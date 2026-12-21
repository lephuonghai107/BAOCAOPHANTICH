# Design System V2 — Đo gốc, cấu hình YAML, prompt và phạm vi kiểm toán

Tọa độ/font đo gốc TED, YAML cấu hình, prompt giao AI khác và phạm vi kiểm toán. Mở bằng `muse.read` khi lập trình dựng slide hoặc giao prompt. Prompt tích hợp cuối file là prompt chính cho báo cáo mới; prompt TED cũ chỉ để tham khảo.

## Đo gốc TED

### Khung trang đo trực tiếp

[GỐC] Tất cả 37 trang có khung PDF **1440 × 810 đơn vị point, tỷ lệ 16:9**. Đây là kích thước tọa độ PDF, không phải độ phân giải ảnh xuất. Các thông số dưới đây lấy từ trang 2 và 5, sử dụng gốc tọa độ ở góc trên trái.

| Thành phần | Tọa độ/kích thước gốc (pt) | Tỷ lệ khung trang |
|---|---|---|
| Trang | 1440 × 810 | 100% × 100% |
| Dấu tam giác đầu trang | x 30,9–55,2; y 10,1–64,1 | x 2,1–3,8%; y 1,3–7,9% |
| Tiêu đề chương (trang có hai dòng) | x 74,5; y 14,7–42,6 | x 5,2%; y 1,8–5,3% |
| Tiêu đề tiểu mục | x 74,5 trước khoảng thụt; y 44,3–66,6 | y 5,5–8,2% |
| Tiêu đề một dòng (trang 2) | x 74,5; y 23,7–51,6 | y 2,9–6,4% |
| Khung ảnh logo góc trên phải | x 1209,4–1440; y −5,2–73,9 | x 84–100%; chiều cao khung 9,8% |
| Đường phân cách đầu trang | y 79,36; dày 1,5 | y 9,8% |
| Đường phân cách chân trang | y 760,6–763,5; dày 2,88 | y 93,9–94,3% |
| Website chân trang | x 34,9; y 778,6–794,3 | x 2,4%; y 96,1–98,1% |
| ASEANSC RESEARCH \| | x 1206,9; y 779,9–795,6 | x 83,8%; y 96,3–98,2% |
| Số trang | x 1389,8; y 780,3–796,0 (trang một chữ số) | gần mép phải 3% |

Lưu ý: khung ảnh logo có vùng đệm trong ảnh và tọa độ vượt mép trên; không phải kích thước của phần logo thực sự nhìn thấy. Khi dựng lại, căn logo theo phần hiển thị, không cố ý tạo ảnh bị cắt.


### Font và cỡ chữ xác minh từ PDF

| Vai trò | Font gốc | Cỡ PDF (pt) | Quy đổi gần đúng PowerPoint 13,333 inch (pt) |
|---|---|---:|---:|
| Tiêu đề chương | Arial Bold | 24,96 | 16,6 |
| Tiêu đề tiểu mục | Arial Bold | 20,04 | 13,4 |
| Đoạn nhận định | Arial Regular/Bold/Italic | 18 | 12 |
| Tóm tắt ngành (trang 3, 31) | Arial Regular/Bold | 16 | 10,7 |
| Footer | Arial Regular/Bold | ~14,04 | 9,4 |
| Điều khoản sử dụng | Arial Bold / Regular | 24 / 18 | 16 / 12 |

Phép quy đổi dựa trên tỷ lệ chiều rộng khung PPT 960 pt / PDF 1440 pt = 2/3. Đây là quy đổi hình học, không xác nhận file PowerPoint gốc dùng các cỡ trên. Một số đoạn văn bản vector có thể nằm dưới infographic raster. Chữ bên trong infographic có dáng khá hẹp và đậm, nhưng không xác định được họ font từ ảnh; không khẳng định đó là Arial Narrow.


## Cấu hình YAML nền (TED)

[CHUẨN HÓA] YAML dưới đây có thể chuyển thành cấu hình Python/JavaScript, dùng cho hệ thống dựng slide, HTML, PDF hoặc dashboard tĩnh. Đơn vị kích thước là px trên canvas 1920×1080, không phải point PDF.

