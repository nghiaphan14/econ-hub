# Trung Quốc: ghép số liệu thật vào khung 7 tầng (02/11/2026)

> Làm theo "Quy trình suy luận khi ghép số liệu thật" ở cuối `docs/ly_thuyet_7_tang.md`.
> Dữ liệu dashboard: `output/data.json` (build 02/11/2026, cách tính mới tách "pha hiện tại" và "hướng sắp tới").
> Số liệu NBS theo tháng: `data/cn_monthly.csv` (mỗi dòng có link stats.gov.cn).
> Những con số lấy ngoài dashboard đều có link ngay cạnh. Chỗ nào nguồn yếu hoặc chưa kiểm được đều ghi rõ.

**Dashboard đang nói gì:**
- **Pha hiện tại** (chỉ báo trùng): **Suy giảm**, độ tin cậy 0,67. Nhưng riêng tháng 9 lại nghiêng sang **Quá nóng** và đang chờ thêm 1 tháng xác nhận.
- **Hướng sắp tới** (chỉ báo sớm): **Đình lạm**, độ tin cậy 1,0.
- Vì hai kết quả khác nhau nên dashboard bật **cảnh báo chuyển pha**.

**Kết luận ngắn của em, giải thích ở mục 5:**
- Em **không đồng ý** với chữ "Suy giảm" ở pha hiện tại. Nó là sản phẩm phụ của cách tính, không phản ánh số liệu tháng 9.
- Em **đồng ý có điều kiện** với hướng "Đình lạm", nhưng vì lý do khác với lý do dashboard đang dùng.
- Trung Quốc hiện là một nền kinh tế **hai tốc độ**: bên ngoài (xuất khẩu) chạy rất nhanh, bên trong (tiêu dùng, đầu tư, bất động sản) đang co lại. Lạm phát đang tăng là do **chi phí đẩy** (dầu, kim loại), không phải do cầu kéo.

---

## Bước 1: Chỉ báo trùng, pha hiện tại

Theo Tầng 6, chỉ báo trùng đo **hoạt động thật đang diễn ra**. Dashboard dùng 4 chỉ báo trùng cho Trung Quốc.

### 1.1. Xuất khẩu (`cn_export`): rất mạnh, phiếu tăng trưởng ↑

