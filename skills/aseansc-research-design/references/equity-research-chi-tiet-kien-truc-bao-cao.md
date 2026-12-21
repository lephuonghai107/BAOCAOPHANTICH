# Equity Research — Chi tiết kiến trúc báo cáo (Phần 0–20)

Chi tiết đi kèm `Equity_Research_Hoan_Chinh.md` (cùng thư mục): checklist, bảng và mẫu của từng phần báo cáo. Nguyên tắc và chuỗi mặc định nằm ở tài liệu chính; file này mở khi dựng hoặc rà một phần cụ thể.

## Phần 0. Câu hỏi đầu tư

Mục tiêu báo cáo phải rõ: khởi tạo phân tích, cập nhật kết quả, đánh giá catalyst, kiểm tra lại định giá, đánh giá chất lượng doanh nghiệp, tìm mispricing, hay phản biện thesis đang tồn tại.

Câu hỏi trung tâm phải kiểm chứng được, không phải “Doanh nghiệp có tốt không?”. Ví dụ: tăng trưởng lợi nhuận ba năm tới đến từ volume, ASP hay biên? Công suất mới tạo tăng trưởng thật hay chỉ tăng CAPEX? Biên có đang ở đỉnh chu kỳ? Giá thị trường hàm ý tăng trưởng dài hạn nào? Catalyst tăng lợi nhuận thực hay chỉ tăng kỳ vọng? Lợi nhuận kế toán có chuyển thành dòng tiền tương xứng?

Output bắt buộc: “Báo cáo này tập trung kiểm định giả thuyết rằng ________, thông qua ba biến số chính là ________, ________ và ________.”

## Phần 1. Investment Snapshot

Viết cuối cùng, đặt đầu báo cáo. Thông tin cơ bản: mã, giá hiện tại, giá mục tiêu, upside/downside, khuyến nghị, phương pháp định giá, thời hạn, vốn hóa, thanh khoản, free float, cổ đông lớn, net debt/cash, EPS, BVPS, ROE, ROIC, các multiple chính.

Kết luận nhanh trả lời: doanh nghiệp tốt hay không; lợi nhuận tăng nhờ gì; phần nào bền vững, phần nào chu kỳ/một lần; giá rẻ hay đắt so với giá trị kinh tế; điều gì khiến thị trường định giá lại; rủi ro lớn nhất là gì.

Ba luận điểm chính theo cấu trúc **Luận điểm → bằng chứng → tác động tài chính → hàm ý định giá**. Ví dụ: công suất sử dụng tăng từ nền thấp làm chi phí cố định/đơn vị giảm, cải thiện biên EBIT; trong model đây là yếu tố đóng góp chính vào tăng trưởng lợi nhuận, không chỉ dựa trên doanh thu.

Key Risks không viết “rủi ro vĩ mô” chung chung: nêu biến số thay đổi, chỉ tiêu bị tác động, độ nhạy tới lợi nhuận/định giá, dấu hiệu nhận biết sớm.

## Phần 2. Phạm vi, phương pháp, chất lượng dữ liệu

Phạm vi: hợp nhất hay công ty mẹ, giai đoạn lịch sử và dự phóng, đơn vị tiền tệ, công ty con/liên kết trọng yếu, mảng tách riêng, phạm vi định giá.

| Nhóm nguồn | Ví dụ |
|---|---|
| Sơ cấp | BCTC, BCTN, nghị quyết, công bố thông tin |
| Ngành | Bộ ngành, hiệp hội, dữ liệu hải quan |
| Doanh nghiệp | Gặp doanh nghiệp, analyst meeting, site visit |
| Thị trường | Giá hàng hóa, lãi suất, tỷ giá |
| Thay thế | Satellite, traffic, app data, giá rao bán |
| Thứ cấp | Báo cáo CTCK, báo chí, dữ liệu thương mại |

Evidence Register: | Luận điểm | Fact | Nguồn | Inference | Assumption | Mức tin cậy | — ví dụ: biên tăng | công suất tăng | báo cáo DN | fixed-cost absorption | chi phí cố định ổn định | trung bình.

