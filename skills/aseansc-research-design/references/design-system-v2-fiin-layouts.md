# Design System V2 — Chi tiết FiinResearch: kiểm toán đo, layout L16–L28, bản đồ 18 trang

Kiểm toán đo, spec L16–L28, thành phần F01–F12 và bản đồ 18 trang của FiinResearch preview 02/2021. Mở bằng `muse.read` khi làm báo cáo ngành/hồ sơ chuẩn hóa hoặc cần thông số gốc Fiin. Không sao chép thương hiệu/số liệu Fiin vào ấn phẩm ASEANSC; quy chuẩn chung ở `ASEANSC_Equity_Industry_Research_Design_System_V2.md` cùng thư mục.

## Kiểm toán đo nguồn FiinResearch

[GỐC] Toàn bộ 18 trang có MediaBox hiển thị **720 × 540 pt, tỷ lệ 4:3**. Khác PDF TED 1440 × 810 pt, nguồn Fiin có nhiều chữ, bảng và hình dạng vector có thể trích xuất trực tiếp. Thông số dưới đây đo từ PDF, không phải thông số nhận diện chính thức của FiinGroup.

### Khung trang phân tích (trang 3–9)

| Thành phần | Quan sát/đo từ PDF | Áp dụng vào V2 (chuẩn hóa 16:9) |
|---|---|---|
| Lề trái | x khoảng 36–39 pt (5–5,4% chiều rộng) | x = 96 px trên 1920 px |
| Tên báo cáo | trang 3: x 39,1; y 18,7–30,1 pt | Dùng header ASEANSC, không thêm dòng tên báo cáo trùng |
| Tên mục | trang 3: x 39,1; y 30,7–44,4 pt | Giữ cấp chương/tiểu mục ASEANSC |
| Đường kẻ ngang | Một đường xanh mảnh dưới header | Giữ đường xanh của ASEANSC |
| Headline | trang 3: x 36; y 56,8–94,3 pt; trang 4 dài ba dòng đến y 113,5 | x 96; y 125; ưu tiên 1–2 dòng; tăng vùng headline nếu cần |
| Tiêu đề hình | trang 3: x 36,7; y 103,7–115,1 pt | Đặt ngay trước biểu đồ, không dùng như headline trùng lặp |
| Nguồn | trang 3: x 36,7; y 485,9–495,1 pt | Nằm ngay dưới từng hình/bảng, trước footer |
| Số trang | trang 3: x 678,7; y 509,8–521,8 pt | Giữ footer ASEANSC |
| Logo | FiinResearch dưới trái; một số trang hồ sơ thêm logo doanh nghiệp trên phải | Logo ASEANSC trên phải; logo doanh nghiệp trong vùng body nếu cần |

Không kéo giãn ảnh 4:3 sang 16:9. Dựng lại bảng, biểu đồ và sơ đồ bằng thành phần có thể chỉnh sửa; thay đổi tỷ lệ phân bổ cột chứ không bóp chữ.

### Typography đo trực tiếp

| Vai trò | Font/cỡ gốc | Màu gốc | Trang kiểm chứng |
|---|---|---|---|
| Tên báo cáo | Trebuchet MS, 10 pt | #0069A7 | 3–9 |
| Tiêu đề mục | Trebuchet MS Bold, 12 pt | #0069A7 | 3–9 |
| Headline phân tích | Trebuchet Bold Italic, 16 pt | #F79646 | 3–9 |
| Tiêu đề hình | Trebuchet MS Bold, 10 pt | #000000 | 3–7 |
| Văn bản phân tích | Trebuchet MS, thường 9–11 pt | #000000 / #002060 / #0070C0 | 3–9 |
| Thanh tiêu đề hồ sơ | Trebuchet MS Bold, khoảng 9,5–10,3 pt | #FFFFFF | 8–9 |
| Nguồn | Trebuchet MS Italic, khoảng 7,6–8,1 pt | #7F7F7F | 3–7 |
| Tiêu đề hồ sơ tổ chức | Arial Nova Light, 18 pt; phần sau có chữ nghiêng | #0069A7 / #F68B31 | 11–17 |
| Headline hồ sơ tổ chức | Arial Nova Light Italic, 14 pt | #F68B31 / #ED7D31 | 11–17 |
| Số trang | Calibri, 12 pt | #898989 | 3–9, 11–17 |

