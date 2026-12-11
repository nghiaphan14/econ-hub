# Mốc chuẩn lịch sử: chuyên gia nhận định pha kinh tế thế nào tại từng thời điểm

Dựng ngày 02/11/2026. Mục đích: khi chạy lại mô hình pha (cách đếm phiếu mới) trên lịch sử, so kết quả với những gì tổ chức uy tín và báo chí nói **tại thời điểm đó**. Dữ liệu máy đọc: [data/benchmark_phases.csv](../data/benchmark_phases.csv), mỗi dòng có link nguồn.

## Cách đọc

- **Hướng tăng trưởng / lạm phát:** ↑ nhanh lên, ↓ chậm lại, → đi ngang. Đây là **hướng thay đổi** như lý thuyết Tầng 0, không phải mức cao hay thấp.
- **Pha** suy ra theo Investment Clock. Khi hai pha cùng hợp lý thì ghi "ranh giới A/B" (trong CSV dùng `A|B`).
- **Mức chắc chắn:**
  - **BẮT BUỘC:** ai cũng đồng ý. Mô hình **phải** bắt đúng các giai đoạn này, nếu sai là mô hình có lỗi.
  - **Rõ:** đa số nguồn cùng chiều.
  - **Tranh cãi:** nguồn lệch nhau, hoặc tăng trưởng và lạm phát kéo hai chiều. Mô hình ra "ranh giới" hay một trong hai pha đều chấp nhận được.
- **Hồi cứu:** nhận định viết sau thời điểm đó (ví dụ NBER công bố ngày suy thoái 2020 vào 7/2021). Những dòng này ghi rõ trong cột `note`.

Trong CSV, cột `certainty` dùng `BAT_BUOC` / `ro` / `tranh_cai`. Cột `growth_dir` và `infl_dir` dùng 1 / 0 / −1.

---

## Mỹ (2016–2026): 19 giai đoạn

