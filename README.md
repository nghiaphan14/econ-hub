# Econ Hub — theo dõi sức khỏe kinh tế VN & thế giới (project cá nhân)

Mở `output\dashboard.html` bằng trình duyệt. Tab: Tổng quan (bản tin tuần `data/weekly_brief.json`, kịch bản 6–12 tháng, gợi ý doanh nghiệp), Việt Nam / Mỹ / Trung Quốc (pha + "vì sao" + dải 3 năm + chỉ số theo sớm/trùng/muộn), Toàn cầu, Sự kiện, Cách đọc. So với tuần trước nhờ ảnh chụp `output/snapshots/`.

## Lịch tự động
Scheduled task `econ-hub-weekly` (Claude desktop app → mục Scheduled): 8:00 sáng thứ Ba hằng tuần, chạy toàn bộ `AGENT_WEEKLY.md`. Chỉ chạy khi app đang mở; app tắt lúc đến giờ thì chạy ở lần mở app sau. Tạo 02/11/2026.

## Cách chạy
```
python fetch.py   # tải data FRED / OECD / Yahoo / VNDirect + đọc data/vn_monthly.csv → hub.db
python build.py   # tính pha, cảnh báo, chuỗi tác động → output/dashboard.html
```
Data VN theo tháng và sự kiện tuần: agent làm theo `AGENT_WEEKLY.md`.

## Cấu trúc
| File | Vai trò |
|---|---|
| `config/indicators.json` | Danh sách chỉ số, nguồn, trục (growth/inflation), giải thích tăng/giảm nghĩa là gì |
| `config/causal_map.json` | Bản đồ nhân quả (node + cạnh có dấu, độ trễ, lý do) — **bản nháp chờ duyệt** |
| `data/vn_monthly.csv` | Data VN theo tháng, mỗi số kèm link nguồn |
| `data/events.json` | Sự kiện 8 tuần gần nhất, gắn node trên bản đồ nhân quả |
| `phase.py` | Investment Clock + Sahm rule + yield curve |
| `fetch.py`, `build.py` | Tải data, dựng dashboard |
| `templates/dashboard.html` | Giao diện (data nhúng lúc build) |

## Logic (đã duyệt 31/10/2026, sửa 02/11/2026)
Lý thuyết đầy đủ: `docs/ly_thuyet_7_tang.md`. Phân tích từng kỳ: `analysis/`.
- **Hai kết quả mỗi nước (02/11):** mỗi chỉ số có `role` sớm/trùng/muộn trong `config/indicators.json`. *Pha hiện tại* = chỉ báo trùng + muộn; *hướng sắp tới* = chỉ báo sớm (`also_feeds` cho phép 1 chỉ số bỏ phiếu cho nước khác, vd dầu Brent → lạm phát sắp tới của US/CN/VN, CLI Mỹ/G20 → tăng trưởng sắp tới VN). Hai kết quả khác nhau → cảnh báo chuyển pha.
- **Đếm phiếu (02/11):** phiếu = tín hiệu EMA3−EMA8 ÷ độ lệch chuẩn 60 tháng trước của chính nó, giới hạn ±2; trục có |điểm| < 0,25 = "đứng yên" → pha "ranh giới". Tiêu đề thẻ = pha tháng mới nhất, kèm nhãn đã/chưa xác nhận 2 tháng. Đã thử "tốc độ giá 3 tháng/6 tháng quy năm" cho chỉ số giá → kém EMA trên lịch sử Mỹ (nhiễu) nên không dùng. Kiểm định: `python backtest.py` so với mốc chuyên gia `data/benchmark_phases.csv` → `analysis/backtest_result.md`.
- **Pha** = hướng tăng trưởng × hướng lạm phát. Mỗi chỉ số bỏ phiếu theo momentum = EMA 3 tháng − EMA 8 tháng (đổi 31/10 từ "TB3 − TB3 của 3 tháng trước" — xem Giới hạn). Điểm trục = trung bình phiếu; độ tin cậy = |điểm|. Đổi pha cần 2 tháng liên tiếp. Bỏ các tháng cuối khi chưa tới một nửa chỉ số công bố.
- **Cảnh báo Mỹ**: yield curve 10Y–2Y (đảo ngược / vừa thoát đảo ngược), Sahm rule ≥ 0.5.
- **Chuỗi tác động**: sự kiện gắn node gốc + chiều; đi theo cạnh tối đa 3 bước, hiệu ứng = chiều × tích dấu.

## Giới hạn đã biết
- Momentum cũ (TB3 − TB3 trễ 3 tháng) báo "giảm" khi chỉ số vừa qua đỉnh rồi bật lại (CPI VN 9/2026: 4.45 → 4.89 → 5.08). Đã thử trên data thật: độ dốc 6 tháng cũng sai cùng kiểu; EMA3 − EMA8 ít đổi chiều nhất (CPI Mỹ 5 lần/36 tháng so với 10) và bắt kịp đổi chiều → chọn.
- Nhược điểm của EMA3 − EMA8: nó đo "đang trên hay dưới xu hướng 8 tháng", nên chỉ số đang hạ nhẹ nhưng vẫn cao hơn mấy tháng trước vẫn có thể hiện "tăng" (vd lạm phát cơ bản VN 9/2026).
- Lỗ 1 tháng giữa chuỗi được nội suy tuyến tính (CPI, thất nghiệp Mỹ T10/2025 không công bố do đóng cửa chính phủ) — giá trị đó là ước tính.
- Trục có 2 chỉ số (vd lạm phát hiện tại Mỹ, VN: CPI + core) dễ hòa phiếu → điểm 0 → giữ hướng của pha đang xác nhận.
- Trung Quốc: từ 02/11 thêm xuất khẩu (FRED, trễ ~2 tháng) và IIP, bán lẻ, PPI (NBS, `data/cn_monthly.csv`); NBS gộp T1–T2 nên 2 tháng đầu năm cùng một giá trị.
- ISM PMI Mỹ không có nguồn miễn phí → chưa dùng.
- VN-Index lấy từ API chart không chính thức của VNDirect — có thể đổi/hỏng.
- FRED chặn request có User-Agent giả trình duyệt → `fetch_fred` gọi không header.
