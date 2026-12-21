# Equity Research hoàn chỉnh — framework mặc định

Framework mặc định cho Equity Research, rà soát mô hình định giá, initiation report, update report, event note và phản biện báo cáo cổ phiếu. Tổng hợp từ rà soát trang Facebook Huy Tú (`huytutc`) và framework xây dựng trong cuộc trao đổi; nguồn, case study và chi tiết từng phần ở mục Detail Files cuối file.

> **Định giá không tạo ra quan điểm đầu tư; định giá chỉ là công cụ lượng hóa một quan điểm đầu tư đã được hình thành từ việc hiểu ngành, hiểu doanh nghiệp và hiểu mô hình kinh doanh.**

## Chuỗi mặc định và nguyên tắc lõi

**Câu hỏi đầu tư → Chuỗi giá trị → Nghiên cứu thị trường → Mô hình kinh doanh → Lợi thế cạnh tranh → Driver–KPI–Proxy → Phân tích tài chính lịch sử → Dự phóng → Financial Model → Định giá → Investment Thesis → Base/Bull/Bear → Catalyst–Trigger → Rủi ro–Falsification → Khuyến nghị–Theo dõi sau khuyến nghị.**

Cùng một chuỗi nhìn từ doanh nghiệp: **Business Model → Driver → KPI → Proxy → Forecast → Financial Model → Valuation → Investment Decision.** Báo cáo tốt trả lời một chuỗi thống nhất — doanh nghiệp kiếm tiền bằng cách nào → thị trường tác động ra sao → driver nào quyết định doanh thu, biên và dòng tiền → lượng hóa thế nào trong model → giá thị trường hàm ý điều gì → đâu là phần thị trường có thể định giá sai. Tính kết nối quan trọng hơn độ dài; không làm các phần rời rạc (tổng quan, ngành, tài chính, catalyst, định giá) thiếu liên kết nhân quả.

- **Model tính gì, báo cáo phải giải thích cái đó; báo cáo nêu catalyst gì, model phải lượng hóa catalyst đó.** Model xây từ driver kinh doanh, không từ giá mục tiêu; không viết xong báo cáo rồi bẻ model cho khớp kết luận.
- **Không định giá trước khi xác định driver. Không khuyến nghị trước khi xác định điều gì khiến thesis đúng hoặc sai.**
- **Tách rõ Fact – Inference/View – Assumption – Valuation output.** Fact kiểm chứng được; inference là diễn giải nhân quả; assumption là biến chưa xảy ra đưa vào model; output phụ thuộc assumption. Biến quan điểm thành “sự thật” là “bốc phét có mô hình”.
- **Không bịa số liệu.** Thiếu dữ liệu ghi **“Chưa có dữ liệu kiểm chứng”**; estimate không trình bày như fact; guidance không phải dự báo độc lập.
- Sai số định giá lớn nhất thường không ở công thức Excel: định giá gồm công cụ tính toán cộng lượng hóa một quan điểm đầu tư, và sai số nằm ở hiểu sai mô hình kinh doanh, chọn sai driver, dự báo sai trạng thái thị trường, không thấy giới hạn tăng trưởng, sai timing dòng tiền, gán multiple/WACC không nhất quán với thesis. DCF chuyển tầm nhìn thành giá trị chi tiết nhưng không làm dự báo thành đúng; model phức tạp với giả định sai chỉ tạo **sai số có vẻ khoa học**.
- Chuỗi nhân quả phải đủ mắt xích, ví dụ: thị trường tăng trưởng → doanh nghiệp hấp thụ được → sản lượng tăng → công suất sử dụng tăng → chi phí cố định/đơn vị giảm → biên EBIT cải thiện → FCFF tăng → giá trị tăng. Không nhảy “ngành triển vọng” → “LNST tăng 30%” → “cổ phiếu hấp dẫn”.
- Không đầu tư dài hạn vào doanh nghiệp rủi ro đạo đức cao (đổi kiểm toán bất thường, chậm công bố, giao dịch liên quan, quản trị mờ): đầu tư dài hạn là giao vốn cho người khác thực thi chiến lược, độ tin cậy của người quản lý là điều kiện tiên quyết.

