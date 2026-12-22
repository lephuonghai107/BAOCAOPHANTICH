exec(open('workspace/outlook2027_fix/info_head.py').read())
exec(open('workspace/outlook2027_fix/infographic_portfolio.py').read().split("# ===== Trang 4")[0].split("CREAM2=")[1].join(["CREAM2=",""]) if False else "")
IMG1='workspace/outlook2027_fix/assets/media-generation-premium-3d-isometric-illustrat-0-b335b11b-9d58-4475-8aec-5007e88f7022.webp'
IMG2='workspace/outlook2027_fix/assets/media-generation-premium-3d-isometric-illustrat-0-0be40dab-5bd3-4552-9e8d-bf3fa6268335.webp'
IMG3='workspace/outlook2027_fix/assets/media-generation-premium-3d-isometric-illustrat-0-449aaba0-1933-46b0-b3f8-a977fc2858f3.webp'

def paste_crop(p,path,box,x0,y0,x1,y1,radius=14):
    im=Image.open(path).convert('RGB')
    im=im.crop((int(im.width*box[0]),int(im.height*box[1]),int(im.width*box[2]),int(im.height*box[3])))
    tw,th=int(X(x1-x0)),int(X(y1-y0)); scale=max(tw/im.width,th/im.height)
    im=im.resize((int(im.width*scale),int(im.height*scale)))
    left=(im.width-tw)//2; top=(im.height-th)//2
    im=im.crop((left,top,left+tw,top+th))
    mask=Image.new('L',(tw,th),0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,tw,th],radius=X(radius),fill=255)
    p.im.paste(im,(int(X(x0)),int(X(y0))),mask)
    p.d=ImageDraw.Draw(p.im)
    p.d.rounded_rectangle([X(x0),X(y0),X(x1),X(y1)],radius=X(radius),outline=(232,222,205),width=int(1.4*S))

def flow(p,items,y=182):
    n=len(items); x0=45; w=(1955-x0)/n
    for i,label in enumerate(items):
        cx=x0+i*w
        pts=[(X(cx+4),X(y)),(X(cx+w-24),X(y)),(X(cx+w-4),X(y+23)),(X(cx+w-24),X(y+46)),(X(cx+4),X(y+46)),(X(cx+24),X(y+23))]
        p.d.polygon(pts,fill=DARK if i%2==0 else RED)
        p.text(cx+w/2,y+11,label,F('sansb',17),WHITE,anchor='ma')
        if i<n-1:
            ax=cx+w-14
            p.d.polygon([(X(ax),X(y+13)),(X(ax+18),X(y+23)),(X(ax),X(y+33))],fill=GOLD)

def analysis(p,left,right,y=248):
    # two justified-ish columns, bold lead sentence handled by separate first line
    for x,paras in [(45,left),(1025,right)]:
        yy=y
        for lead,body in paras:
            yy=p.wrap(x,yy,lead,F('sansb',17.5),BLACK,885,24)
            yy=p.wrap(x,yy+2,body,F('sans',17),(45,45,45),885,24)+14
    p.d.line([X(45),X(532),X(1955),X(532)],fill=(220,210,195),width=int(1.4*S))

def node_plain(p,x,y,w,img,box,name,big,biglabel,lines,rating,driver,img_h=175):
    paste_crop(p,img,box,x,y,x+w,y+img_h)
    p.text(x,y+img_h+12,name,F('sansb',19),BLACK)
    p.text(x+w,y+img_h+8,big,F('sansb',30),RED,anchor='ra')
    p.text(x+w,y+img_h+46,biglabel,F('sans',14.5),GREY,anchor='ra')
    yy=y+img_h+72
    for ln in lines:
        p.wrap(x,yy,ln,F('sans',15.5),(50,50,50),w,20); yy+=22
    p.text(x,yy+4,'Đánh giá: ',F('sans',15.5),GREY)
    p.text(x+92,yy+4,rating,F('sansb',15.5),RED)
    p.wrap(x,yy+30,driver,F('sans',15),(70,70,70),w,20)

