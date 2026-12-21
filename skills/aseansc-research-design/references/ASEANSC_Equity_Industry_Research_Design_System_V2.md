# ASEANSC RESEARCH — HỆ THỐNG THIẾT KẾ BÁO CÁO DOANH NGHIỆP VÀ NGÀNH

**Phiên bản:** 2.0 — TED × FiinResearch. **Nguồn học thiết kế:** `BCPT TED Q3.26 - V2.pdf` (37 trang, 16:9) và `Vietnam Plastic Packaging Market 2021 Preview.pdf` của FiinResearch (02/2021, 18 trang, 4:3). Nền TED, mở rộng trình bày ngành theo Fiin; khi xung đột, quy tắc tích hợp Fiin thắng. Chi tiết ở mục Detail Files cuối tài liệu.

**Ưu tiên khi xung đột:** quy tắc mới hơn trong `~/workspace/custom-skills/aseansc_research_design/SKILL.md` thắng tài liệu này khi người dùng nêu tên mẫu/báo cáo cụ thể — ví dụ mẫu "ASEANSC"/"ASEAN VIP" hạn chế badge, và chuẩn slide DHC (2026-12-19) không bảng dữ liệu, không badge, mỗi slide nội dung đúng 2 biểu đồ. Mặc định thẻ KPI/bảng dưới đây không phá các chuẩn đó.

**Không bao giờ:** bịa số liệu, nguồn, ảnh dự án, giá mục tiêu, kịch bản hay khuyến nghị; sao chép số liệu, luận điểm, logo, tài sản thương hiệu hay thông tin liên hệ của TED/FiinResearch sang báo cáo khác; tự sửa nội dung đã duyệt khi nhiệm vụ chỉ là thiết kế lại; tự viết/rút gọn điều khoản miễn trừ trách nhiệm (dùng đúng bản đã phê duyệt). Thiếu dữ liệu thì ghi `Chưa công bố`/`Không có dữ liệu`, không điền 0, không lấp khối bằng số giả. Số liệu Fiin 2021 không phải dữ liệu hiện hành.

## 0. Cách đọc

- **[GỐC]** quan sát/thông số trích trực tiếp từ PDF. **[SUY RA]** quy luật thị giác nhận diện, không phải thông số nguyên bản đã xác nhận. **[CHUẨN HÓA]** đề xuất tái tạo nhất quán, không khẳng định bản gốc áp dụng tuyệt đối.
- Số trang là số thứ tự trang PDF gốc, từ 1. Body TED phần lớn là ảnh raster: đo chính xác được khung trang, header/footer vector và màu của chúng, không xác định chính xác được font/cỡ/viền/tọa độ bên trong ảnh — các thông số đó là chuẩn hóa. Không có file PowerPoint/Figma hay bộ nhận diện chính thức của hai bên; tài liệu này là quy chuẩn Markdown, không phải template đã kết xuất, và không kiểm toán nội dung/định giá của hai báo cáo mẫu.

## 1. DNA thiết kế

[GỐC] Nghiên cứu chứng khoán tổ chức: nền trắng, xanh rừng đậm chủ đạo, vàng kim điểm nhấn, logo đen góc trên phải; infographic mật độ thông tin tương đối cao. Mỗi trang tự đọc hiểu được không cần người thuyết trình — khác slide sân khấu. Tiêu đề chương/tiểu mục cố định, nội dung chia khối rõ ràng; KPI lớn, số vàng/xanh, từ khóa đậm, nền xanh nhạt/vàng nhạt để nhấn; ảnh hạ tầng/dự án đúng ngành (bìa có phối cảnh đường chéo); đọc trái→phải, trên→dưới, khối dữ liệu chủ đạo lớn hơn khối giải thích. Giữ khoảng trắng có chủ đích, không kéo giãn lấp trang.

[SUY RA] Logic cốt lõi, không bắt buộc thành khối riêng từng bước:

```text
CHƯƠNG / TIỂU MỤC → NHẬN ĐỊNH CHÍNH → BẰNG CHỨNG (KPI/bảng/biểu đồ/sơ đồ)
→ CƠ CHẾ TÁC ĐỘNG → HÀM Ý ĐẦU TƯ / ĐIỀU KIỆN XÁC NHẬN (nếu cần)
```

Trang luận điểm phải giải thích nhân quả, không chỉ tập hợp dữ liệu tích cực.