Thứ tự trình bày kết quả: **Kết luận nhanh → Luận điểm → Dữ liệu/logic → Hàm ý → Base/Bull/Bear → Trigger → Rủi ro → Hành động.**

## Kiến trúc báo cáo (Phần 0–20)

Chi tiết checklist, bảng và mẫu từng phần ở file kiến trúc trong Detail Files.

0. **Câu hỏi đầu tư** — mục tiêu báo cáo rõ (khởi tạo, cập nhật, catalyst, kiểm tra định giá, chất lượng, mispricing, phản biện); câu hỏi kiểm chứng được, không phải “doanh nghiệp có tốt không?”; output: giả thuyết kiểm định + ba biến số chính.
1. **Investment Snapshot** — viết cuối, đặt đầu: giá, giá mục tiêu, upside, khuyến nghị, phương pháp, thời hạn, vốn hóa, thanh khoản, free float, net debt/cash, EPS/BVPS/ROE/ROIC/multiple; sáu câu kết luận nhanh; ba luận điểm theo Luận điểm → bằng chứng → tác động tài chính → hàm ý định giá; key risks cụ thể theo biến số, không “rủi ro vĩ mô” chung chung.
2. **Phạm vi, phương pháp, dữ liệu** — phạm vi hợp nhất, kỳ lịch sử/dự phóng, nguồn theo nhóm, Evidence Register (luận điểm–fact–nguồn–inference–assumption–tin cậy), nguyên tắc dữ liệu ở trên.
3. **Tổng quan doanh nghiệp** — phạm vi kinh tế, không kể lịch sử: cấu trúc/sở hữu, doanh thu–EBIT–tài sản–CAPEX theo mảng, sở hữu và pha loãng.
4. **Chuỗi giá trị** — giá trị nằm ở đâu, ai có quyền định giá, ai chịu biến động đầu vào, lợi nhuận dịch chuyển thế nào; doanh nghiệp là price maker hay price taker.
5. **Nghiên cứu thị trường** — TAM/SAM/SOM và nguồn tăng trưởng (không chỉ CAGR), cung/công suất, cầu, giá–spread–cash cost curve, gọi tên trạng thái chu kỳ, Market Balance.
6. **Cạnh tranh và vị thế** — cấu trúc ngành, benchmark peer, nguồn lợi thế và kiểm tra độ bền (có trong ROIC không, sao chép mất bao lâu, thuộc doanh nghiệp hay chu kỳ).
7. **Mô hình kinh doanh** — Revenue/Margin/Capital Engine và cash conversion (công thức dưới).
8. **Driver–KPI–Proxy Map** — cầu nối định tính → model (bảng dưới).
9. **Quản trị và phân bổ vốn** — công bố, kiểm toán, giao dịch liên quan, track record, thứ tự sử dụng tiền, ROIC/incremental ROIC, Growth = Reinvestment rate × ROIC, spread ROIC − WACC.
10. **Tài chính lịch sử** — giải thích nguyên nhân: phân rã tăng trưởng doanh thu (volume/price/mix/công suất mới/M&A/FX) và biên, chất lượng lợi nhuận, vốn lưu động, CAPEX, đòn bẩy, DuPont.
11. **Red flags kế toán** — doanh thu, chi phí vốn hóa, tài sản, dòng tiền.
12. **Financial Model** — trình tự và schedule ở dưới; ba báo cáo cân logic, không chỉ cân số học.
13. **Dự phóng** — Assumption Register, driver trước tài chính sau, Forecast Bridge bắt buộc.
14. **Định giá** — chọn theo business model (bảng dưới), reverse valuation bắt buộc.
15. **Base/Bull/Bear** — thay đổi economics, không chỉ WACC/multiple; kèm xác suất và expected value.
16. **Investment Thesis** — mispricing, variant perception, earnings path, valuation gap, catalyst, time horizon.
17. **Catalyst–Trigger** — phân biệt catalyst/trigger/milestone/narrative; Catalyst Register.
18. **Rủi ro–Falsification** — mỗi rủi ro nối biến model; viết rõ thesis bị phủ định nếu gì; pre-mortem.
19. **Khuyến nghị** — không chỉ upside: expected return, downside, xác suất, thanh khoản, catalyst, chất lượng, governance, bảng cân đối; vùng tích lũy/giá trị hợp lý/stop thesis.
20. **Monitoring** — Earnings Dashboard actual vs base, Thesis Tracker, Change Log; báo cáo không kết thúc ngày phát hành.