def criteria_line(p,text,y=1006):
    p.d.rectangle([X(45),X(y),X(1955),X(y+3)],fill=GOLD)
    p.wrap(45,y+12,text,F('sans',15.5),(70,70,70),1910,21)

# ===== Trang 4 =====
p=Page('DANH MỤC CỔ PHIẾU ĐẦU TƯ HƯỞNG CỔ TỨC 2027',
 'Lợi suất cổ tức tiền mặt trên 8% trong cả năm 2024 và 2025, thanh khoản tốt, nền tảng tài chính ổn định.',4)
flow(p,['DÒNG TIỀN ỔN ĐỊNH','CỔ TỨC TIỀN MẶT','LỢI SUẤT > 8%','PHÒNG THỦ + TĂNG TRƯỞNG'])
analysis(p,
 [('Lợi suất cao ở đây không phải hiện tượng một năm.',
   'Cả ba cổ phiếu đều duy trì lợi suất cổ tức tiền mặt trên 8% trong hai năm liên tiếp, với bình quân danh mục tăng từ 11,41% năm 2024 lên 12,03% năm 2025. Tính lặp lại này quan trọng hơn mức lợi suất tuyệt đối, vì nó cho thấy cổ tức được tài trợ bởi dòng tiền vận hành và chính sách chi trả ổn định, thay vì một khoản phân phối bất thường. Trong một năm thị trường còn phân hóa theo chất lượng lợi nhuận, dòng tiền mặt nhận về đều đặn tạo lớp đệm cho tổng lợi nhuận ngay cả khi giá cổ phiếu đi ngang.'),
  ('VEA là điểm cân bằng tốt nhất giữa lợi suất và định giá.',
   'VEA đạt lợi suất 16,79% năm 2025, cao nhất danh mục, trong khi P/E chỉ 5,28 lần so với bình quân 9,15 lần. Cổ tức tăng từ 4.658 lên 5.240 đồng/CP cho thấy khả năng chi trả không chỉ duy trì mà còn mở rộng, phù hợp với đặc thù lợi nhuận từ các liên doanh ô tô – xe máy và nguồn tiền tích lũy lớn. Khoảng cách định giá này khiến VEA vừa là cổ phiếu thu nhập, vừa còn dư địa tái định giá nếu thị trường ghi nhận tính bền vững của dòng cổ tức.')],
 [('SAB và VNM đóng vai trò neo ổn định, nhưng với hai rủi ro khác nhau.',
   'SAB giữ cổ tức 5.000 đồng/CP và lợi suất 11,24% cả hai năm, song P/E 12,28 lần đã phản ánh phần nào chất lượng thương hiệu; áp lực thuế tiêu thụ đặc biệt trong trung hạn có thể nén biên lợi nhuận và giới hạn khả năng tăng cổ tức, vì vậy đánh giá chỉ ở mức Trung tính – Khả quan. Ngược lại, VNM có lợi suất thấp nhất danh mục ở 8,06% nhưng thanh khoản vượt trội với KLGD TB20 hơn 2,5 triệu CP/phiên và vị thế đầu ngành sữa; vai trò của VNM là tính thanh khoản và độ bền của dòng tiền hơn là lợi suất tối đa.'),
  ('Hàm ý phân bổ nằm ở sự bổ trợ, không phải cộng dồn lợi suất.',
   'Ba ngành ô tô – xe máy, bia và sữa ít tương quan chu kỳ với nhau, giúp dòng cổ tức danh mục ít phụ thuộc vào một động lực tiêu dùng duy nhất. Nhà đầu tư nên xem đây là phần phòng thủ tạo thu nhập trong danh mục 2027, đồng thời theo dõi chính sách cổ tức công bố cho năm tới và diễn biến thuế tiêu thụ đặc biệt đối với SAB, vì đó là hai biến số quyết định lợi suất thực nhận có giữ được trên ngưỡng 8% hay không.')])