```yaml
style_id: aseansc_equity_research_ted_v1
canvas:
  width: 1920
  height: 1080
  aspect_ratio: '16:9'
  background: '#FFFFFF'
brand:
  title: '#014012'
  subtitle: '#A6832C'
  rule_top: '#014012'
  rule_bottom: '#03430F'
  logo_position: top_right
  triangle_marker: true
palette:
  panel_header: '#064622'
  chart_primary: '#075225'
  chart_secondary: '#39834B'
  chart_tertiary: '#80B94D'
  accent_gold: '#B68A0C'
  positive_surface: '#EAF4E7'
  warning_surface: '#FFF5D9'
  neutral_surface: '#F5F7F5'
  border: '#D9E0DA'
  negative: '#C62828'
  negative_surface: '#FDECEC'
  text: '#000000'
  secondary_text: '#4D5550'
  footer_text: '#7F7F7F'
layout:
  header_height: 106
  footer_top: 1014
  body_bounds: [96, 125, 1824, 1000]
  grid_columns: 12
  gutter: 20
  card_radius: 12
  card_padding: 16
  panel_header_height: 42
  card_border_width: 1
  shadows: none
  footer:
    left: website
    right: 'ASEANSC RESEARCH | page_number'
    show_on_cover: false
    show_on_disclaimer: false
font:
  family: Arial
  cover_title: 84
  cover_company: 44
  chapter: 34
  subchapter: 27
  lead: 26
  panel_title: 24
  kpi: 42
  body: 22
  table: 19
  note: 16
  footer: 19
  line_height: 1.2
charts:
  prefer_vector: true
  use_source_data: true
  show_units: true
  show_period: true
  separate_actual_forecast: true
  bar_baseline_zero: true
  show_source: true
  allow_3d: false
  allow_invented_data: false
quality:
  min_score: 90
  block_on_data_error: true
  block_on_text_overflow: true
  block_on_missing_required_source: true
```


## Prompt TED cũ (đã thay bằng prompt tích hợp cuối file)

Chỉ tham khảo khi làm thuần mẫu TED; báo cáo mới dùng prompt tích hợp. Đính kèm dữ liệu, bản nội dung đã duyệt và file nhận diện nếu có.

```text
Bạn là chuyên gia thiết kế ấn phẩm nghiên cứu cổ phiếu theo phong cách
ASEANSC Research, sử dụng hệ thống thiết kế trong tài liệu này làm chuẩn.

MỤC TIÊU
- Tạo một báo cáo nghiên cứu chuyên nghiệp, tỷ lệ 16:9, nền trắng,
  xanh đậm và vàng kim; đọc được độc lập như một báo cáo, không chỉ là
  slide thuyết trình.
- Chuyển nội dung thành bảng, biểu đồ, sơ đồ, thẻ KPI và khối phân tích
  có chức năng rõ ràng. Mỗi trang chỉ có một thông điệp trung tâm.

THIẾT KẾ
- Dùng master tiêu đề chương/tiểu mục, logo góc phải, đường phân cách
  xanh, website và số trang. Bìa và điều khoản có master riêng.
- Dùng Arial, bảng màu và lưới 12 cột đã quy định; căn lề đồng nhất.
- Thanh tiêu đề khối xanh đậm, chữ trắng, icon đúng ngữ nghĩa; card
  nền trắng/xám nhạt, viền nhẹ, bo góc vừa phải.
- Số quan trọng lớn và nổi bật; hạn chế vàng và đỏ nếu không có ý nghĩa.
- Chọn layout theo loại nội dung từ L01–L15, không ép tất cả các trang
  vào một bố cục. Ưu tiên biểu đồ vector và bảng editable.

BIÊN TẬP
- Tiêu đề nhận định phải cho biết kết luận; bằng chứng đặt liền sau.
- Trình bày theo luận điểm → số liệu → cơ chế → hàm ý → điều kiện
  theo dõi, nếu phù hợp với chức năng trang.
- Viết tiếng Việt tự nhiên, thống nhất thuật ngữ, đơn vị và kỳ dữ liệu.
- Không tự thay đổi nội dung đã duyệt khi nhiệm vụ là thiết kế lại.
- Không tự thêm số liệu, nguồn, giá mục tiêu, kịch bản hoặc khuyến nghị.
- Phân biệt dữ kiện, dự phóng, giả định, ước tính và hàm ý phân tích.
- Dùng hình ảnh đúng ngành; không lấy ảnh minh họa giả làm bằng chứng.

THỰC HIỆN
1. Lập bảng thiết kế từng trang gồm số trang, chương/tiểu mục,
   thông điệp, dữ liệu nguồn, mẫu bố cục, biểu đồ và hàm ý nếu cần.
2. Tạo bảng và biểu đồ từ dữ liệu nguồn; trình bày các trang theo master.
3. Kiểm tra từng trang ở kích thước thực, rà soát lỗi chính tả, màu,
   khoảng cách, tràn chữ, số liệu và nguồn.
4. Đối chiếu mục lục với số trang; kiểm tra theo checklist tài liệu chính mục 10.
5. Xuất đúng định dạng được yêu cầu, kèm file editable nếu thích hợp.

Không được sao chép dữ liệu TED sang doanh nghiệp khác. Khi dữ liệu
không đủ, ghi rõ thiếu dữ liệu hoặc bỏ khối không có căn cứ. Đảm bảo
nhất quán thị giác nhưng không sao chép các điểm yếu của bản tham chiếu.
```


