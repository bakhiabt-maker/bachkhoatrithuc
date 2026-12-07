from mk import write, E, W

items = [
dict(c='cong-nghe', t='Tấm pin mặt trời biến ánh nắng thành điện như thế nào?', img='solar panels rooftop',
d='Khi ánh sáng chiếu vào tấm silic, các photon "đánh bật" electron, tạo ra dòng điện. Đây là hiệu ứng quang điện mà Einstein từng giải thích.',
tags=['pin mặt trời', 'năng lượng tái tạo', 'hiệu ứng quang điện'], src=[E('Solar_cell'), E('Photovoltaic_effect'), E('Photoelectric_effect')],
b='''
Những tấm pin mặt trời màu xanh đen ngày càng xuất hiện nhiều trên mái nhà, cánh đồng điện mặt trời ở Ninh Thuận, Bình Thuận. Chúng lặng lẽ biến ánh nắng thành điện mà không có bộ phận nào chuyển động. Vậy chúng hoạt động ra sao?

## Từ hạt ánh sáng đến dòng điện

Ánh sáng được tạo thành từ những "hạt" năng lượng gọi là **photon**. Năm 1905, Albert Einstein giải thích hiện tượng **quang điện**: khi photon có đủ năng lượng chiếu vào vật liệu, nó có thể đánh bật electron ra khỏi nguyên tử. Công trình này mang lại cho ông giải Nobel Vật lý năm 1921.

## Bên trong một tế bào quang điện

Phần lớn pin mặt trời hiện nay làm từ **silic**, chất bán dẫn cũng dùng để làm chip máy tính. Mỗi tế bào pin gồm hai lớp silic được pha tạp khác nhau:

- **Lớp N**: pha thêm phốt pho, thừa electron.
- **Lớp P**: pha thêm bo, thiếu electron (có lỗ trống).

Tại chỗ tiếp giáp giữa hai lớp hình thành một **điện trường** tự nhiên. Khi photon đánh bật electron, điện trường này đẩy electron về một phía và lỗ trống về phía kia. Nối hai mặt của tế bào bằng dây dẫn, electron chạy qua mạch ngoài, tạo ra **dòng điện một chiều**.

Một tấm pin gồm nhiều tế bào ghép nối tiếp nhau. Bộ **inverter** sẽ chuyển dòng điện một chiều thành dòng xoay chiều để dùng trong gia đình hoặc hòa vào lưới điện.

## Hiệu suất bao nhiêu?

Tấm pin silic thương mại phổ biến hiện nay có hiệu suất khoảng 20–23%, nghĩa là biến khoảng 1/5 năng lượng ánh nắng thành điện. Phần còn lại phản xạ đi hoặc chuyển thành nhiệt. Các phòng thí nghiệm đã tạo ra những tế bào nhiều lớp đạt hiệu suất trên 40%, nhưng giá thành rất cao, chủ yếu dùng cho vệ tinh.

## Pin mặt trời "sợ" nóng

Nghe có vẻ ngược đời, nhưng pin mặt trời hoạt động **kém hơn khi quá nóng**. Nhiệt độ tấm pin tăng làm điện áp giảm. Vì vậy, tấm pin cần được lắp thông thoáng phía sau. Bụi bẩn, lá cây che phủ cũng làm giảm đáng kể sản lượng điện, nên cần vệ sinh định kỳ.

## Giá rẻ bất ngờ

Giá pin mặt trời đã giảm khoảng **90%** trong hơn một thập kỷ qua, khiến điện mặt trời trở thành một trong những nguồn điện rẻ nhất ở nhiều nơi trên thế giới. Việt Nam, với số giờ nắng cao, đặc biệt ở miền Trung và miền Nam, có tiềm năng điện mặt trời rất lớn.

## Thách thức

Mặt Trời chỉ chiếu vào ban ngày và sản lượng phụ thuộc thời tiết. Vì vậy, điện mặt trời cần được kết hợp với **hệ thống lưu trữ** như pin lithium, thủy điện tích năng, và lưới điện thông minh để đảm bảo cung cấp điện ổn định.
'''),
dict(c='cong-nghe', t='Mạng 5G khác 4G ở điểm nào?', img='5G antenna base station',
d='5G không chỉ nhanh hơn mà còn có độ trễ thấp, kết nối được hàng triệu thiết bị trên mỗi km², mở đường cho xe tự lái, nhà máy thông minh.',
tags=['5g', 'mạng di động', 'viễn thông'], src=[E('5G'), E('4G'), ('ITU – IMT-2020 (5G)', 'https://www.itu.int/en/ITU-R/study-groups/rsg5/rwp5d/imt-2020/Pages/default.aspx')],
b='''
Mỗi thế hệ mạng di động đều thay đổi cách chúng ta dùng điện thoại: 2G cho tin nhắn SMS, 3G mở ra Internet di động, 4G giúp xem video, livestream mượt mà. Vậy **5G** mang lại điều gì?

## Ba "siêu năng lực" của 5G

Liên minh Viễn thông Quốc tế (ITU) đặt ra ba nhóm mục tiêu chính cho 5G:

**1. Băng thông siêu rộng.** Tốc độ tải tối đa về lý thuyết lên tới 20 Gbps, nhanh hơn 4G nhiều lần. Một bộ phim dung lượng lớn có thể tải về trong vài giây ở điều kiện lý tưởng.

**2. Độ trễ cực thấp.** Độ trễ là thời gian từ khi gửi tín hiệu đến khi nhận phản hồi. 5G hướng tới độ trễ khoảng **1 mili giây** cho các ứng dụng đặc biệt, so với vài chục mili giây của 4G. Điều này rất quan trọng với xe tự lái, phẫu thuật từ xa, điều khiển robot.

**3. Kết nối khổng lồ.** 5G có thể hỗ trợ tới khoảng **1 triệu thiết bị** trên mỗi km², phù hợp cho Internet vạn vật (IoT): cảm biến, đồng hồ đo, đèn đường thông minh.

## 5G nhanh hơn nhờ đâu?

- **Dải tần mới**: 5G dùng thêm các dải tần cao hơn, trong đó có sóng milimet, có băng thông rất rộng. Tuy nhiên, sóng tần số cao đi không xa và dễ bị tường, cây cối, thậm chí mưa cản trở, nên cần nhiều trạm phát nhỏ hơn.
- **Massive MIMO**: trạm phát có hàng chục, hàng trăm ăng-ten nhỏ, phục vụ nhiều người dùng cùng lúc.
- **Định hướng chùm sóng** (beamforming): thay vì phát sóng ra mọi hướng, trạm 5G "chiếu" sóng tập trung về phía thiết bị của bạn.
- **Cắt lát mạng**: chia mạng thành nhiều "làn đường ảo" riêng cho từng loại dịch vụ.

## 5G ở Việt Nam

Các nhà mạng lớn tại Việt Nam đã chính thức cung cấp dịch vụ 5G thương mại từ cuối năm 2024, sau khi được cấp phép tần số. Vùng phủ sóng đang được mở rộng dần từ các thành phố lớn.

## 5G có ảnh hưởng sức khỏe không?

Sóng 5G là sóng vô tuyến **không ion hóa**, không đủ năng lượng để phá vỡ liên kết hóa học hay làm tổn thương DNA như tia X hay phóng xạ. Theo Tổ chức Y tế Thế giới, chưa có bằng chứng cho thấy tiếp xúc với sóng vô tuyến trong giới hạn an toàn quốc tế gây hại cho sức khỏe. Các tin đồn liên hệ 5G với dịch bệnh là hoàn toàn sai sự thật.

## Sau 5G là gì?

Các nhà nghiên cứu đã bắt đầu phát triển **6G**, dự kiến xuất hiện khoảng năm 2030, với tốc độ còn cao hơn và tích hợp sâu trí tuệ nhân tạo.
'''),
dict(c='cong-nghe', t='Ổ cứng SSD nhanh hơn HDD bao nhiêu và vì sao?', img='SSD HDD comparison',
d='Ổ HDD đọc dữ liệu bằng đầu từ di chuyển trên đĩa quay, còn SSD lưu dữ liệu trong chip nhớ flash, không có bộ phận chuyển động.',
tags=['ssd', 'hdd', 'máy tính'], src=[E('Solid-state_drive'), E('Hard_disk_drive'), E('Flash_memory')],
b='''
Một trong những cách nâng cấp hiệu quả nhất cho chiếc máy tính cũ là thay ổ cứng HDD bằng **SSD**. Máy có thể khởi động trong vài giây thay vì vài phút. Vì sao lại có sự khác biệt lớn như vậy?

## HDD: đĩa quay và đầu từ

Ổ cứng HDD (Hard Disk Drive) ra đời từ năm 1956, khi IBM giới thiệu ổ đĩa đầu tiên to bằng hai chiếc tủ lạnh, lưu được khoảng 5 MB.

Bên trong HDD có:

- Các **đĩa từ** quay với tốc độ thường là 5.400 hoặc 7.200 vòng/phút.
- **Đầu đọc/ghi** gắn trên cánh tay di chuyển, lơ lửng cách mặt đĩa chỉ vài nanomet.

Để đọc dữ liệu, cánh tay phải di chuyển tới đúng rãnh và chờ đĩa quay tới đúng vị trí. Với dữ liệu nằm rải rác, việc di chuyển liên tục khiến tốc độ chậm đi đáng kể.

## SSD: chỉ có chip nhớ

SSD (Solid State Drive) lưu dữ liệu trong các chip **bộ nhớ flash NAND**, giống như thẻ nhớ, USB. Mỗi ô nhớ giữ dữ liệu bằng cách "bẫy" electron trong một lớp cách điện. Không có bộ phận nào chuyển động, bộ điều khiển có thể truy cập bất kỳ vị trí nào gần như tức thì.

## Chênh lệch tốc độ

- HDD thông thường: tốc độ đọc tuần tự khoảng 100–200 MB/giây.
- SSD chuẩn SATA: khoảng 500–550 MB/giây.
- SSD NVMe gắn khe M.2: từ vài nghìn đến hơn 10.000 MB/giây với các thế hệ mới.

Quan trọng hơn, khi đọc nhiều tệp nhỏ rải rác (như lúc khởi động hệ điều hành, mở phần mềm), SSD có thể nhanh hơn HDD **hàng trăm lần**.

## Ưu và nhược điểm

**SSD:**
- Nhanh, êm, nhẹ, tiêu thụ ít điện, chịu va đập tốt.
- Giá mỗi GB cao hơn HDD.
- Mỗi ô nhớ chỉ ghi được một số lần nhất định, nhưng SSD hiện đại có độ bền đủ cho nhiều năm sử dụng thông thường.

**HDD:**
- Rẻ hơn, dung lượng lớn, phù hợp lưu trữ phim ảnh, sao lưu.
- Chậm hơn, ồn, dễ hỏng khi bị rơi khi đang hoạt động.

## Lời khuyên

Cách phổ biến là dùng **SSD cho hệ điều hành và phần mềm**, HDD hoặc ổ cứng gắn ngoài cho dữ liệu lớn. Dù dùng loại nào, hãy luôn **sao lưu** dữ liệu quan trọng ở ít nhất hai nơi, vì cả SSD và HDD đều có thể hỏng bất ngờ. Khi SSD hỏng, việc khôi phục dữ liệu thường khó hơn HDD.
'''),
dict(c='cong-nghe', t='Máy bay nặng hàng trăm tấn bay lên bằng cách nào?', img='airplane wing takeoff',
d='Cánh máy bay được thiết kế để làm lệch luồng không khí xuống dưới. Theo định luật Newton, không khí bị đẩy xuống thì cánh được đẩy lên.',
tags=['máy bay', 'lực nâng', 'khí động học'], src=[E('Lift_(force)'), E('Airfoil'), ('NASA Glenn – What is lift?', 'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/what-is-lift/')],
b='''
Một chiếc Airbus A350 có thể nặng tới khoảng 280–320 tấn khi cất cánh. Thế nhưng nó vẫn nhẹ nhàng rời đường băng và bay qua đại dương. Lực nào đã nâng khối kim loại khổng lồ ấy lên?

## Bốn lực tác dụng lên máy bay

- **Trọng lực** kéo máy bay xuống.
- **Lực nâng** từ cánh đẩy máy bay lên.
- **Lực đẩy** từ động cơ đưa máy bay về phía trước.
- **Lực cản** của không khí kéo máy bay lại.

Máy bay bay được khi lực nâng lớn hơn hoặc bằng trọng lực, và lực đẩy thắng lực cản.

## Cánh máy bay tạo lực nâng thế nào?

Mặt cắt của cánh máy bay có hình dạng đặc biệt, gọi là **biên dạng cánh**: mặt trên cong, mặt dưới phẳng hơn, và cánh thường được đặt hơi nghiêng lên một góc so với luồng gió (gọi là **góc tấn**).

Khi máy bay lao về phía trước, cánh làm luồng không khí bị **bẻ cong hướng xuống** phía sau cánh. Theo định luật III Newton, khi cánh đẩy không khí xuống, không khí đẩy ngược cánh lên.

Đồng thời, luồng không khí chảy nhanh hơn ở mặt trên cánh, tạo ra áp suất thấp hơn so với mặt dưới (theo nguyên lý Bernoulli). Chênh lệch áp suất này cũng chính là lực nâng. Hai cách giải thích là hai mặt của cùng một hiện tượng vật lý.

## Một hiểu lầm phổ biến

Nhiều sách giáo khoa từng giải thích rằng không khí ở mặt trên phải đi quãng đường dài hơn nên phải chạy nhanh hơn để "gặp lại" không khí ở mặt dưới tại mép sau cánh. Giải thích này **không chính xác**: thực tế không khí ở mặt trên chạy nhanh hơn nhiều và đến mép sau cánh sớm hơn. Hơn nữa, máy bay vẫn bay được khi lộn ngược, điều mà giải thích "quãng đường dài hơn" không lý giải được.

## Tốc độ quan trọng

Lực nâng tăng theo **bình phương vận tốc**. Đó là lý do máy bay phải chạy đà trên đường băng tới tốc độ khoảng 250–300 km/h mới cất cánh được. Khi cất và hạ cánh ở tốc độ thấp, phi công mở rộng **cánh tà** (flaps) và cánh trước (slats) để tăng diện tích và độ cong của cánh, tạo thêm lực nâng.

## Không khí loãng trên cao

Máy bay phản lực thường bay ở độ cao khoảng 10–12 km, nơi không khí loãng hơn, lực cản thấp hơn nên tiết kiệm nhiên liệu. Bù lại, máy bay phải bay rất nhanh, khoảng 850–900 km/h, để có đủ lực nâng.

## Từ anh em nhà Wright đến hôm nay

Ngày 17/12/1903, anh em **Wright** thực hiện chuyến bay có động cơ đầu tiên, kéo dài 12 giây và đi được khoảng 37 mét. Chỉ hơn 100 năm sau, mỗi ngày có hàng chục nghìn chuyến bay thương mại chở hàng triệu hành khách khắp thế giới, và hàng không là một trong những phương tiện giao thông an toàn nhất.
'''),
dict(c='cong-nghe', t='Tàu đệm từ maglev bay lơ lửng trên đường ray như thế nào?', img='Shanghai maglev train',
d='Tàu maglev dùng lực từ để nâng tàu lên khỏi đường ray và đẩy tàu đi, không có ma sát bánh xe, đạt tốc độ trên 400 km/h.',
tags=['maglev', 'tàu cao tốc', 'nam châm'], src=[E('Maglev'), E('Shanghai_maglev_train'), E('Chūō_Shinkansen')],
b='''
Ở Thượng Hải (Trung Quốc), hành khách đi từ sân bay Phố Đông vào thành phố có thể ngồi trên một đoàn tàu chạy với tốc độ tối đa khoảng **430 km/h**, quãng đường hơn 30 km chỉ mất khoảng 8 phút. Đoàn tàu ấy không có bánh xe chạm vào đường ray. Đó là **tàu đệm từ** (maglev, viết tắt của magnetic levitation – nâng bằng từ trường).

## Không bánh xe, không ma sát

Tàu thông thường dùng bánh xe thép lăn trên đường ray. Ma sát và rung lắc giới hạn tốc độ và gây hao mòn. Tàu maglev "lơ lửng" cách đường ray khoảng 1–10 cm nhờ lực từ, loại bỏ hoàn toàn ma sát với đường ray. Lực cản duy nhất đáng kể là sức cản của không khí.

## Hai cách để "bay"

**1. Lực hút từ (EMS).** Tàu có các nam châm điện ôm vòng phía dưới đường ray thép. Lực hút kéo tàu lên phía đường ray. Máy tính điều chỉnh dòng điện liên tục hàng nghìn lần mỗi giây để giữ khoảng cách ổn định khoảng 1 cm. Tàu maglev Thượng Hải dùng công nghệ này, phát triển từ hệ thống Transrapid của Đức.

**2. Lực đẩy từ (EDS).** Tàu mang nam châm siêu dẫn cực mạnh. Khi tàu chạy nhanh, từ trường tạo ra dòng điện cảm ứng trong các cuộn dây ở thành đường ray, sinh ra lực đẩy nâng tàu lên khoảng 10 cm. Ở tốc độ thấp, lực này không đủ, nên tàu vẫn cần bánh xe khi khởi động và dừng. Tuyến Chūō Shinkansen của Nhật Bản dùng công nghệ này.

## Đẩy tàu bằng "sóng từ trường"

Để tàu chạy, đường ray được lắp các cuộn dây tạo ra từ trường di chuyển dọc theo đường. Nam châm trên tàu liên tục bị từ trường phía trước hút và phía sau đẩy, như một động cơ điện được "trải dài" ra. Đây gọi là **động cơ tuyến tính**.

## Kỷ lục tốc độ

Năm 2015, tàu maglev thử nghiệm L0 của Nhật Bản đạt tốc độ **603 km/h**, kỷ lục thế giới cho tàu chạy trên đường ray. Tuyến Chūō Shinkansen nối Tokyo với Nagoya, rồi Osaka, đang được xây dựng, dự kiến rút ngắn thời gian đi Tokyo – Nagoya xuống khoảng 40 phút.

## Vì sao chưa phổ biến?

- **Chi phí xây dựng rất cao**: cần đường ray chuyên dụng hoàn toàn mới, không dùng chung với tàu thường.
- Phần lớn tuyến ở Nhật Bản phải đào hầm xuyên núi.
- Tàu cao tốc bánh sắt hiện đại cũng đã đạt khoảng 300–350 km/h với chi phí thấp hơn.

Tuy nhiên, maglev êm hơn, ít hao mòn, bảo trì ít hơn và có tiềm năng nhanh hơn nhiều, nên vẫn được kỳ vọng là phương tiện của tương lai cho những tuyến đường đông đúc.
'''),
dict(c='cong-nghe', t='Mật khẩu thế nào là mạnh? Vì sao nên bật xác thực hai lớp', img='password security lock',
d='Mật khẩu ngắn, quen thuộc có thể bị bẻ khóa trong vài giây. Mật khẩu dài kết hợp xác thực hai lớp giúp tài khoản an toàn hơn rất nhiều.',
tags=['mật khẩu', 'bảo mật', 'xác thực hai lớp'], src=[E('Password_strength'), E('Multi-factor_authentication'), ('NIST SP 800-63B – Digital Identity Guidelines', 'https://pages.nist.gov/800-63-3/sp800-63b.html')],
b='''
"123456", "password", "matkhau" hay ngày sinh của chính mình vẫn là những mật khẩu phổ biến nhất ở nhiều nơi. Chúng cũng là những mật khẩu kẻ gian thử đầu tiên.

## Mật khẩu bị bẻ khóa như thế nào?

- **Đoán thử hàng loạt**: máy tính có thể thử hàng tỷ tổ hợp mỗi giây khi kẻ gian có được dữ liệu mật khẩu đã mã hóa bị rò rỉ.
- **Tấn công từ điển**: thử các từ phổ biến, tên người, ngày tháng, và các biến thể như thay "a" bằng "@".
- **Dùng mật khẩu bị lộ**: khi một trang web bị hack, mật khẩu bị rò rỉ. Nếu bạn dùng cùng mật khẩu cho nhiều nơi, kẻ gian sẽ thử nó trên tài khoản email, ngân hàng, mạng xã hội của bạn.
- **Lừa đảo**: trang web giả mạo, tin nhắn giả danh để lừa bạn tự nhập mật khẩu.

## Độ dài quan trọng hơn ký tự lạ

Mỗi ký tự thêm vào làm số tổ hợp cần thử tăng lên rất nhiều lần. Một mật khẩu 8 ký tự dù có ký tự đặc biệt vẫn có thể bị bẻ khóa nhanh hơn nhiều so với một **cụm từ dài** khoảng 15–20 ký tự.

Hướng dẫn của Viện Tiêu chuẩn và Công nghệ Quốc gia Mỹ (NIST) khuyến khích ưu tiên **độ dài**, cho phép dùng cụm từ dài, và không bắt người dùng đổi mật khẩu định kỳ vô cớ, mà chỉ đổi khi có dấu hiệu bị lộ.

Ví dụ một cụm mật khẩu dễ nhớ: ghép 4–5 từ ngẫu nhiên không liên quan, như "maybay-xoai-dentrang-songhong" (đừng dùng đúng ví dụ này).

## Mỗi tài khoản một mật khẩu

Điều quan trọng nhất là **không dùng lại mật khẩu**. Nhớ hàng chục mật khẩu dài là bất khả thi, vì vậy hãy dùng **trình quản lý mật khẩu**. Các trình duyệt và hệ điều hành phổ biến đều có sẵn tính năng này, giúp tạo và lưu mật khẩu mạnh, khác nhau cho từng trang web.

## Xác thực hai lớp: thêm một ổ khóa

**Xác thực hai lớp** (2FA) yêu cầu thêm một bằng chứng ngoài mật khẩu khi đăng nhập:

- Mã gửi qua tin nhắn SMS.
- Mã từ ứng dụng xác thực trên điện thoại (thay đổi mỗi 30 giây).
- Khóa bảo mật vật lý hoặc **passkey** dùng vân tay, khuôn mặt.

Dù kẻ gian có mật khẩu, chúng vẫn không đăng nhập được nếu không có lớp xác thực thứ hai. Mã từ ứng dụng xác thực và passkey an toàn hơn SMS, vì SMS có thể bị chiếm đoạt qua chiêu lừa đổi SIM.

## Quy tắc vàng

- **Không bao giờ** đọc mã OTP cho bất kỳ ai, kể cả người tự xưng là nhân viên ngân hàng, công an, nhà mạng.
- Kiểm tra kỹ địa chỉ trang web trước khi nhập mật khẩu.
- Bật thông báo đăng nhập để phát hiện truy cập lạ.
'''),
dict(c='cong-nghe', t='Chatbot AI hiểu và trả lời câu hỏi như thế nào?', img='large language model neural network',
d='Các chatbot như trợ lý AI dựa trên mô hình ngôn ngữ lớn, được huấn luyện để dự đoán từ tiếp theo trên khối lượng văn bản khổng lồ.',
tags=['trí tuệ nhân tạo', 'chatbot', 'mô hình ngôn ngữ lớn'], src=[E('Large_language_model'), E('Transformer_(deep_learning_architecture)'), ('Vaswani et al. (2017) – Attention Is All You Need', 'https://arxiv.org/abs/1706.03762')],
b='''
Chỉ trong vài năm, các trợ lý trí tuệ nhân tạo (AI) có thể trò chuyện, viết văn, dịch thuật, giải thích bài học, viết mã lập trình đã trở nên quen thuộc với hàng trăm triệu người. Đằng sau chúng là công nghệ gọi là **mô hình ngôn ngữ lớn** (LLM).

## Dự đoán từ tiếp theo

Ở mức cơ bản, mô hình ngôn ngữ được huấn luyện để làm một việc nghe rất đơn giản: **đoán từ (hay chính xác hơn là mảnh từ) tiếp theo** trong một đoạn văn bản. Ví dụ, sau cụm "Thủ đô của Việt Nam là", mô hình học được rằng "Hà Nội" là khả năng cao nhất.

Để đoán tốt trên hàng nghìn tỷ từ từ sách, báo, trang web, mã nguồn, mô hình buộc phải "nắm bắt" ngữ pháp, kiến thức, cách lập luận và văn phong ẩn chứa trong ngôn ngữ.

## Kiến trúc Transformer

Năm 2017, một nhóm nhà nghiên cứu tại Google công bố bài báo "Attention Is All You Need" giới thiệu kiến trúc **Transformer**. Điểm cốt lõi là cơ chế **chú ý** (attention): khi xử lý mỗi từ, mô hình xem xét mối liên hệ với tất cả các từ khác trong đoạn văn để hiểu ngữ cảnh.

Ví dụ trong câu "Con mèo không chịu ăn vì nó no rồi", cơ chế chú ý giúp mô hình hiểu "nó" là con mèo. Hầu hết các mô hình ngôn ngữ lớn hiện nay dựa trên kiến trúc này.

## Ba giai đoạn huấn luyện

1. **Tiền huấn luyện**: mô hình học từ lượng văn bản khổng lồ, cần hàng nghìn bộ xử lý đồ họa (GPU) chạy trong nhiều tuần, nhiều tháng. Mô hình có thể có hàng trăm tỷ tham số (các con số được điều chỉnh trong quá trình học).
2. **Tinh chỉnh**: mô hình học cách làm theo hướng dẫn và trò chuyện từ các ví dụ hội thoại chất lượng cao.
3. **Học từ phản hồi**: con người (và các phương pháp tự động) đánh giá câu trả lời, giúp mô hình trả lời hữu ích, trung thực và an toàn hơn.

## Vì sao AI đôi khi "bịa"?

Vì mô hình tạo ra câu trả lời dựa trên các mẫu thống kê đã học, đôi khi nó tạo ra thông tin nghe rất hợp lý nhưng **sai sự thật**, ví dụ trích dẫn một cuốn sách không tồn tại. Hiện tượng này gọi là "ảo giác" (hallucination). Nhiều hệ thống hiện nay kết hợp tìm kiếm web và trích dẫn nguồn để giảm lỗi, nhưng không loại bỏ hoàn toàn.

## Dùng AI thông minh

- Kiểm tra lại thông tin quan trọng, đặc biệt về sức khỏe, pháp luật, tài chính, với nguồn đáng tin cậy.
- Không nhập thông tin cá nhân nhạy cảm, mật khẩu, dữ liệu bí mật của công ty.
- Dùng AI như một trợ lý để gợi ý, giải thích, học hỏi, nhưng quyết định cuối cùng vẫn thuộc về con người.
'''),
dict(c='cong-nghe', t='Internet từ vệ tinh hoạt động thế nào?', img='satellite internet dish',
d='Các chòm vệ tinh quỹ đạo thấp gồm hàng nghìn vệ tinh giúp mang Internet tốc độ cao tới vùng núi, hải đảo, tàu biển mà cáp quang khó vươn tới.',
tags=['internet vệ tinh', 'vệ tinh', 'viễn thông'], src=[E('Satellite_Internet_access'), E('Low_Earth_orbit'), E('Starlink')],
b='''
Ở những bản làng vùng cao, những đảo xa hay trên một con tàu giữa đại dương, kéo cáp quang là việc gần như bất khả thi. Internet từ vệ tinh là một lời giải.

## Thế hệ cũ: vệ tinh địa tĩnh

Trong nhiều thập kỷ, Internet vệ tinh dựa vào các **vệ tinh địa tĩnh** ở độ cao khoảng **35.786 km** trên đường xích đạo. Ở độ cao này, vệ tinh quay quanh Trái Đất cùng tốc độ tự quay của hành tinh, nên luôn "đứng yên" so với mặt đất. Chỉ cần vài vệ tinh là phủ sóng gần hết thế giới.

Nhược điểm lớn là **độ trễ**: tín hiệu phải đi lên vệ tinh và xuống mặt đất, tổng quãng đường hơn 70.000 km cho mỗi chiều truyền. Độ trễ khứ hồi thường khoảng 600 mili giây trở lên, khiến gọi video, chơi game trực tuyến rất khó khăn.

## Thế hệ mới: chòm vệ tinh quỹ đạo thấp

Các hệ thống mới đặt vệ tinh ở **quỹ đạo thấp** (LEO), khoảng 500–1.200 km. Vì ở gần hơn, độ trễ giảm xuống còn khoảng 20–50 mili giây, gần bằng mạng mặt đất.

Nhưng ở độ cao thấp, mỗi vệ tinh chỉ phủ sóng một vùng nhỏ và bay vụt qua bầu trời trong vài phút. Để có kết nối liên tục, cần **hàng nghìn vệ tinh** hoạt động phối hợp, tạo thành một "chòm sao" nhân tạo. Một số hệ thống còn dùng tia laser để truyền dữ liệu trực tiếp giữa các vệ tinh.

## Ăng-ten tự "lái" sóng

Đầu thu của người dùng là một chảo ăng-ten phẳng dùng công nghệ **mảng pha**: hàng trăm ăng-ten nhỏ phối hợp để điều hướng chùm sóng điện tử, tự động bám theo vệ tinh đang di chuyển mà không cần xoay cơ học.

## Ứng dụng

- Kết nối cho vùng sâu vùng xa, hải đảo, nhà giàn trên biển.
- Internet cho tàu biển, máy bay.
- Khôi phục liên lạc nhanh khi thiên tai làm đứt cáp, đổ trạm phát sóng.
- Hỗ trợ cứu hộ, cứu nạn, nghiên cứu khoa học ở vùng cực.

## Những thách thức

- **Thiên văn học**: những vệt sáng từ hàng nghìn vệ tinh làm "ô nhiễm" ảnh chụp bầu trời của các kính viễn vọng.
- **Rác vũ trụ**: số lượng vệ tinh tăng nhanh làm tăng nguy cơ va chạm.
- Chi phí thiết bị và cước phí còn cao so với Internet cáp quang ở thành phố.
- Vấn đề cấp phép, quản lý tần số và an ninh dữ liệu, mỗi quốc gia có quy định riêng.

Hiện nhiều công ty và quốc gia đang cạnh tranh xây dựng các chòm vệ tinh Internet, biến quỹ đạo thấp quanh Trái Đất thành "xa lộ thông tin" mới.
'''),
dict(c='cong-nghe', t='Mã vạch trên bao bì chứa thông tin gì?', img='barcode scanner supermarket',
d='Các vạch đen trắng là những con số được mã hóa bằng độ rộng vạch. Ba số đầu của mã EAN-13 cho biết tổ chức mã số quốc gia nơi đăng ký, không phải nơi sản xuất.',
tags=['mã vạch', 'ean-13', 'bán lẻ'], src=[E('Barcode'), E('International_Article_Number'), ('GS1 Việt Nam', 'https://gs1vn.org.vn/')],
b='''
Mỗi lần thanh toán ở siêu thị, nhân viên thu ngân chỉ cần "bíp" một cái là máy tính tiền hiện ngay tên sản phẩm và giá. Thông tin ấy đến từ những vạch đen trắng nhỏ trên bao bì: **mã vạch**.

## Lịch sử ra đời

Năm 1948, Norman Joseph Woodland, một sinh viên ở Philadelphia (Mỹ), nghĩ ra ý tưởng mã vạch khi vẽ những vệt dài trên cát, lấy cảm hứng từ mã Morse kéo dài ra. Ông cùng Bernard Silver đăng ký bằng sáng chế năm 1952.

Ngày 26/6/1974, tại một siêu thị ở Troy, bang Ohio (Mỹ), sản phẩm đầu tiên được quét mã vạch UPC ở quầy thanh toán là **một gói kẹo cao su**.

## Mã vạch mã hóa như thế nào?

Mã vạch một chiều phổ biến nhất trên hàng tiêu dùng ở Việt Nam là **EAN-13**, gồm 13 chữ số. Mỗi chữ số được mã hóa bằng một tổ hợp gồm 2 vạch đen và 2 khoảng trắng có độ rộng khác nhau. Máy quét chiếu tia sáng qua mã vạch: vạch đen hấp thụ ánh sáng, khoảng trắng phản xạ lại. Cảm biến ghi nhận chuỗi tín hiệu sáng tối và giải mã thành các con số.

Hai vạch dài ở hai bên và ở giữa là các **vạch bảo vệ**, giúp máy quét xác định điểm bắt đầu, kết thúc, và đọc được dù quét theo chiều xuôi hay ngược.

## Ý nghĩa 13 chữ số

- **2–3 số đầu**: mã của tổ chức mã số quốc gia nơi doanh nghiệp **đăng ký** mã (Việt Nam là **893**).
- **Các số tiếp theo**: mã doanh nghiệp và mã sản phẩm.
- **Số cuối cùng**: **số kiểm tra**, được tính từ 12 số trước bằng một công thức. Nếu máy đọc sai một chữ số, số kiểm tra sẽ không khớp và máy sẽ báo lỗi.

## Hiểu lầm phổ biến

Nhiều người tin rằng nhìn ba số đầu là biết hàng được **sản xuất** ở nước nào, và mã 893 chắc chắn là hàng Việt Nam. Thực tế, ba số đầu chỉ cho biết doanh nghiệp đăng ký mã ở tổ chức GS1 của nước nào. Một công ty Việt Nam có thể sản xuất hàng ở nước ngoài và dùng mã 893, và ngược lại. Mã vạch cũng có thể bị làm giả. Để biết xuất xứ, cần xem nhãn hàng hóa và các thông tin truy xuất nguồn gốc chính thức.

## Mã vạch hai chiều

Mã vạch một chiều chỉ chứa được vài chục ký tự. Các loại **mã hai chiều** như mã QR, Data Matrix chứa được nhiều thông tin hơn, dùng để truy xuất nguồn gốc, thanh toán, vé điện tử, và có thể đọc bằng camera điện thoại.
'''),
]

write(items, '2026-11-30')