node_plain(p,45,552,600,IMG1,(0.24,0.50,0.47,0.84),'VEA · Ô tô – xe máy','16,79%','Lợi suất 2025 · 2024: 14,93%',
 ['Giá 31.200 · EPS 5.909 · P/E 5,28 · KLGD TB20 548.534 CP/phiên','Cổ tức 4.658 → 5.240 đồng/CP'],'Khả quan',
 'Lợi nhuận ổn định từ liên doanh, nguồn tiền dồi dào chi trả cổ tức.')
node_plain(p,700,552,600,IMG1,(0.46,0.16,0.66,0.74),'SAB · Bia','11,24%','Lợi suất 2024 & 2025',
 ['Giá 44.500 · EPS 3.623 · P/E 12,28 · KLGD TB20 613.168 CP/phiên','Cổ tức 5.000 đồng/CP cả hai năm'],'Trung tính – Khả quan',
 'Thương hiệu dẫn đầu, tối ưu phân phối; lưu ý thuế tiêu thụ đặc biệt.')
node_plain(p,1355,552,600,IMG1,(0.62,0.36,0.80,0.80),'VNM · Sữa','8,06%','Lợi suất 2024 & 2025',
 ['Giá 54.000 · EPS 5.455 · P/E 9,90 · KLGD TB20 2.556.605 CP/phiên','Cổ tức 4.350 đồng/CP cả hai năm'],'Khả quan',
 'Đầu ngành sữa, dòng tiền vững, đổi mới sản phẩm, mở rộng xuất khẩu.')
criteria_line(p,'Tiêu chí lọc: lợi suất cổ tức 2024 và 2025 đều trên 8% · KLGD TB20 trên 200.000 CP/phiên · P/E không quá 15 lần · nền tảng tài chính ưu tiên dòng tiền bền vững · chính sách cổ tức tiền mặt ổn định. Hình ảnh minh họa.')
p.save('workspace/outlook2027_fix/deep_p4.png')

# ===== Trang 5 =====
p=Page('DANH MỤC CỔ PHIẾU TĂNG TRƯỞNG & CỔ TỨC 2027',
 'Lợi suất cổ tức > 5% · KLGD TB20 > 200.000 CP/phiên · Tăng trưởng LN 2025 và 4Q > 15% · ROE 4Q > 20%.',5)