| Giai đoạn | Tăng trưởng | Lạm phát | Pha | Chắc chắn | Căn cứ chính |
|---|---|---|---|---|---|
| 2016 H1 | ↓ | ↓ | Suy giảm | Rõ | [IMF WEO 4/2016 "Too slow for too long"](https://www.imf.org/en/blogs/articles/2016/04/12/global-growth-too-slow-for-too-long/index.md) |
| 2016 H2 | ↑ | ↑ | ranh giới Phục hồi/Quá nóng | Tranh cãi | [Fed tăng lãi 12/2016](https://www.federalreserve.gov/newsevents/pressreleases/monetary20161214a.htm) |
| 2017 | ↑ | → | Phục hồi | Rõ | IMF WEO 10/2017: đà tăng đồng loạt, lạm phát "thấp đáng lo" ([tin](https://sofiaglobe.com/?p=67338)) |
| 2018 | ↑ | ↑ | Quá nóng | Rõ | [Fed 12/2018](https://www.federalreserve.gov/newsevents/pressreleases/monetary20181219a.htm): tăng lãi lần 4 trong năm, "rising at a strong rate" |
| 2019 | ↓ | ↓ | Suy giảm | Rõ | [Fed cắt lãi 7/2019](https://www.federalreserve.gov/newsevents/pressreleases/monetary20190731a.htm), lạm phát dưới 2% |
| 2/2020–4/2020 | ↓ | ↓ | Suy giảm | **BẮT BUỘC** | [NBER](https://www.nber.org/news/business-cycle-dating-committee-announcement-july-19-2021): đỉnh 2/2020, đáy 4/2020 (hồi cứu) |
| 5/2020–12/2020 | ↑ | ↓ | Phục hồi | **BẮT BUỘC** | NBER: mở rộng từ 5/2020 |
| 2021 H1 | ↑ | ↑ | Quá nóng | Rõ | Lạm phát tăng tốc từ quý 2 (hồi cứu) |
| 2021 H2 | ↑ | ↑ | Quá nóng | **BẮT BUỘC** | [CPI 10/2021 6,2%, cao nhất từ 1990](https://www.upi.com/Top_News/US/2021/11/10/economy-consumer-prices-index-inflation/1871636557241/) |
| 2022 H1 | ↓ | ↑ | Đình lạm | **BẮT BUỘC** | [Fed tăng lãi 3/2022](https://federalreserve.gov/newsevents/pressreleases/monetary20220316a.htm); [GDP âm Q1, Q2](https://www.bea.gov/news/2022/gross-domestic-product-second-quarter-2022-advance-estimate); [CPI 6/2022 9,1%](https://www.bls.gov/opub/ted/2022/consumer-prices-up-9-1-percent-over-the-year-ended-june-2022-largest-increase-in-40-years.htm) |
| 2022 H2 | ↓ | ↓ | Suy giảm | Tranh cãi | [CPI qua đỉnh, 7,1% (11/2022)](https://fortune.com/2022/12/13/november-inflation-report-cpi-cooler-than-expected/amp) |
| 2023 H1 | → | ↓ | ranh giới Suy giảm/Phục hồi | Tranh cãi | Đa số dự báo suy thoái nhưng không xảy ra ([tin IMF/Reuters](https://gulfnews.com/business/economy/imf-lifts-world-growth-outlook-on-us-stability-but-risks-linger-1.97173495)) |
| 2023 H2 | ↑ | ↓ | Phục hồi | Rõ | [IMF 10/2023: khả năng hạ cánh mềm tăng](https://krdo.com/news/2023/10/10/the-imf-sees-greater-chance-of-a-soft-landing-for-the-global-economy/) |
| 2024 H1 | → | ↓ | ranh giới Phục hồi/Suy giảm | Tranh cãi | *Chưa có nguồn đương thời riêng* |
| 2024 H2 | ↓ | ↓ | Suy giảm | Tranh cãi | [Fed cắt 50bp 9/2024](https://www.centralbanking.com/central-banks/monetary-policy/7962350/fomc-initiates-rate-cutting-with-50bp-reduction) |
| 2025 H1 | ↓ | → | ranh giới Suy giảm/Đình lạm | Tranh cãi | [GDP Q1/2025 âm do nhập khẩu dồn trước thuế](https://www.calculatedriskblog.com/2025/04/bea-real-gdp-decreased-at-03-annualized.html) |
| 2025 H2 | ↓ | ↑ | Đình lạm | Tranh cãi | [Fed 9/2025](https://federalreserve.gov/newsevents/pressreleases/monetary20250917a.htm): "job gains have slowed", "inflation has moved up"; cắt 3 lần |
| 2026 H1 | ↑ | ↑ | Quá nóng (chi phí đẩy) | Tranh cãi | [IMF 4/2026 hạ dự báo vì phong tỏa Hormuz](https://www.aljazeera.com/economy/2026/4/14/imf-cuts-global-growth-forecast-during-hormuz-blockade) |
| 7–9/2026 | ↑ | ↑ | Quá nóng (chi phí đẩy) | Tranh cãi | [GDP Q3 3,4%](https://www.bea.gov/news/2026/gdp-advance-estimate-3rd-quarter-2026), [Fed tăng lãi 16/9](https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm) |

**Ghi chú cho Mỹ:**
- **Giai đoạn 2023–2025 là vùng chuyên gia lệch nhau nhiều nhất.** Năm 2023 phần lớn dự báo suy thoái nhưng kinh tế lại tăng tốc. Năm 2024 tranh cãi giữa "hạ cánh mềm" và "đang nguội". Năm 2025 thuế quan làm méo GDP (nhập khẩu dồn trước thuế), cộng thêm chính phủ đóng cửa nên thiếu số liệu.
- **Năm 2026 chỉ có nguồn kỳ này** (IMF, BEA, Fed và phân tích ngày 02/11), chưa đủ độ lùi để biết đánh giá đã chính xác chưa.

## Trung Quốc (2019–2026): 13 giai đoạn

| Giai đoạn | Tăng trưởng | Lạm phát | Pha | Chắc chắn | Căn cứ chính |
|---|---|---|---|---|---|
| 2019 | ↓ | ↑ | Đình lạm (theo CPI tổng) | Tranh cãi | [NBS: CPI 12/2019 4,5%](https://www.stats.gov.cn/english/PressRelease/202001/t20200110_1722189.html) do thịt lợn; CPI lõi chỉ 1,4% |
| Q1/2020 | ↓ | ↓ | Suy giảm | **BẮT BUỘC** | [GDP Q1 −6,8%](https://www.cnbc.com/amp/2020/04/17/china-economy-beijing-contracted-in-q1-2020-gdp-amid-coronavirus.html) |
| 4–12/2020 | ↑ | ↓ | Phục hồi | Rõ | [Hồi phục sau COVID](https://ualberta.ca/china-institute/news/the-latest/2020/09/h1-2020.html) |
| 2021 H1 | → | ↑ | ranh giới Quá nóng/Đình lạm | Tranh cãi | Đỉnh tăng trưởng do nền thấp, PPI tăng mạnh (hồi cứu) |
| 2021 H2 | ↓ | ↑ | Đình lạm (theo PPI) | Tranh cãi | [GDP Q3 4,9%, PPI 10/2021 13,5% kỷ lục](https://www.businesslive.co.za/bd/world/asia/2021-11-10-chinas-ppi-climbs-to-26-year-high-amid-power-crunch/); CPI chỉ 1,5% |
| 2022 H1 | ↓ | → | Suy giảm/Đình lạm | **BẮT BUỘC (trục tăng trưởng)** | [Phong tỏa Thượng Hải, GDP Q2 0,4%](https://www.caixinglobal.com/2022-07-15/covid-lockdowns-sink-chinas-second-quarter-gdp-growth-101913231.html) |
| 2022 H2 | → | ↓ | Suy giảm | Tranh cãi | [Hồi từ đáy Q2 rồi vướng sóng COVID](https://bbvaresearch.com/en/publicaciones/china-growth-is-recovering-from-its-q2-trough) |
| Q1/2023 | ↑ | ↓ | Phục hồi | Rõ | Mở cửa lại sau zero-COVID (hồi cứu) |
| 4–12/2023 | ↓ | ↓ | Suy giảm | **BẮT BUỘC** | [CPI 7/2023 −0,3%, giảm phát lần đầu từ 2021; PPI −4,4%](https://www.cumhuriyet.com.tr/cumhuriyet-daily/china-tips-into-deflation-as-efforts-to-stoke-recovery-falter-2106914) |
| 2024 | ↓ | ↓ | Suy giảm | Rõ | [GDP Q3 4,6%](https://news.rthk.hk/rthk/en/component/k2/1775107-20241018.htm), [PBoC kích thích 9/2024](https://www.caixinglobal.com/2024-09-27/china-cuts-policy-rate-and-bank-reserves-to-boost-economy-102240525.html), PPI âm |
| 2025 H1 | → | ↓ | Suy giảm | Rõ | [PPI 6/2025 −3,6%](https://www.stats.gov.cn/english/PressRelease/202507/t20250716_1960443.html) |
| 2025 H2 | ↓ | ↑ (âm thu hẹp) | ranh giới Suy giảm/Đình lạm | Tranh cãi | [GDP 2025 5%, Q4 4,5% chậm nhất từ 2022](https://www.aa.com.tr/en/asia-pacific/china-economy-grows-5-in-2025-meeting-annual-target/3803489) |
| 1–9/2026 | → | ↑ | ranh giới Quá nóng/Phục hồi | Tranh cãi | [NBS: PPI 9/2026 +5,0%](https://www.stats.gov.cn/english/PressRelease/202610/t20261015_1965499.html), [GDP Q3 4,5%](https://www.stats.gov.cn/english/PressRelease/202610/t20261019_1965619.html) |

**Ghi chú cho Trung Quốc:**
- **Hai thước đo lạm phát hay chỉ ngược nhau.** CPI và PPI tách nhau ở các năm 2019 (thịt lợn đẩy CPI), 2021 (PPI kỷ lục, CPI thấp) và 2026 (PPI tăng mạnh, CPI lõi đứng yên). Mô hình dùng chỉ số nào cho trục lạm phát thì kết quả có thể khác, nên các giai đoạn này đều ghi "tranh cãi".
- **Số GDP chính thức bị nghi ngờ.** Có chuyên gia cho rằng số chính thức cao hơn thực tế: BOFIT với quý 2/2022, Rhodium ước năm 2025 chỉ tăng 2,5–3%. Đây là lý do mô hình nên dựa vào nhiều chỉ số thay vì chỉ GDP.

## Việt Nam (2019–2026): 14 giai đoạn

| Giai đoạn | Tăng trưởng | Lạm phát | Pha | Chắc chắn | Căn cứ chính |
|---|---|---|---|---|---|
| 2019 | → | → | Ổn định (không rõ pha) | Rõ | [GDP 7,02%](https://e.vnexpress.net/news/business/economy/gdp-growth-tops-7-pct-4034015.html), [CPI bình quân 2,79%, thấp nhất 3 năm](https://en.vietnamplus.vn/vietnam-s-cpi-growth-in-2019-hits-three-year-low/166254.vnp) |
| 2020 H1 | ↓ | ↓ | Suy giảm | **BẮT BUỘC** | [GDP Q2 0,36%, H1 1,81%](https://tuoitrenews.vn/news/business/20200629/vietnam-secondquarter-gdp-growth-slows-to-036-due-to-coronavirus-pandemic/55318.html) |
| 2020 H2 | ↑ | ↓ | Phục hồi | Rõ | Q4/2020 4,61% (hồi cứu) |
| 2021 H1 | ↑ | → | Phục hồi | Rõ | [H1 5,64%, Q2 ~6,6%](https://vietnamnet.vn//en/business/vietnam-economic-growth-pace-accelerates-in-2q-753408.html) |
| Q3/2021 | ↓ | → | Suy giảm | **BẮT BUỘC** | [GDP Q3 −6,17%, phong tỏa Delta](https://vietnamnews.vn/economy/1050263/viet-nams-third-quarter-gdp-down-617-per-cent-largest-quarterly-decline-since-2000.html) |
| Q4/2021 | ↑ | → | Phục hồi | Rõ | [Q4 5,22%](https://en.vietstock.vn/2022/01/vietnam-gdp-grew-522-percent-in-the-fourth-quarter-of-2021-38-466733.htm) |
| 1–9/2022 | ↑ | ↑ | Quá nóng | **BẮT BUỘC** | [GDP 2022 8,02%, cao nhất từ 1997](https://en.vietstock.vn/2022/12/vietnam-2022-gdp-growth-quickens-to-802-fastest-since-1997-38-498295.htm); [NHNN tăng lãi 23/9, lần đầu từ 2011](https://vietnamnews.vn/economy/1337529/state-bank-revises-up-interest-rates-by-1-per-cent-from-september-23.html) |
| Q4/2022 | ↓ | ↑ | Đình lạm | Tranh cãi | Q4 5,92% (từ 13,71%); [NHNN tăng tiếp 25/10](https://en.vneconomy.vn/sbv-increases-interest-rates.htm) |
| 2023 H1 | ↓ | ↓ | Suy giảm | **BẮT BUỘC** | [H1 3,72%](https://theinvestor.vn/vietnam-forecast-to-see-slow-growth-more-rate-cuts-in-q3-uob-d6790.html); [cầu hàng VN sụp, NHNN cắt 150bp](https://vinacapital.com/wp-content/uploads/2023/08/VinaCapital-Insights-Vietnams-Interest-Rate-Cuts-are-Boosting-Stock-Prices.pdf) |
| 2023 H2 | ↑ | → | Phục hồi | Rõ | [Q3 5,47%, Q4 6,72%](https://vietnamnews.vn/economy/1638666/viet-nam-achieves-5-05-per-cent-economic-growth-in-2023-gso.html); xuất khẩu hồi từ Q4 |
| 2024 H1 | ↑ | ↑ | Quá nóng (nhẹ) | Tranh cãi | [Q1 5,98% → Q2 7,25%](https://thoibaotaichinhvietnam.vn/viet-nams-gdp-growth-accelerates-to-709-in-2024-168042.html); [CPI lên 4,3–4,4%](https://www.nso.gov.vn/?p=52344) |
| 2024 H2 | ↑ | ↓ | Phục hồi | Rõ | [Q4 7,55%, cả năm 7,09%](https://vietnamnews.vn/economy/1690191/gdp-grows-by-over-7-per-cent-exceeds-target-for-2024.html); [CPI về 2,63% (9/2024)](https://www.nso.gov.vn/?p=53351) |
| 2025 | ↑ | → | Phục hồi | Rõ | [GDP 7,05 → 8,46%, cả năm 8,02%](https://vietnamnews.vn/economy/1743192/viet-nam-records-8-02-gdp-growth-in-2025-8-46-in-q4.html); CPI ~3,1–3,6% |
| 1–9/2026 | ↑ | ↑ | Quá nóng | Rõ | [GDP Q3 9,95%](https://www.vietnamplus.vn/toc-do-tang-truong-gdp-chin-thang-nam-2026-uoc-dat-901-so-voi-cung-ky-post1139772.vnp); [CPI 9/2026 5,08%](https://www.nso.gov.vn/?p=62508) |

**Ghi chú cho Việt Nam:**
- **Năm 2022 tăng trưởng bị méo vì nền thấp.** Quý 3/2022 tăng 13,71% chủ yếu vì quý 3/2021 phong tỏa (−6,17%). Một mô hình đọc số "so cùng kỳ" sẽ thấy quý 4/2022 chậm lại rất mạnh, nhưng phần lớn là do nền, không hẳn là cầu thật yếu đi. Vì vậy quý 4/2022 ghi "tranh cãi".
- **Lý do NHNN tăng lãi 9/2022 có nguồn lệch nhau.** FocusEconomics cho rằng chủ yếu vì áp lực tỷ giá, không phải lạm phát. Điều này khớp với Tầng 4, Cửa 2.
- **Xuất khẩu 2023 có hai con số khác nhau.** Chưa tìm được nguồn cho con số "xuất khẩu nửa đầu 2023 giảm 12%". Nguồn có được: [9 tháng giảm 8,2%](https://www.spglobal.com/market-intelligence/en/news-insights/research/vietnam-gdp-growth-improves-in-third-quarter-of-2023-oct23), cả năm giảm 4,4%.

---

## Các mốc BẮT BUỘC mô hình phải bắt đúng (11 mốc)

| Nước | Giai đoạn | Mô hình phải ra |
|---|---|---|
| Mỹ | 2/2020–4/2020 | Tăng trưởng ↓ (Suy giảm) |
| Mỹ | 5/2020–12/2020 | Tăng trưởng ↑, lạm phát ↓ (Phục hồi) |
| Mỹ | 2021 H2 | Lạm phát ↑, tăng trưởng ↑ (Quá nóng) |
| Mỹ | 2022 H1 | Tăng trưởng ↓, lạm phát ↑ (Đình lạm) |
| Trung Quốc | Q1/2020 | Tăng trưởng ↓ |
| Trung Quốc | 2022 H1 | Tăng trưởng ↓ (chỉ bắt buộc trục này) |
| Trung Quốc | 4–12/2023 | Tăng trưởng ↓, lạm phát ↓ (Suy giảm, giảm phát) |
| Việt Nam | 2020 H1 | Tăng trưởng ↓ (Suy giảm) |
| Việt Nam | Q3/2021 | Tăng trưởng ↓ (Suy giảm) |
| Việt Nam | 1–9/2022 | Tăng trưởng ↑, lạm phát ↑ (Quá nóng) |
| Việt Nam | 2023 H1 | Tăng trưởng ↓, lạm phát ↓ (Suy giảm) |

**Lưu ý khi chấm:** các cú sốc ngắn như Mỹ 2–4/2020 hay Việt Nam quý 3/2021 kéo dài 1–3 tháng. Với quy tắc "chờ 2 tháng mới xác nhận đổi pha", mô hình gần như chắc chắn **xác nhận trễ**. Vì vậy với các mốc ngắn, nên chấm theo **pha thô của tháng** (không qua quy tắc 2 tháng). Cho phép lệch ±1 tháng vì lịch công bố số liệu.

## Giới hạn của bảng này

- **Hồi cứu:** một số dòng chỉ có nguồn viết sau thời điểm đó (NBER 2020, Trung Quốc 2021 H1, Q1/2023, Việt Nam 2020 H2). Các dòng này đã ghi rõ trong cột `note`.
- **Chia giai đoạn thô:** theo nửa năm, hoặc theo quý khi có cú sốc. Chuyển pha thật có thể nằm giữa giai đoạn, nên dòng "tranh cãi" không nên dùng để chấm đúng/sai, chỉ để tham khảo.
- **Thiếu nguồn:** Mỹ 2024 H1 chưa có nguồn đương thời riêng, ô nguồn trong CSV để trống.
- **Hướng lạm phát có khi suy ra từ dữ liệu:** với một số giai đoạn, nguồn chỉ nói về tăng trưởng, nên hướng lạm phát em suy ra từ số liệu CPI/PPI công bố cùng kỳ (đã ghi trong `note`). Đây không phải nhận định của tổ chức.
- **Chưa đối chiếu hết với văn bản gốc:** nhiều số liệu lấy qua báo chí (Reuters, Bloomberg dẫn lại), chưa đối chiếu từng bản gốc của IMF, NBS, GSO.