**Bổ sung Fiin (dữ liệu làm trung tâm):** tiêu đề chủ đề → headline kết luận → tiêu đề hình đánh số → bằng chứng trực quan lớn → nguồn ngay dưới hình; ít thẻ bo góc/icon trang trí hơn TED. Chuẩn tích hợp: một headline khẳng định (giải thích ngắn chỉ khi cần), chọn đồ họa theo câu hỏi chứ không ép mọi trang thành dashboard, trình tự ngành→doanh nghiệp, hồ sơ doanh nghiệp cố định trường/kỳ/đơn vị để so sánh, luôn tách thực tế/ước tính/dự báo bằng cả nhãn lẫn hình thức, nguồn ở cấp hình/bảng, tăng diện tích dữ liệu thay vì thêm trang trí lấp chỗ trống.

**Chọn phong cách:** cơ chế/chuỗi giá trị/rủi ro/luận điểm nhiều tầng → L06/L09/L13; so sánh theo thời gian/phân khúc → L17/L19/L20; phân loại ngành/đối thủ → L16/L18 (luồng đầu vào–đầu ra thì L06); hồ sơ nhiều doanh nghiệp → L21 lặp cùng bố cục; tóm tắt điều hành/định giá → L02/L10–L12; giới thiệu tổ chức/đội ngũ/phạm vi → L22–L28 chỉ khi có mục đích thật, không đưa trang quảng bá vào luận điểm đầu tư.

## 2. Khung trang và lưới

[CHUẨN HÓA] Canvas **1920 × 1080 px** (16:9) hoặc PowerPoint 13,333 × 7,5 inch; mọi kích thước theo tỷ lệ, không áp trực tiếp point PDF (TED gốc 1440 × 810 pt) sang point PowerPoint. Không kéo giãn bố cục Fiin 4:3 sang 16:9: dựng lại bảng/biểu đồ/sơ đồ dạng chỉnh sửa được, đổi tỷ lệ cột chứ không bóp chữ.

| Vùng | Tọa độ 1920 × 1080 | Quy tắc |
|---|---|---|
| Header | y 0–106 | Tam giác trái, chương/tiểu mục, logo phải |
| Body an toàn | x 96–1824; y 125–1000 | Lề ngang 5%, đồng nhất |
| Footer | y 1014–1080 | Đường xanh, website trái, `ASEANSC RESEARCH \| số trang` phải |
| Tiêu đề nhận định | theo lưới body; y 132–220 | Ưu tiên 1–3 dòng, tối đa 4–5 |
| Khoảng cách khối | 16–24 px | Cùng hàng/cột căn thẳng |
| Bo góc / đệm nội bộ | 10–16 px / 12–20 px | Nhẹ, không viên thuốc; chữ không dính mép |
| Thanh tiêu đề khối | cao 36–48 px | Xanh đậm, icon + chữ trắng |

Bìa và điều khoản dùng master riêng (không footer chuẩn). Logo từ tài sản được phép, không vẽ lại bằng AI, giữ tỷ lệ/vùng an toàn.

Lưới 12 cột, gutter 20 px, chọn theo nhiệm vụ trang: 12 = bảng lớn/timeline/chuỗi giá trị/biểu đồ chủ đạo; 6+6 = so sánh/SWOT/cơ chế+bằng chứng; 7+5 hoặc 8+4 = biểu đồ chính + hàm ý; 3+6+3 = chỉ tiêu nhanh + biểu đồ chủ đạo + diễn giải; 4+4+4 = ba cụm ngang (rủi ro, cân đối, động lực); 3 hàng × 2 cột = mục lục; 2 hàng × 3 cột = 5 rủi ro + 1 hàm ý; dải KPI 4–7 ô, nhiều hơn thì kiểm tra cỡ chữ hoặc tách hai hàng. Một biểu đồ chính chiếm ~55–75% vùng nội dung; hai biểu đồ mỗi panel nửa chiều rộng [CHUẨN HÓA].

## 3. Màu

Trích chính xác từ vector TED: tiêu đề chương `#014012`, tiểu mục vàng `#A6832C`, đường chân trang/tam giác `#03430F`, đường đầu trang/nền điều khoản `#014012`, chữ chính `#000000`, footer `ASEANSC RESEARCH` `#7F7F7F`, chữ nghiêng diễn giải `#111C16`, nền `#FFFFFF`.