[CHUẨN HÓA] Áp dụng Arial và cỡ chữ ASEANSC ở tài liệu chính mục 4; chỉ học vai trò phân cấp của Fiin.

### Màu trích xuất từ chữ và hình vector

| Màu nguồn Fiin | Vai trò quan sát | Màu triển khai mặc định ASEANSC |
|---|---|---|
| #0069A7 | Header xanh lam đậm | #014012 |
| #00B0F0 | Thanh tiêu đề, nhóm dữ liệu xanh cyan | #064622 |
| #92D050 | Nhóm dữ liệu thứ hai, header bảng | #79B85B (đề xuất) |
| #FFC000 | Nhóm dữ liệu vàng, bullet, điểm nhấn | #B68A0C (đề xuất) |
| #F79646 / #F68B31 | Headline cam | Đen hoặc xanh đậm; vàng kim nhấn từ khóa |
| #7030A0 | Khung chú thích vùng biến động trang 6 | Màu vàng kim hoặc xám đậm, có nhãn |
| #002060 | Văn bản xanh đậm trang hồ sơ | #000000 / #374151 |
| #F2F2F2 | Nền khối hồ sơ | #F5F7F5 |
| #7F7F7F | Chú thích nguồn | #666666 |

Không trộn bảng màu Fiin vào nhận diện ASEANSC mặc định. Có thể dùng xanh lam như màu phân loại phi ngữ nghĩa khi số nhóm lớn hơn khả năng phân biệt của bảng màu chính, nếu người duyệt chấp thuận. Không dùng xanh/đỏ cho phân khúc một cách ngẫu nhiên nếu có thể gây hiểu nhầm tăng/giảm.


## Layout L16–L28

[CHUẨN HÓA] Tất cả mẫu thiết kế lại trên master 16:9 của tài liệu chính mục 2. Tỷ lệ cột là đề xuất; nội dung quyết định bởi dữ liệu thực.

### L16 — Bản đồ cấu trúc ngành (Fiin trang 3)

**Khi dùng:** Phân loại thị trường theo sản phẩm, công nghệ, vật liệu hoặc phân khúc khách hàng. Không đánh đồng cây phân loại với chuỗi giá trị.

- Lưới 12 cột: ngành gốc 2 cột | nhóm chính 3 cột | nhóm con 3 cột | mô tả/bằng chứng 4 cột. Các nhánh khác nhau có thể bỏ tầng nhóm con.
- Gốc nguồn dùng dải xanh lá dọc; nhánh dùng khối cyan; nhóm con dùng vàng và khung tím để làm nổi bật phạm vi báo cáo. Bản ASEANSC đổi màu theo token tài liệu chính mục 3, ưu tiên nhãn ngang để dễ đọc tiếng Việt.
- Mỗi nút có tên, định nghĩa ngắn; nếu có nguồn thì thêm số doanh nghiệp, sản phẩm/khách hàng điển hình.
- Đường nối phải thể hiện quan hệ cha–con, không hàm ý luồng vật chất. Tô nhấn phạm vi phân tích, giảm độ nổi của phần ngoài phạm vi.
- Nếu phân khúc có giao thoa, ghi rõ quy tắc phân loại và tránh cộng trùng.

```text
HEADLINE: Thị trường được phân thành ...; phân khúc ... là trọng tâm
[NGÀNH] ── [NHÓM 1] ── [NHÓM CON A] ── [Đặc điểm / số liệu]
        │            └─ [NHÓM CON B] ── [Đặc điểm / số liệu]
        ├─ [NHÓM 2] ─────────────────── [Đặc điểm]
        └─ [NHÓM 3] ─────────────────── [Đặc điểm]
Nguồn: ... | Phạm vi: ... | Kỳ dữ liệu: ...
```

