"""Tính pha + tóm tắt chỉ số + chuỗi tác động sự kiện → output/dashboard.html."""
import json
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd

import phase as ph

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).parent
REGIONS = {"US": "Mỹ", "CN": "Trung Quốc", "VN": "Việt Nam", "GL": "Toàn cầu"}


def load_series(con):
    df = pd.read_sql("SELECT key, date, value FROM obs", con)
    return {k: g.set_index("date")["value"].sort_index() for k, g in df.groupby("key")}


def summarize(ind, s_monthly, sig, raw):
    s = s_monthly.dropna()
    if s.empty:
        return {**ind, "has_data": False}

    def chg(n):
        return None if len(s) <= n else round(float(s.iloc[-1] - s.iloc[-1 - n]), 2)

    mom = sig.dropna()
    trend = None if mom.empty else (1 if mom.iloc[-1] > 0 else -1 if mom.iloc[-1] < 0 else 0)
    last_raw_date = raw.index.max() if raw is not None and len(raw) else None
    return {
        **ind, "has_data": True,
        "last": round(float(s.iloc[-1]), 2), "last_month": s.index[-1].strftime("%Y-%m"),
        "last_obs": last_raw_date,
        "chg_1m": chg(1), "chg_3m": chg(3), "chg_12m": chg(12),
        "trend": trend,
        "spark": [{"d": d.strftime("%Y-%m"), "v": round(float(v), 2)} for d, v in s.iloc[-60:].items()],
    }


def propagate(edges, start, direction, max_hops=3):
    """Đi theo mũi tên từ node gốc; hiệu ứng = direction × tích các sign."""
    out, frontier, seen = [], [(start, direction, [])], {start}
    for hop in range(1, max_hops + 1):
        nxt = []
        for node, eff, path in frontier:
            for e in edges:
                if e["from"] == node and e["to"] not in seen:
                    ne = eff * e["sign"]
                    p = path + [{"from": node, "to": e["to"], "effect": ne, "why": e["why"], "lag": e["lag"]}]
                    out.append({"node": e["to"], "effect": ne, "hop": hop, "path": p})
                    nxt.append((e["to"], ne, p))
        seen.update(n for n, _, _ in nxt)
        frontier = nxt
    return out