[CHUẨN HÓA] Infographic gốc biến thiên (thanh xanh quanh `#014110`/`#03421E`/`#014C21`, có gradient) nên dùng bộ thống nhất: thanh tiêu đề khối `#064622`; biểu đồ chính `#075225`, phụ `#39834B`, nhẹ `#80B94D`; vàng nhấn `#B68A0C`; nền xanh nhạt `#EAF4E7`, vàng nhạt `#FFF5D9`, trung tính `#F5F7F5`; viền `#D9E0DA`; âm/cảnh báo `#C62828` trên `#FDECEC`; trục/chú thích `#4D5550`.

Trắng là nền chủ đạo; xanh cho cấu trúc/dữ liệu chính; vàng dùng có chủ đích, không mặc định tốt/xấu, không tô mọi con số vàng; đỏ chỉ khi rủi ro/giá trị bất lợi. Nền xanh đậm thì chữ trắng; chữ vàng trên nền sáng kiểm tra tương phản; chuỗi biểu đồ phải có chú giải/nhãn, không chỉ phân biệt bằng màu. Không trộn bảng màu Fiin (xanh lam `#0069A7`, cyan, cam headline) vào nhận diện ASEANSC; xanh lam chỉ dùng làm màu phân loại phi ngữ nghĩa khi quá nhiều nhóm và người duyệt chấp thuận; không dùng xanh/đỏ cho phân khúc gây hiểu nhầm tăng/giảm.

## 4. Chữ

Arial xuyên suốt (không trộn Trebuchet/Arial Nova của Fiin; học vai trò phân cấp, không sao chép headline cam nghiêng dài). Chữ hẹp trong bảng: rút gọn nội dung trước khi đổi font/nén chữ. Trên canvas 1920 × 1080 [CHUẨN HÓA]: bìa 72–100 bold, tên doanh nghiệp bìa 38–52; H1 chương 32–36, H2 tiểu mục 24–28; lead nhận định 24–28; tiêu đề khối 22–26; KPI 34–48; body 20–24; bảng 17–21 (bảng Fiin-style 20–26); trục/nguồn/chú thích 15–18 (nguồn 16–20); footer 18–20. Headline phân tích kiểu Fiin: Arial Bold đen/xanh đậm 30–38, tiêu đề hình 24–28. Quá dày thì tách trang, không giảm dưới ngưỡng.

Tiêu đề chương/tiểu mục và nhiều thanh khối viết hoa như bản gốc; headline/lead là câu tiếng Việt có chủ ngữ, động từ, kết luận — không lặp tên tiểu mục. Căn trái văn bản dài, chỉ căn giữa câu ngắn/KPI. Đậm kết luận/từ khóa trọng yếu, không đậm cả đoạn. Giãn dòng 1,15–1,3; hạn chế nghiêng ngoài chú thích/câu kết ngắn; không thu hẹp ngang chữ bất thường; không viết hoa toàn bộ nội dung dài.

## 5. Thành phần tái sử dụng

TED C01–C17 (chi tiết + trang gốc ở file TED): C01 thanh tiêu đề khối, C02 thẻ KPI, C03 khung nhận định, C04 bảng dữ liệu, C05 dải hàm ý, C06 timeline, C07 sơ đồ hệ sinh thái, C08 sơ đồ cơ chế, C09 thẻ dự án/dịch vụ, C10 xếp hạng, C11 SWOT 2×2, C12 thẻ rủi ro, C13 thẻ kịch bản, C14 công thức định giá, C15 theo dõi kỳ tới, C16 thẻ mục lục, C17 khối nguồn. Fiin bổ sung F01–F12 (file Fiin): headline kết luận, tiêu đề hình đánh số, vùng dự báo, nhãn CAGR, cây phân loại, nhãn phân nhóm hàng, chú thích điểm ngoặt, panel biểu đồ song song, bảng hồ sơ đồng nhất, dải động lực bổ trợ, nguồn/phương pháp sát hình, trang chuyển chương.