### L17 — Quy mô, phân khúc và vùng dự phóng (Fiin trang 4)

**Khi dùng:** Tổng quy mô thị trường được cấu thành bởi các nhóm cộng được; cần mô tả đồng thời lịch sử và tương lai.

- Dành 10–12 cột cho biểu đồ cột chồng; nếu cần hàm ý thêm một cột bên phải 3/12 và giảm biểu đồ còn 9/12.
- Trục X là năm, trục Y có đơn vị ngay trên đồ thị. Nhóm giữ màu cố định qua mọi năm; chú giải đặt gần biểu đồ.
- Cột lịch sử tô đặc; vùng dự báo có nền xanh/xám rất nhạt, nhãn DỰ PHÓNG, vạch dọc tại ranh giới; cột ước tính/dự báo dùng hatch hoặc độ trong suốt khác, nhưng giữ màu phân khúc.
- Ghi CAGR tại giai đoạn áp dụng, không đặt đè lên nhãn cột. Chỉ tính từ điểm đầu/cuối cùng định nghĩa. Tách CAGR lịch sử và dự báo nếu cả hai tồn tại.
- Đặt chú thích định nghĩa quy mô (ví dụ nội địa + xuất khẩu), phương pháp và nguồn phía dưới. Không giả lập cột khi nguồn thiếu giá trị.
- Nếu hai chuỗi không cộng được, dùng hai panel thay vì cột chồng.

### L18 — Bản đồ cạnh tranh theo phân khúc (Fiin trang 5)

**Khi dùng:** Mô tả doanh nghiệp dẫn đầu, sở hữu nội/ngoại, mức tập trung và khác biệt giữa các nhóm sản phẩm.

- Dùng bảng phẳng phân cấp: 2 cột nhóm lớn | 3 cột phân khúc | 7 cột diễn giải và tên doanh nghiệp. Dùng đường kẻ mảnh, tránh các card lồng nhau.
- Mỗi hàng có kết luận về cấu trúc cạnh tranh; số liệu CRn, thị phần, số doanh nghiệp chỉ thêm khi có cùng mẫu số và kỳ đo.
- Logo trong nguồn là bằng chứng nhận diện tên, không phải tỷ trọng. Khi tái tạo, dùng tên doanh nghiệp hoặc mã chứng khoán; logo thật chỉ khi được phép, kích thước hiển thị tương đương.
- Nêu rõ thị trường phân mảnh theo số doanh nghiệp có thể vẫn tập trung theo doanh thu. Không đánh đồng xếp hạng uy tín với thị phần.
- Nếu phân tích M&A, tách sở hữu, thương vụ hoàn tất và thương vụ dự kiến.

### L19 — Hiệu quả tài chính ngành: biểu đồ đôi (Fiin trang 6)

**Khi dùng:** Kiểm tra tăng trưởng doanh thu và chất lượng sinh lời cùng kỳ.

- Hai panel 6:6, chung trục thời gian; trái: tăng trưởng doanh thu (ngành và nhóm); phải: biên gộp, biên EBIT, biên ròng.
- Mỗi panel có tên, đơn vị, legend riêng, trục Y rõ. Có thể dùng nét liền cho ngành tổng hợp và nét đứt cho phân khúc; giữ màu nhất quán với L17.
- Khoanh vùng biến động bằng khung mảnh hoặc vùng tô nhạt; đặt chú thích nguyên nhân cạnh điểm ngoặt, không che đường dữ liệu.
- Ghi cách tổng hợp (gia quyền doanh thu hoặc trung vị hoặc bình quân doanh nghiệp), cỡ mẫu, phạm vi hợp nhất; không tự suy đoán phương pháp nếu nguồn không nêu.
- Nhận định phải phân biệt biến động doanh thu và biên lợi nhuận; dự báo về giá nguyên liệu không được trình bày như sự kiện đã xảy ra.

