# Thiết kế ASEANSC Research — Institutional Brokerage Infographic

Skill riêng của người dùng, đóng gói từ Design System V2 + master prompts của họ
(bản sao trong `references/`) và các bài học phản hồi thực tế. Dùng cho mọi yêu
cầu thiết kế/trình bày lại trang báo cáo, trang bìa, mục lục, phụ lục, slide
ASEANSC Research. Đọc `references/ASEANSC_Equity_Industry_Research_Design_System_V2.md`
khi cần thông số chi tiết; file này là bản vận hành rút gọn + gu của người dùng.

## Gu thẩm mỹ đã học từ người dùng (ưu tiên cao nhất)

1. **Ruột báo cáo = infographic dày đặc, thật wow.** Không tối giản. Panel thanh
   xanh, icon nét trắng, KPI khổ lớn, biểu đồ/donut/gauge/timeline, dải hàm ý.
   Bản tối giản từng bị từ chối.
2. **Trang bổ sung phải đồng nhất với trang hiện tại.** Giữ nguyên page master
   (header/footer/lề/font) của báo cáo gốc; phần thân mới được phép wow. Trang
   chèn không được trông như tài liệu khác.
3. **Trang bìa = ít chữ, hình to.** Ảnh ngành full-bleed, chỉ logo + tên doanh
   nghiệp + mã + một câu luận điểm. Không footer, không text góc trên phải,
   logo trắng trong suốt hòa vào ảnh. Chú ý dấu câu cuối câu luận điểm theo
   đúng yêu cầu người dùng.
4. **Mục lục = lưới thẻ chương 2×3** (L04/C16): số La Mã, icon, mô tả, khoảng
   trang màu vàng; không ảnh nền.
5. Cấu trúc báo cáo logic: doanh nghiệp → vị thế/chuỗi giá trị → triển vọng
   ngành → cạnh tranh → tài chính → định giá & khuyến nghị cuối cùng.
6. Không bịa số liệu, giả định mô hình, analyst hay công bố xung đột lợi ích.
   Thiếu input nội bộ thì ghi rõ "bổ sung theo quy định nội bộ", không tự chế.
7. Giữ nguyên file gốc của người dùng; xuất bản mới với hậu tố phiên bản.

## Page master (canvas 2560×1440, tỷ lệ 16:9; PDF 1440×810pt)

- Dấu tam giác xanh `#03430F` góc trái trên; tiêu đề chương Arial/Liberation
  Sans Bold ~42px màu `#014012`; tiểu mục Bold ~29px màu vàng `#A6832C`;
  logo ASEAN Securities góc phải; đường phân cách đầu trang y≈141.
- Lề body x=128 (5%), vùng nội dung y 164–1330, gutter 24–32px, bo góc 20–28px.
- Footer: đường xanh y≈1352; trái `www.aseansc.com.vn | Nguồn: ASEANSC Research
  tính toán`; phải `ASEANSC RESEARCH | <số trang>` (brand xám `#7F7F7F`).
- Trang bìa và trang khuyến cáo dùng master riêng.

## Design tokens

| Token | HEX | Vai trò |
|---|---|---|
| brand.title | `#014012` | Tiêu đề chương, cấu trúc |
| panel.header | `#064622` | Thanh tiêu đề khối |
| chart.green | `#075225` | Chuỗi dữ liệu chính |
| chart.medium | `#39834B` | Chuỗi phụ |
| chart.light / lime | `#80B94D` | Động lực phụ, vùng tích lũy |
| brand.gold | `#A6832C` | Tiểu mục, khoảng trang |
| accent.gold | `#D4AF37`/`#BC9C22` | KPI nổi bật trên nền tối, kịch bản tích cực |
| surface.green | `#EAF4E7` | Kết luận tích cực |
| surface.gold | `#FFF5D9` | Điểm mấu chốt, dải hàm ý |
| border | `#D9E0DA` | Viền card |
| negative | `#C62828` | Số âm, rủi ro cao, vùng không mua |
| deep gradient | `#022E10 → #075225` | Hero/panel nhấn nền tối, chữ trắng |

Quy tắc: trắng làm nền chủ đạo; xanh cho cấu trúc; vàng dùng có chủ đích,
không mặc định vàng = tốt/xấu; đỏ chỉ cho rủi ro/giá trị bất lợi; không tô mọi
con số màu vàng; kịch bản phải có nhãn chữ, không chỉ phân biệt bằng màu.

## Typography (canvas 2560×1440)

Arial (thay bằng Liberation Sans khi render bằng PIL, đủ dấu tiếng Việt).
H1 42 Bold; H2/tiểu mục 29 Bold; lead/nhận định 27–30; panel title 30 Bold
trắng; KPI 56–104 Bold; body 26–28; chú thích/nguồn 22–24; footer 22–25.
Căn trái văn bản dài; chỉ căn giữa KPI/câu ngắn. In đậm kết luận và từ khóa,
không in đậm cả đoạn. Giãn dòng 1,15–1,3.

## Thư viện layout wow (đã kiểm chứng với người dùng)

- **Hero khuyến nghị:** dải gradient xanh đậm bo góc; trái: nhãn kỳ hạn +
  khuyến nghị khổ 72 + câu luận điểm + chip hành động (vùng mua / không mua);
  giữa: giá trị cơ sở khổ ~104 vàng gold + phương pháp + chip upside; phải:
  đồng hồ thang giá (gauge) 3 vùng màu + kim giá hiện tại + nhãn mốc.
- **Thẻ luận điểm 3 cột:** thanh tiêu đề xanh + icon; KPI khổ 56; đơn vị vàng;
  ghi chú 2 dòng; thanh tiến độ lime/gold ở chân thẻ.
- **Timeline chất xúc tác:** đường ngang, nút tròn đánh số, mốc thời gian vàng
  phía trên, tiêu đề + ghi chú phía dưới.