Nguyên tắc: không có dữ liệu ghi **“Chưa có dữ liệu kiểm chứng”**; không biến estimate thành fact; guidance không phải dự báo độc lập; dữ liệu xung đột phải giải thích; proxy phải có xác nhận độc lập.

## Phần 3. Tổng quan doanh nghiệp

Mục tiêu là phạm vi kinh tế, không kể lịch sử thành lập. Cấu trúc: công ty mẹ/con/liên kết, tỷ lệ sở hữu, mảng hợp nhất, mảng theo phương pháp vốn chủ sở hữu, giao dịch nội bộ, tài sản không cốt lõi.

Cơ cấu tối thiểu: doanh thu, lợi nhuận gộp, EBIT/EBITDA theo mảng; tỷ trọng tài sản, CAPEX, vốn lưu động; tỷ trọng lợi nhuận tiền mặt và phi tiền mặt. Sở hữu: cổ đông kiểm soát, Nhà nước nếu có, cổ đông chiến lược, ESOP, sở hữu chéo, giao dịch bên liên quan, khả năng pha loãng.

Output dạng cây: Tập đoàn → Mảng A (% doanh thu – % EBIT), Mảng B, công ty liên kết C, tài sản không cốt lõi.

## Phần 4. Chuỗi giá trị

Xác định giá trị kinh tế nằm ở đâu, ai có quyền định giá, ai chịu biến động đầu vào, lợi nhuận dịch chuyển giữa các mắt xích thế nào, doanh nghiệp ở vị trí nào. Sơ đồ: Nguyên liệu → Sản xuất/chế biến → Phân phối → Bán lẻ → Khách hàng cuối → Dịch vụ hậu mãi.

Từng mắt xích: quy mô giá trị, biên, mức tập trung, rào cản gia nhập, quyền thương lượng, cường độ vốn, rủi ro chu kỳ, khả năng thay thế, khả năng chuyển chi phí. Câu hỏi trọng yếu: price maker hay price taker; lợi thế từ tài sản/thương hiệu/công nghệ/quan hệ; quyền lực ở nhà cung cấp hay khách hàng; giá trị có dịch sang mắt xích khác; nguy cơ disintermediation/commoditization.

Output: | Mắt xích | Giá trị tạo ra | Quyền định giá | Doanh nghiệp tham gia | Hàm ý |.

## Phần 5. Nghiên cứu thị trường

Quy mô/tăng trưởng: TAM, SAM, SOM; tăng trưởng lịch sử, cấu trúc, chu kỳ, danh nghĩa và thực; động lực volume và price. Không chỉ dùng CAGR — giải thích nguồn tăng trưởng.

Cung: công suất hiện hữu và mới, tỷ lệ sử dụng, pipeline, thời gian xây dựng, rào cản pháp lý, khả năng đóng/mở công suất, cấu trúc chi phí đối thủ. Cầu: số khách hàng, tần suất, khả năng chi trả, co giãn giá, nhạy lãi suất, thay thế, nhân khẩu học, chính sách. Giá/biên ngành: giá bán, giá nguyên liệu, spread, logistics, chi phí vốn, thuế/phí, điểm hòa vốn, cash cost curve, điểm rơi biên lợi nhuận.

Trạng thái chu kỳ phải gọi tên: đầu chu kỳ, tăng tốc, cuối chu kỳ, dư cung, tái cân bằng, hay phục hồi. Market Balance: | Chỉ tiêu | Hiện tại | Xu hướng | Hàm ý | với tăng trưởng cầu→volume, công suất mới→cạnh tranh, utilization→margin, giá bán→ASP, giá đầu vào→gross margin.

## Phần 6. Cạnh tranh và vị thế

Cấu trúc ngành: thị phần, tập trung, số đối thủ, khác biệt sản phẩm, rào cản, switching cost, cạnh tranh giá, substitution, regulation.