### L20 — Động lực tăng trưởng theo ngành tiêu thụ cuối (Fiin trang 7)

**Khi dùng:** Xác định phân khúc khách hàng vừa lớn vừa tăng trưởng nhanh và truyền dẫn nhu cầu sang ngành mục tiêu.

- Nguồn trình bày cột doanh số và điểm CAGR trên trục phụ, chia hai nhóm thực phẩm/đồ uống; dải giải thích phía dưới bổ sung động lực khác.
- V2: 2 panel 6:6 với trục giá trị cùng thang nếu so sánh tuyệt đối; trục CAGR độc lập có nhãn %. Ưu tiên biểu đồ phân tán quy mô–CAGR nếu mục tiêu là xếp nhóm cơ hội.
- Màu phân nhóm khác nhau; điểm CAGR dùng marker riêng, có nhãn khi đủ khoảng trống. Không nối marker giữa các danh mục rời rạc.
- Dải dưới dùng 2–3 khối giải thích: nhu cầu cuối → sản lượng/giá đầu ra → doanh thu ngành mục tiêu → điều kiện chuyển hóa.
- Ghi rõ doanh số ngành tiêu thụ không đồng nghĩa doanh thu của doanh nghiệp cung ứng; không quy đổi thành tăng trưởng lợi nhuận nếu thiếu hệ số truyền dẫn.

### L21 — Hồ sơ doanh nghiệp chuẩn hóa (Fiin trang 8–9)

**Khi dùng:** So sánh nhiều doanh nghiệp niêm yết và chưa niêm yết theo mẫu thống nhất, mỗi doanh nghiệp một trang.

- Header nhận định về vị thế, kỳ và thước đo (doanh thu/thị phần/công suất); logo doanh nghiệp tùy chọn trong body.
- Lưới 6:6, bốn vùng: trái trên hồ sơ; phải trên mảng kinh doanh/sản phẩm; trái dưới sở hữu và quản trị; phải dưới tài chính.
- Giữ đúng thứ tự, cùng đơn vị và kỳ qua các doanh nghiệp. Vùng có ít dữ liệu vẫn giữ vị trí; ghi rõ chưa công bố, không bịa số liệu để lấp bảng.
- Bảng tài chính tối thiểu (nếu có): doanh thu thuần, lợi nhuận gộp, EBIT, LNST, tài sản, nợ phải trả, vốn chủ. Bổ sung biên/ROE/đòn bẩy nếu có căn cứ. LNST hợp nhất không thay cho LNST cổ đông mẹ.
- Bảng sản phẩm có cột tên và mô tả; sở hữu có cổ đông và tỷ lệ; quản trị có chức danh và thông tin liên quan. Chỉ sử dụng thông tin đã xác minh.

```text
[HEADLINE VỊ THẾ CÔNG TY + KỲ + THƯỚC ĐO]
┌──────────────────────────┬──────────────────────────┐
│ HỒ SƠ DOANH NGHIỆP       │ MẢNG KINH DOANH/SẢN PHẨM  │
│ Pháp nhân, lịch sử, vị thế│ Bảng mảng | mô tả        │
├──────────────────────────┼──────────────────────────┤
│ SỞ HỮU / QUẢN TRỊ        │ CHỈ TIÊU TÀI CHÍNH       │
│ Cổ đông | tỷ lệ          │ Chỉ tiêu | N-2 | N-1 | N │
└──────────────────────────┴──────────────────────────┘
Nguồn: ... | Kỳ: ... | Đơn vị: ...
```

### L22 — Trang chuyển chương có ảnh toàn chiều cao (Fiin trang 10, 14)

Dùng riêng cho báo cáo dài có nhiều phần. Bố cục 5:7: trái tên chương và 3–4 mục chính; phải ảnh liên quan chủ đề, phủ lớp màu thương hiệu. Nguồn dùng nền xanh lam và ảnh tòa nhà. V2 dùng xanh rừng, đường nhấn vàng; chữ trắng tương phản tốt. Không tạo trang chuyển chương nếu chỉ làm loãng nội dung.

