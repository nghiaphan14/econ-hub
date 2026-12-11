"""Tải data các chỉ số trong config/indicators.json vào hub.db (SQLite).

Nguồn tự động: FRED (CSV công khai), OECD SDMX, Yahoo Finance. Nguồn 'manual'
(data VN theo tháng) đọc từ data/vn_monthly.csv do agent hằng tuần ghi.
Mỗi chỉ số lỗi thì bỏ qua và ghi log, không làm hỏng cả lần chạy.
"""
import csv
import io
import json
import sqlite3
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

sys.stdout.reconfigure(encoding="utf-8")  # console Windows mặc định cp1252, không in được tiếng Việt

ROOT = Path(__file__).parent
DB = ROOT / "hub.db"
START = "2015-01-01"


def init_db(con):
    con.execute("""CREATE TABLE IF NOT EXISTS obs (
        key TEXT, date TEXT, value REAL, PRIMARY KEY (key, date))""")
    con.execute("""CREATE TABLE IF NOT EXISTS fetch_log (
        key TEXT PRIMARY KEY, fetched_at TEXT, status TEXT, n INTEGER, last_date TEXT)""")


def fetch_fred(sid):
    # FRED chặn request có User-Agent trình duyệt giả → gọi không gắn header
    r = requests.get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={START}", timeout=40)
    r.raise_for_status()
    rows = list(csv.reader(io.StringIO(r.text)))[1:]
    return [(d, float(v)) for d, v in rows if v not in ("", ".")]


def fetch_oecd(dataflow, area):
    if dataflow == "cli":
        url = (f"https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_CLI,4.1/"
               f"{area}.M.LI...AA...H?startPeriod={START[:7]}&format=csvfile")
    else:  # CPI tổng, % so cùng kỳ
        url = (f"https://sdmx.oecd.org/public/rest/data/OECD.SDD.TPS,DSD_PRICES@DF_PRICES_ALL,1.0/"
               f"{area}.M.N.CPI.PA._T.N.GY?startPeriod={START[:7]}&format=csvfile")
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    out = []
    for row in csv.DictReader(io.StringIO(r.text)):
        if row.get("OBS_VALUE"):
            out.append((row["TIME_PERIOD"] + "-01", float(row["OBS_VALUE"])))
    return sorted(out)


def fetch_yahoo(sym):
    r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}",
                     params={"range": "10y", "interval": "1d"},
                     headers={"User-Agent": "Mozilla/5.0"}, timeout=40)
    r.raise_for_status()
    res = r.json()["chart"]["result"][0]
    closes = res["indicators"]["quote"][0]["close"]
    out = []
    for ts, c in zip(res["timestamp"], closes):
        if c is not None:
            out.append((datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d"), float(c)))
    return out


def fetch_vndirect(sym):
    # Yahoo không có lịch sử VN-Index → dùng API chart công khai của VNDirect (không chính thức, có thể đổi)
    now = int(time.time())
    r = requests.get("https://dchart-api.vndirect.com.vn/dchart/history",
                     params={"resolution": "D", "symbol": sym, "from": now - 10 * 365 * 86400, "to": now},
                     headers={"User-Agent": "Mozilla/5.0"}, timeout=40)
    r.raise_for_status()
    j = r.json()
    return [(datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d"), float(c))
            for ts, c in zip(j["t"], j["c"]) if c is not None]


def load_manual():
    """data/vn_monthly.csv, data/cn_monthly.csv: date (YYYY-MM), indicator, value, source_url, note."""
    by_key = {}
    for name in ("vn_monthly.csv", "cn_monthly.csv"):
        path = ROOT / "data" / name
        if not path.exists():
            continue
        with open(path, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                if not row.get("value"):
                    continue
                by_key.setdefault(row["indicator"].strip(), []).append(
                    (row["date"].strip()[:7] + "-01", float(row["value"])))
    return by_key


def main():
    cfg = json.loads((ROOT / "config" / "indicators.json").read_text(encoding="utf-8"))
    con = sqlite3.connect(DB)
    init_db(con)
    manual = load_manual()
    now = datetime.now().isoformat(timespec="seconds")
    failed = []
    for ind in cfg["indicators"]:
        key, src, sid = ind["key"], ind["source"], ind["id"]
        try:
            if src == "fred":
                data = fetch_fred(sid)
                time.sleep(0.5)
            elif src == "oecd_cli":
                data = fetch_oecd("cli", sid)
            elif src == "oecd_cpi":
                data = fetch_oecd("cpi", sid)
            elif src == "yahoo":
                data = fetch_yahoo(sid)
            elif src == "vndirect":
                data = fetch_vndirect(sid)
            elif src == "manual":
                data = manual.get(sid, [])
            else:
                raise ValueError(f"source lạ: {src}")
            if not data and src != "manual":
                raise ValueError("không có dòng nào")
            con.execute("DELETE FROM obs WHERE key=?", (key,))
            con.executemany("INSERT OR REPLACE INTO obs VALUES (?,?,?)", [(key, d, v) for d, v in data])
            last = data[-1][0] if data else None
            status = "ok" if data else "trống"
            con.execute("INSERT OR REPLACE INTO fetch_log VALUES (?,?,?,?,?)", (key, now, status, len(data), last))
            print(f"[{status}] {key:14s} {len(data):5d} dòng, mới nhất {last}")
        except Exception as e:
            failed.append(key)
            # giữ data cũ trong DB, chỉ ghi lỗi
            con.execute("INSERT OR REPLACE INTO fetch_log (key, fetched_at, status, n, last_date) "
                        "VALUES (?, ?, ?, COALESCE((SELECT n FROM fetch_log WHERE key=?),0), "
                        "(SELECT last_date FROM fetch_log WHERE key=?))",
                        (key, now, f"lỗi: {type(e).__name__}", key, key))
            print(f"[LỖI] {key}: {e}")
        con.commit()
    con.close()
    print(f"Xong. Lỗi: {failed or 'không'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