Benchmark đối thủ: | Chỉ tiêu | DN | Peer 1 | Peer 2 | Hàm ý | — thị phần→vị thế, ASP→pricing power, gross margin→cost advantage, ROIC→chất lượng, DSO/DIO→vốn lưu động, CAPEX/doanh thu→cường độ vốn, net debt/EBITDA→rủi ro.

Nguồn lợi thế: chi phí thấp, quy mô, thương hiệu, phân phối, công nghệ, dữ liệu, network effect, switching cost, pháp lý, vị trí, vùng nguyên liệu, quan hệ khách hàng, năng lực vốn. Kiểm tra độ bền: đo lường được không; có trong ROIC không; đối thủ mất bao lâu sao chép; có đòi tái đầu tư lớn; thuộc doanh nghiệp hay chu kỳ; khách hàng có trả premium thật không.

## Phần 7. Mô hình kinh doanh

Revenue Engine bóc theo đơn vị kinh tế thực:

```text
Doanh thu = Số khách hàng × Tần suất × Sản lượng/giao dịch × Giá bán × Mix
         = Công suất × Utilization × Yield × ASP
Doanh thu bán lẻ = Số cửa hàng × Diện tích/cửa hàng × Doanh thu/m² × Thời gian hoạt động
                 = Số điểm bán hoạt động × Doanh thu/điểm bán × Thời gian ramp-up × Tăng trưởng cùng cửa hàng
```

Margin Engine: biến phí/định phí, operating leverage, product/customer/channel mix, giá nguyên liệu, năng suất lao động, logistics, discount, marketing, khấu hao.

Capital Engine: CAPEX duy trì/mở rộng, vốn lưu động, thời gian thu hồi vốn, asset turnover, ROIC và incremental ROIC, nhu cầu tài trợ ngoài.

Cash Conversion: EBITDA → thuế tiền mặt → vốn lưu động → CAPEX → FCFF. Kiểm tra: lợi nhuận có thành tiền; tăng trưởng có hút vốn lưu động; CAPEX vượt depreciation kéo dài; có phụ thuộc bán tài sản hay vay mới.

## Phần 8. Driver – KPI – Proxy Map

Cầu nối định tính → model:

| Driver | KPI trực tiếp | Proxy chính | Proxy xác nhận | Độ trễ | Dòng model |
|---|---|---|---|---|---|
| Nhu cầu | Volume | Dữ liệu ngành | Công suất sử dụng | 1 quý | Doanh thu |
| Giá đầu vào | Unit cost | Giá hàng hóa | Gross margin peer | 1–2 quý | Giá vốn |
| Cạnh tranh | Market share | Sell-out | Channel checks | 1 quý | Volume/ASP |
| Mở rộng | Công suất mới | CAPEX | Tiến độ dự án | 2–4 quý | TSCĐ/DT |

Proxy phải có logic nhân quả, tần suất phù hợp, độ trễ xác định, chuyển được thành biến model, nguồn độc lập xác nhận, không nhiễu quá lớn bởi yếu tố ngoài thesis. Proxy Register lưu: driver, KPI cần dự báo, nguồn, tần suất, độ trễ, hệ số chuyển đổi, lịch sử tương quan, rủi ro diễn giải, ngưỡng xác nhận/phủ định.

## Phần 9. Quản trị, ban lãnh đạo, phân bổ vốn

Quản trị: chất lượng công bố, kiểm toán, giao dịch liên quan, cấu trúc sở hữu, xung đột lợi ích, ESOP, pha loãng, cam kết với cổ đông thiểu số. Track record: hoàn thành kế hoạch, kỷ luật CAPEX, quản trị đòn bẩy và chu kỳ, tích hợp M&A, nhất quán lời nói–thực thi.

Thứ tự sử dụng tiền để đánh giá: CAPEX duy trì → CAPEX tăng trưởng → M&A → giảm nợ → cổ tức → mua cổ phiếu quỹ → đầu tư tài chính. Chỉ tiêu: ROIC, incremental ROIC, reinvestment rate, Growth = Reinvestment rate × ROIC, FCF after growth CAPEX, value creation spread = ROIC – WACC.