Icon một họ thống nhất, ưu tiên SVG vector, đơn sắc theo ngữ nghĩa khối (tòa nhà, tiền xu, mục tiêu, khiên, biểu đồ, đường/cầu, phương tiện, checklist); 24–40 px trong card, 20–28 px trong thanh tiêu đề; không emoji ngẫu nhiên, icon nhiều màu, trộn 3D với nét mảnh. Ảnh đúng chủ đề ngành, crop cùng tỷ lệ trong một nhóm; ảnh minh họa tổng quan cho bìa/giới thiệu, ảnh dự án thực khi khẳng định dự án cụ thể, minh họa phải ghi rõ, không tạo ảnh giả tài liệu/công trình thực, không dùng ảnh thay bằng chứng, trang dữ liệu không dùng ảnh nền giảm đọc. Bìa có thể dùng đường chéo/dải vàng/họa tiết kỹ thuật. Giảm gradient.

## 6. Biểu đồ, bảng và dữ liệu tài chính

Chọn theo câu hỏi: tăng trưởng theo thời gian → cột đứng (xanh đậm, nhãn trên cột, trục từ 0); hai kỳ → cột nhóm + bảng, ghi chênh lệch cùng kỳ; doanh thu + lợi nhuận/biên → cột + đường, trục phụ ghi rõ đơn vị hai bên; đóng góp → thanh ngang xếp giảm dần; tỷ trọng → donut chỉ khi nhóm không trùng, mẫu số đầy đủ, tổng 100% (thiếu tổng thì bảng/thanh hoặc ghi phạm vi); vị thế đối thủ → ma trận/scatter có định nghĩa trục và căn cứ, định tính ghi rõ; cầu nối dòng tiền → waterfall kiểm tra phép cộng; P/E lịch sử → đường + tham chiếu (hiện tại, trung bình, ±1 độ lệch chuẩn, ngành; ghi kỳ/cách tính, màu tham chiếu nhất quán); phụ thuộc giả định → cột kịch bản/bảng độ nhạy tách khỏi thực tế, không hàm ý xác suất khi chưa có mô hình. Ngành cấu thành từ đâu → cây phân loại L16 (không Sankey khi không có luồng định lượng); quy mô + cơ cấu → cột chồng L17 (chỉ chuỗi cộng được, không cộng trùng); dẫn đầu phân khúc → L18/thanh thị phần (không suy từ cỡ logo); tăng trưởng có đi cùng lợi nhuận → hai đường L19; nguồn cầu lớn + nhanh → cột + marker CAGR L20 hoặc scatter quy mô–CAGR; so công ty cùng tiêu chí → hồ sơ L21 + benchmark.

Quy tắc dựng: mỗi biểu đồ một câu hỏi, bỏ khung/lưới/chú giải thừa, không 3D/bóng gây sai độ lớn, không tạo biểu đồ bằng AI sinh ảnh từ số liệu — dựng từ bảng nguồn, xuất SVG/vector, bảng/biểu đồ quan trọng giữ editable, không raster hóa toàn trang. Đơn vị ở tiêu đề/trục/góc; không trộn tỷ đồng/triệu đồng/đồng/cp trên một trục; không ép tương quan bằng thang đo/trục phụ tùy tiện. Số âm dấu trừ, đỏ khi hợp nghĩa; số dương không tự động là tin tốt (tăng nợ/chi phí). Lũy kế 9T/10T không so trực tiếp cả năm không cảnh báo. Lặp KPI chỉ khi chức năng mới (nhấn mạnh/so sánh/kiểm chứng).

Trạng thái dữ liệu phân biệt bằng nhãn + hình thức, không chỉ màu: thực tế `A` (hoặc không hậu tố nếu chú giải rõ)/màu đặc, ước tính `E` + phương pháp/nguồn + họa tiết nhẹ, dự phóng `F` + vùng nền nhạt + vạch ranh giới + nhãn `DỰ PHÓNG` + hatch/opacity giữ màu phân khúc, kế hoạch/mục tiêu ghi đúng là kế hoạch. Kiểm tra cả bản in xám. Kỳ: `2025A`, `2026F`, `9T/2026`, `30/09/2026`; không trộn ngày dữ liệu với ngày công bố. Số tiếng Việt: `1.234,5 tỷ đồng`, `24,8%`, `+1,2 điểm %`, `112.300 đồng/cp`, `6,9 lần` (hoặc `6,9x` thống nhất); thập phân nhất quán cùng chỉ tiêu, căn dấu thập phân. Tăng trưởng ghi so cùng kỳ hay kỳ trước; chênh lệch biên dùng điểm phần trăm. CAGR = (cuối/đầu)^(1/số năm) − 1, chỉ khi đầu/cuối dương, cùng phạm vi/định nghĩa, ghi kỳ áp dụng, tách CAGR lịch sử/dự báo; 2015→2019 là bốn khoảng năm. Thị phần chỉ tổng hợp khi mẫu số thống nhất, không trùng.