flow(p,['TĂNG TRƯỞNG LN','ROE > 20%','CỔ TỨC > 5%','P/E THẤP','TÁI ĐỊNH GIÁ'])
analysis(p,
 [('Danh mục này mua tăng trưởng, nhưng chỉ khi hiệu quả vốn đã được chứng minh.',
   'Lợi nhuận 2025 bình quân tăng 53,51% và tăng trưởng quý 4 đạt 47,25%, trong khi ROE quý 4 bình quân ở mức 24,05% với cả năm cổ phiếu đều trên 20%. Việc đồng thời lọc theo tăng trưởng, ROE và lợi suất cổ tức trên 5% giúp loại bỏ những trường hợp lợi nhuận tăng nhờ nền thấp hoặc đòn bẩy: doanh nghiệp phải vừa mở rộng lợi nhuận, vừa sinh lời cao trên vốn chủ, vừa còn dòng tiền để chia cổ tức. Đó là lý do P/E bình quân chỉ 5,01 lần trở nên đáng chú ý — thị trường đang trả giá thấp cho một nhóm có chất lượng lợi nhuận cao hơn mặt bằng.'),
  ('TNG và DRI là hai cực của cùng một luận điểm định giá thấp.',
   'TNG có lợi suất cổ tức cao nhất danh mục ở 12,58% với P/E 4,31 lần, nhưng tăng trưởng lợi nhuận 2025 chỉ 24,86%, thấp nhất nhóm; giá trị của TNG nằm ở thu nhập hiện tại và khả năng mở rộng đơn hàng xuất khẩu. DRI ngược lại có ROE cao nhất ở 27,55% và tăng trưởng 44,72%, lợi suất 7,94% vẫn đủ dày để bù đắp rủi ro chu kỳ giá cao su. Hai cổ phiếu này cho thấy danh mục không đặt cược vào một kiểu tăng trưởng duy nhất.')],
 [('DCM và DHC được đánh giá Tích cực vì động lực 2027 rõ ràng nhất.',
   'DCM tăng trưởng lợi nhuận quý 4 tới 43,43% với ROE 23,80%, gắn với sản lượng tiêu thụ, xuất khẩu và tối ưu chi phí sản xuất. DHC còn mạnh hơn ở quý 4 với mức tăng 94,92% và lợi nhuận cả năm tăng 62,38%, phản ánh sự phục hồi nhu cầu bao bì và cải thiện biên lợi nhuận; tuy vậy P/E 6,25 lần, cao nhất danh mục, cho thấy một phần kỳ vọng đã vào giá. VGS là trường hợp tăng trưởng nóng nhất với lợi nhuận 2025 tăng 97,55% nhưng ROE 20,47% sát ngưỡng lọc và phụ thuộc nhiều vào đầu tư công, vì vậy mức Khả quan phản ánh đúng sự đánh đổi giữa tốc độ và độ bền.'),
  ('Rủi ro chính là tính chu kỳ của chính các ngành tạo ra tăng trưởng.',
   'Dệt may, cao su, phân bón, giấy – bao bì và thép đều nhạy với giá hàng hóa và nhu cầu bên ngoài; tăng trưởng cao năm 2025 tạo nền so sánh khó cho 2027. Lợi suất cổ tức bình quân 7,56% đóng vai trò bù đắp trong giai đoạn chờ đợi, nhưng nhà đầu tư cần theo dõi đơn hàng, giá cao su, giá phân bón, nhu cầu bao bì và tiến độ đầu tư công — khi các biến số này đảo chiều, ROE sẽ là chỉ báo sớm nhất cho thấy luận điểm còn đứng vững hay không.')])
nodes5=[
 ('TNG · Dệt may',(0.06,0.56,0.29,0.94),'12,58%','Lợi suất cổ tức',['LN +24,86% · 4Q +33,91% · ROE 23,57%','P/E 4,31 · Giá 15.900 · EPS 3.685'],'Khả quan','Mở rộng đơn hàng xuất khẩu, nâng biên lợi nhuận.'),
 ('DRI · Cao su',(0.22,0.32,0.43,0.74),'7,94%','Lợi suất cổ tức',['LN +44,72% · 4Q +34,51% · ROE 27,55%','P/E 4,38 · Giá 12.600 · EPS 2.874'],'Khả quan','Sản lượng khai thác tăng, hưởng lợi giá cao su.'),
 ('DCM · Phân bón',(0.40,0.28,0.58,0.66),'6,55%','Lợi suất cổ tức',['LN +38,05% · 4Q +43,43% · ROE 23,80%','P/E 5,95 · Giá 30.550 · EPS 5.132'],'Tích cực','Tăng tiêu thụ, xuất khẩu, tối ưu chi phí.'),
 ('DHC · Giấy – bao bì',(0.57,0.24,0.79,0.60),'5,42%','Lợi suất cổ tức',['LN +62,38% · 4Q +94,92% · ROE 24,86%','P/E 6,25 · Giá 35.250 · EPS 5.638'],'Tích cực','Bao bì phục hồi, biên lợi nhuận cải thiện.'),
 ('VGS · Thép',(0.63,0.46,0.86,0.68),'5,32%','Lợi suất cổ tức',['LN +97,55% · 4Q +29,48% · ROE 20,47%','P/E 4,18 · Giá 18.800 · EPS 4.498'],'Khả quan','Đầu tư công, xây dựng thúc đẩy tiêu thụ.')]