## Phạm vi xác minh TED

- Đã mở đúng file PDF tham chiếu, xác minh 37 trang, kích thước 1440 × 810 pt, kiểm tra hình ảnh trang và toàn bộ bố cục dưới dạng contact sheet giữ tỷ lệ 16:9.
- Đã kiểm tra thành phần vector, vị trí và font của header/footer; lấy mẫu màu ở nhiều ảnh nội dung. Các thông số exact chỉ áp dụng cho phần đo được; token, lưới, cỡ card, font trong infographic và tiêu chuẩn nghiệm thu được ghi là đề xuất chuẩn hóa.
- Không có file PowerPoint/Figma gốc, bộ nhận diện chính thức hoặc nguồn font infographic. Tài liệu này không khẳng định có thể khôi phục từng layer, font, mã màu hoặc tài sản hình ảnh nguyên bản.
- Đây là hướng dẫn thiết kế bằng Markdown, không phải template PPTX hoặc ảnh kết xuất. Số liệu, giá mục tiêu và luận điểm đầu tư TED không được sao chép làm dữ liệu mẫu cho báo cáo khác.
## Cấu hình và prompt tích hợp

### YAML bổ sung

Phần mở rộng của YAML nền ở trên; không thay thế toàn bộ cấu hình gốc.

```yaml
version: '2.0'
brand: ASEANSC Research
references:
  - file: 'BCPT TED Q3.26 - V2.pdf'
    pages: 37
    ratio: '16:9'
    role: brand_and_equity_research
  - file: 'Vietnam Plastic Packaging Market 2021 Preview.pdf'
    pages: 18
    ratio: '4:3'
    role: industry_research_and_data_layout
canvas:
  width: 1920
  height: 1080
  grid_columns: 12
  preserve_aspect_ratio: true
  allow_stretch_reference: false
style:
  primary_master: TED
  font_family: Arial
  data_first_layouts: [L16, L17, L18, L19, L20, L21]
  corporate_appendix_layouts: [L22, L23, L24, L25, L26, L27, L28]
  allow_reference_brand_assets: false
figures:
  number_figures: true
  number_tables: true
  source_position: directly_below
  show_units: true
  show_period: true
  forecast:
    label: 'DỰ PHÓNG'
    divider: true
    region_tint: true
    distinguish_estimate: true
    preserve_series_color: true
  missing_data: 'Chưa công bố / Không có dữ liệu'
  editable_preferred: true
profiles:
  fixed_sections: [company_profile, business_products, ownership_management, financials]
  consistent_period_and_units: true
  separate_parent_and_consolidated_profit: true
quality:
  minimum_score: 90
  block_on_mislabeled_forecast: true
  block_on_wrong_denominator: true
  block_on_missing_required_source: true
  block_on_data_error: true
  block_on_overflow: true
```