def main():
    cfg = json.loads((ROOT / "config" / "indicators.json").read_text(encoding="utf-8"))["indicators"]
    cmap = json.loads((ROOT / "config" / "causal_map.json").read_text(encoding="utf-8"))
    # tham số 1 (tùy chọn): file events khác để test; tham số 2: file output
    ev_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "events.json"
    events = json.loads(ev_path.read_text(encoding="utf-8"))
    con = sqlite3.connect(ROOT / "hub.db")
    raw = load_series(con)
    log = {r[0]: {"fetched_at": r[1], "status": r[2], "n": r[3], "last_date": r[4]}
           for r in con.execute("SELECT * FROM fetch_log")}
    con.close()

    level, monthly, sigs, inds = {}, {}, {}, []
    for ind in cfg:
        s = raw.get(ind["key"])
        level[ind["key"]] = ph.to_monthly(s) if s is not None and len(s) else pd.Series(dtype=float)
        monthly[ind["key"]] = ph.transform(level[ind["key"]], ind["transform"])
    for ind in cfg:
        k = ind["key"]
        if ind.get("deflate_by"):  # bán lẻ thực ước tính = danh nghĩa − CPI cùng tháng
            monthly[k] = (monthly[k] - monthly[ind["deflate_by"]]).dropna()
        sigs[k] = ph.signal(level[k], monthly[k], ind.get("signal", "ema"))
        inds.append({**summarize(ind, monthly[k], sigs[k], raw.get(k)), "fetch": log.get(k)})

    # Tầng 6: "pha hiện tại" từ chỉ báo trùng + muộn, "hướng sắp tới" từ chỉ báo sớm (sửa 02/11/2026)
    def inputs(reg, axis, roles):
        out = []
        for i in cfg:
            s = sigs[i["key"]].dropna()
            if s.empty or i["role"] not in roles:
                continue
            if i["region"] == reg and i["axis"] == axis:
                out.append((i["key"], s, i["sign"]))
            out += [(i["key"], s, f["sign"]) for f in i.get("also_feeds", [])
                    if f["region"] == reg and f["axis"] == axis]
        return out

    phases, full = {}, {}
    for reg in ("US", "CN", "VN"):
        now_roles, lead_roles = ("coincident", "lagging"), ("leading",)
        cur = ph.classify(inputs(reg, "growth", now_roles), inputs(reg, "inflation", now_roles))
        out = ph.classify(inputs(reg, "growth", lead_roles), inputs(reg, "inflation", lead_roles))
        if cur:
            cur["outlook"] = out and {k: out[k] for k in ("latest", "latest_name", "as_of", "growth_score",
                                                          "inflation_score", "confidence", "votes")}
            # chỉ báo sớm chỉ một pha rõ ràng, khác pha tháng mới nhất của chỉ báo trùng → cảnh báo chuyển pha
            cur["transition"] = bool(out and "|" not in out["latest"] and out["latest"] != "unclear"
                                     and out["latest"] != cur["latest"])
        phases[reg] = cur
        # lịch sử đầy đủ (không cắt 36 tháng) để so với mốc chuẩn chuyên gia
        full[reg] = {"current": ph.classify(inputs(reg, "growth", now_roles), inputs(reg, "inflation", now_roles), months=None),
                     "outlook": out and ph.classify(inputs(reg, "growth", lead_roles), inputs(reg, "inflation", lead_roles), months=None)}

    risk = {
        "sahm": ph.sahm_rule(monthly["us_unrate"].dropna()),
        "curve": ph.curve_status(monthly["us_curve"]),
    }

    for ev in events.get("events", []):
        ev["chains"] = [{"node": n["node"], "direction": n["direction"],
                         "effects": propagate(cmap["edges"], n["node"], n["direction"])}
                        for n in ev.get("nodes", []) if n.get("node") in cmap["nodes"]]

    # bản tin tuần (agent hằng tuần viết) + so với ảnh chụp pha của lần build ≥5 ngày trước
    brief_path = ROOT / "data" / "weekly_brief.json"
    brief = json.loads(brief_path.read_text(encoding="utf-8")) if brief_path.exists() else None
    snap_dir = ROOT / "output" / "snapshots"
    snap_dir.mkdir(parents=True, exist_ok=True)
    today = datetime.now().date()
    snap = {r: p and {"latest": p["latest"], "latest_name": p["latest_name"],
                      "outlook": p["outlook"] and p["outlook"]["latest_name"]} for r, p in phases.items()}
    older = sorted(f for f in snap_dir.glob("*.json") if (today - datetime.strptime(f.stem, "%Y-%m-%d").date()).days >= 5)
    prev = json.loads(older[-1].read_text(encoding="utf-8")) | {"date": older[-1].stem} if older else None
    (snap_dir / f"{today}.json").write_text(json.dumps(snap, ensure_ascii=False), encoding="utf-8")

    payload = {
        "built_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "regions": REGIONS, "phases": phases, "risk": risk, "indicators": inds,
        "events": events, "causal": cmap, "brief": brief, "prev": prev,
    }
    tpl = (ROOT / "templates" / "dashboard.html").read_text(encoding="utf-8")
    html = tpl.replace("/*__DATA__*/null", json.dumps(payload, ensure_ascii=False))
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "output" / "dashboard.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    # cùng data dạng JSON cho agent phân tích đọc
    (out.parent / "data.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    hist = {r: {k: v and v["history"] for k, v in f.items()} for r, f in full.items()}
    (out.parent / "phase_history.json").write_text(json.dumps(hist, ensure_ascii=False, indent=1), encoding="utf-8")

    for reg, p in phases.items():
        o = p and p["outlook"]
        print(f"{REGIONS[reg]:12s}: " + (f"hiện tại {p['latest_name']} [{'đã xác nhận' if p['latest_confirmed'] else 'xác nhận: ' + str(p['phase_name'])}] "
              f"(TT {p['growth_score']:+.2f}, LP {p['inflation_score']:+.2f}, tháng {p['as_of']})"
              + (f" | sắp tới {o['latest_name']} (TT {o['growth_score']:+.2f}, LP {o['inflation_score']:+.2f}, tháng {o['as_of']})" if o else " | sắp tới: chưa đủ data")
              + (" | ⚠ CHUYỂN PHA" if p["transition"] else "") if p else "chưa đủ data"))
    print(f"Sahm: {risk['sahm'] and risk['sahm']['value']} | Curve: {risk['curve'] and risk['curve']['state']}")
    print(f"Đã ghi {out}")


if __name__ == "__main__":
    main()