Phân biệt chặt: LNST hợp nhất ≠ LNST cổ đông mẹ (EPS dùng lợi nhuận cổ đông thường + số cổ phiếu của mô hình, không trộn hai loại trong một chuỗi không chú thích); hợp đồng ký mới ≠ backlog còn lại ≠ ứng trước khách hàng ≠ doanh thu nghiệm thu, không đổi tên cho tiện trình bày; số dư tiền ≠ tiền dùng tự do; dòng tiền được hỗ trợ bởi vốn lưu động bất thường phải giải thích. Bảng phẳng: nền trắng, header xanh chủ đạo, header cấp hai xanh nhạt chữ tương phản, viền ngang nhẹ bỏ viền dọc thừa, chỉ tiêu căn trái số căn phải, kỳ đầu cột, đơn vị ở tiêu đề/nhãn, hàng tổng rõ, tự hiểu độc lập không mất phạm vi/kỳ.

## 7. Kiến trúc báo cáo

**Doanh nghiệp (theo TED 37 trang):** bìa 1 → tóm tắt quyết định + triển vọng ngành 2–3 → mục lục 4 → I Tổng quan doanh nghiệp 5–10 → II Vị thế/mô hình 11–16 → III Tài chính 17–19 → IV Luận điểm đầu tư 20–26 → V Dự phóng/định giá/rủi ro 27–30 → VI Triển vọng ngành 31–36 → điều khoản 37. Trang 3/31 gốc gần trùng: giữ một executive summary.

**Ngành (theo Fiin, số trang tùy dữ liệu):** 0 Tóm tắt (ngành hấp dẫn ở đâu, điều kiện quyết định; L02/L03) → I Cấu trúc (L16 phân loại + L06 chuỗi giá trị, hai thứ riêng biệt) → II Quy mô/phân khúc (L17) → III Cạnh tranh (L18+L07) → IV Hiệu quả tài chính (L19+L08) → V Động lực/triển vọng (L20+L09/L14) → VI Hồ sơ doanh nghiệp (L21+L05/L07) → VII Hàm ý/rủi ro (L13/L09) → phụ lục phạm vi/định nghĩa/nguồn/giới hạn. Không bắt buộc giá mục tiêu/kịch bản cổ phiếu trong báo cáo ngành; có khuyến nghị + dữ liệu hợp lệ mới dùng L10–L12.

## 8. Layout L01–L28 (spec đầy đủ ở file chi tiết)

TED: **L01** bìa (trái tên báo cáo/doanh nghiệp/ticker/câu định vị không hứa lợi nhuận, phải ảnh ngành đường chéo) · **L02** tóm tắt đầu tư (khuyến nghị + thông tin cổ phiếu; luận điểm/rủi ro 3–5; dự phóng/định giá/kịch bản; hàm ý) · **L03** tổng quan ngành (3–4 động lực có điều kiện, rủi ro/KPI, phân hóa giữa doanh nghiệp) · **L04** mục lục 2×3, dải trang tự cập nhật · **L05** hồ sơ/cổ đông/hệ sinh thái · **L06** chuỗi giá trị (không biết quan hệ thực thì không vẽ mũi tên như sự thật) · **L07** vị thế/cạnh tranh (thước đo rõ, bảng chung kỳ/phạm vi, không gán hạng thiếu tiêu chí) · **L08** tài chính (lịch sử/cập nhật/bảng cân đối + donut) · **L09** luận điểm (nguyên nhân→biến hoạt động→tài chính→định giá→KPI xác nhận/bác bỏ; phức tạp dùng 2 trang) · **L10** dự phóng KQKD 3+5+4 từ mô hình đã tính · **L11** định giá lịch sử 3+6+3 (phân biệt P/E thực tế/dự phóng, chiết khấu ≠ cơ hội mua) · **L12** giá mục tiêu/kịch bản (`EPS × P/E`, cơ sở hệ số cạnh phép tính; không mặc định P/E/kịch bản) · **L13** rủi ro 3×2 (cơ chế/chỉ báo/mức tác động có nhãn chữ, không tự gán xác suất) · **L14** động lực ngành (cơ hội ngành ≠ hợp đồng/doanh thu doanh nghiệp) · **L15** liên hệ/điều khoản bản phê duyệt.

