"""Xác định pha chu kỳ theo Investment Clock (cách đếm phiếu sửa 02/11/2026).

1. Tín hiệu mỗi chỉ số:
   - chỉ số giá có chuỗi gốc theo tháng (signal="pace"): tốc độ 3 tháng quy năm − tốc độ 12 tháng
     (chuỗi "so cùng kỳ" là trung bình 12 tháng nên phản ứng chậm khi giá vừa tăng/giảm tốc);
   - còn lại: EMA 3 tháng − EMA 8 tháng của chuỗi đã biến đổi.
2. Phiếu = tín hiệu ÷ độ lệch chuẩn của chính tín hiệu đó trong 60 tháng trước (không nhìn tương lai),
   giới hạn ±2 → phiếu có độ lớn (dầu +40% so xu hướng nặng hơn tỷ giá lệch 1%).
3. Điểm trục = trung bình phiếu. |điểm| < NEUTRAL → trục "đứng yên" → pha là "ranh giới" giữa 2 pha.
4. Pha xác nhận chỉ đổi khi một pha rõ ràng lặp lại 2 tháng liên tiếp; tháng ranh giới không đổi pha xác nhận.
"""
import numpy as np
import pandas as pd

CAP = 2.0
NEUTRAL = 0.25

PHASES = {
    (True, False): ("recovery", "Phục hồi"),
    (True, True): ("overheat", "Quá nóng"),
    (False, True): ("stagflation", "Đình lạm"),
    (False, False): ("reflation", "Suy giảm"),
}

PHASE_NOTES = {
    "recovery": "Tăng trưởng tăng tốc, lạm phát còn thấp/giảm. Ngân hàng trung ương thường vẫn nới lỏng; lợi nhuận doanh nghiệp hồi phục, tiêu dùng cải thiện. Lịch sử: giai đoạn thuận lợi nhất cho cổ phiếu.",
    "overheat": "Tăng trưởng mạnh nhưng lạm phát bắt đầu tăng. Ngân hàng trung ương chuyển sang thắt chặt; giá hàng hóa, nguyên liệu, cước vận tải thường tăng; chi phí đầu vào bào mòn biên lợi nhuận.",
    "stagflation": "Tăng trưởng chậm lại trong khi lạm phát vẫn tăng — pha khó nhất: chính sách tiền tệ bị kẹt (hạ lãi suất thì lạm phát, giữ thì kinh tế yếu thêm), sức mua thực giảm.",
    "reflation": "Tăng trưởng chậm lại, lạm phát giảm. Ngân hàng trung ương có dư địa hạ lãi suất; cầu yếu, doanh nghiệp cắt tồn kho; lịch sử: trái phiếu tốt nhất. Đây là pha tạo đáy trước khi Phục hồi.",
}


def to_monthly(s: pd.Series) -> pd.Series:
    s = s.copy()
    s.index = pd.to_datetime(s.index)
    # lỗ đúng 1 tháng giữa chuỗi → nội suy tuyến tính (BLS không công bố CPI, thất nghiệp T10/2025 do
    # chính phủ Mỹ đóng cửa; thiếu điểm này thì YoY tháng 10/2026 ra trống)
    return s.resample("MS").mean().interpolate(limit=1, limit_area="inside")


def transform(s: pd.Series, how: str) -> pd.Series:
    if how == "yoy":
        return (s / s.shift(12) - 1) * 100
    return s


def momentum(s: pd.Series) -> pd.Series:
    # EMA 3 tháng − EMA 8 tháng (kiểu MACD). Đổi 31/10/2026 từ "TB3 − TB3 của 3 tháng trước":
    # trên data thật cách cũ báo chậm khi chỉ số vừa qua đỉnh rồi bật lại (CPI VN 9/2026),
    # cách này vừa ít đổi chiều hơn vừa bắt kịp đổi chiều sớm hơn.
    return s.ewm(span=3).mean() - s.ewm(span=8).mean()


def pace(level: pd.Series) -> pd.Series:
    """Tốc độ 3 tháng quy năm − tốc độ 12 tháng (%), cho chỉ số giá đã điều chỉnh mùa vụ."""
    return ((level / level.shift(3)) ** 4 - 1) * 100 - (level / level.shift(12) - 1) * 100


def signal(level: pd.Series, transformed: pd.Series, kind: str = "ema") -> pd.Series:
    return pace(level) if kind == "pace" else momentum(transformed)


def strength(sig: pd.Series) -> pd.Series:
    """Tín hiệu ÷ độ lệch chuẩn 60 tháng trước đó (tối thiểu 12 tháng), giới hạn ±CAP."""
    sig = sig.dropna()
    scale = sig.rolling(60, min_periods=12).std().shift(1)
    return (sig / scale).replace([np.inf, -np.inf], np.nan).clip(-CAP, CAP)


def axis_votes(series_list):
    """series_list: [(key, signal_series, sign)] → DataFrame phiếu có độ lớn (−CAP..+CAP) theo tháng."""
    cols = {key: strength(s) * sign for key, s, sign in series_list}
    df = pd.DataFrame(cols).sort_index()
    # data công bố lệch nhau: cho phép dùng giá trị tháng trước tối đa 2 tháng
    return df.ffill(limit=2)


def direction(score: float) -> int:
    return 0 if abs(score) < NEUTRAL else (1 if score > 0 else -1)


