"""Chấm mô hình pha (cách cũ vs cách mới) theo mốc chuẩn chuyên gia data/benchmark_phases.csv.

Mỗi tháng trong một giai đoạn chuẩn: so hướng tăng trưởng và hướng lạm phát của "pha hiện tại"
với hướng chuyên gia nhận định. Mỗi trục: trùng = 1, một bên đứng yên (0) = 0.5, ngược chiều = 0.
Cho lệch ±1 tháng (lấy tháng khớp nhất) vì số liệu và quy tắc xác nhận đều có độ trễ.
Chạy: python backtest.py [NEUTRAL...]  → in bảng + ghi analysis/backtest_result.md
"""
import csv
import json
import sqlite3
import sys
from pathlib import Path

import pandas as pd

import phase as ph

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).parent


def load():
    cfg = json.loads((ROOT / "config" / "indicators.json").read_text(encoding="utf-8"))["indicators"]
    con = sqlite3.connect(ROOT / "hub.db")
    df = pd.read_sql("SELECT key, date, value FROM obs", con)
    con.close()
    raw = {k: g.set_index("date")["value"].sort_index() for k, g in df.groupby("key")}
    level, monthly, sigs = {}, {}, {}
    for i in cfg:
        s = raw.get(i["key"])
        level[i["key"]] = ph.to_monthly(s) if s is not None and len(s) else pd.Series(dtype=float)
        monthly[i["key"]] = ph.transform(level[i["key"]], i["transform"])
    for i in cfg:
        k = i["key"]
        if i.get("deflate_by"):
            monthly[k] = (monthly[k] - monthly[i["deflate_by"]]).dropna()
        sigs[k] = ph.signal(level[k], monthly[k], i.get("signal", "ema"))
    return cfg, monthly, sigs


def inputs(cfg, series, reg, axis):
    out = []
    for i in cfg:
        s = series[i["key"]].dropna()
        if s.empty or i["role"] not in ("coincident", "lagging"):
            continue
        if i["region"] == reg and i["axis"] == axis:
            out.append((i["key"], s, i["sign"]))
        out += [(i["key"], s, f["sign"]) for f in i.get("also_feeds", []) if f["region"] == reg and f["axis"] == axis]
    return out


def dirs_new(cfg, sigs, reg, neutral):
    ph.NEUTRAL = neutral
    r = ph.classify(inputs(cfg, sigs, reg, "growth"), inputs(cfg, sigs, reg, "inflation"), months=None)
    return {h["date"]: (ph.direction(h["growth"]), ph.direction(h["inflation"])) for h in r["history"]}


def dirs_old(cfg, monthly, reg):
    """Cách trước 02/11: phiếu ±1 theo dấu EMA3−EMA8 trên chuỗi đã biến đổi, hòa = 0."""
    out = {}
    axes = {}
    for axis in ("growth", "inflation"):
        cols = {k: (ph.momentum(s) * sg).apply(lambda x: (x > 0) - (x < 0)) for k, s, sg in inputs(cfg, monthly, reg, axis)}
        axes[axis] = pd.DataFrame(cols).sort_index().ffill(limit=2).mean(axis=1)
    both = pd.concat(axes, axis=1).dropna()
    for d, row in both.iterrows():
        out[d.strftime("%Y-%m")] = tuple(int((v > 0) - (v < 0)) for v in row)
    return out


def axis_score(m, b):
    return 1.0 if m == b else 0.5 if 0 in (m, b) else 0.0


def score(model, bench):
    rows = []
    for b in bench:
        months = pd.period_range(b["start"], b["end"], freq="M")
        per = []
        for p in months:
            cand = [model.get(str(p + k)) for k in (-1, 0, 1)]
            cand = [c for c in cand if c]
            if not cand:
                continue
            per.append(max((axis_score(c[0], int(b["growth_dir"])) + axis_score(c[1], int(b["infl_dir"]))) / 2 for c in cand))
        rows.append({**b, "n": len(per), "score": round(sum(per) / len(per), 2) if per else None})
    return rows


def main():
    cfg, monthly, sigs = load()
    with open(ROOT / "data" / "benchmark_phases.csv", encoding="utf-8-sig") as f:
        bench = list(csv.DictReader(f))
    neutrals = [float(x) for x in sys.argv[1:]] or [0.15, 0.25, 0.35, 0.5]
    lines = ["# Kết quả chấm mô hình theo mốc chuẩn chuyên gia", "",
             "Điểm mỗi giai đoạn = trung bình các tháng; mỗi trục trùng hướng = 1, một bên đứng yên = 0,5, ngược = 0; cho lệch ±1 tháng.", ""]
    summary = []
    for reg in ("US", "CN", "VN"):
        bs = [b for b in bench if b["region"] == reg]
        res = {"cũ": score(dirs_old(cfg, monthly, reg), bs)}
        for n in neutrals:
            res[f"mới {n}"] = score(dirs_new(cfg, sigs, reg, n), bs)
        lines += [f"## {reg}", "", "| Giai đoạn | Chuẩn TT/LP | Mức chắc | " + " | ".join(res) + " |",
                  "|---|---|---|" + "---|" * len(res)]
        for idx, b in enumerate(bs):
            cells = [str(r[idx]["score"]) if r[idx]["score"] is not None else "–" for r in res.values()]
            lines.append(f"| {b['start']}→{b['end']} | {b['growth_dir']}/{b['infl_dir']} | {b['certainty']} | " + " | ".join(cells) + " |")
        for name, r in res.items():
            ok = [x for x in r if x["score"] is not None]
            must = [x for x in ok if x["certainty"] == "BAT_BUOC"]
            avg = lambda xs: round(sum(x["score"] * x["n"] for x in xs) / max(1, sum(x["n"] for x in xs)), 2) if xs else None
            summary.append((reg, name, avg(ok), avg(must), len(ok), len(r)))
        lines.append("")
    lines += ["## Tổng hợp", "", "| Nước | Cách | Điểm chung | Điểm mốc bắt buộc | Giai đoạn có data |", "|---|---|---|---|---|"]
    lines += [f"| {r} | {n} | {a} | {m} | {k}/{t} |" for r, n, a, m, k, t in summary]
    (ROOT / "analysis" / "backtest_result.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    for r, n, a, m, k, t in summary:
        print(f"{r} {n:9s} chung {a}  bắt buộc {m}  ({k}/{t} giai đoạn có data)")


if __name__ == "__main__":
    main()