Fiin: **L16** cấu trúc ngành (cây cha–con, nhấn phạm vi, tránh cộng trùng; ≠ chuỗi giá trị) · **L17** quy mô/phân khúc/dự phóng (cột chồng, CAGR theo giai đoạn, định nghĩa + phương pháp dưới hình) · **L18** cạnh tranh phân khúc (CRn/thị phần chỉ khi cùng mẫu số/kỳ; uy tín ≠ thị phần; M&A tách sở hữu/hoàn tất/dự kiến) · **L19** biểu đồ đôi 6:6 tăng trưởng | biên (ghi cách tổng hợp/mẫu, điểm ngoặt không che đường) · **L20** động lực ngành tiêu thụ cuối (doanh số ngành tiêu thụ ≠ doanh thu nhà cung ứng) · **L21** hồ sơ doanh nghiệp 6:6 bốn vùng, cùng trường/đơn vị/kỳ, thiếu ghi chưa công bố · **L22** chuyển chương 5:7 dùng tiết chế · **L23** tổ chức/pháp lý · **L24** dịch vụ/hệ sinh thái chức năng (≠ sở hữu) · **L25** đội ngũ (chỉ ảnh/tiểu sử xác minh) · **L26** ma trận sản phẩm–đối tượng–ứng dụng · **L27** phạm vi nghiên cứu · **L28** đối tác/khách hàng + kết trang (không lấy logo/khách hàng Fiin làm của ASEANSC; ưu tiên L15).

## 9. Biên tập, nguồn, tích hợp

Một trang một luận điểm trung tâm: chương/tiểu mục định danh, lead/headline cho kết quả phân tích; kết luận trước, số liệu ngay sau, cơ chế, hàm ý; mỗi khối một chức năng, không viết lại cùng nhận định ba lần; kết luận cuối trang chỉ khi đổi quyết định/tổng hợp bằng chứng, headline đủ rồi thì không lặp, hàm ý chỉ khi có nội dung mới. Ưu tiên bảng khi cần so chính xác, biểu đồ khi cần xu hướng, sơ đồ khi cần cơ chế; không trang trí số liệu bằng infographic nếu bảng đơn giản rõ hơn. Tiếng Việt tự nhiên, thuật ngữ/mã/đơn vị/kỳ/tên doanh nghiệp nhất quán; giải thích tiếng Anh lần đầu, giữ mã/chỉ số chuyên ngành khi cần (backlog, free float, re-rate, Bear/Base/Bull giữ hoặc Việt hóa nhất quán, không đổi nghĩa).

Phân biệt dữ kiện công bố, ước tính, dự phóng, giả định mô hình, hàm ý phân tích. Nguồn sát từng hình/bảng, không chỉ cuối báo cáo: `Nguồn: [tổ chức/tài liệu], [kỳ/ngày công bố]; [đơn vị nghiên cứu] tính toán.` Nhiều nguồn thì chỉ rõ tương ứng; ghi ngày chốt, phạm vi, mẫu số, phương pháp tự tính; ảnh ghi nguồn/quyền khi cần. Hình/bảng đánh số theo chương (`Hình 2.1`) hoặc xuyên suốt — một phương án cả báo cáo; không đếm thẻ KPI là hình nếu không dẫn chiếu. Header/footer/nhận diện ASEANSC là mặc định cả với L16–L28; chuyển chương là ngoại lệ có chủ đích. Không lấy tiêu đề tiếng Anh/số lịch sử của nguồn mẫu điền tự động vào báo cáo mới; dịch thuật ngữ theo nội dung, giữ tên riêng chính thức.

## 10. Quy trình và kiểm soát chất lượng