## Phần 10. Tài chính lịch sử

Không chỉ trình bày tỷ lệ, phải giải thích nguyên nhân. Doanh thu: Revenue growth = Volume + Price + Mix + New capacity + M&A + FX. Biên: ASP, input cost, mix, utilization, scale, SG&A, một lần, FX.

Chất lượng lợi nhuận: CFO/LNST, FCF/LNST, accrual ratio, thu nhập khác, hoàn nhập dự phòng, lãi đánh giá lại, lãi bán tài sản, lợi nhuận liên kết, khoản phi tiền mặt. Vốn lưu động: DSO, DIO, DPO, cash conversion cycle, contract assets, người mua trả trước, phải thu bên liên quan, tồn kho chậm luân chuyển. CAPEX/tài sản: CAPEX/doanh thu, CAPEX/depreciation, asset turnover, utilization, ROA, ROIC, incremental asset turnover. Đòn bẩy/thanh khoản: net debt, net debt/EBITDA, interest coverage, debt maturity, floating/fixed, FX exposure, covenant, liquidity headroom.

DuPont: ROE = Net margin × Asset turnover × Financial leverage — xác định ROE cao từ biên, vòng quay, hay đòn bẩy.

## Phần 11. Red flags kế toán

Doanh thu: phải thu tăng nhanh hơn doanh thu, contract assets bất thường, doanh thu tăng nhưng tiền thu giảm, ghi nhận trước, channel stuffing, giao dịch bên liên quan. Chi phí: vốn hóa chi phí, kéo dài khấu hao, sửa chữa chuyển thành CAPEX, dự phòng thiếu, lãi vay vốn hóa quá mức. Tài sản: goodwill lớn, dở dang kéo dài, tồn kho khó bán, phải thu khác lớn, đầu tư tài chính không minh bạch, tài sản không tạo doanh thu. Dòng tiền: CFO thấp kéo dài, FCF âm dù lợi nhuận tăng, vay mới trả cổ tức, bán tài sản bù hoạt động, phụ thuộc người mua trả trước.

## Phần 12. Financial Model

Trình tự bắt buộc: Operating assumptions → Revenue build-up → Cost and margin → Working capital → CAPEX and depreciation → Debt and interest → Tax → Income statement → Balance sheet → Cash flow → Valuation.

Revenue Schedule mỗi mảng: driver, đơn vị, lịch sử, dự báo, nguồn, logic, scenario — không chỉ tăng trưởng %. Cost Schedule tách nguyên liệu, nhân công, điện/nhiên liệu, logistics, khấu hao, marketing, SG&A, biến đổi/cố định.

Working capital theo driver vận hành: Phải thu = Doanh thu × DSO/365; Tồn kho = Giá vốn × DIO/365; Phải trả = Giá vốn × DPO/365 — điều chỉnh khi có advance payment, project accounting, contract assets, seasonal working capital, inventory build.

CAPEX Schedule tách maintenance, expansion, land acquisition, project CAPEX, capitalized interest, construction in progress, commissioning, ramp-up. Debt Schedule: dư đầu kỳ, vay mới, trả nợ, lãi suất, ngắn/dài hạn, theo tiền tệ, tài sản bảo đảm, covenant, dư cuối kỳ.

Model Check: balance sheet, cash flow reconciliation, retained earnings/debt/fixed asset roll-forward, working capital consistency, circularity, sign convention, historical fit.

## Phần 13. Dự phóng và giả định

Assumption Register: | Biến | Base | Bull | Bear | Nguồn | Logic | Độ tin cậy | (volume, ASP, gross margin, CAPEX, …).

Nguyên tắc: dự phóng driver trước, tài chính sau; tách structural/cyclical và recurring/one-off; không ngoại suy vô hạn từ đỉnh; không dùng guidance mà không kiểm tra năng lực thực thi; terminal assumptions không mâu thuẫn lợi thế cạnh tranh.

Forecast Bridge bắt buộc: LNST năm trước + volume + ASP + mix + cải thiện biên − khấu hao mới − lãi vay − thuế = LNST dự phóng. Cho thấy tăng trưởng đến từ đâu.