- Dashboard lấy chuỗi xuất khẩu của OECD qua FRED (USD, đã điều chỉnh mùa vụ), mới nhất **tháng 8/2026: +24,9%** so với cùng kỳ. Các tháng 5–8 lần lượt là +20,5%, +25,5%, +23,9%, +24,9%.
- Số **tháng 9** của Hải quan Trung Quốc đã có nhưng dashboard chưa có: **+36,3%**, đạt kỷ lục 447,18 tỷ USD, cao hơn hẳn dự báo khoảng 25% ([Trading Economics](https://tradingeconomics.com/china/exports-yoy/news/581809); dashboard ghi sự kiện ngày 14/10 với nguồn [bluewin](https://www.bluewin.ch/en/news/china-s-september-foreign-trade-figures-significantly-exceed-expectations-li.3635032)). Cùng tháng đó nhập khẩu tăng 31%, chủ yếu là hàng liên quan AI như mạch điện tử và thiết bị lưu trữ.
- Lũy kế 9 tháng theo NBS: xuất khẩu **+16,4%**, tính bằng nhân dân tệ ([NBS 19/10/2026](https://www.stats.gov.cn/english/PressRelease/202610/t20261019_1965619.html)).

**Đọc theo Tầng 1 và Tầng 2:** động cơ X của Trung Quốc đang chạy hết tốc lực. Tầng 1 đã nói Trung Quốc bù cho bất động sản yếu bằng cách đẩy xuất khẩu, và năm 2026 đúng như vậy. Thêm vào đó có làn sóng mua thiết bị AI trên toàn thế giới.

**Lưu ý về nhiễu:** chuỗi FRED có một tháng **2/2026 tăng +39,9%** trong khi tháng 3 chỉ +1,2%. Đây gần như chắc chắn là méo do thời điểm Tết: Tết 2026 rơi vào giữa tháng 2, Tết 2025 rơi vào cuối tháng 1, và việc điều chỉnh mùa vụ không khử hết. Bẫy hiệu ứng nền và Tết đã được nói ở Tầng 5 Phần G. Em đã thử thay tháng 2 bằng trung bình của tháng 1 và tháng 3: phiếu xuất khẩu tháng 8 **vẫn là ↑**, mạnh hơn một chút. Vậy kết luận "xuất khẩu đang tăng tốc" **không phụ thuộc vào tháng nhiễu đó**.

### 1.2. Sản xuất công nghiệp (`cn_iip`): ổn định, phiếu ↑ nhưng rất sát

- Theo NBS ([tháng 9](https://www.stats.gov.cn/english/PressRelease/202610/t20261019_1965619.html)), các tháng 4–9/2026 lần lượt là +4,1%, +4,5%, +5,3%, +4,5%, +5,2%, **+5,5%**.
- Phiếu tháng 9 là ↑, nhưng hiệu số EMA3 − EMA8 chỉ **+0,05 điểm**. Tức là gần như đi ngang.

**Đọc:** nhà máy Trung Quốc chạy đều, nhích lên nhẹ trong quý 3. Không bùng nổ như xuất khẩu, vì một phần sản lượng phục vụ cầu trong nước đang yếu.

### 1.3. Bán lẻ (`cn_retail`): rất yếu, phiếu ↓

- Theo NBS, các tháng 4–9/2026 lần lượt là +0,2%, **−0,6%**, +1,0%, +0,6%, +0,4%, **+1,1%**. Một năm trước, quý 2/2025, con số này là 5–6%.
- Đây là tăng trưởng **danh nghĩa**. Trừ đi CPI khoảng 0,9% thì tiêu dùng thực gần như **không tăng**.
- Phiếu ↓ vì EMA 8 tháng vẫn chứa các tháng đầu năm cao hơn (2,8% của tháng 1–2, theo số NBS gộp). Tháng 9 có nhích lên, và hiệu số đã thu hẹp từ −1,14 (tháng 5) xuống **−0,21** (tháng 9). Nghĩa là bán lẻ **đã chạm đáy và hồi rất nhẹ**, chưa phải đang lao dốc.

**Đọc theo Tầng 2 Phần A:** người dân Trung Quốc không chi tiêu vì ba lý do. Tài sản lớn nhất là nhà đang mất giá (mục 3.3 bên dưới). Thất nghiệp thành thị **5,2%** tháng 9 ([NBS](https://www.stats.gov.cn/english/PressRelease/202610/t20261019_1965619.html)). Niềm tin thấp. Động cơ C của Trung Quốc gần như tắt.

### 1.4. CPI (`cn_cpi`): gần như đi ngang, phiếu lạm phát ↑ nhưng rất sát

- Các tháng 4–9/2026 lần lượt là 1,2%, 1,2%, 1,0%, 0,5%, 0,8%, **0,9%**. Tháng 9 thấp hơn dự báo 1,0% ([Trading Economics](https://tradingeconomics.com/china/inflation-cpi/news/591665)).
- **CPI lõi tháng 9 là 1,0%, không đổi so với tháng 8** ([CGTN 14/10](https://news.cgtn.com/news/2026-10-14/China-s-CPI-and-PPI-rise-faster-in-September-1RejVMpQwo0/share_amp.html)).
- Phiếu ↑, nhưng hiệu số chỉ **+0,03**. Đây là phiếu duy nhất trên trục lạm phát hiện tại, nên một thay đổi 0,1 điểm của CPI cũng đủ lật cả trục.

**Đọc theo Tầng 1 Phần B:** lạm phát tiêu dùng khoảng 1% và **lạm phát lõi đứng yên** nghĩa là **không có lạm phát cầu kéo (Nguồn 1)**. Phần CPI nhích lên chủ yếu do năng lượng. Nhiều nguồn ghi "CPI rises on higher energy prices" ([QNA](https://qna.org.qa/en/News-Area/News/2026-10/14/chinas-cpi-rises-on-higher-energy-prices)).

### 1.5. Ghép lại: pha hiện tại

- **Trục tăng trưởng:** 2 phiếu ↑ (xuất khẩu mạnh, sản xuất sát ngưỡng) và 1 phiếu ↓ (bán lẻ). Điểm **+0,33**.
- **Trục lạm phát:** 1 phiếu ↑ sát ngưỡng. Điểm **+1,0**, nhưng chỉ vì có đúng 1 phiếu.
- Tháng 9 thô vì vậy ra **Quá nóng**. Pha xác nhận vẫn là **Suy giảm** chỉ vì tháng 7–8 CPI giảm (1,0 → 0,5) và quy tắc "2 tháng liên tiếp mới đổi pha" chưa cho đổi.

Số liệu tháng 9 cho thấy **tăng trưởng nhích lên nhờ bên ngoài** và **lạm phát tiêu dùng đi ngang quanh 1%**. Đó không phải "Suy giảm" như dashboard đang ghi, mà cũng không phải "Quá nóng" theo nghĩa của Tầng 0 (máy chạy hết công suất, lương tăng, giá bán lẻ tăng rộng). Cách gọi đúng nhất là: **phục hồi do xuất khẩu kéo, nhưng cầu trong nước đứng yên**.

GDP xác nhận điều này. Quý 3/2026 tăng **4,5%**, cao hơn quý 2 (4,3%); tăng 1,2% so với quý trước ([NBS](https://www.stats.gov.cn/english/PressRelease/202610/t20261019_1965619.html)). Mức này nhỉnh hơn dự báo khoảng 4,4% ([Al Jazeera](https://www.aljazeera.com/amp/economy/2026/10/19/chinas-economy-grows-4-5-percent-in-q3-beating-forecasts)).

---

## Bước 2: Chỉ báo sớm, hướng sắp tới

Dashboard dùng 4 chỉ báo sớm. Hai cái cho tăng trưởng (CLI Trung Quốc, CLI G20) và hai cái cho lạm phát (PPI Trung Quốc, dầu Brent).

### 2.1. CLI Trung Quốc (`cn_cli`): giảm đều 20 tháng, phiếu ↓

- CLI giảm liên tục từ 101,4 (tháng 2/2025) xuống **97,4 (tháng 9/2026)**, không có tháng nào đi lên. Hiệu số −0,60, là phiếu "chắc" nhất trong cả bộ.
- **Nhưng nó mâu thuẫn với thực tế:** trong đúng 20 tháng đó xuất khẩu tăng tốc mạnh và GDP quý 3 vượt dự báo. Theo Tầng 6 Phần B mục 6, CLI được thiết kế để đi trước 6–9 tháng. Nếu nó đúng thì đáng lẽ hoạt động thật phải yếu đi từ cuối 2025, mà điều đó đã không xảy ra với xuất khẩu.
- Cách giải thích hợp lý nhất (suy luận của em, **chưa kiểm được** thành phần CLI Trung Quốc của OECD): CLI gộp các chỉ báo **trong nước** như xây dựng, bất động sản, tín dụng. Những thứ này đúng là đang co lại (mục 3.3). Nó **bắt được nửa trong nước** nhưng **không bắt được làn sóng xuất khẩu AI**.

**Đọc:** CLI ↓ nên được hiểu là "**cầu trong nước tiếp tục yếu**", chứ không nên hiểu là "cả nền kinh tế sắp suy giảm".

### 2.2. CLI G20 (`gl_cli`): gần như đi ngang, phiếu ↓ sát ngưỡng

- 100,14 (tháng 9/2026), đi xuống rất chậm từ 100,33 (tháng 2). Hiệu số **−0,03**. Phiếu này gần như vô nghĩa.

### 2.3. PMI chính thức tháng 10: chỉ báo sớm mới nhất, không có trong phiếu dashboard

- PMI sản xuất của NBS tháng 10 giảm còn **49,3** từ 50,1 tháng 9, **thấp hơn dự báo 49,9**. Đơn hàng mới 49,4. PMI phi sản xuất 49,7. NBS nêu lý do: cầu đã bị kéo lên trước kỳ nghỉ Quốc khánh, và **đơn hàng nước ngoài giảm** ([CGTN 31/10](https://news.cgtn.com/news/2026-10-31/China-s-manufacturing-PMI-at-49-3-non-manufacturing-PMI-at-49-7-1RGwN3PBXpu/share_amp.html), [China Daily](http://global.chinadaily.com.cn/a/202610/31/WS6ae561fbe4b06d4aa05663b0.html)).
- **PMI Caixin tháng 10:** em **chưa tìm được số** tin cậy (kết quả tìm kiếm toàn bài cũ của 2024–2025). Tháng 9 Caixin là 52,1 theo [TrendForce](https://datatrack.trendforce.com/blog/content/64759/chinas-end-q3-caixin-manufacturing-pmi-rises-to-521-beating-expectations-incremental-policies-help-economic-recovery).

**Đọc theo Tầng 6:** đây là chỉ báo sớm đầu tiên cho thấy **chính động cơ xuất khẩu** bắt đầu chậm lại. Nhưng đó mới là một tháng, lại có yếu tố kỳ nghỉ. Theo quy tắc đọc kết hợp số 2 ở Tầng 6 Phần E, cần thêm 1–2 tháng.

### 2.4. PPI (`cn_ppi`): tăng vọt, phiếu lạm phát ↑ rất rõ

- PPI đi từ **−1,4% (tháng 1/2026)** lên **+0,5% (tháng 3)**, **+4,1% (tháng 6)** và **+5,0% (tháng 9)**. Tháng 9 tăng 1,2% so với tháng 8, cao hơn dự báo 4,4–4,5% và là mức cao nhất từ giữa 2022 ([NBS PPI 15/10](https://www.stats.gov.cn/english/PressRelease/202610/t20261015_1965499.html), [TrendForce](https://datatrack.trendforce.com/blog/content/65310/chinas-q3-2026-ppi-yoy-growth-climbs-to-50-beating-expectations-industrial-recovery-emerges-but-domestic-demand-remains-lagging)).
- Với Trung Quốc điều này **rất bất thường**: suốt 2023–2025 PPI âm, tức là giảm phát tại nhà máy.

**Vì sao PPI tăng?** Đây là câu hỏi quan trọng nhất của Bước 2. Theo bảng ngành tháng 9:
- Khai thác dầu và khí **+24,5%**, khai thác than **+35,3%** ([Trading Economics](https://tradingeconomics.com/china/producer-prices-change/news/591666), [TrendForce](https://datatrack.trendforce.com/blog/content/65310/chinas-q3-2026-ppi-yoy-growth-climbs-to-50-beating-expectations-industrial-recovery-emerges-but-domestic-demand-remains-lagging)).
- Luyện kim loại màu **+21,4%**.
- Máy tính, thiết bị truyền thông, điện tử **+5,8%**, nhờ cầu AI.
- Trong khi đó **giá ô tô, đồ uống giảm**, tức là phía hàng tiêu dùng cuối vẫn đang giảm giá.

Đối chiếu với dầu Brent trên dashboard: trung bình tháng từ khoảng 65–69 USD (tháng 1–2/2026) nhảy lên **99,6 USD tháng 3**, rồi 102–104 USD tháng 4–5, giảm về 85–88 USD mùa hè, lên lại **102 USD tháng 9** và **108 USD tháng 10**. PPI Trung Quốc chuyển dương **đúng tháng 3** và tăng tốc lại **đúng tháng 9**. Thời điểm khớp gần như hoàn toàn.

👉 Đây là **Nguồn 2 (chi phí đẩy)** ở Tầng 1 và **Lực gốc 4 (cú sốc nguồn cung)** ở Tầng 3: căng thẳng Hormuz đẩy dầu, than và năng lượng lên. Cộng thêm giá kim loại màu và một phần điện tử AI.

**Về chính sách "chống cạnh tranh nội cuộn" (anti-involution):** em đã tìm nhưng **không thấy nguồn nào** trong các bản tin PPI tháng 9 nhắc đến nó như một nguyên nhân. Em **không đưa** yếu tố này vào kết luận. Nếu anh muốn, đây là việc cần kiểm riêng.

### 2.5. Dầu Brent (`gl_brent`): phiếu lạm phát ↑ mạnh

- Trung bình tháng 11 (mới 2 ngày) khoảng 109,7 USD. Ngày 30/10 chạm 117 USD sau vụ tàu dầu trúng mìn ở Hormuz, rồi về khoảng 111 USD ngày 2/11 (sự kiện 30/10 trong `events.json`, có gắn "verify").

### 2.6. Ghép lại: hướng sắp tới

- **Trục tăng trưởng sớm:** CLI Trung Quốc ↓ (chắc, nhưng chỉ đại diện cầu trong nước), CLI G20 ↓ (sát ngưỡng). Thêm PMI tháng 10 rơi về 49,3 với đơn hàng nước ngoài giảm, dù dashboard chưa có phiếu này. **Hướng: chậm lại.**
- **Trục lạm phát sớm:** PPI ↑ và Brent ↑, cả hai rất rõ. **Hướng: tăng, do chi phí.**
- Ghép lại thành **Đình lạm**, đúng như dashboard.

Nhưng loại Đình lạm này cần hiểu cho đúng. Nó là **"Đình lạm chi phí ở cấp nhà máy"**: giá đầu vào tăng trong khi đơn hàng chậm lại. Người tiêu dùng Trung Quốc gần như **chưa thấy** lạm phát, vì CPI lõi vẫn 1%.

---

## Bước 3: Chỉ báo muộn và chính sách

### 3.1. Ngân hàng trung ương (PBoC), Lực gốc 1

- Lãi suất cho vay cơ bản LPR tháng 10/2026 **giữ nguyên**: 1 năm **3,0%**, 5 năm **3,5%**. Đây là **tháng thứ 17 liên tiếp** không đổi ([Trading Economics](https://tradingeconomics.com/china/interest-rate/news/593249)). Lưu ý: một trang lịch kinh tế còn ghi "chưa công bố", nên em coi đây là nguồn khá nhưng chưa đối chiếu được trên trang PBoC.
- Không tìm thấy tin cắt tỷ lệ dự trữ bắt buộc (RRR) trong tháng 10/2026.

**Đọc theo Tầng 3:** PBoC đang **đứng yên**. Lý giải theo đúng thế "bị kẹt" của Tầng 3 Lực 4: tăng trưởng trong nước yếu thì cần hạ lãi suất, nhưng PPI đang tăng 5% do dầu. Hạ lãi suất không làm ra thêm dầu, chỉ làm đồng nhân dân tệ yếu đi và nhập khẩu năng lượng càng đắt hơn. PBoC chọn **chờ xem**, đúng như Tầng 1 mô tả cách ngân hàng trung ương xử lý cú sốc chi phí.

### 3.2. Chính sách tài khóa, Lực gốc 2

- Trung Quốc đã **phát hành xong 1.300 tỷ nhân dân tệ trái phiếu đặc biệt siêu dài hạn** cho năm 2026, công bố ngày 16/10 ([People's Daily](https://en.people.cn/n3/2026/1017/c90000-20509610.html), [Yicai](https://www.yicaiglobal.com/news/china-finishes-issuing-usd1944-billion-of-ultra-long-special-treasury-bonds-for-2026)). Trong đó 50 tỷ dành cho một quỹ phối hợp tài chính – tài khóa để kích cầu trong nước.
- Ưu tiên ngân sách 2026 là **mở rộng cầu trong nước** và kiểm soát nợ địa phương ([Caixin 3/2026](https://www.caixinglobal.com/2026-03-17/china-maps-2026-fiscal-push-to-boost-demand-curb-local-debt-102424053.html)).
- Nhưng **đầu tư hạ tầng 9 tháng vẫn giảm 4,2%** ([NBS](https://www.stats.gov.cn/english/PressRelease/202610/t20261019_1965619.html)). Tiền chi ra **chưa đủ** để kéo đầu tư công lên. Tình trạng này giống chuyện giải ngân chậm ở Việt Nam (Tầng 2 Phần C), hoặc tiền được dùng để trả nợ địa phương nhiều hơn là xây mới. Đây là suy luận, chưa kiểm.

### 3.3. Tín dụng và bất động sản, Lực gốc 6: đây là gốc của "nửa trong nước" yếu

Theo NBS ([19/10/2026](https://www.stats.gov.cn/english/PressRelease/202610/t20261019_1965619.html)), 9 tháng đầu năm 2026:
- **Đầu tư phát triển bất động sản: −20,6%.**
- Diện tích nhà mới bán ra: −13,2%. Doanh thu bán nhà: −13,9%.
- **Tổng đầu tư tài sản cố định: −7,2%**, trong đó sản xuất −2,1% và hạ tầng −4,2%.

Giá nhà mới tại 70 thành phố tháng 9 **giảm 2,8%** so với cùng kỳ (tháng 8 giảm 3,0%), và giảm 0,1% so với tháng trước theo tính toán của Reuters. 49/70 thành phố giảm giá. Các thành phố cấp 2 lần đầu đi ngang sau 2 tháng giảm ([NBS 70 thành phố](https://www.stats.gov.cn/english/PressRelease/202610/t20261019_1965629.html); con số −2,8% là tính toán của Reuters, dẫn qua [Eastern Herald](https://easternherald.com/2026/10/18/china-new-home-prices-70-cities-nbs/)). Tức là giá nhà **vẫn giảm nhưng giảm chậm lại**.

Tín dụng: tổng huy động vốn cho nền kinh tế (TSF) 9 tháng đạt 27.460 tỷ nhân dân tệ, **ít hơn cùng kỳ 2.630 tỷ** (số PBoC, dẫn qua [SMM](https://news.metal.com/newscontent/104157548-pboc-social-financing-rose-rmb2746-trillion-in-first-three-quarters-new-loans-hit-rmb1152-trillion); em chưa tìm được số riêng tháng 9).

**Đọc theo Tầng 3 Lực 6:** Trung Quốc vẫn đang ở **giai đoạn đổ vỡ kéo dài** của chu kỳ tín dụng – bất động sản đã bắt đầu từ 2021. Đây là chỉ báo muộn, xác nhận động cơ I của Trung Quốc (Tầng 1) **đang co lại**, không chỉ chậm lại. Giá nhà giảm chậm hơn là tín hiệu tốt đầu tiên, nhưng còn xa mới tới đáy.

### 3.4. Thị trường chứng khoán (chỉ báo sớm nhiễu, để tham khảo)

Shanghai Composite trung bình tháng giảm từ **4.152 (tháng 5/2026)** xuống **3.719 (tháng 10)** và **3.622 (2 ngày đầu tháng 11)**, tức giảm khoảng 13%. Nhà đầu tư trong nước đang **bi quan dần** từ giữa năm, khớp với hướng CLI ↓. Nhưng theo Tầng 6, chứng khoán Trung Quốc rất nhiễu vì chính sách và dòng tiền nhỏ lẻ, nên em chỉ dùng như một dấu hiệu phụ.

---

## Bước 4: Tin tức 8 tuần, tin nào giải thích được số liệu

Em đi theo quy trình 5 bước ở Tầng 5 Phần D cho các tin liên quan Trung Quốc.

### Tin 1: Thượng đỉnh Trump – Tập tại Washington (23–25/9), gia hạn đình chiến thương mại

- **Lực gốc:** Lực 5 (thương mại).
- **Nội dung:** đình chiến được gia hạn **thêm 2 tháng, tới 10/1/2027** (trước đó hết hạn 10/11/2026). Hai bên dự định giảm thuế cho khoảng 30 tỷ USD hàng của nhau, nhưng **không giải quyết** được thuế quan, đất hiếm, hạn chế công nghệ ([Al Jazeera](https://www.aljazeera.com/amp/news/2026/9/23/trump-meets-chinas-xi-jinping-at-us-airport-on-arrival-for-three-day-trip), [SCMP](https://scmp.com/news/china/diplomacy/article/3369263/us-china-trade-truce-remains-fragile-after-xi-trump-summit-analysts-say)).
- **Bất ngờ:** gần như đúng kỳ vọng, vì việc gia hạn được thống nhất trước. Một chuyên gia nói gia hạn "ngắn hơn nhiều so với kỳ vọng của Trung Quốc". Vì vậy dashboard không gắn node, và em đồng ý với cách làm đó.
- **Tác động:** tránh được cú sốc thuế mới trong quý 4, nhưng **sự không chắc chắn kéo dài**. Theo Tầng 2 Phần B mục 4, điều này làm doanh nghiệp tiếp tục hoãn đầu tư. Nó khớp với đầu tư sản xuất 9 tháng −2,1%.
- **Phải kiểm:** trước ngày 10/1/2027 có gia hạn tiếp hay không.

### Tin 2: Xuất khẩu tháng 9 tăng 36,3% (công bố 14/10)

- **Loại:** tin kết quả (Tầng 5, Loại 2), **bất ngờ lớn theo chiều tăng** (dự báo khoảng 25%).
- **Giải thích:** cầu thiết bị AI toàn cầu, cộng thêm hiệu ứng nền vì tháng 9/2025 chỉ +7,3% theo chuỗi FRED, không quá thấp. Một phần có thể là **dồn đơn trước kỳ nghỉ Quốc khánh** (TrendForce ghi "Golden Week effects", [link](https://datatrack.trendforce.com/blog/content/65309/chinas-september-trade-surplus-surges-to-1335-billion-as-ai-pull-in-and-golden-week-effects-take-hold)). Điều này khớp với việc PMI tháng 10 ghi "cầu bị kéo lên trước kỳ nghỉ" và đơn hàng nước ngoài giảm sau đó.
- **Hướng đi theo thị trường:** lũy kế 9 tháng, thương mại với **ASEAN tăng 22,7%**, với EU 8,4%, với Mỹ 4,1% ([MLex](https://www.mlex.com/mlex/articles/2537603)). Hàng Trung Quốc đang **chảy mạnh sang Đông Nam Á** ([SEAsia](https://seasia.co/2026/08/07/chinas-goods-are-flowing-to-hanoi-bangkok-and-jakarta-instead-of-washington)).

### Tin 3: GDP quý 3 tăng 4,5% (19/10)

- **Bất ngờ:** nhỉnh hơn dự báo (khoảng 4,4%).
- **Giải thích:** đúng như Bước 1, phần tăng đến từ **xuất khẩu ròng**. Đầu tư (−7,2%) và tiêu dùng (bán lẻ khoảng 1%) đều kéo xuống.

### Tin 4: PPI tháng 9 lên 5,0%, CPI 0,9% (15/10)

- **Lực gốc:** Lực 4 (dầu, Hormuz), qua Nguồn 2 của Tầng 1. Bất ngờ theo chiều **tăng** với PPI (dự báo 4,4–4,5%), theo chiều **giảm** với CPI (dự báo 1,0%).
- **Giải thích:** chênh lệch giữa PPI 5% và CPI lõi 1% là dấu hiệu rõ nhất rằng đây là **chi phí đẩy, chưa lan sang cầu**. Áp dụng câu hỏi tự kiểm tra ở Tầng 1 mục 10: tăng ở đâu? Ở năng lượng và kim loại. Lạm phát lõi có tăng theo không? Không. Kết luận: chưa đáng lo theo kiểu Nguồn 1 hay Nguồn 3, nhưng **biên lợi nhuận của nhà máy hạ nguồn bị bóp**. Ô tô và đồ uống giảm giá cho thấy họ không chuyển được chi phí sang người mua.

### Tin 5: Hormuz, chuỗi tháng 9–10 (14/9, 29/9, 30/10)

- **Lực gốc:** Lực 4. Trung Quốc là **nước nhập khẩu dầu lớn nhất**, nên bị tác động trực tiếp.
- Giải thích được **thời điểm** PPI tăng vọt (tháng 3 và tháng 9, như Bước 2).

### Tin 6: PMI chính thức tháng 10 về 49,3 (31/10)

- **Bất ngờ:** thấp hơn dự báo 49,9. Đây là tin **mới nhất** và **đi ngược** câu chuyện "xuất khẩu bùng nổ".
- **Phải kiểm:** số xuất khẩu tháng 10 của Hải quan (dự kiến khoảng 7–9/11) có xác nhận đơn hàng nước ngoài giảm không.

### Những tin còn thiếu trong `events.json`

Em đề xuất thêm vào lần cập nhật tới:
- PPI tháng 9 vượt dự báo, công bố 15/10. Tin này quan trọng với lạm phát nhập khẩu của Việt Nam.
- Số liệu bất động sản và đầu tư 9 tháng (19/10): bất động sản −20,6%.
- Trung Quốc hoàn tất 1.300 tỷ nhân dân tệ trái phiếu đặc biệt (16/10).

Em không tự sửa `events.json`, vì đó nằm ngoài phạm vi được giao.

---

## Bước 5: Kết luận pha Trung Quốc

### 5.1. Pha hiện tại (data tới tháng 9/2026)

**Dashboard: "Suy giảm".** Em **không đồng ý**, vì 3 lý do:
1. Chữ "Suy giảm" là do quy tắc chờ 2 tháng giữ lại từ tháng 7–8, khi CPI tạm giảm từ 1,0 xuống 0,5. Riêng tháng 9 thì dashboard đã ra Quá nóng.
2. Trục lạm phát chỉ có **1 phiếu** (CPI) với hiệu số **+0,03**. CPI nhích 0,1 điểm là cả trục lật từ −1 sang +1. Trong 14 tháng qua, pha xác nhận của Trung Quốc đã **đổi 5 lần**. Đó là nhiễu, không phải chu kỳ thật.
3. GDP quý 3 tăng tốc (4,3 lên 4,5%) và sản xuất nhích lên, mâu thuẫn với chữ "Suy giảm".

**Kết luận của em:** Trung Quốc đang ở **ranh giới Phục hồi / Quá nóng, nhưng là phiên bản "hai tốc độ"**:
- **Tăng trưởng: tăng nhẹ**, hoàn toàn nhờ xuất khẩu (AI, chuyển hướng sang ASEAN). Tiêu dùng đứng yên, đầu tư và bất động sản co lại.
- **Lạm phát tiêu dùng: đi ngang quanh 1%**, lõi 1,0%. Không có áp lực cầu.
- Tức là **không có điều kiện nào** của "Quá nóng" thật theo Tầng 0: không có máy chạy hết công suất trong cả nền kinh tế, không có thị trường lao động thắt chặt (thất nghiệp 5,2%), không có giá bán lẻ tăng rộng.

**Độ tin cậy: trung bình.**

### 5.2. Hướng sắp tới (1–2 quý)

**Dashboard: "Đình lạm", tin cậy 1,0.** Em **đồng ý về hướng, không đồng ý về độ tin cậy**:
- Đúng là có hai lực cùng lúc: **(a)** chi phí năng lượng và kim loại đang đẩy PPI lên (chắc chắn, đã thấy trong số liệu), và **(b)** đơn hàng xuất khẩu có dấu hiệu chậm lại (PMI tháng 10 49,3, đơn hàng nước ngoài giảm). Theo Tầng 3 Lực 4, cú sốc nguồn cung cộng với động cơ chính chậm lại chính là con đường vào Đình lạm.
- Nhưng **độ tin cậy 1,0 là quá cao**. Phiếu tăng trưởng "chắc" nhất là CLI Trung Quốc, mà CLI đã báo sai hướng xuất khẩu suốt 20 tháng. Phiếu còn lại (CLI G20) chỉ −0,03. Bằng chứng thật cho "tăng trưởng chậm lại" hiện chỉ có **1 tháng PMI**, lại có yếu tố kỳ nghỉ.
- Em đánh giá: **khả năng nghiêng về Đình lạm chi phí ở cấp nhà máy trong quý 4/2026 là trung bình**. Nó phụ thuộc gần như hoàn toàn vào **giá dầu** (Hormuz) và **xuất khẩu tháng 10–11**.

### 5.3. Những điều phải kiểm tra trong 1–3 tháng tới

Theo Bước 5 của Tầng 5: nếu suy luận đúng thì phải thấy các điều dưới đây. Nếu không thấy, phải xem lại.

| Khi nào | Kiểm gì | Nếu suy luận đúng thì phải thấy |
|---|---|---|
| ~7–9/11 | Xuất khẩu tháng 10 (Hải quan) | Tăng chậm lại rõ so với 36,3% (ví dụ dưới 20%). Nếu vẫn trên 30% thì PMI tháng 10 chỉ là nhiễu kỳ nghỉ, và hướng "Đình lạm" yếu đi. |
| ~9–10/11 | PPI và CPI tháng 10 | PPI vẫn ≥ 5% vì Brent tháng 10 cao hơn tháng 9. CPI lõi vẫn khoảng 1%. Nếu lõi tăng lên 1,3–1,5% thì chi phí bắt đầu lan sang tiêu dùng (Nguồn 3), và đáng lo hơn. |
| giữa tháng 11 | Sản xuất, bán lẻ, đầu tư, bất động sản tháng 10 | Sản xuất chậm lại theo PMI. Bán lẻ vẫn khoảng 0–1%. Giá nhà tiếp tục giảm chậm dần. |
| 1/12 | PMI chính thức và Caixin tháng 11 | PMI chính thức có ở dưới 50 lần thứ hai liên tiếp không. |
| 20/11, 22/12 | LPR | Giữ nguyên chừng nào PPI còn cao. Nếu PBoC hạ lãi suất dù dầu cao, tức là họ lo tăng trưởng hơn lạm phát, một tín hiệu đổi hướng chính sách. |
| tháng 12 | Hội nghị Công tác Kinh tế Trung ương | Mục tiêu và gói kích thích 2027, đặc biệt kích cầu tiêu dùng. |
| trước 10/1/2027 | Đình chiến thương mại Mỹ – Trung | Gia hạn tiếp hay để hết hạn. |

---

## Mục 6: Tác động sang Việt Nam (dành cho phần phân tích Việt Nam)

Đi theo 4 cửa của Tầng 4.

### Cửa 3 (giá cả): **thay đổi lớn nhất năm 2026**

Suốt 2023–2025 Trung Quốc "**xuất khẩu giảm phát**": PPI âm, hàng và nguyên liệu Trung Quốc rẻ dần, giúp **kìm lạm phát Việt Nam**. Tầng 4 Cửa 3 có nhắc đến điều này.

**Từ tháng 3/2026, chiều này đã đảo ngược.** PPI Trung Quốc +5,0% (tháng 9), tập trung ở **năng lượng, than, kim loại màu, điện tử**, đúng là các nhóm Việt Nam nhập nhiều từ Trung Quốc làm đầu vào sản xuất. Hệ quả có thể:
- Chi phí đầu vào nhập từ Trung Quốc của nhà máy Việt Nam **tăng**, chồng lên tác động trực tiếp của dầu.
- Đây là một nguồn giải thích **có thể có** cho việc CPI Việt Nam tăng lên 5,08% tháng 9. **Em chưa kiểm** được tỷ trọng, nên agent Việt Nam cần đối chiếu.
- Nhưng **hàng tiêu dùng thành phẩm** Trung Quốc (ô tô, đồ uống, có lẽ cả đồ gia dụng) **vẫn giảm giá**. Nghĩa là áp lực cạnh tranh về giá với hàng tiêu dùng Việt Nam **không giảm**.

### Cửa 1 (thương mại): **cạnh tranh trực tiếp tăng**

- Cầu trong nước Trung Quốc yếu (bán lẻ khoảng 1%, bất động sản −20,6%), nên hàng dư thừa được đẩy ra nước ngoài. Thương mại Trung Quốc – ASEAN 9 tháng **+22,7%**, nhanh gấp 5 lần với Mỹ (+4,1%) ([MLex](https://www.mlex.com/mlex/articles/2537603)).
- Với Việt Nam: (a) hàng Trung Quốc cạnh tranh mạnh hơn **ngay trên thị trường Việt Nam và ASEAN**; (b) Việt Nam **nhập thêm nguyên liệu, linh kiện** Trung Quốc để lắp ráp xuất khẩu, phần tích cực cho xuất khẩu Việt Nam; (c) rủi ro Mỹ soi kỹ chuyện **trung chuyển** hàng Trung Quốc qua Việt Nam.
- Cầu nội địa Trung Quốc yếu cũng làm **xuất khẩu Việt Nam sang Trung Quốc** (nông sản, một phần linh kiện) khó tăng. Em chưa có số liệu để kiểm.

### Cửa 4 (đầu tư, dịch chuyển chuỗi cung ứng)

- Đình chiến Mỹ – Trung **chỉ gia hạn tới 10/1/2027** và không giải quyết thuế quan. Sự không chắc chắn này thường **giữ động lực "Trung Quốc + 1"**, có lợi cho FDI vào Việt Nam.
- Nếu đình chiến **hết hạn mà không gia hạn**, thuế lên hàng Trung Quốc tăng sẽ làm đơn hàng chuyển sang Việt Nam. Nhưng đi kèm rủi ro Mỹ siết quy tắc xuất xứ với Việt Nam.

### Cửa 2 (tài chính)

- PBoC đứng yên 17 tháng, nhân dân tệ không có cú sốc lớn trong dữ liệu em có. Chưa thấy tác động đáng kể qua cửa này. Em không có số liệu tỷ giá nhân dân tệ trong dashboard.

**Tóm lại cho agent Việt Nam:** Trung Quốc đang đẩy sang Việt Nam **hai lực ngược nhau**. Thứ nhất là **lạm phát chi phí** qua nguyên liệu (mới từ 2026). Thứ hai là **giảm phát cạnh tranh** qua hàng thành phẩm giá rẻ (vẫn như cũ). Cộng thêm **xuất khẩu Trung Quốc có dấu hiệu chậm lại tháng 10**, đây có thể là tín hiệu sớm cho đơn hàng điện tử của cả khu vực, trong đó có Việt Nam.

---

## Mục 7: Vấn đề phát hiện ở dashboard

1. **Trục lạm phát "hiện tại" của Trung Quốc chỉ có 1 phiếu** (CPI), với hiệu số +0,03. Pha xác nhận đổi 5 lần trong 14 tháng là nhiễu. Đề xuất: (a) thêm **CPI lõi Trung Quốc** làm chỉ báo muộn, vì NBS có công bố; (b) thêm **vùng trung tính**: hiệu số EMA rất nhỏ so với độ dao động thường ngày của chỉ số thì bỏ phiếu 0, không phải ±1.
2. **Cảnh báo chuyển pha đang so "hướng sắp tới" với pha *xác nhận*,** trong khi pha thô tháng mới nhất đã khác pha xác nhận. Kết quả là thẻ Trung Quốc hiện đồng thời "Suy giảm", "nghiêng sang Quá nóng" và "sắp tới Đình lạm", người đọc khó hiểu. Đề xuất: hiển thị rõ cả pha thô tháng mới nhất, hoặc so sánh với pha thô.
3. **`cn_export` (OECD qua FRED) chậm 1 tháng** so với Hải quan: dashboard dừng ở tháng 8, trong khi số tháng 9 (+36,3%) đã có từ 14/10. Đề xuất: chuyển sang nhập tay số Hải quan vào `cn_monthly.csv`, giống cách làm với Việt Nam.
4. **Tháng 2/2026 của `cn_export` (+39,9%) là điểm méo do Tết.** Lần này không đổi phiếu, nhưng có thể đổi ở lần khác. Đề xuất: với dữ liệu Trung Quốc và Việt Nam, gộp tháng 1–2 khi tính momentum.
5. **CLI Trung Quốc báo "giảm" liên tục 20 tháng**, ngược với xuất khẩu và GDP. Nó đang được coi là phiếu "chắc chắn nhất" của hướng sắp tới. Đề xuất: thêm **PMI chính thức hoặc Caixin** (đơn hàng mới) làm chỉ báo sớm cho Trung Quốc. PMI sát với đơn hàng hơn CLI.
6. **Bán lẻ Trung Quốc**: EMA 8 tháng đang chứa số gộp tháng 1–2 (2,8%) lặp lại 2 lần. Tác động lần này nhỏ (phiếu ↓ vẫn đúng hướng), nhưng đây là cùng một vấn đề với mục 4.
7. **Không có chỉ báo nào cho Lực gốc 6 của Trung Quốc** (bất động sản, tín dụng), trong khi đây là gốc của nửa nền kinh tế đang co lại. Đề xuất: thêm giá nhà 70 thành phố hoặc đầu tư bất động sản lũy kế làm chỉ báo muộn.
