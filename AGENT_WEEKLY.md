# Nhiệm vụ agent hằng tuần — Econ Hub

Thư mục: `C:\Users\admin\econ-hub`. Chạy xong thì dashboard ở `output\dashboard.html`.

## Nguyên tắc bắt buộc
- **Không bịa số.** Mỗi con số ghi vào `data/vn_monthly.csv` phải có `source_url` trỏ tới trang có đúng con số đó (thông cáo GSO, SBV, S&P Global, báo chính thống trích GSO). Không tìm được thì bỏ trống, không ước lượng.
- Mỗi sự kiện phải có ít nhất 1 link nguồn.
- Chỉ ghi vào `data/vn_monthly.csv` và `data/events.json`. Không sửa `config/` (bản đồ nhân quả và danh sách chỉ số do anh Nghia duyệt) — nếu thấy cần thêm cạnh/node, ghi đề xuất ở cuối báo cáo.

## Bước 1 — Cập nhật data Việt Nam theo tháng
File `data/vn_monthly.csv`, cột: `date,indicator,value,source_url,note`
- `date` = tháng dữ liệu, dạng `YYYY-MM` (không phải ngày công bố).
- Mỗi (date, indicator) chỉ 1 dòng; nếu đã có thì cập nhật khi số được điều chỉnh.

| indicator | Ý nghĩa — ghi đúng loại số | Nguồn thường dùng |
|---|---|---|
| `vn_pmi` | PMI sản xuất S&P Global Việt Nam (điểm) | S&P Global / báo trích |
| `vn_iip` | IIP **tháng** so với cùng kỳ năm trước (%) — KHÔNG lấy số lũy kế từ đầu năm | GSO thông cáo tháng |
| `vn_export` | Kim ngạch xuất khẩu **tháng** so với cùng kỳ (%) — không lấy lũy kế | GSO / Hải quan |
| `vn_retail` | Tổng mức bán lẻ hàng hóa & dịch vụ **tháng** so cùng kỳ (%) | GSO |
| `vn_cpi` | CPI tháng so với cùng kỳ năm trước (%) | GSO |
| `vn_core_cpi` | Lạm phát cơ bản tháng so cùng kỳ (%) | GSO |
| `vn_refi` | Lãi suất tái cấp vốn SBV (%) — ghi cho mỗi tháng, kể cả khi không đổi | SBV |

Lần chạy đầu: backfill **từ 2024-01 tới tháng mới nhất**. Các lần sau: thêm tháng mới, kiểm tra 2 tháng gần nhất có bị điều chỉnh không.
Nếu GSO chỉ đưa số lũy kế thì ghi `note` và bỏ trống `value` — không tự trừ ra số tháng nếu không chắc.

### Bước 1b — Data Trung Quốc theo tháng
File `data/cn_monthly.csv` (cùng định dạng). `cn_iip` (giá trị gia tăng công nghiệp tháng, % YoY), `cn_retail` (bán lẻ hàng tiêu dùng tháng, % YoY), `cn_ppi` (PPI tháng, % YoY) — nguồn thông cáo NBS (stats.gov.cn). T1–T2 NBS gộp: ghi cùng giá trị cho cả 2 tháng, note "NBS gộp T1-T2".

## Bước 2 — Sự kiện tuần
File `data/events.json`. Giữ sự kiện của **8 tuần gần nhất**, xóa cũ hơn. Mỗi tuần chọn **3–8 sự kiện có tác động vĩ mô thật** (chính sách Fed/SBV/PBoC, thuế quan, giá dầu, địa chính trị, số liệu lớn công bố lệch dự báo). Bỏ qua tin vụn.

```json
{
  "updated": "2026-11-07",
  "events": [
    {
      "date": "2026-11-05",
      "type": "Chính sách tiền tệ | Thương mại/thuế quan | Hàng hóa | Địa chính trị | Số liệu",
      "title": "Ngắn, dạng tin",
      "summary": "2–3 câu: chuyện gì xảy ra, con số chính.",
      "surprise": "So với dự báo thị trường: cao hơn/thấp hơn/đúng kỳ vọng (ghi số nếu có). Bỏ trống nếu không áp dụng.",
      "context": "1–2 câu nối với tình hình hiện tại trên dashboard (pha, chỉ số liên quan).",
      "sources": ["https://..."],
      "nodes": [{"node": "us_fedfunds", "direction": 1}]
    }
  ]
}
```
- `nodes[].node` phải là khóa có trong `config/causal_map.json` → `nodes`.
- `direction`: **+1 nếu sự kiện đẩy node đó lên SO VỚI KỲ VỌNG/hiện trạng, −1 nếu đẩy xuống.** Ví dụ Fed giữ nguyên khi thị trường đã kỳ vọng giữ → không gắn node (không có cú sốc); Fed giữ khi thị trường kỳ vọng cắt → `us_fedfunds` +1.
- Chỉ gắn 1–2 node gốc trực tiếp nhất; dashboard tự suy ra chuỗi lan tỏa.
- Nếu nguồn yếu (blog, trang môi giới, tin ghép từ nhiều nguồn không khớp) → thêm trường `"verify": "lý do ngắn"`; dashboard hiện nhãn "nguồn yếu – cần kiểm".

## Bước 3 — Chạy pipeline
```
cd C:\Users\admin\econ-hub
python fetch.py
python build.py
```
`fetch.py` báo `[LỖI]` ở chỉ số nào thì ghi vào báo cáo (data cũ vẫn giữ).

## Bước 3b — Bản tin tuần (tab "Tổng quan" của dashboard)
Sau khi build, đọc `output/data.json` (pha hiện tại, hướng sắp tới, phiếu từng chỉ số, `prev` = pha tuần trước) và viết lại `data/weekly_brief.json` theo đúng cấu trúc file hiện có: `week`, `data_to`, `headline` (2–3 câu), `countries.{US,CN,VN}.summary/meaning`, `watch` (lịch số liệu 2–6 tuần tới + xem điều gì), `scenarios` (chính/tốt/xấu cho 6–12 tháng, mỗi kịch bản có dấu hiệu nhận biết), `business` (gợi ý chung cho doanh nghiệp xuất khẩu), `sources`.
- Văn phong dễ hiểu như `docs/ly_thuyet_7_tang.md`; mỗi con số phải có trong data hoặc có nguồn; kịch bản bám nhận định đa số tổ chức (IMF/OECD/Fed/ADB/WB…), ghi rõ chỗ mình khác họ.
- Pha đổi so với `prev` → nói rõ trong headline và giải thích vì sao (chỉ số nào kéo).
- Không khuyến nghị đầu tư (cổ phiếu, vàng, tiền số…). Rồi chạy lại `python build.py`.
- Cảnh giác: một số URL trang NSO ghi năm 2019/2020 nhưng nội dung là báo cáo năm khác — kiểm năm trong nội dung.

## Bước 4 — Báo cáo ngắn (5–10 dòng)
Pha hiện tại của Mỹ / Trung Quốc / Việt Nam và có đổi so với tuần trước không; 2–3 sự kiện quan trọng nhất; chỉ số nào lỗi/thiếu; đề xuất sửa bản đồ nhân quả (nếu có).