### L23 — Tổng quan tổ chức và hồ sơ pháp lý (Fiin trang 11)

Lưới 6:6, trái mốc phát triển/năng lực; phải bảng thông tin pháp lý, sở hữu, kiểm toán, nhân sự, địa bàn. Căn nhãn và giá trị theo cột. Phù hợp với trang giới thiệu tổ chức hoặc doanh nghiệp; không dùng thông tin quảng bá như bằng chứng định giá.

### L24 — Danh mục dịch vụ và hệ sinh thái chức năng (Fiin trang 12)

Trung tâm là tổ chức; bốn nhóm chức năng bố trí 2×2; danh sách dịch vụ liên quan ở bốn phía. Nguồn dùng cụm cánh bo tròn, khung nét đứt và màu cam nhấn nhóm nghiên cứu. V2 giản lược thành bốn khối phẳng và nhấn đúng phạm vi báo cáo. Không thể hiện quan hệ sở hữu nếu sơ đồ chỉ mô tả chức năng.

### L25 — Hồ sơ đội ngũ theo lưới (Fiin trang 13)

Tách HĐQT và ban điều hành theo hàng; ảnh chân dung có tỷ lệ thống nhất, tên/chức vụ đậm, mô tả kinh nghiệm ngắn. Nguồn có 3 cột HĐQT và 4 cột điều hành. V2 ưu tiên 3–4 cột tùy số người, chỉ dùng ảnh có căn cứ. Không tự suy luận năng lực từ ảnh hay thêm tiểu sử chưa xác minh.

### L26 — Ma trận sản phẩm, đối tượng và ứng dụng (Fiin trang 15)

Bảng 4 cột: sản phẩm/dịch vụ | mô tả | đối tượng | ứng dụng. Nguồn ghép vùng đối tượng và ứng dụng dùng chung nhiều dòng. V2 chỉ gộp ô nếu phạm vi dùng chung thực sự; ưu tiên bảng chữ và icon nhỏ, không dùng mockup nếu không giúp hiểu sản phẩm.

### L27 — Phạm vi nghiên cứu và năng lực thực thi (Fiin trang 16)

Lưới 6:6: một bên phân nhóm ngành/lĩnh vực theo danh mục; bên kia minh họa sản phẩm và năng lực nghiên cứu theo yêu cầu. Phù hợp phụ lục giới thiệu phạm vi nghiên cứu. Có thể chuyển thành ma trận ngành × phạm vi dữ liệu/kỳ cập nhật nếu có dữ liệu, nhưng đây là nâng cấp đề xuất, không phải mẫu gốc.

### L28 — Danh mục đối tác/khách hàng và kết trang (Fiin trang 17–18)

Biến thể A: bảng ngang theo nhóm thị trường/loại khách hàng, logo hoặc tên trên nền trắng, đường kẻ phân nhóm. Biến thể B: trang kết nền ảnh thành phố phủ xanh, thông tin liên hệ bố trí hai cột, chữ trắng. V2 ưu tiên L15 cho khuyến cáo bắt buộc; nếu dùng biến thể B, phải giữ thông tin chính thức ASEANSC và đủ tương phản. Không lấy logo/khách hàng của FiinResearch làm tài sản hay tuyên bố quan hệ của ASEANSC.


## Thành phần F01–F12