- **Đối lập dự báo:** cột lớn hai kỳ có nhãn giá trị + chip % thay đổi
  (xanh nhạt cho tăng, đỏ nhạt cho giảm); panel donut nền tối cho tỷ lệ
  CFO/CAPEX hoặc cơ cấu, số % khổ lớn ở tâm.
- **Cầu nối yếu tố:** chuỗi 5 vòng tròn icon nối bằng dấu ›, tên yếu tố + cơ chế.
- **Cột kịch bản định giá:** 3 cột như skyline (tiêu cực lime nhạt, cơ sở xanh
  đậm, tích cực gold), giá trị khổ 52 trên đỉnh, chip giá hiện tại/upside.
- **Thẻ quy tắc hành động:** 3 thẻ xếp chồng theo vùng giá, màu xanh/vàng/đỏ
  nhạt, giá khổ 42 trái, hành động phải, ghi chú dưới.
- **Độ nhạy:** hai số khổ 72 nối bằng mũi tên + chip %; đoạn giải thích cơ chế.
- **Ma trận rủi ro 3×2:** thẻ viền trái màu theo mức độ, icon trong vòng tròn
  xanh nhạt, tên rủi ro, tác động màu cảnh báo, chỉ báo theo dõi, thang đo
  5 nấc + điểm x/5. Mức độ luôn có nhãn chữ/số kèm màu.
- **Thang khuyến nghị chevron:** 4 mũi tên nối nhau xanh đậm → lime → gold →
  đỏ; ghi rõ nấc hiện tại của cổ phiếu và điều kiện.
- **Dải hàm ý cuối trang:** gradient xanh đậm, câu kết luận nghiêng trắng căn
  giữa — hoặc dải vàng nhạt chữ xanh nghiêng khi cần đồng nhất tuyệt đối với
  trang gốc. Mỗi trang một câu hàm ý đầu tư duy nhất, sắc.
- **Panel công bố/nguồn:** nền tối hoặc xanh nhạt, bullet chấm gold, ghi nguồn
  + ngày chốt dữ liệu + lưu ý ảnh minh họa.

## Mạch biên tập (Editorial v2.0)

Kết luận → dữ liệu/bằng chứng → cơ chế nhân quả → hàm ý đầu tư. Tách dữ kiện,
kế hoạch doanh nghiệp, dự phóng và giả định; dự phóng ghi F và phân biệt bằng
nhãn/màu. Số âm dùng dấu trừ + đỏ khi hợp nghĩa. Mỗi biểu đồ có nguồn/ngày chốt.
Tiêu đề panel là kết luận ngắn có động từ, không phải nhãn máy móc
("Insight", "Hàm ý" đứng một mình bị cấm).

## Quy trình thực hiện

1. Đọc báo cáo gốc: trích số liệu đã kiểm chứng, cấu trúc trang, page master
   thực tế (render trang mẫu để đối chiếu), không suy đoán số.
2. Chọn layout theo nhiệm vụ trang (bảng thư viện trên); một trang một thông điệp.
3. Render bằng PIL ở 2560×1440 (script mẫu: `scripts/example_wow_pages.py` —
   chứa helpers base/panel/icon/gauge/donut/gradient/card đã dùng thật).
   Font Liberation Sans tại `/usr/share/fonts/truetype/liberation/`.
4. Tự kiểm tra bằng contact sheet: chồng chữ, tràn lề, nhãn biểu đồ, dấu tiếng
   Việt, tương phản. Sửa trước khi giao.
5. Ghép vào PDF bằng pypdf (1440×810pt), giữ metadata + bookmark theo chương;
   xuất PNG từng trang + PDF báo cáo bản mới; không ghi đè file gốc.
6. Giao kèm mô tả ngắn từng trang và nêu rõ input còn thiếu cho production
   (analyst, giả định mô hình, bội số peer, dữ liệu giao dịch) nếu liên quan.

## Checklist nghiệm thu

- [ ] Đồng nhất page master với trang hiện tại; số trang/footer đúng
- [ ] Một thông điệp chính mỗi trang; KPI lớn nhất là số quan trọng nhất
- [ ] Mọi số khớp nguồn; kỳ/đơn vị/ngày chốt ghi rõ; dự phóng có F
- [ ] Không chồng chữ, không tràn, đọc được ở khổ thu nhỏ
- [ ] Màu đúng token; đỏ/vàng có nhãn chữ kèm; tương phản đạt
- [ ] Dấu tiếng Việt đầy đủ; thuật ngữ nhất quán (Giao Long 3, LNST, CFO, CAPEX)
- [ ] Ảnh minh họa ghi rõ là minh họa, không giả danh cơ sở doanh nghiệp
- [ ] File gốc nguyên vẹn; bản mới có hậu tố phiên bản, metadata, bookmark

## Mẫu chuẩn TED & ngành Thủy tinh (học 18/12/2026)

Chi tiết trong `references/BAI_HOC_TED_VA_NGANH_THUY_TINH.md`; file gốc BCPT TED
và toàn bộ khung phân tích của người dùng nằm trong `references/`.

- **Cấu trúc báo cáo doanh nghiệp chuẩn (TED, 41 trang):** bìa ảnh chéo → tóm
  tắt dashboard 2 trang (khuyến nghị, luận điểm, rủi ro, dự phóng, định giá,
  3 kịch bản) → mục lục → I. Tổng quan (giới thiệu/cổ đông/hệ sinh thái/chuỗi
  giá trị) → II. Vị thế & mô hình kinh doanh (thị trường, dự án tiêu biểu,
  cạnh tranh, mảng kinh doanh, SWOT) → III. Tài chính → IV. Luận điểm đầu tư
  (mỗi luận điểm một trang, tiêu đề là kết luận) → V. Dự phóng, định giá &
  rủi ro → VI. Triển vọng ngành → liên hệ & khuyến cáo.
- **Cấu trúc báo cáo ngành chuẩn (Thủy tinh):** phân khúc → thế giới → Việt Nam
  (cân đối cung–cầu) → chuỗi giá trị → động lực cung–cầu → cạnh tranh/doanh
  nghiệp → triển vọng → rủi ro → hàm ý; không tính trùng quy mô giữa các công
  đoạn; không dùng một tốc độ tăng trưởng cho mọi phân khúc.