## Phần 14. Định giá — chi tiết trình bày

DCF phải trình bày FCFF/FCFE, WACC/cost of equity, risk-free rate, ERP, beta, cost of debt, terminal growth, mid-year convention, net debt, minority interest, associates, non-operating assets.

RNAV mỗi dự án/tài sản: diện tích, quyền lợi kinh tế, tỷ lệ sở hữu, pháp lý, giá bán, tiến độ, chi phí đất, xây dựng, SG&A, thuế, timing, discount rate, nợ dự án, xác suất triển khai.

SOTP: Giá trị mảng A + mảng B + công ty liên kết + tài sản không cốt lõi − nợ ròng − minority interest − holding discount = Equity value.

Relative phải chuẩn hóa tăng trưởng, ROE/ROIC, margin, đòn bẩy, accounting, chu kỳ, thanh khoản, governance. Reverse valuation bắt buộc: giá hiện tại hàm ý doanh thu, biên, ROIC hay tăng trưởng dài hạn nào — thường quan trọng hơn chỉ tính target price. Chọn phương pháp theo loại doanh nghiệp: xem bảng ở tài liệu chính.

## Phần 15. Base – Bull – Bear

Scenario phải thay đổi economics, không chỉ WACC/multiple. Base: xác suất cao nhất, dựa dữ liệu hiện tại, không quá lạc quan/bảo thủ. Bull cần trigger cụ thể: volume/ASP tốt hơn, ramp-up nhanh, biên tăng, CAPEX thấp, cost of capital giảm, catalyst pháp lý hoàn thành. Bear: cầu thấp, cạnh tranh giá, chậm tiến độ, input cost tăng, DSO/DIO xấu, nợ tăng, pha loãng, governance event.

Bảng scenario: | Biến | Bear | Base | Bull | gồm volume, ASP, margin, CAPEX, WACC, giá trị/cp, xác suất. Expected value = Bear×P(Bear) + Base×P(Base) + Bull×P(Bull).

## Phần 16. Investment Thesis

Sáu cấu phần. Mispricing: thị trường sai tăng trưởng, margin, ROIC, timing; bỏ sót tài sản; định giá quá cao yếu tố một lần; áp sai peer/multiple; phản ánh quá mức rủi ro ngắn hạn. Variant Perception: consensus giả định gì, model mình khác ở biến nào, bằng chứng tốt hơn vì sao, sai biệt ảnh hưởng EPS/valuation bao nhiêu — không chỉ “kỳ vọng tích cực hơn thị trường”. Earnings Path: tăng trưởng từ đâu, điểm rơi khi nào, yếu tố dẫn dắt, khi nào thị trường nhận ra. Valuation Gap: upside từ earnings growth, re-rating, asset realization, giảm net debt; phần phụ thuộc terminal value. Catalyst: kết quả kinh doanh, hoàn thành dự án, pháp lý, M&A, thoái vốn, cổ tức, chính sách, tái cấu trúc, nâng hạng, thay đổi cung cầu. Time Horizon: trigger 1–3 tháng, catalyst 6–12 tháng, thesis 2–3 năm.

## Phần 17. Catalyst và Trigger

Catalyst: sự kiện có thể làm thị trường đổi định giá. Trigger: tín hiệu dữ liệu xác nhận thesis đang diễn ra. Milestone: bước tiến thực thi. Narrative: câu chuyện chưa có bằng chứng tài chính.

Catalyst Register: | Catalyst | Thời điểm | Xác suất | Tác động EPS | Tác động định giá | Đã phản ánh? |. Catalyst tốt: thời gian tương đối rõ, có xác suất, cơ chế tác động, lượng hóa được, chưa phản ánh đầy đủ vào giá.

## Phần 18. Rủi ro và Falsification