## Driver Map và mô hình kinh doanh

| Driver | KPI trực tiếp | Tác động model |
|---|---|---|
| Nhu cầu | Sản lượng, số khách hàng | Doanh thu |
| Giá bán | ASP, mix | Doanh thu, biên |
| Công suất | Utilization | Volume, fixed-cost absorption |
| Nguyên liệu | Giá đầu vào | Gross margin |
| Cạnh tranh | Thị phần, chiết khấu | Revenue, SG&A |
| CAPEX | Công suất mới | TSCĐ, khấu hao, FCF |
| Vốn lưu động | DSO, DIO, DPO | CFO |
| Đòn bẩy | Nợ, lãi suất | Interest, equity value |

Mỗi luận điểm có Evidence Map: fact, nguồn, inference, assumption, proxy xác nhận, độ trễ, yếu tố phủ định. Proxy phải có logic nhân quả, tần suất và độ trễ xác định, chuyển được thành biến model, có nguồn độc lập xác nhận.

Doanh thu bóc theo đơn vị kinh tế thực, không dự báo từ kế hoạch doanh nghiệp, tăng trưởng lịch sử hay CAGR ngành:

```text
Doanh thu = Số khách hàng × Tần suất × Sản lượng/giao dịch × Giá bán × Mix
         = Công suất × Utilization × Yield × ASP
         = Quy mô thị trường × thị phần × khả năng cung ứng × ASP
```

Tách existing business, new capacity, price, volume, mix, M&A, FX, one-off. Margin Engine: biến phí/định phí, operating leverage, mix, giá nguyên liệu, năng suất, logistics, discount, khấu hao. Capital Engine: CAPEX duy trì/mở rộng, vốn lưu động, ROIC/incremental ROIC. Cash conversion: EBITDA → thuế tiền mặt → vốn lưu động → CAPEX → FCFF; kiểm tra lợi nhuận có thành tiền, tăng trưởng có hút vốn lưu động, có phụ thuộc bán tài sản/vay mới.

## Financial Model và dự phóng

Trình tự bắt buộc: Operating assumptions → Revenue build-up → Cost and margin → Working capital → CAPEX and depreciation → Debt and interest → Tax → Income statement → Balance sheet → Cash flow → Valuation. Liên kết logic: doanh thu–công nợ, tồn kho–giá vốn, CAPEX–tài sản–khấu hao, nợ–tiền–lãi, lợi nhuận–vốn chủ, vốn lưu động–CFO. Vốn lưu động theo driver: Phải thu = Doanh thu × DSO/365, Tồn kho = Giá vốn × DIO/365, Phải trả = Giá vốn × DPO/365 (điều chỉnh advance/project accounting/contract assets/mùa vụ). Model Check: cân bảng, đối chiếu dòng tiền, roll-forward vốn chủ/nợ/tài sản, circularity, historical fit.

Dự phóng: tách structural/cyclical và recurring/one-off; không ngoại suy vô hạn từ đỉnh chu kỳ; kiểm tra năng lực thực thi guidance; terminal assumptions không mâu thuẫn lợi thế cạnh tranh. Forecast Bridge bắt buộc: LNST năm trước + volume + ASP + mix + biên − khấu hao mới − lãi vay − thuế = LNST dự phóng.

## Định giá: chọn theo business model

Phương pháp chọn theo business model, cơ cấu tài sản, độ trưởng thành, khả năng dự báo dòng tiền, chu kỳ, cấu trúc tài chính và thesis cần lượng hóa. Không phương pháp nào mặc nhiên “cao cấp” hơn; không bình quân các phương pháp máy móc.

| Loại doanh nghiệp | Phương pháp chính |
|---|---|
| Dòng tiền ổn định | DCF |
| Bất động sản | RNAV/SOTP |
| Ngân hàng | P/B, residual income |
| Bảo hiểm | P/B, embedded value |
| Holding | SOTP |
| Công ty tài sản | NAV |
| Doanh nghiệp chu kỳ | Mid-cycle multiple, DCF chuẩn hóa |
| Tăng trưởng cao | DCF, EV/Sales có điều chỉnh |