- **Trình bày kiểu TED:** mở trang bằng bullet nhận định cụm dẫn đậm; panel
  thanh xanh icon; biểu đồ nhãn giá trị trực tiếp; dải Insights xanh đậm giữa
  trang; thẻ KPI + dòng thời gian ở trang giới thiệu; định giá hiển thị công
  thức EPS × P/E = giá mục tiêu kèm bảng Bear/Base/Bull; mục lục danh sách
  2 cột cho báo cáo dài, thẻ 2×3 cho báo cáo ngắn.
- **Khung phân tích:** IERC (Snapshot → Question → Generator/Critic/Optimizer
  → Five Quality Gates), Fact–View–Assumption, Driver–KPI–Proxy cho panel
  theo dõi, cầu nối catalyst → giả định → định giá.

## Học tiếp từ phản hồi

Sau mỗi vòng giao bản, ghi bài học mới (đạt / sửa điểm nào / không lặp lại)
vào mục "Gu thẩm mỹ" của file này và bộ nhớ. Ví dụ mẫu tốt/xấu người dùng gửi
thêm thì lưu vào `references/examples/` kèm ghi chú vì sao đạt/chưa đạt.

## Mẫu infographic chuẩn của người dùng (học 18/12/2026)

Người dùng xác nhận: "infographic là kiểu này" — mẫu chuỗi giá trị DHC tại
`references/examples/infographic_chuoi_gia_tri_DHC_mau.png`. Khi người dùng nói
"infographic", mặc định là kiểu này, không phải dashboard biểu đồ phẳng:

- **Minh họa 3D isometric** cho mọi đối tượng: nhà máy, cuộn giấy, thùng carton,
  nguyên liệu, tiền xu — bán thực, đổ bóng mềm, trên nền trắng/kem.
- **Luồng chevron ngang** ở đỉnh: ĐẦU VÀO → SẢN XUẤT → SẢN PHẨM → ĐẦU RA,
  thanh xanh đậm bo tròn, icon trắng, mũi tên vàng gold giữa các chặng.
- **Nhãn dọc bên trái** cho từng mảng/chuỗi (thanh xanh đậm, icon + tên mảng
  chữ trắng khổ lớn), mỗi hàng là một chuỗi hoàn chỉnh đọc trái → phải.
- Mỗi nút trong chuỗi: hình minh họa lớn + chip tên xanh + chip số liệu kem/
  vàng bên dưới; mũi tên vàng nối các nút; nhánh rẽ dùng đường nối + chip %.
- **Cột giải thích bên phải** (~28% chiều rộng): hộp câu hỏi xanh đậm với dấu
  ? vàng, các panel trắng viền xanh nhạt, chip % xanh, bảng nhỏ có tick xanh/
  vàng, bullet nguyên nhân.
- **Dải tổng kết chân trang:** nhãn xanh đậm trái + chỉ tiêu so sánh + chip
  vàng khổ lớn.
- Màu: xanh ASEAN đậm, vàng gold, kem `#FFF8E1`, nâu carton tự nhiên của hình
  minh họa; chữ đen đậm, số liệu trong chip màu.
- Mật độ cao nhưng đọc bằng hình trước, chữ sau; mỗi con số gắn với một hình
  hoặc chip, không để số trôi trong đoạn văn.

Cách dựng: sinh minh họa 3D isometric bằng image model (nền trắng, không chữ)
rồi ghép chữ/chip bằng PIL để số liệu và tiếng Việt chính xác tuyệt đối; hoặc
sinh toàn trang kèm ảnh mẫu làm tham chiếu phong cách và kiểm tra kỹ từng chữ.

## Tiết chế badge, tập trung ý chính (học 18/12/2026)

Giữ nguyên kiểu infographic 3D isometric ở trên, nhưng **bớt badge/chip**,
chỉ giữ các ý chính, không bôi ra quá nhiều chi tiết phụ. Mỗi trang tối đa
3–4 nút hình chính, mỗi nút một chip số liệu duy nhất; cột phải tối đa 2–3 ý;
không thêm đoạn văn dài thay thế infographic (bản text-trên/đồ-thị-dưới đã bị
người dùng yêu cầu trả lại như cũ). Insight lồng tự nhiên, không ghi nhãn
"Insights".

Bổ sung 18/12/2026: bỏ badge nhỏ, trình bày gần với báo cáo phân tích chuyên
sâu institutional brokerage hơn — page master chuẩn (tam giác, tiêu đề chương,
tiểu mục vàng, logo, footer), 2 bullet nhận định ngắn cụm dẫn đậm, một hình
minh họa 3D chính ở giữa với nhãn chữ plain (không chip/badge), một đồ thị/
thang đo sạch ở dưới.

## Mẫu chuẩn đã duyệt + độ sâu nội dung (học 18/12/2026)

