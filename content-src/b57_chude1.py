from mk import write, E, W

items = [
dict(c='khoa-hoc', t='Vì sao táo, chuối cắt ra để lâu lại bị thâm?', img='sliced apple browning',
d='Miếng táo chuyển nâu chỉ sau vài phút là do một phản ứng hóa học giữa enzyme trong quả và oxy trong không khí. Hiểu cơ chế này, ta có vài mẹo đơn giản để giữ trái cây tươi lâu hơn.',
tags=['hóa học', 'enzyme', 'oxy hóa', 'thực phẩm'], src=[E('Enzymatic_browning'), E('Polyphenol_oxidase'), E('Ascorbic_acid')],
b='''
Gọt một quả táo, cắt đôi quả chuối hay quả bơ rồi để trên bàn, chỉ chừng **5–10 phút** sau bề mặt đã ngả sang màu nâu. Hiện tượng quen thuộc này có tên khoa học là **hóa nâu do enzyme** (enzymatic browning).

## Thủ phạm: enzyme gặp oxy

Bên trong tế bào của táo, lê, chuối, khoai tây, bơ… có hai thành phần được **cất ở hai ngăn riêng**:

- Các hợp chất **polyphenol** (chất chống oxy hóa tự nhiên).
- Enzyme **polyphenol oxidase (PPO)**.

Khi còn nguyên vẹn, chúng không gặp nhau. Nhưng khi ta **cắt, gọt hay làm dập** quả, thành tế bào bị phá vỡ. Enzyme PPO tiếp xúc với polyphenol và **oxy trong không khí**, biến polyphenol thành các chất gọi là **quinone**. Quinone tiếp tục kết hợp với nhau tạo thành **melanin** – sắc tố màu nâu, cùng họ với sắc tố tạo màu da và tóc của con người.

Vì vậy, chỗ nào bị **dập** trên quả chuối cũng thâm đen dù vỏ chưa bị bóc: tế bào bên trong đã vỡ.

## Thâm có ăn được không?

Có. Phần bị thâm do enzyme **không độc**, chỉ hơi kém ngon, mềm hơn và giảm một ít vitamin C. Nó khác với **nấm mốc** hay **thối rữa** do vi sinh vật – những trường hợp đó nên bỏ đi.

Thú vị là con người lại **cố tình** dùng chính phản ứng này: màu nâu của **trà đen**, **ca cao** hay **nho khô** một phần đến từ quá trình hóa nâu do enzyme.

## Mẹo giữ trái cây không bị thâm

Muốn chặn phản ứng, chỉ cần "đánh" vào một trong ba yếu tố: enzyme, oxy hoặc độ pH.

1. **Vắt chanh**: vitamin C (axit ascorbic) biến quinone trở lại thành polyphenol, còn môi trường chua làm enzyme hoạt động kém đi.
2. **Ngâm nước muối loãng**: ion chloride ức chế enzyme PPO. Nhớ rửa lại bằng nước sạch.
3. **Ngâm nước lạnh hoặc bọc kín**: hạn chế tiếp xúc với oxy.
4. **Để tủ lạnh**: nhiệt độ thấp làm enzyme chậm lại.
5. **Chần nhanh qua nước sôi**: nhiệt độ cao phá hủy enzyme (cách hay dùng với rau củ trước khi cấp đông).

## Vì sao dưa hấu, cam không bị thâm?

Những loại quả như **cam, chanh, dưa hấu** có rất ít enzyme PPO, hoặc chứa nhiều **vitamin C** tự nhiên, nên dù cắt ra để lâu vẫn giữ được màu. Các nhà khoa học thậm chí đã tạo ra giống táo **Arctic** bằng cách "tắt" gen tạo PPO, giúp táo cắt ra không bị thâm.
'''),

dict(c='trai-dat', t='Dự báo thời tiết được làm như thế nào?', img='weather forecast satellite map',
d='Mỗi bản tin dự báo thời tiết là kết quả của hàng triệu số đo từ trạm mặt đất, bóng thám không, vệ tinh và các siêu máy tính giải phương trình vật lý của khí quyển.',
tags=['thời tiết', 'dự báo', 'vệ tinh', 'siêu máy tính'], src=[E('Weather_forecasting'), E('Numerical_weather_prediction'), E('Radiosonde')],
b='''
Câu "ngày mai trời có mưa không?" nghe đơn giản, nhưng để trả lời, các nhà khí tượng phải theo dõi **cả bầu khí quyển của Trái Đất** cùng lúc.

## Bước 1: Đo đạc khắp nơi

Dữ liệu được thu thập liên tục từ:

- **Trạm khí tượng mặt đất**: đo nhiệt độ, độ ẩm, áp suất, gió, lượng mưa. Việt Nam có hàng trăm trạm như vậy.
- **Bóng thám không** (radiosonde): quả bóng chứa khí heli mang theo thiết bị đo, bay lên cao tới khoảng **30 km**. Trên thế giới, gần **900 điểm** thả bóng mỗi ngày, thường vào 0 giờ và 12 giờ giờ quốc tế.
- **Vệ tinh khí tượng**: chụp mây, đo nhiệt độ mặt biển, hơi nước trong không khí.
- **Radar thời tiết**: "nhìn" thấy các đám mây mưa, giông trong bán kính vài trăm km.
- **Máy bay, tàu biển, phao** trên đại dương.

## Bước 2: Siêu máy tính "chạy" khí quyển

Bầu khí quyển tuân theo các định luật vật lý về **chuyển động, nhiệt và độ ẩm**. Các nhà khoa học chia khí quyển thành một **lưới ô vuông** khổng lồ (mỗi ô rộng vài km đến vài chục km, xếp thành nhiều tầng), rồi dùng **siêu máy tính** giải các phương trình để tính trạng thái của từng ô sau mỗi vài phút.

Phương pháp này gọi là **dự báo thời tiết số trị**. Ý tưởng có từ năm 1922 của nhà khoa học Anh **Lewis Fry Richardson**, nhưng phải đến năm **1950**, với máy tính điện tử ENIAC, mới thực hiện được bản dự báo đầu tiên.

## Bước 3: Dự báo viên tổng hợp

Máy tính cho ra nhiều kết quả khác nhau. Các trung tâm lớn chạy **dự báo tổ hợp**: chạy cùng một mô hình hàng chục lần với số liệu đầu vào hơi khác nhau. Nếu phần lớn các lần chạy đều cho mưa, khả năng mưa cao.

Đó là lý do bản tin hay nói "**khả năng mưa 70%**": nghĩa là trong những điều kiện tương tự, khoảng 7/10 lần sẽ có mưa ở khu vực đó.

Cuối cùng, **dự báo viên** dựa trên kinh nghiệm về địa hình, mùa và kết quả của nhiều mô hình để đưa ra bản tin.

## Vì sao không dự báo chính xác được mãi?

Khí quyển là một **hệ hỗn loạn**: sai lệch rất nhỏ ban đầu có thể lớn dần theo thời gian – chính là "**hiệu ứng cánh bướm**" do nhà khí tượng **Edward Lorenz** phát hiện. Ngày nay:

- Dự báo **3 ngày** tới khá tin cậy.
- Dự báo **7 ngày** có độ chính xác tương đương dự báo 3 ngày của những năm 1980.
- Sau khoảng **10–14 ngày**, dự báo chi tiết gần như không còn giá trị, chỉ nói được xu hướng chung.

Gần đây, các mô hình **trí tuệ nhân tạo** học từ hàng chục năm số liệu đã bắt đầu cho kết quả ngang hoặc tốt hơn mô hình truyền thống, mở ra một chương mới cho ngành dự báo.
'''),

dict(c='sinh-hoc', t='Hạt giống "ngủ" hàng nghìn năm vẫn có thể nảy mầm?', img='date palm seedling',
d='Từ hạt chà là 2.000 năm tuổi ở Israel đến hạt sen cổ ở Trung Quốc, nhiều hạt giống có thể "ngủ đông" rất lâu rồi vẫn nảy mầm. Bí mật nằm ở trạng thái ngủ nghỉ của hạt.',
tags=['thực vật', 'hạt giống', 'nảy mầm', 'kỷ lục'], src=[E('Judean_date_palm'), E('Seed_dormancy'), E('Svalbard_Global_Seed_Vault')],
b='''
Năm **2005**, các nhà khoa học Israel gieo một hạt chà là được tìm thấy trong khu khảo cổ **pháo đài Masada**. Hạt đã khoảng **2.000 năm tuổi**. Thật bất ngờ, nó **nảy mầm** và lớn thành một cây chà là được đặt tên là **Methuselah**. Đến năm 2020, các nhà khoa học còn trồng thêm được vài cây từ những hạt cổ khác.

## Hạt giống là một "con tàu" sinh tồn

Mỗi hạt giống chứa:

- Một **phôi** – cây con thu nhỏ.
- Một kho **chất dinh dưỡng** (tinh bột, dầu, protein).
- Một **vỏ hạt** bảo vệ.

Khi hạt chín và khô đi, lượng nước trong hạt giảm xuống chỉ còn khoảng **5–15%**. Hoạt động sống gần như dừng lại, hạt bước vào trạng thái **ngủ nghỉ** (dormancy). Ít nước thì các phản ứng hóa học diễn ra cực chậm, phôi tiêu hao rất ít năng lượng.

## Khi nào hạt "thức dậy"?

Hạt chỉ nảy mầm khi gặp đủ điều kiện: **nước, nhiệt độ thích hợp, oxy**, đôi khi cả **ánh sáng**. Nhiều loài còn có "khóa an toàn" riêng:

- Có hạt cần trải qua **mùa đông lạnh** mới chịu nảy mầm.
- Có hạt cần **lửa cháy rừng** hoặc khói mới mở vỏ.
- Có hạt phải đi qua **dạ dày động vật** để vỏ mềm ra.

Nhờ vậy, cây con chỉ mọc vào thời điểm có cơ hội sống sót cao nhất.

## Những hạt giống "thọ" nhất

- **Hạt sen** tìm thấy dưới lòng hồ cạn ở Đông Bắc Trung Quốc, khoảng **1.300 năm tuổi**, vẫn nảy mầm được. Vỏ hạt sen rất cứng và kín nước.
- **Cây Silene stenophylla**: năm 2012, các nhà khoa học Nga hồi sinh được loài hoa này từ mô quả trong hang sóc bị chôn trong **băng vĩnh cửu Siberia** khoảng **32.000 năm**. Đây là trường hợp cây được hồi sinh từ mô cổ nhất từng biết.

Tuy vậy, đa số hạt giống thông thường chỉ giữ được sức sống vài năm đến vài chục năm.

## "Két sắt ngày tận thế" cho hạt giống

Hiểu được khả năng ngủ của hạt, con người xây dựng các **ngân hàng hạt giống**. Nổi tiếng nhất là **Kho hạt giống toàn cầu Svalbard** ở Na Uy, đào sâu trong núi gần Bắc Cực, giữ hạt ở **-18°C**. Kho lưu giữ hơn **một triệu mẫu hạt** từ khắp thế giới – như một bản sao lưu cho nông nghiệp của loài người.
'''),

dict(c='suc-khoe', t='Thức khuya rồi "ngủ bù" cuối tuần có được không?', img='alarm clock bed night',
d='Ngủ bù vào cuối tuần giúp đỡ mệt, nhưng không xóa được hết tác hại của việc thiếu ngủ kéo dài và còn làm lệch đồng hồ sinh học. Khoa học nói gì về "nợ ngủ"?',
tags=['giấc ngủ', 'đồng hồ sinh học', 'melatonin', 'sức khỏe'], src=[E('Sleep_debt'), E('Circadian_rhythm'), E('Social_jetlag')],
b='''
Cả tuần ngủ 5–6 tiếng mỗi đêm, đến thứ Bảy, Chủ nhật thì ngủ một mạch tới trưa. Rất nhiều người làm vậy với suy nghĩ "**ngủ bù là được**". Thực tế không đơn giản thế.

## "Nợ ngủ" là gì?

Người trưởng thành cần khoảng **7–9 giờ ngủ** mỗi đêm. Nếu chỉ ngủ 6 giờ trong 5 ngày, bạn đang "**nợ**" khoảng 5–10 giờ ngủ. Các nghiên cứu cho thấy thiếu ngủ kéo dài làm:

- Giảm **tập trung, trí nhớ** và khả năng phản xạ – thiếu ngủ nặng có thể nguy hiểm như say rượu khi lái xe.
- Tăng cảm giác **thèm ăn** đồ ngọt, dễ tăng cân.
- Tăng nguy cơ **tiểu đường type 2, tăng huyết áp**, suy giảm miễn dịch.

## Ngủ bù có tác dụng không?

**Có một phần.** Ngủ thêm vào cuối tuần giúp giảm buồn ngủ và mệt mỏi. Nhưng một nghiên cứu năm **2019** của Đại học Colorado (Mỹ) cho thấy: nhóm người thiếu ngủ trong tuần rồi ngủ bù cuối tuần vẫn bị **rối loạn đường huyết** và **ăn vặt buổi tối nhiều hơn**, gần như không khác nhóm thiếu ngủ liên tục.

Nói cách khác, ngủ bù giống trả **tiền lãi**, chưa trả được hết **tiền gốc**.

## "Lệch múi giờ xã hội"

Cơ thể có **đồng hồ sinh học** khoảng 24 giờ, điều khiển giờ buồn ngủ qua hormone **melatonin**. Khi ngày thường dậy 6 giờ nhưng cuối tuần ngủ tới 11 giờ, đồng hồ này bị đẩy lùi, giống như bạn vừa bay sang một múi giờ khác. Các nhà khoa học gọi là **social jetlag** (lệch múi giờ xã hội).

Hậu quả quen thuộc: tối Chủ nhật khó ngủ, sáng thứ Hai mệt rũ.

## Ánh sáng màn hình làm khó ngủ thế nào?

Melatonin được tiết ra khi trời tối. Ánh sáng, đặc biệt là **ánh sáng xanh** từ điện thoại, máy tính, làm não tưởng vẫn còn ban ngày và **trì hoãn** tiết melatonin. Lướt điện thoại đến khuya vì thế dễ kéo giờ ngủ trễ dần.

## Lời khuyên

1. **Giữ giờ thức dậy** gần như nhau mỗi ngày, cuối tuần lệch không quá **1 giờ**.
2. Nếu thiếu ngủ, hãy **ngủ trưa ngắn 15–20 phút** hoặc đi ngủ sớm hơn thay vì dậy muộn.
3. Tắt màn hình hoặc bật chế độ ánh sáng ấm **30–60 phút** trước khi ngủ.
4. Ra **ánh nắng buổi sáng** để "chỉnh giờ" đồng hồ sinh học.

Giấc ngủ đều đặn mỗi đêm vẫn là cách tốt nhất – không có "khoản vay" nào trả hết được bằng một lần ngủ nướng.
'''),

dict(c='lich-su', t='Vua Lê Thánh Tông và bộ luật Hồng Đức – bộ luật tiến bộ bậc nhất thời phong kiến', img='Le Thanh Tong statue',
d='Ra đời vào thế kỷ 15, bộ Quốc triều hình luật (luật Hồng Đức) nổi bật với nhiều điều khoản bảo vệ phụ nữ và người yếu thế – điều hiếm thấy trong luật pháp phong kiến châu Á.',
tags=['lịch sử Việt Nam', 'nhà Hậu Lê', 'luật pháp', 'Lê Thánh Tông'], src=[W('Lê_Thánh_Tông'), W('Quốc_triều_hình_luật'), E('Lê_Code')],
b='''
**Lê Thánh Tông** (1442–1497), tên thật **Lê Tư Thành**, là vị vua thứ năm của nhà **Hậu Lê**, trị vì **38 năm** (1460–1497). Thời của ông được xem là đỉnh cao của nhà nước phong kiến Đại Việt, và một trong những di sản lớn nhất là bộ **Quốc triều hình luật**, thường gọi là **luật Hồng Đức** (theo niên hiệu Hồng Đức 1470–1497).

## Một bộ luật đồ sộ

Bộ luật được hoàn thiện qua nhiều năm dưới thời Lê Thánh Tông, dựa trên các luật lệ có từ trước và bổ sung thêm. Bản còn lưu lại gồm **6 quyển, 13 chương** với khoảng **722 điều**, bao trùm:

- Hình sự: các tội và hình phạt.
- Dân sự: đất đai, mua bán, vay nợ, thừa kế.
- Hôn nhân gia đình.
- Tố tụng: cách xét xử, thời hạn xét án.

## Điểm tiến bộ: bảo vệ phụ nữ

Trong xã hội phong kiến chịu ảnh hưởng của Nho giáo "trọng nam khinh nữ", luật Hồng Đức có nhiều điều khoản **đặc biệt** cho phụ nữ:

- Con gái được **hưởng thừa kế** ruộng đất của cha mẹ như con trai, kể cả khi không có con trai thì con gái được giữ phần hương hỏa.
- Người vợ có **quyền sở hữu tài sản** riêng và tài sản chung; khi chồng mất, vợ được hưởng một phần tài sản.
- Người vợ được **xin ly hôn** nếu chồng bỏ bê, không đi lại với vợ trong một thời gian nhất định (5 tháng, hoặc 1 năm nếu đã có con).
- Xử phạt nặng tội **xâm hại phụ nữ**.

Nhiều nhà nghiên cứu trong và ngoài nước đánh giá đây là điểm khác biệt nổi bật so với luật nhà Minh, nhà Thanh cùng thời ở Trung Hoa.

## Bảo vệ người yếu thế và chủ quyền

Bộ luật còn có điều khoản:

- Phạt quan lại **không chăm sóc** người già cô đơn, trẻ mồ côi, người tàn tật không nơi nương tựa.
- Giảm hoặc miễn hình phạt cho người **trên 70 tuổi, dưới 15 tuổi**.
- Xử rất nặng tội **đem đất đai** của quốc gia bán cho nước ngoài.

## Ảnh hưởng lâu dài

Luật Hồng Đức được áp dụng suốt hơn **ba thế kỷ**, đến tận cuối thời Lê. Ngoài bộ luật, thời Lê Thánh Tông còn để lại nhiều dấu ấn: tổ chức đều đặn các khoa thi, cho **dựng bia tiến sĩ** ở Văn Miếu (từ năm 1484), hoàn thiện bản đồ **Hồng Đức** – bộ bản đồ đất nước đầu tiên do nhà nước chủ trì vẽ.
'''),

dict(c='lich-su', t='Cuộc đổ bộ Normandy 1944: ngày D thay đổi cục diện Thế chiến II', img='Normandy landing 1944',
d='Sáng 6/6/1944, hơn 150.000 binh sĩ Đồng minh vượt eo biển Manche đổ bộ lên bờ biển Normandy (Pháp). Đây là chiến dịch đổ bộ đường biển lớn nhất lịch sử, mở ra mặt trận phía Tây chống phát xít Đức.',
tags=['lịch sử thế giới', 'Chiến tranh thế giới thứ hai', 'Pháp', 'quân sự'], src=[E('Normandy_landings'), E('Operation_Overlord'), E('Operation_Fortitude')],
b='''
Rạng sáng ngày **6 tháng 6 năm 1944**, hàng nghìn tàu chiến và tàu đổ bộ xuất hiện ngoài khơi vùng **Normandy**, miền Bắc nước Pháp. Ngày ấy được gọi là **D-Day** (ngày D) – khởi đầu của **Chiến dịch Overlord**, chiến dịch giải phóng Tây Âu khỏi phát xít Đức.

## Quy mô chưa từng có

Chỉ riêng ngày đầu tiên:

- Khoảng **156.000 binh sĩ** Mỹ, Anh, Canada và các nước Đồng minh đổ bộ lên bờ hoặc nhảy dù xuống phía sau phòng tuyến.
- Gần **7.000 tàu thuyền** và hơn **11.000 máy bay** tham gia.
- Bờ biển dài khoảng **80 km** được chia thành **5 bãi**: Utah, Omaha (quân Mỹ), Gold, Sword (quân Anh) và Juno (quân Canada).

## Đánh lừa đối phương

Quân Đức biết Đồng minh sẽ đổ bộ, nhưng **không biết ở đâu**. Đồng minh tổ chức chiến dịch nghi binh **Fortitude**: dựng cả một "**đạo quân ma**" với xe tăng bơm hơi, máy bay giả bằng gỗ, tín hiệu radio giả… ở Đông Nam nước Anh, khiến Đức tin rằng cuộc tấn công chính sẽ diễn ra ở **Pas-de-Calais** – nơi eo biển hẹp nhất.

Ngay cả khi cuộc đổ bộ đã bắt đầu, nhiều chỉ huy Đức vẫn nghĩ Normandy chỉ là đòn nghi binh và giữ quân dự bị ở Calais thêm nhiều tuần.

## Thời tiết – một "nhân vật" quan trọng

Cuộc đổ bộ cần **trăng sáng, thủy triều thấp lúc rạng đông và biển lặng**. Ban đầu dự kiến ngày 5/6, nhưng bão lớn buộc tướng **Dwight Eisenhower**, tư lệnh tối cao Đồng minh, phải hoãn. Các nhà khí tượng dự báo một "khoảng lặng" ngắn vào ngày 6/6, và Eisenhower quyết định tấn công. Trong khi đó, phía Đức cho rằng thời tiết quá xấu, nhiều sĩ quan rời vị trí – kể cả thống chế **Rommel** về Đức dự sinh nhật vợ.

## Cái giá đắt

Bãi **Omaha** là nơi khốc liệt nhất: sóng lớn, công sự Đức còn nguyên vẹn sau các đợt ném bom, quân Mỹ chịu thương vong nặng ngay trên bờ cát. Ước tính Đồng minh có khoảng **10.000 người thương vong** trong ngày D, trong đó khoảng 4.400 người tử trận.

## Ý nghĩa

Chỉ trong vài tuần, hơn **một triệu binh sĩ** Đồng minh đã lên bờ. Ngày **25/8/1944**, Paris được giải phóng. Cùng với các cuộc tiến công của Liên Xô ở mặt trận phía Đông, cuộc đổ bộ Normandy khiến nước Đức phải chiến đấu trên hai mặt trận, góp phần dẫn tới sự đầu hàng của phát xít Đức vào **tháng 5/1945**.
'''),

dict(c='lich-su', t='Người băng Ötzi – xác ướp 5.300 năm kể chuyện thời đồ đồng', img='Otzi iceman',
d='Năm 1991, hai du khách phát hiện một thi thể trong băng trên dãy Alps. Hóa ra đó là người đàn ông sống cách đây khoảng 5.300 năm, mang theo cả quần áo, rìu đồng và… một mũi tên trong vai.',
tags=['khảo cổ', 'xác ướp', 'thời tiền sử', 'châu Âu'], src=[E('Ötzi'), E('South_Tyrol_Museum_of_Archaeology')],
b='''
Ngày **19/9/1991**, hai du khách người Đức leo núi ở vùng **Ötztal Alps**, biên giới Áo – Ý, thấy một thi thể nhô lên khỏi lớp băng đang tan. Ban đầu, ai cũng nghĩ đó là một người leo núi gặp nạn gần đây. Nhưng các nhà khoa học nhanh chóng nhận ra: người này đã nằm đó khoảng **5.300 năm**.

Ông được đặt tên **Ötzi** (theo tên vùng núi), và trở thành **xác ướp tự nhiên lâu đời nhất được bảo quản nguyên vẹn** ở châu Âu.

## Một "cỗ máy thời gian" hoàn hảo

Khác với xác ướp Ai Cập được ướp bằng hóa chất, Ötzi được **băng tuyết bảo quản tự nhiên**. Nhờ vậy, các nhà khoa học có được những thứ hiếm khi còn sót lại từ thời tiền sử:

- **Quần áo**: mũ lông gấu, áo khoác và xà cạp bằng da dê, cừu; giày bằng da có lót **cỏ khô** để giữ ấm.
- **Rìu đồng** cán gỗ thủy tùng – một món đồ quý giá thời ấy.
- **Dao đá lửa**, cung dài chưa hoàn thiện, ống đựng tên, bộ đồ nhóm lửa.
- Túi đựng **nấm** có tác dụng như "thuốc" và bùi nhùi.

## Ötzi là ai?

Phân tích hiện đại cho thấy:

- Ông cao khoảng **1,6 m**, khoảng **45 tuổi** khi chết.
- Trên da có **61 hình xăm** – những vạch và chữ thập nhỏ, phần lớn ở các khớp xương bị đau. Nhiều nhà khoa học cho rằng đây có thể là một hình thức **chữa bệnh** giống châm cứu.
- Ông bị **đau khớp**, sâu răng, có trứng giun trong ruột.
- Bữa ăn cuối cùng có **thịt dê núi**, thịt hươu và lúa mì cổ, ăn chỉ vài giờ trước khi chết.

## Một vụ án 5.000 năm

Năm **2001**, chụp X-quang phát hiện một **mũi tên đá** cắm sâu trong vai trái của Ötzi, làm đứt động mạch. Ông còn có vết thương ở tay và đầu. Các nhà khoa học kết luận Ötzi đã **bị giết**, có lẽ sau một cuộc xung đột – một trong những "vụ án mạng" cổ nhất được biết đến.

## Ötzi ngày nay

Thi thể Ötzi được lưu giữ tại **Bảo tàng Khảo cổ Nam Tyrol** ở thành phố Bolzano (Ý), trong phòng lạnh mô phỏng điều kiện của sông băng, ở khoảng **-6°C** và độ ẩm gần 100%. Du khách có thể ngắm ông qua một ô cửa nhỏ. Đến nay, Ötzi vẫn tiếp tục là đối tượng của hàng trăm nghiên cứu, từ ADN đến vi khuẩn trong ruột.
'''),

dict(c='lich-su', t='Göbekli Tepe – ngôi đền cổ hơn Stonehenge 6.000 năm', img='Gobekli Tepe pillars',
d='Ở miền Nam Thổ Nhĩ Kỳ, những cột đá khổng lồ chạm khắc thú vật được dựng lên từ khoảng 11.500 năm trước, khi con người còn chưa biết làm nông. Phát hiện này làm thay đổi hiểu biết về sự ra đời của văn minh.',
tags=['khảo cổ', 'thời tiền sử', 'Thổ Nhĩ Kỳ', 'di sản UNESCO'], src=[E('Göbekli_Tepe'), E('Pre-Pottery_Neolithic_A')],
b='''
Trên một ngọn đồi ở tỉnh **Şanlıurfa**, miền Đông Nam **Thổ Nhĩ Kỳ**, có một địa điểm tên là **Göbekli Tepe** (nghĩa là "đồi bụng phệ"). Từ năm **1995**, nhóm khảo cổ do nhà nghiên cứu Đức **Klaus Schmidt** dẫn đầu bắt đầu khai quật, và những gì họ tìm thấy đã khiến giới khảo cổ sửng sốt.

## Những cột đá khổng lồ

Dưới lòng đồi là các **vòng tròn** lớn gồm những **cột đá vôi hình chữ T**, cao tới **5–6 m**, nặng hàng tấn. Nhiều cột được chạm khắc:

- Thú vật: **cáo, lợn rừng, rắn, kền kền, bọ cạp**…
- Có cột mang hình **cánh tay, bàn tay** và thắt lưng, cho thấy chúng có thể tượng trưng cho **con người** hoặc thần linh.

## Cổ đến mức khó tin

Định tuổi bằng **carbon phóng xạ** cho thấy các công trình sớm nhất có từ khoảng **9.500 năm trước Công nguyên** – tức khoảng **11.500 năm** trước. Để so sánh:

- **Stonehenge** (Anh): khoảng 3.000 năm TCN.
- **Kim tự tháp Giza** (Ai Cập): khoảng 2.500 năm TCN.
- Chữ viết đầu tiên: khoảng 3.200 năm TCN.

Göbekli Tepe được dựng lên khi con người **chưa có đồ gốm**, chưa có kim loại, chưa có bánh xe – và theo hiểu biết lúc khai quật, vẫn đang sống bằng **săn bắt, hái lượm**.

## Đảo ngược câu hỏi "cái nào có trước"

Quan điểm truyền thống cho rằng con người phải **làm nông, định cư** trước, có lương thực dư thừa rồi mới xây đền đài. Göbekli Tepe gợi ý điều ngược lại: có thể chính nhu cầu **tụ họp, tế lễ** đã thúc đẩy con người ở lại một chỗ, từ đó dẫn tới nông nghiệp. Thật trùng hợp, khu vực xung quanh là một trong những nơi **lúa mì** được thuần hóa sớm nhất thế giới.

Klaus Schmidt từng có một câu nói nổi tiếng: "**Đầu tiên là ngôi đền, sau đó mới là thành phố.**"

## Những tranh luận mới

Các cuộc khai quật gần đây tìm thấy dấu vết **nhà ở**, bể chứa nước và công cụ xay hạt, cho thấy có thể đã có người **sống thường xuyên** ở đây, không chỉ là nơi hành lễ. Cuộc tranh luận vẫn đang tiếp diễn – và mới chỉ một phần nhỏ của khu di tích được khai quật.

Năm **2018**, Göbekli Tepe được UNESCO công nhận là **Di sản thế giới**.
'''),

dict(c='lich-su', t='Hang Lascaux – "nhà nguyện Sistine" của người tiền sử', img='Lascaux cave painting',
d='Năm 1940, bốn thiếu niên Pháp tình cờ phát hiện một hang động có gần 2.000 hình vẽ bò rừng, ngựa, hươu… từ khoảng 17.000 năm trước. Đây là một trong những kiệt tác nghệ thuật cổ nhất của loài người.',
tags=['khảo cổ', 'thời tiền sử', 'nghệ thuật', 'Pháp'], src=[E('Lascaux'), E('Cave_painting')],
b='''
Tháng **9 năm 1940**, ở vùng **Dordogne**, miền Tây Nam nước Pháp, chàng thiếu niên **Marcel Ravidat** cùng ba người bạn đi tìm con chó bị lọt xuống một cái hố. Chui xuống theo, họ bước vào một hang động mà trên vách là những **con vật khổng lồ** được vẽ bằng màu đỏ, đen, vàng. Đó là **hang Lascaux**.

## Gần 2.000 hình vẽ

Các nhà khoa học đã thống kê khoảng **600 hình vẽ** và gần **1.500 hình khắc** trên vách hang. Chúng có tuổi khoảng **17.000 năm**, thuộc thời kỳ **Đồ đá cũ muộn**. Nổi bật là:

- **Phòng Bò Mộng** (Hall of the Bulls): những con bò rừng **auroch** dài tới hơn **5 m**.
- Ngựa, hươu đực với gạc lớn, bò bison, dê núi, mèo lớn.
- Rất ít hình người. Nổi tiếng nhất là cảnh bí ẩn một **người đầu chim** nằm cạnh một con bò bison bị thương.

## Người xưa vẽ bằng gì?

Họa sĩ tiền sử dùng:

- Màu từ **khoáng chất**: đất son (oxit sắt) cho màu đỏ, vàng; **mangan** và than cho màu đen.
- Cọ làm từ lông thú, rêu; hoặc **thổi màu** qua ống xương rỗng.
- Đèn đốt **mỡ động vật** để chiếu sáng trong hang tối.
- **Giàn giáo** gỗ để vẽ lên trần cao – người ta còn tìm thấy lỗ cắm cột trên vách.

Họ còn tận dụng **các chỗ lồi lõm** của vách đá để con vật trông như có khối, và vẽ chân chồng lên nhau để gợi cảm giác **chuyển động**.

## Vẽ để làm gì?

Đến nay vẫn chưa có câu trả lời chắc chắn. Các giả thuyết gồm: nghi lễ cầu may cho **săn bắn**, hoạt động tâm linh của **pháp sư**, kể chuyện, hay thậm chí là **lịch** theo mùa sinh sản của thú.

## Đóng cửa để bảo vệ

Lascaux mở cửa đón khách từ năm **1948**. Chỉ sau 15 năm, hơi thở và nhiệt của hơn **một nghìn du khách mỗi ngày** làm thay đổi độ ẩm, khí CO₂, khiến **rêu, nấm mốc** phát triển trên tranh. Năm **1963**, hang bị **đóng cửa vĩnh viễn** với công chúng.

Thay vào đó, người Pháp xây dựng các **bản sao** chính xác đến từng milimet. Bản sao mới nhất, **Lascaux IV**, mở cửa năm **2016**. Năm **1979**, Lascaux cùng các hang động trong thung lũng Vézère được UNESCO công nhận là **Di sản thế giới**.
'''),
]

write(items, '2026-12-09', per_day=3)