- **DCF** lượng hóa giá trị và timing dòng tiền, bóc tách tăng trưởng/biên/CAPEX/vốn lưu động, cho sensitivity/scenario; nhưng nhạy terminal growth, WACC, biên dài hạn, dễ tạo độ chính xác giả và thao túng được. Trình bày FCFF/FCFE, WACC và thành phần, terminal growth, net debt, minority, associates, tài sản ngoài hoạt động.
- **RNAV** cho doanh nghiệp mà tài sản là “cần câu cơm” (bất động sản, khu công nghiệp, holding, tài sản ghi sổ thấp hơn giá trị kinh tế). Không phải diện tích × giá thị trường: điều chỉnh sở hữu, pháp lý, tiền sử dụng đất, xây dựng, bán hàng, thuế, nợ dự án, timing và giá trị thời gian, hấp thụ, xác suất/rủi ro không hoàn thành, nghĩa vụ ngoài bảng. Đất “giá trị lớn” thiếu pháp lý/khả năng triển khai có thể có giá trị hiện tại thấp hơn nhiều giá rao bán.
- **SOTP** = mảng A + mảng B + liên kết + tài sản không cốt lõi − nợ ròng − minority − holding discount.
- **Relative (P/E, P/B, EV/EBITDA)** là mượn quan điểm thị trường (so peer, so lịch sử chính doanh nghiệp), không độc lập với giá thị trường và không tự chứng minh rẻ/đắt; chuẩn hóa peer theo business model, tăng trưởng, chất lượng lợi nhuận, đòn bẩy, accounting, chu kỳ, ROIC, tái đầu tư, thanh khoản, governance.
- **Reverse valuation bắt buộc:** giá hiện tại đang hàm ý doanh thu, biên, ROIC hay tăng trưởng dài hạn nào? Thường quan trọng hơn chỉ tính target price. Tách upside từ earnings growth và từ multiple re-rating.

## Thesis, scenario, catalyst, rủi ro

Investment view lượng hóa được chỉ ra: biến số nào thay đổi, tại sao, khi nào, mức độ, phần chưa phản ánh vào giá, dữ liệu xác nhận/phủ định. “Đầu ngành / hưởng lợi đầu tư công / quỹ đất lớn / ngành còn dư địa / ban lãnh đạo kinh nghiệm” không phải thesis. Thesis đủ sáu phần: mispricing ở đâu; variant perception (consensus giả định gì, mình khác biến nào, bằng chứng tốt hơn vì sao, ảnh hưởng EPS/valuation bao nhiêu); earnings path và điểm rơi; valuation gap (earnings/re-rating/asset realization/giảm net debt, phần phụ thuộc terminal value); catalyst; horizon (trigger 1–3 tháng, catalyst 6–12 tháng, thesis 2–3 năm).

Base là kịch bản xác suất cao nhất theo dữ liệu hiện tại; Bull/Bear thay đổi volume, ASP, margin, CAPEX, tiến độ, pháp lý, vốn lưu động, nợ, pha loãng — không chỉ WACC/multiple. Expected value = Σ giá trị scenario × xác suất.

Catalyst là sự kiện có thể đổi định giá; trigger là dữ liệu xác nhận thesis đang diễn ra; milestone là bước thực thi; narrative là câu chuyện chưa có bằng chứng tài chính. Catalyst tốt: thời gian tương đối rõ, có xác suất, cơ chế tác động, lượng hóa được vào EPS/FCF/NAV, chưa phản ánh đầy đủ vào giá.

Mỗi rủi ro nối vào model: rủi ro → biến bị tác động → tác động P&L/BS/CF → dấu hiệu sớm → cách theo dõi. Viết rõ **“Thesis sẽ bị phủ định nếu ________”** (ví dụ công suất dưới ngưỡng hai quý, ASP giảm dù nguyên liệu ổn định, DSO tăng mà CFO không cải thiện, incremental ROIC < WACC) và làm pre-mortem: nếu khuyến nghị sai sau 12 tháng, đã bỏ sót gì.