for i,(name,box,big,bl,lines,rating,driver) in enumerate(nodes5):
    node_plain(p,45+i*386,552,356,IMG2,box,name,big,bl,lines,rating,driver,img_h=165)
criteria_line(p,'Tiêu chí lọc: lợi suất cổ tức trên 5% · KLGD TB20 trên 200.000 CP/phiên · tăng trưởng lợi nhuận 2025 và quý 4 trên 15% · ROE quý 4 trên 20% · loại trừ VEA, SAB, VNM, LPB, VHM. Hình ảnh minh họa.')
p.save('workspace/outlook2027_fix/deep_p5.png')

# ===== Trang 6 =====
p=Page('DANH MỤC CỔ PHIẾU TÍCH SẢN 2027',
 'Doanh nghiệp đầu ngành, tăng trưởng lợi nhuận khả quan, động lực tái định giá, dòng tiền bền vững; lợi tức tiền mặt là yếu tố bổ trợ.',6)
flow(p,['ĐẦU NGÀNH','TĂNG TRƯỞNG EPS','TÁI ĐỊNH GIÁ','DÒNG TIỀN BỀN VỮNG','TÍCH SẢN DÀI HẠN'])
analysis(p,
 [('Đây là danh mục tích sản, nên lợi tức hiện tại không phải tiêu chí xếp hạng.',
   'Mười ba cổ phiếu được chọn vì vị thế đầu ngành, triển vọng lợi nhuận 2027 và động lực tái định giá, trong khi lợi tức tiền mặt chỉ đóng vai trò hỗ trợ. Điều đó giải thích vì sao MSN vẫn có mặt dù lợi tức bằng 0,00% và VCB chỉ 0,89%: luận điểm nằm ở tăng trưởng EPS và khả năng thị trường trả P/E cao hơn khi lợi nhuận được xác nhận, không nằm ở dòng tiền chia ngay. Ngược lại, MBB với lợi tức 5,35% và SSI 5,19% cho thấy một số mã đầu ngành vẫn trả thu nhập đáng kể trong thời gian chờ tái định giá, làm giảm chi phí cơ hội của việc nắm giữ dài hạn.'),
  ('Trọng tâm tài chính là lựa chọn có chủ đích, đồng thời là rủi ro tập trung lớn nhất.',
   'Chín trong mười ba mã thuộc chứng khoán và ngân hàng, phản ánh kỳ vọng nâng hạng thị trường, thanh khoản, cho vay ký quỹ, IPO và tăng trưởng tín dụng sẽ là trục tái định giá chính của năm 2027. Tuy nhiên, sự tập trung này khiến danh mục nhạy với cùng một biến số: dòng tiền vào thị trường và chất lượng tài sản hệ thống. GMD, HPG, MWG và MSN mang động lực riêng từ công suất cảng, Dung Quất 2, thép ray, Bách Hóa Xanh, EraBlue và WinCommerce, giúp danh mục không phụ thuộc hoàn toàn vào chu kỳ tài chính.')],
 [('Định giá trong danh mục phân hóa mạnh và cần được đọc theo từng cụm.',
   'Ngân hàng giao dịch ở P/E thấp nhất, từ CTG 5,49 lần, MBB 5,72 lần đến VCB 10,08 lần, cho thấy thị trường vẫn chiết khấu rủi ro tín dụng dù EPS của CTG và VCB thuộc nhóm cao nhất danh mục. Chứng khoán ở cực đối diện: HCM có P/E 26,33 lần, cao hơn hẳn SSI 12,67 lần, VCI 15,17 lần và TCX 14,61 lần, nghĩa là kỳ vọng tăng trưởng của HCM đã được trả giá trước và biên an toàn mỏng hơn. HPG ở P/E 6,15 lần và MWG 9,12 lần nằm giữa hai cực, nơi câu chuyện công suất và phục hồi sức mua có thể tạo tái định giá nếu lợi nhuận theo kịp.'),
  ('Cách sử dụng danh mục là tích lũy theo xác nhận, không mua đuổi theo kỳ vọng.',
   'Vì tiêu chí chính là động lực tái định giá trong 2027, điểm mua hợp lý gắn với bằng chứng lợi nhuận quý, tiến độ nâng hạng và giải ngân đầu tư công hơn là biến động giá ngắn hạn. Nhà đầu tư nên ưu tiên các mã có lợi tức hỗ trợ như MBB, SSI, GMD khi thị trường rung lắc, và yêu cầu chiết khấu lớn hơn ở những mã P/E cao như HCM. Khi EPS tăng trưởng được xác nhận mà P/E chưa mở rộng tương ứng, đó là thời điểm luận điểm tích sản phát huy giá trị rõ nhất.')])