| Mã | Thành phần | Quy cách triển khai | Trang nguồn |
|---|---|---|---|
| F01 | Headline có kết luận | Một mệnh đề chính; không lặp tên tiểu mục; nêu hướng và lý do nếu có | 3–9 |
| F02 | Tiêu đề hình đánh số | Hình X. Tên dữ liệu/kết quả cần hiểu; không trùng headline | 3–7 |
| F03 | Vùng dự báo | Nền nhạt, ranh giới dọc, nhãn dự phóng, hatch/opacity | 4 |
| F04 | Nhãn CAGR theo giai đoạn | Phần trăm kèm kỳ; vị trí cạnh chuỗi, tránh che cột | 4, 7 |
| F05 | Cây phân loại | Nút cấp cha/con và đường nối; highlight phạm vi | 3 |
| F06 | Nhãn phân nhóm hàng | Thanh hoặc ô màu phân cấp, nhãn đọc ngang trong V2 | 5 |
| F07 | Chú thích điểm ngoặt | Khung mảnh, chú thích ngắn ngay cạnh vùng thay đổi | 6 |
| F08 | Panel biểu đồ song song | Cùng chiều cao, trục thời gian đồng bộ, legend rõ | 6–7 |
| F09 | Bảng hồ sơ đồng nhất | Cùng trường, kỳ, đơn vị, thứ tự giữa công ty | 8–9 |
| F10 | Dải động lực bổ trợ | Nền nhẹ, số liệu/diễn giải bổ sung không lặp đồ thị | 7 |
| F11 | Nguồn và phương pháp sát hình | Nguồn, kỳ, phạm vi/mẫu số/ước tính khi cần | 3–7 |
| F12 | Trang chuyển chương | Ảnh chủ đề và khối tiêu đề; phân cấp rõ, dùng tiết chế | 10, 14 |


## Bản đồ thiết kế 18 trang FiinResearch

| Trang PDF | Chức năng gốc | Điểm thiết kế học được | Mẫu V2 |
|---:|---|---|---|
| 1 | Bìa preview | Logo trên trái, tên và ngày, ảnh sản phẩm lớn, mảng chéo dưới | L01 |
| 2 | Mục lục | Bảng số thứ tự/chủ đề/trang tối giản | L04 biến thể bảng phẳng |
| 3 | Cấu trúc ngành | Cây phân cấp, khoanh phạm vi bao bì nhựa, mô tả nhánh | L16 |
| 4 | Quy mô và phân khúc | Cột chồng, CAGR, vùng forecast và chú thích định nghĩa | L17 |
| 5 | Cạnh tranh | Ma trận nhóm lớn–phân khúc–đối thủ, logo và mức tập trung | L18 |
| 6 | Hiệu quả tài chính | Hai biểu đồ đường tăng trưởng/biên, khung chú giải điểm ngoặt | L19 |
| 7 | Động lực | Hai cụm cột doanh số + marker CAGR, dải bổ trợ phía dưới | L20 |
| 8 | Hồ sơ Batico | Lưới hai cột, bốn vùng hồ sơ–sản phẩm–sở hữu–tài chính | L21 |
| 9 | Hồ sơ Srithai | Cùng mẫu trang 8, điều chỉnh chiều cao theo nội dung | L21 |
| 10 | Chuyển phần FiinGroup | Ảnh kiến trúc phủ xanh, tên chương, danh sách mục | L22 |
| 11 | Hồ sơ tổ chức | Mô tả bên trái, bảng pháp lý và năng lực bên phải | L23 |
| 12 | Danh mục dịch vụ | Sơ đồ bốn chức năng quanh trung tâm, danh sách sản phẩm | L24 |
| 13 | Quản trị/điều hành | Lưới chân dung, nhóm HĐQT và điều hành riêng | L25 |
| 14 | Chuyển phần nghiên cứu | Lặp master trang 10 | L22 |
| 15 | Tổng quan dịch vụ | Ma trận sản phẩm–mô tả–khách hàng–ứng dụng | L26 |
| 16 | Phạm vi nghiên cứu | Hai nửa danh mục ngành và năng lực dịch vụ | L27 |
| 17 | Danh mục khách hàng | Các hàng nhóm thị trường, logo cân bằng | L28-A |
| 18 | Liên hệ | Nền ảnh đô thị phủ xanh, danh bạ hai cột | L28-B / L15 |

**Lưu ý phạm vi:** Tài liệu là bản preview năm 2021. Không suy diễn cấu trúc hoặc nội dung các trang của bản trả phí chưa được cung cấp. Trang 11 kiểm tra bố cục và chữ từ PDF; không dựa vào nhận dạng danh tính trong ảnh.