### Prompt tích hợp chính cho báo cáo mới

```text
Hãy thiết kế báo cáo theo ASEANSC Equity & Industry Research Design System V2.0.
Đọc tài liệu chính và các file chi tiết trong mục Detail Files của nó.

GIỮ NHẬN DIỆN ASEANSC
- Canvas 16:9, nền trắng, xanh rừng, vàng kim, Arial; header/footer theo TED.
- Không sao chép nhận diện FiinResearch. Chỉ học cấu trúc trình bày và format dữ liệu.
- Không kéo giãn bố cục 4:3. Dựng lại thành phần theo lưới 12 cột.

CHỌN MẪU THEO NỘI DUNG
- Báo cáo doanh nghiệp: L01–L15; bổ sung L16–L21 khi cần dữ liệu ngành/đối chiếu.
- Báo cáo ngành: cấu trúc → quy mô/phân khúc → cạnh tranh → tài chính → động lực → hồ sơ doanh nghiệp → hàm ý/rủi ro.
- Cây phân loại L16; cột chồng và forecast L17; bản đồ cạnh tranh L18;
  biểu đồ tài chính đôi L19; nguồn cầu theo phân khúc L20; hồ sơ chuẩn hóa L21.
- Trang chuyển chương và phụ lục L22–L28 chỉ dùng nếu có vai trò rõ ràng.

KỶ LUẬT TRÌNH BÀY
- Mỗi trang một kết luận trung tâm. Tên chương/tiểu mục không lặp headline.
- Ưu tiên biểu đồ/bảng lớn, đọc được; dùng card/ảnh/icon khi thực sự hữu ích.
- Ghi nguồn, đơn vị, kỳ và phạm vi sát từng hình/bảng. Phân biệt thực tế,
  ước tính, dự phóng và kế hoạch bằng nhãn và hình thức trực quan.
- Không bịa số liệu, không suy ra thị phần từ logo, không thay số liệu thiếu bằng 0.
- Không tự sửa nội dung đã duyệt. Không bắt buộc kết luận cuối trang nếu trùng headline.
- Hồ sơ nhiều doanh nghiệp phải dùng cùng bộ trường, đơn vị và kỳ so sánh.
- Không dùng dữ liệu lịch sử của hai tài liệu mẫu làm dữ liệu cho báo cáo mới.

QUY TRÌNH
1. Lập bảng số trang, chủ đề, headline, nguồn, layout, hình/bảng và hàm ý (nếu có).
2. Chọn bố cục phù hợp dữ liệu, dựng biểu đồ và bảng chỉnh sửa được.
3. Kiểm tra số liệu, mẫu số, kỳ, chính tả, tràn chữ, nguồn và mục lục.
4. Đánh giá checklist tài liệu chính mục 10; ngưỡng thiết kế đề xuất tối thiểu 90/100;
   không có lỗi chặn xuất bản.
5. Xuất đúng định dạng được yêu cầu; không tuyên bố đạt điểm nếu chưa kiểm tra.
```


## Phạm vi kiểm toán

- Tổng phạm vi tham chiếu: 55 trang thuộc hai PDF mẫu (TED 37, FiinResearch 18); layout L01–L28, thành phần bổ sung F01–F12. Fiin kiểm tra trực tiếp bằng PyMuPDF (tỷ lệ trang, text span, font, màu vector); thông số nguyên bản chỉ nêu khi xác minh được, kích thước 16:9/màu ánh xạ/tiêu chuẩn dàn trang là đề xuất thích nghi.
- Không có file PowerPoint/Figma hay bộ nhận diện chính thức của hai bên; không xác nhận mọi layer, bảng màu thương hiệu hoặc cỡ chữ nội bộ từ ảnh raster TED.
- Không kiểm toán nội dung, định giá hay dự báo thị trường trong hai báo cáo mẫu; mục tiêu là học thiết kế, bố cục và kỷ luật trình bày. Các file Markdown này là quy chuẩn, không phải template đồ họa đã kết xuất hay báo cáo cập nhật thị trường.