Kết luận khuyến nghị theo **Đánh giá doanh nghiệp → định giá → trigger → rủi ro → hành động**, kèm vùng tích lũy, giá trị hợp lý, mức rà soát, stop thesis (không chỉ stop price) và mức bất đối xứng risk/reward.

## Ba loại báo cáo

- **Initiation 25–40 trang:** Snapshot, Thesis, Base/Bull/Bear, Valuation, Company Overview, Value Chain, Market Research, Competitive Position, Business Model, Driver–KPI–Proxy, Management/Governance, Historical Financials, Forecast, Model Bridge, Catalysts, Risks/Falsification, Appendices.
- **Update 8–12 trang:** kết luận thay đổi, kết quả kinh doanh, actual vs forecast, driver update, forecast revision, valuation revision, catalyst/risks, khuyến nghị.
- **Event Note 1–3 trang:** sự kiện, fact, tác động, mức đã phản ánh, thay đổi model, hành động.

## Cổng kiểm soát chất lượng

1. **Chưa hiểu business model thì chưa dự báo** — fail nếu chỉ dùng tăng trưởng lịch sử, không xác định volume/ASP, không biết doanh thu từ đâu, không giải thích margin.
2. **Chưa có driver map thì chưa hoàn thiện model** — fail nếu forecast không nối dữ liệu ngành, không KPI trực tiếp, proxy không nhân quả, không biết độ trễ.
3. **Chưa lượng hóa catalyst thì chưa gọi là catalyst** — fail nếu không tác động EPS/FCF/NAV, không timing, không xác suất, đã phản ánh vào giá mà vẫn tính upside.
4. **Chưa có Bear Case thì chưa khuyến nghị** — fail nếu chỉ tính upside, không downside, không falsification, không đánh giá bảng cân đối.
5. **Không có Variant Perception thì chưa có thesis** — fail nếu luận điểm giống hệt consensus, không chỉ ra thị trường sai ở đâu, không bằng chứng khác biệt.

Checklist trước phát hành — Logic: chuỗi nhân quả khép kín, luận điểm trong model, model trong định giá, catalyst đổi earnings/valuation, rủi ro nối biến model. Dữ liệu: fact có nguồn, estimate gắn nhãn, proxy có xác nhận, cùng kỳ/cùng phạm vi. Model: ba báo cáo cân, historical fit, không hardcode ẩn/circularity mất kiểm soát, terminal hợp lý, scenario đổi economics. Định giá: phương pháp hợp business model, peer so được, loại tài sản/nợ ngoài hoạt động, không double counting, reverse valuation, mức phụ thuộc terminal/re-rating. Khuyến nghị: expected return xứng rủi ro, catalyst đủ gần, downside kiểm soát, thanh khoản phù hợp, điều gì khiến đổi quan điểm.

Báo cáo hoàn chỉnh trả lời đồng thời năm câu: **doanh nghiệp kiếm tiền từ đâu; lợi nhuận thay đổi vì biến số nào; biến số đó kiểm chứng bằng dữ liệu nào; giá hiện tại hàm ý điều gì; điều gì khiến thesis đúng hoặc sai.** Thiếu một câu, báo cáo có thể dài và đẹp nhưng chưa phải Equity Research hoàn chỉnh.

## Detail Files

- `~/workspace/custom-skills/aseansc_research_design/references/equity-research-chi-tiet-kien-truc-bao-cao.md` — checklist, bảng, công thức và mẫu của từng Phần 0–20, 19 bảng biểu bắt buộc, mẫu kết luận institutional. Mở bằng `muse.read` khi dựng hoặc rà một phần báo cáo cụ thể.
- `~/workspace/custom-skills/aseansc_research_design/references/equity-research-nguon-huy-tu-va-case.md` — provenance trang Huy Tú, câu hỏi chi tiết value chain/market/business model, dòng “mập mờ”, case FPT/bất động sản/ngân hàng/PVI, analyst Level I–IV và dấu hiệu thiếu chuyên môn. Mở bằng `muse.read` khi cần nguồn, ví dụ ngành, hoặc chấm mức chuyên môn của một sản phẩm phân tích.