Quy trình: (1) khóa phạm vi/đối tượng/ngày dữ liệu/nguồn/mục tiêu/phương pháp; (2) dựng câu chuyện tóm tắt→doanh nghiệp→mô hình/vị thế→tài chính→luận điểm→dự phóng/định giá/rủi ro→ngành; (3) danh sách trang: chương/tiểu mục/thông điệp/dữ liệu nguồn/layout/biểu đồ/hàm ý; (4) master + token + lưới/font/màu/icon/bảng thống nhất, biểu đồ từ dữ liệu nguồn; (5) dàn theo L01–L28, tách trang nếu chữ nhỏ, không cắt nội dung trọng yếu ép vào mẫu; (6) kiểm toán chéo số/nhãn/đơn vị/thời gian/nguồn/dự phóng/công thức/tổng, mâu thuẫn giải quyết với người phụ trách nội dung không tự sửa âm thầm; (7) render kích thước thực, đọc tổng quan + zoom bảng/nhãn trục/chú thích, sửa dấu tiếng Việt/cắt chữ/tràn/logo/căn chỉnh; (8) khóa mục lục/số trang, lưu editable + xuất PDF/PNG theo yêu cầu. Giao AI khác thì dùng prompt tích hợp trong file đo/cấu hình/prompt (Detail Files).

**Lỗi chặn xuất bản** (điểm cao không bỏ qua): số/nguồn/ảnh tự tạo; sai chính tả/dấu, cắt/đè/mất glyph/tràn khung; nhầm đơn vị/kỳ/chỉ tiêu/doanh nghiệp/thực tế-dự phóng; giá mục tiêu/EPS/hệ số/tiềm năng tính sai; biểu đồ/bảng lệch nguồn, cơ cấu/cầu nối không kiểm được, sai mẫu số; biến hợp đồng ký mới thành backlog hay ứng trước thành doanh thu; nguồn/ngày tham chiếu/giới hạn mô hình không rõ; logo/điều khoản/liên hệ sai bản phê duyệt; mục lục/số trang lệch bản cuối; đổi nội dung trái yêu cầu thiết kế lại; sao chép thương hiệu/số liệu mẫu thành số mới; kéo giãn 4:3 thành 16:9.

Kiểm tra thiết kế: 16:9 nền trắng master nhất quán giữa mẫu TED/Fiin; xanh/vàng đúng vai trò, đỏ có lý do, đủ tương phản; font/phân cấp rõ, đọc được toàn màn hình; căn lưới, khoảng cách/bo góc/thanh tiêu đề đồng bộ; không khối rỗng/trang trí thừa/khoảng trắng thiếu chủ đích; lead ≠ kết luận lặp; ảnh đúng ngành crop nhất quán logo không biến dạng; cây phân loại ≠ chuỗi giá trị; quy mô/cơ cấu/thị phần/CAGR có định nghĩa/mẫu số/giai đoạn/đơn vị/nguồn; hai panel đồng bộ kỳ; chú thích điểm ngoặt không che đồ thị/không biến suy luận thành dữ kiện; hồ sơ doanh nghiệp cùng trường/kỳ; logo/xếp hạng/danh mục khách hàng không đồng nhất thị phần/sở hữu/sức mạnh cạnh tranh; số trong headline khớp bảng/biểu đồ; không giữ trang quảng bá/chuyển chương chỉ để tăng độ dài. Thang nội bộ đề xuất [CHUẨN HÓA]: chính xác dữ liệu/nguồn/phép tính 30, logic/hàm ý 20, thương hiệu/phân cấp 15, bố cục/lưới/khoảng trắng 15, đọc/biểu đồ-bảng 15, hoàn thiện 5 = 100; chỉ xuất bản ≥90 và không còn lỗi chặn; không tuyên bố đạt điểm khi chưa kiểm tra.

## Detail Files

- `~/workspace/custom-skills/aseansc_research_design/references/design-system-v2-ted-components-layouts.md` — thành phần C01–C17 đầy đủ, bản đồ thiết kế đủ 37 trang TED, spec layout L01–L15. Mở khi dựng từng trang theo mẫu TED hoặc tra trang gốc.
- `~/workspace/custom-skills/aseansc_research_design/references/design-system-v2-fiin-layouts.md` — kiểm toán đo Fiin (khung/font/màu gốc), spec layout L16–L28, thành phần F01–F12, bản đồ đủ 18 trang Fiin. Mở khi làm báo cáo ngành/hồ sơ chuẩn hóa hoặc cần thông số gốc Fiin.
- `~/workspace/custom-skills/aseansc_research_design/references/design-system-v2-measurements-config-prompts.md` — tọa độ/font đo gốc TED, YAML cấu hình, prompt tích hợp chính (prompt TED cũ chỉ để tham khảo), phạm vi kiểm toán. Mở khi lập trình dựng slide hoặc giao prompt cho AI khác.