def label(g: int, i: int):
    """(hướng tăng trưởng, hướng lạm phát) → (khóa, tên). Một trục đứng yên → ranh giới 2 pha."""
    if g and i:
        return PHASES[(g > 0, i > 0)]
    if not g and not i:
        return ("unclear", "Chưa rõ hướng (cả hai trục đứng yên)")
    if not i:
        a, b = PHASES[(g > 0, False)], PHASES[(g > 0, True)]
        return (f"{a[0]}|{b[0]}", f"Ranh giới {a[1]} / {b[1]} (lạm phát đứng yên)")
    a, b = PHASES[(True, i > 0)], PHASES[(False, i > 0)]
    return (f"{a[0]}|{b[0]}", f"Ranh giới {a[1]} / {b[1]} (tăng trưởng đứng yên)")


def classify(growth_inputs, infl_inputs, months=36):
    """Trả về dict: lịch sử pha + pha tháng mới nhất + pha đã xác nhận + phiếu từng chỉ số."""
    if not growth_inputs or not infl_inputs:
        return None
    g = axis_votes(growth_inputs)
    i = axis_votes(infl_inputs)
    # bỏ các tháng cuối mà chưa tới một nửa chỉ số đã công bố (tránh pha dựa trên số kéo dài)
    real = pd.concat([s.rename(k) for k, s, _ in growth_inputs + infl_inputs], axis=1)
    enough = real.notna().sum(axis=1) >= real.shape[1] / 2
    last_ok = enough[enough].index.max()
    g, i = g[g.index <= last_ok], i[i.index <= last_ok]
    idx = g.index.union(i.index)
    g, i = g.reindex(idx).ffill(limit=2), i.reindex(idx).ffill(limit=2)
    gs, is_ = g.mean(axis=1, skipna=True), i.mean(axis=1, skipna=True)
    valid = gs.notna() & is_.notna()
    gs, is_ = gs[valid], is_[valid]
    if gs.empty:
        return None

    hist, confirmed, pending = [], None, None
    for d in gs.index:
        raw = label(direction(gs[d]), direction(is_[d]))
        if raw[0] in ("recovery", "overheat", "stagflation", "reflation"):
            if confirmed is None:
                confirmed = raw
            elif raw != confirmed:
                if pending == raw:
                    confirmed, pending = raw, None
                else:
                    pending = raw
            else:
                pending = None
        hist.append({
            "date": d.strftime("%Y-%m"),
            "growth": round(float(gs[d]), 2), "inflation": round(float(is_[d]), 2),
            "raw": raw[0], "raw_name": raw[1], "phase": confirmed and confirmed[0],
        })

    last = hist[-1]
    d = gs.index[-1]
    detail = []
    for axis, df in (("growth", g), ("inflation", i)):
        for k in df.columns:
            v = df.loc[d, k]
            detail.append({"axis": axis, "key": k, "vote": None if pd.isna(v) else round(float(v), 2)})
    key, name = confirmed or (None, None)
    return {
        "phase": key, "phase_name": name, "note": PHASE_NOTES.get(key, ""),
        "latest": last["raw"], "latest_name": last["raw_name"],
        "latest_note": PHASE_NOTES.get(last["raw"], "Một trục chưa có hướng rõ (thay đổi nhỏ hơn mức dao động bình thường) — "
                                       "nền kinh tế đang ở giữa hai pha; xem chỉ báo sớm để biết sẽ nghiêng về phía nào."),
        "latest_confirmed": last["raw"] == key,
        "as_of": last["date"],
        "growth_score": last["growth"], "inflation_score": last["inflation"],
        "confidence": round(min(1.0, (abs(last["growth"]) + abs(last["inflation"])) / 2), 2),
        "n_growth": len(growth_inputs), "n_infl": len(infl_inputs),
        "votes": detail,
        "history": hist[-months:] if months else hist,
    }


def sahm_rule(unrate: pd.Series):
    """Sahm: TB 3 tháng thất nghiệp − đáy (TB 3 tháng) 12 tháng trước ≥ 0.5 → tín hiệu suy thoái."""
    ma = unrate.rolling(3).mean()
    gap = ma - ma.rolling(12).min().shift(1)
    gap = gap.dropna()
    if gap.empty:
        return None
    return {"value": round(float(gap.iloc[-1]), 2), "as_of": gap.index[-1].strftime("%Y-%m"),
            "triggered": bool(gap.iloc[-1] >= 0.5),
            "series": [{"date": d.strftime("%Y-%m"), "v": round(float(v), 2)} for d, v in gap.iloc[-36:].items()]}


def curve_status(curve_m: pd.Series):
    c = curve_m.dropna()
    if c.empty:
        return None
    last = float(c.iloc[-1])
    recent = c.iloc[-24:]
    inverted_recently = bool((recent < 0).any())
    if last < 0:
        state, msg = "inverted", "Đang đảo ngược — lịch sử thường đi trước suy thoái 12–18 tháng."
    elif inverted_recently:
        state, msg = "uninverting", "Vừa thoát đảo ngược trong 24 tháng qua — giai đoạn này lịch sử hay trùng thời điểm suy thoái bắt đầu. Theo dõi thêm thất nghiệp (Sahm rule)."
    else:
        state, msg = "normal", "Dương bình thường — không có tín hiệu cảnh báo từ yield curve."
    return {"value": round(last, 2), "as_of": c.index[-1].strftime("%Y-%m"), "state": state, "msg": msg}