nodes6=[
 ('Chứng khoán',(0.01,0.06,0.21,0.64),'Tích cực','Nâng hạng, thanh khoản, ký quỹ, IPO.',
  ['SSI  EPS 1.484 · P/E 12,67 · 5,19%','VCI  EPS 1.216 · P/E 15,17 · 3,99%','HCM  EPS 860 · P/E 26,33 · 3,52%','TCX  EPS 1.868 · P/E 14,61 · 1,82%']),
 ('Ngân hàng',(0.19,0.20,0.39,0.54),'Khả quan','Tín dụng, thu dịch vụ, ngân hàng số.',
  ['TCB  EPS 2.694 · P/E 7,94 · 3,24%','MBB  EPS 3.232 · P/E 5,72 · 5,35%','CTG  EPS 5.479 · P/E 5,49 · 1,49%','BID  EPS 4.453 · P/E 6,78 · 1,49%','VCB  EPS 4.990 · P/E 10,08 · 0,89%']),
 ('Cảng – logistics · GMD',(0.29,0.48,0.55,0.92),'Khả quan','Nam Đình Vũ 3, Gemalink 2.',
  ['GMD  EPS 4.150 · P/E 11,68 · 4,53%']),
 ('Thép · HPG',(0.54,0.18,0.79,0.57),'Khả quan','Dung Quất 2, thép ray, thép đặc biệt.',
  ['HPG  EPS 3.251 · P/E 6,15 · 2,46%']),
 ('Bán lẻ – tiêu dùng',(0.77,0.42,0.99,0.80),'Tích cực','Bách Hóa Xanh, EraBlue, WinCommerce.',
  ['MWG  EPS 7.576 · P/E 9,12 · 2,89%','MSN  EPS 6.199 · P/E 10,90 · 0,00%'])]
for i,(name,box,rating,driver,lines) in enumerate(nodes6):
    x=45+i*386; w=356
    paste_crop(p,IMG3,box,x,552,x+w,717)
    p.text(x,729,name,F('sansb',18),BLACK)
    yy=758
    for ln in lines:
        p.text(x,yy,ln,F('sans',15),(50,50,50)); yy+=22
    p.text(x,878,'Đánh giá: ',F('sans',15.5),GREY)
    p.text(x+92,878,rating,F('sansb',15.5),RED)
    p.wrap(x,904,driver,F('sans',15),(70,70,70),w,20)
criteria_line(p,'Tiêu chí lọc: vị thế đầu ngành · triển vọng lợi nhuận 2027 khả quan đến tích cực · động lực tái định giá rõ ràng · dư địa cải thiện ROE/P/B · thanh khoản phù hợp tích lũy trung – dài hạn · lợi tức tiền mặt là yếu tố hỗ trợ, không phải tiêu chí xếp hạng chính. EPS tính bằng đồng, lợi tức là lợi tức tiền mặt. Hình ảnh minh họa.')
p.save('workspace/outlook2027_fix/deep_p6.png')