Mỗi rủi ro nối vào model: | Rủi ro | Biến bị tác động | Tác động P&L/BS/CF | Dấu hiệu sớm | Theo dõi | — ví dụ giá đầu vào tăng→unit cost→gross margin giảm→giá hàng hóa→theo dõi tuần; chậm pháp lý→timing→NPV giảm→quyết định pháp lý→theo dõi sự kiện.

Viết rõ “Thesis sẽ bị phủ định nếu ________”: công suất dưới ngưỡng hai quý liên tiếp; ASP giảm dù nguyên liệu ổn định; DSO tăng và CFO không cải thiện; dự án không đạt mốc pháp lý; incremental ROIC < WACC; net debt vượt ngưỡng an toàn.

Pre-mortem (khuyến nghị sai sau 12 tháng): bỏ sót yếu tố nào; giả định nào quá lạc quan; catalyst nào đã phản ánh; tài sản nào không thực hiện được; rủi ro quản trị nào chưa định giá.

## Phần 19. Khuyến nghị và hành động

Không chỉ dựa upside: expected return, downside, xác suất, thanh khoản, volatility, catalyst, time horizon, chất lượng doanh nghiệp và lợi nhuận, governance, rủi ro bảng cân đối. Cấu trúc kết luận: **Đánh giá doanh nghiệp → định giá → trigger → rủi ro → hành động** (ví dụ: chất lượng cao nhưng định giá chưa hấp dẫn; trung bình nhưng có catalyst ngắn hạn; tài sản tốt nhưng timing dài; tăng trưởng mạnh nhưng FCF yếu; hấp dẫn ở Base nhưng downside Bear lớn).

Vùng ra quyết định: tích lũy, giá trị hợp lý, mức rà soát thesis, stop thesis (không chỉ stop price), điều kiện nâng/hạ khuyến nghị.

## Phần 20. Monitoring Dashboard

Báo cáo không kết thúc ngày phát hành. Earnings Dashboard: | KPI | Actual | Base | Chênh lệch | Kết luận | (volume, ASP, gross margin, DSO, net debt). Thesis Tracker: luận điểm còn đúng; evidence mới hỗ trợ hay phủ định; catalyst đã xảy ra; giá đã phản ánh bao nhiêu; dự báo nâng/hạ; multiple phù hợp có đổi. Change Log: | Ngày | Biến thay đổi | Cũ | Mới | Lý do | Tác động TP |.

## Bảng biểu bắt buộc (19)

1. Sơ đồ cấu trúc doanh nghiệp. 2. Sơ đồ chuỗi giá trị. 3. Market supply-demand balance. 4. Benchmark đối thủ. 5. Revenue driver tree. 6. Margin bridge. 7. Driver–KPI–Proxy Map. 8. Historical financial summary. 9. Earnings quality. 10. Working capital. 11. Debt maturity. 12. Forecast bridge. 13. Base/Bull/Bear assumptions. 14. Valuation summary. 15. Reverse valuation. 16. Catalyst register. 17. Risk register. 18. Thesis falsification. 19. Earnings monitoring dashboard.

## Mẫu kết luận chuẩn institutional

```text
KẾT LUẬN NHANH

Chúng tôi đánh giá [doanh nghiệp] là doanh nghiệp [chất lượng cao/trung bình/thấp]
nhờ [lợi thế cốt lõi], nhưng chất lượng tăng trưởng hiện phụ thuộc chủ yếu vào
[driver chính].

Trong kịch bản cơ sở, doanh thu và lợi nhuận được dẫn dắt bởi [volume/ASP/margin],
trong khi [CAPEX/vốn lưu động/đòn bẩy] là yếu tố hạn chế khả năng chuyển đổi lợi
nhuận thành dòng tiền.

Giá trị hợp lý được xác định bằng [phương pháp], trong đó phần lớn upside đến từ
[tăng trưởng lợi nhuận/tái định giá/hiện thực hóa tài sản]. Catalyst trọng yếu là
[...], nhưng cần được xác nhận bởi [...] trước khi thesis được coi là hoàn thành.

Rủi ro lớn nhất là [...]. Thesis sẽ bị phủ định nếu [...].

Quan điểm đầu tư: [...]
```