Người dùng duyệt tổng thể trình bày institutional ở trên ("về trình bày tổng
thể thì ok, lưu mẫu này lại") — mẫu lưu tại
`references/examples/institutional_sau/`. Nhưng độ sâu nội dung chưa đạt:
thay bullet ngắn bằng **đoạn văn phân tích chuyên sâu** — mỗi đoạn mở bằng câu
kết luận đậm, tiếp theo là bằng chứng số liệu cụ thể, cơ chế nhân quả, rồi
hàm ý đầu tư lồng tự nhiên trong văn; tuyệt đối không ghi nhãn "Insights",
không sáo rỗng, không khẳng định không có cơ sở. Hình/đồ thị ở dưới chỉ bổ
trợ cho đoạn văn, không thay thế lập luận.
Bổ sung: mỗi trang phải có đồ thị hợp lý chứng minh cho đoạn văn; hình minh
họa căn trong khung riêng, nhãn/chữ không bao giờ đè lên hình hay chồng nhau —
kiểm tra contact sheet trước khi giao. Khi sửa một vùng trên slide có sẵn:
**xoá sạch toàn bộ phần cũ trong vùng đó trước, rồi mới gán phần mới** —
không bao giờ vẽ đè lên chữ/hình cũ để lại vệt sót; phần mới **căn thẳng
lề trái** với cột nội dung gốc của trang (người dùng nhắc lại 21/12/2026
sau lỗi slide 05 mục lục và slide 54 ảnh đè ảnh cũ). **Không dùng dải
chevron/badge luồng đỏ dưới phụ đề** trên slide danh mục và slide kịch bản
(người dùng yêu cầu bỏ 21/12/2026); nội dung dịch lên lấp khoảng trống,
phân tích vẫn justify, ảnh không đè chữ. Hình minh họa luôn giữ nguyên tỷ lệ
khung hình gốc bằng cách cắt phủ khung (cover-crop), tuyệt đối không kéo giãn
làm méo hình (người dùng nhắc 21/12/2026 ở mẫu slide 63 ngành điện).

## Chuẩn Premium 4K (học 18/12/2026)

- Canvas đích 3840×2160 (16:9), nền trắng, xanh đậm `#014012`, vàng kim `#C5A028`, xanh nhạt/xám trung tính; gradient xanh–vàng có kiểm soát.
- Tiêu đề là kết luận nghiên cứu. Khoảng 25–35% diện tích phía trên cho đoạn văn phân tích căn đều hai lề; 55–65% phía dưới cho infographic/hình/biểu đồ/bảng; còn lại header/footer/nguồn.
- Đoạn phân tích: luận điểm → bằng chứng định lượng → cơ chế tác động → hàm ý; in đậm số/cụm quan trọng; không lặp toàn bộ số trong biểu đồ; không sáo rỗng.
- Infographic theo dòng chảy nhân quả/cơ chế tạo giá trị, kết nối trực quan thay vì khung rời rạc; dùng chuỗi giá trị, waterfall, timeline, ma trận, dòng tiền, cấu trúc chi phí, độ nhạy khi phù hợp.
- Minh họa 3D isometric công nghiệp đồng nhất góc nhìn/ánh sáng/tỷ lệ/chất liệu; không che số liệu; hình tạo minh họa phải ghi “Hình ảnh minh họa”.
- Không ghi “Insight”, “Key Takeaway”, “WOW” hoặc “Institutional Brokerage” lên slide. Không lạm dụng bo góc/đổ bóng/icon trang trí.
- Kiểm tra tiếng Việt Unicode, số liệu/phép tính/đơn vị/trục; phân biệt thực tế, dự phóng F, mục tiêu và giả định; không tự đổi khuyến nghị/giá trị định giá.
- Badge/thẻ rủi ro hoặc KPI không trình bày như khối chữ phẳng: mỗi badge theo hướng infographic gồm hình minh họa 3D isometric liên quan ở một phía và một số/mốc nổi bật khổ lớn trong chip kem/vàng ngay dưới hoặc cạnh hình; phần chữ còn lại chỉ giữ cơ chế, chỉ báo và ngưỡng cảnh báo ngắn. Số highlight phải có nhãn đơn vị/kỳ rõ ràng và lấy từ dữ liệu đã kiểm chứng.
- Bảng số liệu/dự báo ưu tiên chuyển thành đồ thị đúng tỷ lệ (cột, bullet, waterfall, thanh ngang) thay vì bảng chữ; trạng thái chưa có số thể hiện trực tiếp trên đồ thị bằng dấu hỏi/chưa chốt, không tạo cột giả. Tránh panel phụ dạng danh sách cổng phê duyệt/đầu vào cần chốt chiếm diện tích; thông tin trạng thái lồng vào đồ thị, chú thích hoặc đoạn phân tích.

## Dữ liệu thực tế thay hình minh họa ở trang tóm tắt (học 18/12/2026)

Ở trang tóm tắt đầu tư/điều hành DHC, người dùng yêu cầu dùng dữ liệu thực tế thay vì hình ảnh minh họa: ưu tiên KPI BCTC, đồ thị dòng tiền/bảng cân đối, cầu nối công suất, tự chủ nguyên liệu, sở hữu/room ngoại và bản đồ vùng giá. Hình 3D chỉ dùng khi người dùng yêu cầu hoặc khi không có dữ liệu thực tế đủ mạnh để thay thế.

## Mẫu "ASEANSC" — infographic phân tích sâu, hạn chế badge (chuẩn người dùng duyệt và đặt tên 18/12/2026)

Người dùng yêu cầu ghi nhớ cách trình bày 3 trang danh mục Outlook 2027
(trang 4–6, bản v12), đặt tên mẫu này là **"ASEANSC"** và áp dụng cho
các trang khác. Khi người dùng nói "mẫu ASEANSC", mặc định là mẫu này. Mẫu lưu tại
`references/examples/outlook_infographic_sau/` (3 ảnh trang + script
`deep_portfolio.py`). Đây là chuẩn mặc định khi làm trang infographic
phân tích/danh mục, trừ khi người dùng yêu cầu khác:

1. **Khung trang theo báo cáo gốc**: header/logo/chân trang/cỡ chữ bằng các
   trang thường của báo cáo; tông màu theo báo cáo (Outlook: đỏ #C80016,
   đỏ đậm, vàng gold trên nền trắng; báo cáo xanh dùng xanh đậm/vàng).
2. **Luồng chevron ở đỉnh** ngay dưới tiêu đề phụ: 4–5 đoạn chevron màu
   chủ đạo xen kẽ đậm/nhạt, mũi tên vàng giữa các đoạn, tóm tắt logic
   luận điểm của trang (ví dụ: Dòng tiền ổn định → Cổ tức tiền mặt →
   Lợi suất > 8% → Phòng thủ + tăng trưởng).
3. **Phân tích chuyên sâu chiếm phần trên**: 4 đoạn văn hai cột, **căn đều hai lề (justify)**, mỗi đoạn
   mở bằng câu kết luận in đậm, tiếp theo bằng chứng số liệu cụ thể, cơ
   chế nhân quả, hàm ý đầu tư lồng tự nhiên trong văn, rủi ro và biến số
   cần theo dõi. Không ghi nhãn "Insight/Key Takeaway", không sáo rỗng,
   không bịa số; mọi con số lấy từ dữ liệu đã có của trang/báo cáo.
4. Không dùng thanh ngang ngăn cách giữa phần chữ phân tích và hàng nút hình;
   cũng không kẻ gạch vàng giữa hình minh họa và nội dung ngay dưới hình
   (người dùng nhắc 21/12/2026 ở mẫu slide 63). Ba cột nhóm căn cùng một
   lưới: hình cùng chiều cao, tiêu đề/tiêu chí/dòng mã bắt đầu cùng một
   mốc dọc, lề trái/phải khớp khung trang.
5. **Nút hình 3D isometric ở phần dưới**: mỗi cổ phiếu/ngành/chủ thể một
   hình minh họa 3D isometric liên quan, cùng hàng, ghi "Hình ảnh minh
   họa". Dưới hình là chữ thuần: tên in đậm, một số nổi bật khổ lớn màu
   chủ đạo kèm nhãn đơn vị/kỳ, 2 dòng số liệu chính, đánh giá dạng chữ
   ("Đánh giá: Khả quan"), một câu động lực ngắn.
6. **Hạn chế badge tối đa**: không chip tên, không chip số liệu kem/vàng,
   không chip đánh giá, không chip tiêu chí, không thẻ KPI rời. Chỉ giữ
   chevron đỉnh trang và hình 3D làm xương sống infographic.
7. **Tiêu chí/phương pháp ở chân trang dạng một dòng chữ** dưới đường kẻ
   vàng, kèm nguồn và ghi chú hình minh họa.
8. Kiểm tra render trước khi giao: chữ phân tích không tràn xuống hình,
   không chồng lấn, dấu tiếng Việt đầy đủ, số liệu khớp nguồn, đánh giá
   giữ nguyên văn (không rút gọn nhãn đánh giá).

## Mẫu "ASEAN VIP" (bổ sung 18/12/2026)

Giống hệt mẫu "ASEANSC" ở trên về cấu trúc và quy tắc (chevron đỉnh trang,
4 đoạn phân tích chuyên sâu hai cột căn justify, nút hình 3D isometric chữ
thuần, hạn chế badge tối đa, không thanh ngang ngăn cách, tiêu chí một dòng
chân trang), chỉ khác **theme màu cố định**: xanh đậm `#014012` (màu chủ đạo:
chevron, tiêu đề, số nổi bật), vàng gold `#A6832C` (mũi tên chevron, tiểu mục,
đường kẻ chân trang, điểm nhấn), đen `#000000` (chữ chính, nhãn dọc, footer).
Nền trắng; không dùng đỏ Outlook hay màu phụ khác ngoài 3 màu này (trừ màu
tự nhiên của hình minh họa 3D và đỏ cho số âm khi cần). Khi người dùng nói
"mẫu ASEAN VIP", áp dụng mẫu này. Ảnh demo lưu tại
`references/examples/asean_vip/`.

## Ngữ pháp Outlook 2027 Final (học 18/12/2026)
Chi tiết `references/examples/outlook_final/GRAMMAR.md` + 3 contact sheet.
Tóm tắt: bìa màu toàn trang; trang quyết định theo mẫu ASEANSC; mục lục danh
sách thoáng; ngăn chương nửa màu/nửa ảnh đen trắng; trang nội dung = tiêu đề
kết luận cơ chế + tiểu mục hàm ý + văn 2 cột justify + biểu đồ/bảng cơ chế +
dải ảnh đen trắng chân trang; biến thể 4 ô cơ chế, KPI band, bảng kịch bản,
ma trận, chủ điểm 3 cột theo nhiệm vụ trang.

## Vòng training 1 — chấm bộ DHC ASEAN VIP v2 (19/12/2026)

Người dùng chấm tổng thể **1/10**; trang đạt nhất là **trang 10 Rủi ro**;
các trang còn lại đều yếu. Bài học bắt buộc:
- Trang 10 đạt vì 4 thẻ rủi ro lấp đầy trang, mỗi thẻ có số/mốc cảnh báo
  khổ lớn đọc được ngay (Cuối 2027; −1%/+2,4%; 974 tỷ; 670k tấn), cơ chế
  ngắn và ngưỡng theo dõi cụ thể. Đây là mật độ và độ rõ tối thiểu cho
  mọi trang nội dung.
- Không giao bộ mẫu thưa/trống: bìa một màu phẳng không hình lớn, mục lục
  loãng, ngăn chương ảnh không đúng chủ đề, trang nội dung nhiều khoảng
  trắng nửa dưới, chữ phân tích nhỏ và đồ thị đơn độc đều bị chấm yếu.
- "Thoáng" theo Outlook Final không được hiểu là trống. Mỗi trang phải có
  một hệ hình chính chiếm phần lớn diện tích (3D isometric/infographic
  nhân quả/đồ thị lớn), số nổi bật khổ lớn và dải kết luận; khoảng trắng
  chỉ để thở, không để lấp chỗ thiếu nội dung.
- Trước khi giao bộ mẫu nhiều trang, tự chấm từng trang theo chuẩn trang
  10: lấp đầy có chủ đích, số lớn, cơ chế rõ, không thẻ rỗng. Trang nào
  dưới chuẩn thì làm lại trước, không đưa người dùng chấm hộ.

## Vòng training 2 — chấm bộ DHC ASEAN VIP v3 (19/12/2026)

Người dùng chấm v3 tổng thể **1/10**; trang đạt nhất là **trang 1 bìa**
(hình lớn, ít chữ); trang yếu nhất là **trang định giá (footer 24)**;
điều tuyệt đối không lặp lại: **nhiều badge**.
- Sửa sai vòng 1 bằng cách lấp trang bằng thẻ/badge là quá đà và sai hướng:
  mật độ phải đến từ hình chính lớn + đoạn phân tích sâu + một đồ thị lớn,
  không đến từ lưới thẻ số. Thẻ/badge chỉ tối đa khi thật cần, mặc định
  chữ thuần như mẫu ASEANSC/ASEAN VIP gốc.
- Trang bìa hình to ít chữ là chuẩn đã xác nhận hai lần; giữ nguyên hướng này.
- Trang định giá không dùng skyline thẻ màu + thước vùng giá dạng badge;
  trình bày bằng đoạn phân tích + một đồ thị kịch bản lớn, số gắn trực tiếp
  trên đồ thị, vùng giá dạng chữ thuần một dòng.
- Trước khi làm lại cả bộ, làm một trang mẫu (định giá) theo hướng ít badge
  để người dùng duyệt, tránh lặp lại lỗi nhân rộng hướng sai.

## Quy tắc tối thiểu 2 đồ thị/ảnh mỗi trang (19/12/2026)

Người dùng bổ sung: **mỗi trang tối thiểu 2 đồ thị hoặc ảnh thực tế minh họa**.
Áp dụng cho mọi trang nội dung ASEANSC/ASEAN VIP: một đồ thị/ảnh chính chưa
đủ; trang phải có ít nhất hai hệ hình độc lập (ví dụ đồ thị kịch bản + đồ thị
độ nhạy/vùng giá, hoặc đồ thị + ảnh thực tế minh họa ngành). Vẫn giữ quy tắc
ít badge: hai hệ hình lớn, chữ thuần, không lưới thẻ/chip. Bìa và ngăn chương
dùng ảnh lớn làm hệ hình chính, bổ sung dải số/ảnh phụ khi hợp lý.

## Chuẩn Institutional Research Editorial xanh vàng ASEANSC (19/12/2026)

Người dùng chốt chuẩn: phân tích chuyên sâu thành đoạn văn phía trên, đồ thị
định lượng bổ trợ phía dưới, không sáo rỗng, không bịa số liệu, mỗi slide
một ảnh 4K (3840×2160). Theme xanh vàng ASEANSC. Áp dụng cùng các quy tắc
đã học: ít badge, mỗi trang tối thiểu 2 đồ thị/ảnh khi dữ liệu cho phép,
tiêu đề kết luận, số gắn trực tiếp trên đồ thị, nguồn/kỳ/đơn vị ở chân trang.

## Bỏ bảng dữ liệu, 2 đồ thị/slide, phân tích sâu hơn (19/12/2026)

Người dùng yêu cầu: bỏ bảng dữ liệu khóa khỏi slide; mỗi slide đúng 2 đồ thị
định lượng; phần phân tích chuyên sâu hơn, nhiều insights lồng tự nhiên trong
văn, không sáo rỗng, tuyệt đối không ghi nhãn "Insights" vào báo cáo. Mọi số
vẫn lấy từ dữ liệu khóa, không bịa; insights suy ra từ cơ chế và số đã có.

## Chuỗi thời gian dài hơn (19/12/2026)

Người dùng yêu cầu đồ thị dùng chuỗi thời gian dài hơn: ưu tiên kéo dài chuỗi
lịch sử + dự phóng từ workbook/dữ liệu khóa sẵn có (nhiều năm/kỳ nhất có thể)
thay vì chỉ 2–3 điểm; phân biệt A/F bằng màu và nhãn, không nội suy, không
bịa kỳ không có dữ liệu. Trang không có chuỗi thời gian thì giữ đồ thị cơ cấu
nhưng ghi rõ kỳ.

## Chuẩn chốt 19/12/2026 tối — không badge, 2 đồ thị chuỗi dài, đoạn văn sâu

Bỏ mọi badge/chip/thẻ số/chevron trang trí. Mỗi slide nội dung: phần phân
tích chuyên sâu thành đoạn văn phía trên (nhiều insights lồng tự nhiên, không
sáo rỗng, không ghi nhãn Insights), phía dưới đúng 2 đồ thị có chuỗi thời
gian dài. Trang không có dữ liệu chuỗi thì dùng 2 đồ thị cơ cấu theo kỳ và
ghi rõ, không bịa chuỗi.

## Phản hồi bản hợp nhất BCPT+V22 (19/12/2026)

Trang 1 bìa đạt **10 điểm** — giữ nguyên hướng bìa hình lớn ít chữ.
Yêu cầu mới:
- Highlight chữ quan trọng trong đoạn phân tích (đậm/màu xanh-vàng có chủ đích).
- Cột tương lai/dự phóng fill gạch chéo để phân biệt với thực tế.
- Đồ thị đa dạng hơn, không chỉ dạng cột: đường, vùng, waterfall, thanh ngang,
  donut, scatter/bullet tùy câu hỏi; mỗi trang chọn dạng đúng bản chất dữ liệu.
- Mục lục tham khảo cách trình bày của 1_BCPT.
- Không lặp lại đồ thị nhiều lần; chỗ nào cần đồ thị mới cho vào, không ép
  2 đồ thị mọi trang nếu nội dung không cần.
- Lấy file PDF 1_BCPT người dùng gửi làm core, chỉ bổ sung thêm, không thay
  thế toàn bộ nội dung core.

## Quy tắc 2 hệ hình liên quan mỗi slide (19/12/2026)

Mỗi slide nội dung phải có **2 đồ thị liên quan trực tiếp đến nội dung slide**,
hoặc **1 đồ thị + 1 hình ảnh minh họa thực tế** liên quan. Không đồ thị lặp,
không hình trang trí không liên quan; ảnh minh họa ghi rõ là minh họa. Kết hợp
với các quy tắc trước: highlight chữ quan trọng, cột dự phóng gạch chéo, đồ
thị đa dạng, đoạn văn sâu, bỏ badge/bảng, core 1_BCPT chỉ bổ sung.

## Ngôn ngữ phân tích tự nhiên (19/12/2026)

Đoạn phân tích phải chuyên sâu và tự nhiên, không dùng từ nội bộ khó hiểu
như "V22", "core", "1_BCPT" trên slide. Không thêm dải "Điều kiện theo dõi"
ở chân trang; điều kiện/hàm ý lồng trong đoạn văn. Nguồn chân trang viết
ngắn gọn dễ hiểu.

## Trang mẫu 2 đạt chuẩn (19/12/2026)

Người dùng duyệt trang mẫu 2 v5 đạt hướng: đoạn văn sâu tự nhiên, highlight,
2 đồ thị liên quan, cột dự phóng gạch chéo, không dải điều kiện chân trang,
không từ nội bộ. Áp dụng chuẩn này cho toàn bộ báo cáo hợp nhất.

## Phản hồi bản hợp nhất v4: 7/10 (19/12/2026)

- Nâng chất lượng phân tích: nhiều insights, không sáo rỗng, trình bày tự nhiên.
- Mỗi slide bắt buộc 2 đồ thị liên quan nội dung; bỏ phương án 1 đồ thị + 1 ảnh.
- Dữ liệu dự báo chỉ dùng trong slide dự báo; slide thực trạng/giới thiệu
  công ty chỉ dùng dữ liệu thực tế.
- Bỏ mọi đoạn text "Cập nhật V22" và từ nội bộ.
- Thu thập thêm thông tin/dữ liệu từ báo cáo CTCK người dùng gửi để làm giàu
  phân tích, nhưng không ghi nguồn tên CTCK khác vào báo cáo.

## Viết diễn giải cho nhà đầu tư (học từ Effective Business Writing, 19/12/2026)

Người dùng yêu cầu phần phân tích trình bày theo hướng diễn giải, tham khảo
"Effective Business Writing for Financial Advisors". Nguyên tắc áp dụng:
- Viết cho người đọc: nói điều nhà đầu tư cần biết, không kể lại hành trình
  nghiên cứu. Kết luận đưa lên trước, bằng chứng và diễn giải theo sau
  (đảo ngược quá trình phân tích khi trình bày).
- Luôn trả lời "vậy thì sao?": mỗi số liệu phải kèm ý nghĩa với nhà đầu tư,
  vì sao quan trọng và điều gì cần theo dõi tiếp. Quan sát không có kết luận
  thì người đọc không biết nên hiểu thế nào; kết luận không có diễn giải thì
  người đọc không tự quyết định được.
- Tiêu đề là kết luận rõ ràng, không phải nhãn chủ đề. Mỗi đoạn một ý,
  câu mở đoạn nêu ý chính, các câu sau bổ trợ; mỗi câu một đến hai ý.
- Ngôn ngữ đời thường: từ ngắn, quen thuộc, tránh thuật ngữ và viết tắt khó
  hiểu; bỏ từ thừa; câu chủ động; tránh câu dài nhiều mệnh đề. Trên slide
  không dùng tiếng Anh khó hiểu như stress/runway/waterfall/coverage/peer/
  moat/free float/landed/ramp-up/yield/contribution/backtest — thay bằng
  kịch bản bất lợi/bảng tiền theo quý/trình tự dòng tiền/khả năng chi trả/
  nhóm so sánh/lợi thế bền vững/tỷ lệ cổ phiếu tự do chuyển nhượng/giá về
  nhà máy/tăng tải/tỷ lệ thu hồi/biên đóng góp/không dùng dữ liệu tương lai
  (tự rà soát 20/12/2026, lỗi này đã lặp lại ở bản nâng cấp V8).
- Cụ thể thay trừu tượng: nêu con số, mốc thời gian, hành động cụ thể thay
  vì khái niệm chung chung. Tránh sáo rỗng.
- Giọng tích cực, có chủ đích: nêu điều kiện để luận điểm đúng và việc cần
  làm, thay vì chỉ cảnh báo chung chung.
- Bìa ít chữ, diễn đạt tự nhiên như nói với nhà đầu tư; không dùng cụm
  kỹ thuật kiểu "định giá tham chiếu có điều kiện" làm dòng chính trên bìa.

## Slide giới thiệu công ty (19/12/2026)

Slide giới thiệu tập trung giới thiệu công ty: lịch sử hình thành theo
timeline, logo công ty thực tế, hình nhà máy. Chỉ dữ liệu thực tế, không dự
báo. Logo/ảnh nhà máy dùng nguồn công khai của doanh nghiệp, ghi nguồn; ảnh
minh họa phải ghi rõ nếu không xác minh được là cơ sở thật.

## Phản hồi v7: 7/10 (19/12/2026)

Còn lỗi chữ đè lên đồ thị — QA bắt buộc kiểm từng trang ở khổ thật, không
chồng nhãn/chữ lên cột/đường. Thiếu slide luận điểm đầu tư: báo cáo phải có
chương luận điểm riêng, mỗi luận điểm một slide, tiêu đề là kết luận.

## Slide tóm tắt trang 2 theo mẫu BSR (20/12/2026)

Trang 2 là slide tóm tắt format mẫu: cột trái bảng Thông tin cơ bản (sàn,
giá thị trường, EPS, P/E, giá trị sổ sách, P/B, KLGD TB 20 phiên, KLCP lưu
hành, vốn hóa) + đồ thị biến động giá 1 năm; cột phải Khuyến nghị đầu tư,
Dự phóng kết quả kinh doanh, Luận điểm đầu tư (mũi tên, đậm ý chính), Yếu tố
theo dõi. Mẫu ở references/examples/tom_tat_trang2_mau_BSR.png.

## Phản hồi v9 (20/12/2026)

Bỏ slide 3. Trang 2 phần Khuyến nghị đầu tư tập trung trả lời cổ phiếu có phù
hợp phương pháp đầu tư tích sản không và cơ sở hợp lý, nhiều insights không
sáo rỗng, không ghi yêu cầu này lên slide. Trang triển vọng ngành tập trung
2027-2030, bổ sung xu thế ngành, trình bày hợp lý tham khảo format slide 2.

## Bìa mẫu mới + khuyến nghị tích sản (20/12/2026)

Bìa theo mẫu ảnh người dùng gửi: nền xanh đậm trái, ảnh nhà máy cuộn giấy
phải, logo ASEAN Securities góc trái trên, dòng vàng "BÁO CÁO PHÂN TÍCH CHUYÊN
SÂU", tên công ty trắng lớn, viên vàng mã — sàn, ngành, luận điểm vàng +
dòng phụ trắng. Mẫu references/examples/bia_DHC_mau_20_12.png.
Khuyến nghị trên bìa và trang 2 phải trả lời: cổ phiếu có phù hợp đầu tư
tích sản không và tích sản tại vùng giá bao nhiêu, nhất quán hai nơi.

## Độ sâu phân tích doanh nghiệp (20/12/2026)

Phân tích ở chuẩn chuyên gia phân tích doanh nghiệp kỳ cựu: cơ chế kinh tế,
động lực/biến số quyết định, độ nhạy, so sánh lịch sử/ngành, hàm ý định giá
và rủi ro, mọi nhận định gắn số liệu truy vết, không sáo rỗng.

## Chỉnh chu infographic (20/12/2026)

Slide bức tranh tổng thể phải chỉnh chu chuẩn institutional brokerage: lưới
căn thẳng, khoảng cách đều, icon/minh họa cùng phong cách, số lớn có thứ bậc,
không cắt cụt hình, không khoảng trống thừa, màu nhất quán xanh vàng.

## Không badge hàm ý (20/12/2026)

Không dùng badge/khối "HÀM Ý" hay "HÀM Ý VỚI DHC"; hàm ý lồng ghép tự nhiên
vào đoạn phân tích, không nhãn.

## Sản phẩm hoàn chỉnh, không badge note chân trang (20/12/2026)

Báo cáo xuất ra trình bày như sản phẩm hoàn chỉnh: không ghi trạng thái chờ
phê duyệt/chưa phát hành, không bảng lỗi đóng/mở, không nhãn nội bộ
(HOLD/P0/QA/version) trên slide, footer, text layer hay metadata; phần đối
chiếu kỹ thuật chỉ nằm ở hồ sơ bàn giao riêng ngoài báo cáo. Không dùng
badge/note khoanh vàng dưới chân trang. Slide 2 giữ format tóm tắt cũ nhưng
mọi số phải đồng nhất bộ dữ liệu đã khóa toàn báo cáo; khi gửi ảnh slide để
người dùng chấm, kiểm tra đúng file của bản mới nhất (hash/đường dẫn), không
gửi ảnh của bản cũ.

## Bài học 2026-12-20 tối
- Slide cơ cấu cổ đông đạt 8/10 khi có đồ thị tròn + tỷ lệ từng cổ đông lớn ghi rõ kỳ; slide hệ sinh thái đạt 8/10 khi có sơ đồ tổ chức công ty con/liên kết kèm tỷ lệ sở hữu, vai trò, vốn điều lệ. Áp dụng chuẩn này cho mọi báo cáo: cơ cấu sở hữu luôn pie chart từng chủ thể, cấu trúc tập đoàn luôn organization chart kèm tỷ lệ.
- Bản nâng cấp bị người dùng chê tệ hơn bản trước phải trả lại bản cũ ngay, không xây tiếp trên bản bị chê.
- Bìa báo cáo: không đưa note quy đổi giá trước/sau quyền, thanh ngày dữ liệu/mục tiêu/ảnh minh họa hay badge/note tương tự dưới bìa; bìa chỉ giữ khuyến nghị và vùng giá sau quyền, sạch. Người dùng đã khoanh đỏ yêu cầu bỏ và tránh lặp lại (2026-12-20).

## Bài học 2026-12-20 tối (2)
- Toàn bộ slide tiếp cận nhất quán hướng tích cực, không phân tích trung lập/nước đôi; rủi ro chỉ đề cập trong phần rủi ro riêng (trang/chương rủi ro), các trang khác chỉ nhắc điều kiện theo dõi ngắn nếu cần. Không ghi yêu cầu này vào báo cáo.

## Bài học 2026-12-20 tối (3)
- Nội dung dự phóng và mọi chỗ đề cập kết quả kinh doanh phải kèm so sánh tăng/giảm so với cùng kỳ (±% YoY), tính từ số đã khóa; chỉ tiêu chưa có số cùng kỳ đã khóa thì không ghi % để tránh bịa số. Áp dụng cả văn bản lẫn nhãn đồ thị.
- Slide đề cập thời gian/lộ trình (tiến độ dự án, kịch bản theo mốc vận hành, trình tự tiền theo quý, tiết kiệm theo năm) trình bày bằng đồ thị dòng thời gian kèm thông tin chi tiết tại từng mốc, thay vì bảng. Slide lịch sử công ty vốn đã là timeline thì giữ.
- Slide vị thế ngành Việt Nam so với thế giới (bản đồ + top 5 xuất khẩu + Việt Nam) người dùng yêu cầu trả lại bản cũ sau khi trình bày lại infographic bản đồ lớn (20/12/2026 tối): không tự ý đổi bố cục slide này nữa; muốn đổi phải gửi mẫu duyệt trước.

## Viết lại native thay vì edit ảnh (21/12/2026)

Người dùng yêu cầu sửa phần phân tích và trình bày danh mục Outlook 2027
"tập trung sắp xếp theo cơ chế hưởng lợi của từng doanh nghiệp và từng danh
mục, viết lại hoàn toàn thay vì edit ảnh". Chuẩn áp dụng từ nay cho trang
danh mục: dựng lại trang dạng text native chọn được (không vá chữ lên ảnh
render, không để vệt sót/đè chữ), ba nhóm cơ chế hưởng lợi mỗi danh mục,
mỗi mã có một dòng cơ chế riêng kèm P/E, ROE, nhóm có mô tả cơ chế và biến
kiểm chứng; phân tích hai cột gồm cơ chế, số liệu thực tế sàng lọc và cách
sử dụng danh mục. Bản v59 ở workspace/outlook2027_rewrite/ là mẫu dựng.
