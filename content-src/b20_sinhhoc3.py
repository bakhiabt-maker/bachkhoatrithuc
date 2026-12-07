from mk import write, E, W

items = [
dict(c='sinh-hoc', t='Cá thở dưới nước bằng cách nào?', img='fish gills',
d='Mang cá có hàng nghìn sợi mảnh chứa mạch máu, lấy oxy hòa tan trong nước theo cơ chế "dòng chảy ngược" cực kỳ hiệu quả.',
tags=['cá', 'mang', 'hô hấp'], src=[E('Gill'), E('Countercurrent_exchange')],
b='''
Nước chứa oxy, nhưng ít hơn không khí rất nhiều, thường chỉ khoảng 1/30 hoặc ít hơn. Vậy mà cá vẫn bơi lội khỏe mạnh suốt đời dưới nước. Bí mật nằm ở bộ mang tinh vi.

## Cấu tạo của mang

Hai bên đầu cá có các **cung mang**, mỗi cung mang mang hàng trăm **sợi mang** mảnh như lược. Trên mỗi sợi mang lại có vô số **phiến mang** nhỏ hơn, mỏng chỉ vài tế bào, chứa đầy mao mạch. Cấu trúc nhiều tầng này tạo ra diện tích bề mặt rất lớn để trao đổi khí.

## Nước chảy một chiều

Cá há miệng hớp nước, rồi khép miệng và đẩy nước qua mang, thoát ra ngoài qua khe mang. Nước luôn chảy theo **một chiều** qua mang, khác với phổi của con người, nơi không khí đi vào và ra cùng một đường.

Một số loài cá như cá ngừ, nhiều loài cá mập phải **bơi liên tục** với miệng mở để nước tự chảy qua mang. Nếu ngừng bơi, chúng có thể bị ngạt.

## Cơ chế dòng chảy ngược

Điều làm mang cá đặc biệt hiệu quả là máu trong phiến mang chảy **ngược chiều** với dòng nước. Nhờ vậy, dọc suốt chiều dài phiến mang, nước luôn có nồng độ oxy cao hơn máu một chút, giúp oxy liên tục khuếch tán vào máu. Mang cá có thể lấy được phần lớn lượng oxy hòa tan trong nước chảy qua, hiệu quả cao hơn nhiều so với nếu hai dòng chảy cùng chiều.

## Vì sao cá chết khi lên cạn?

Trên cạn có rất nhiều oxy, nhưng cá vẫn chết ngạt. Lý do là khi ra khỏi nước, các sợi mang mềm mại xẹp xuống, dính vào nhau, làm diện tích bề mặt giảm mạnh. Mang cũng nhanh chóng bị khô và không thể trao đổi khí.

## Cá cũng có thể "chết đuối"

Nghe có vẻ lạ, nhưng cá có thể chết ngạt trong nước khi nước thiếu oxy. Điều này xảy ra ở ao hồ ô nhiễm, nước quá nóng (nước ấm chứa ít oxy hơn), hoặc khi tảo phát triển bùng nổ rồi chết và phân hủy, tiêu thụ hết oxy. Đó là lý do bể cá cảnh cần máy sục khí, và cá trong ao thường nổi đầu đớp không khí vào sáng sớm những ngày oi bức.

## Những loài cá biết thở không khí

Một số loài cá có thể thở không khí, rất quen thuộc ở Việt Nam:

- **Cá lóc (cá quả), cá rô đồng** có cơ quan hô hấp phụ, sống được ở ao tù thiếu oxy và có thể sống khá lâu khi ra khỏi nước.
- **Cá thòi lòi** ở rừng ngập mặn bò lên bùn, thở qua da và khoang miệng.
- **Cá phổi** ở châu Phi, Nam Mỹ, Úc có phổi thực sự, có thể sống trong lớp bùn khô suốt mùa hạn.
'''),
dict(c='sinh-hoc', t='Sâu biến thành bướm: điều gì xảy ra bên trong cái kén?', img='monarch butterfly chrysalis emerging',
d='Trong nhộng, cơ thể sâu bị phân giải phần lớn thành một "món súp" tế bào, rồi những nhóm tế bào đặc biệt xây dựng lại thành con bướm.',
tags=['bướm', 'biến thái', 'côn trùng'], src=[E('Metamorphosis'), E('Pupa'), E('Imaginal_disc')],
b='''
Một con sâu béo tròn, bò chậm chạp và chỉ biết ăn lá, vài tuần sau lại trở thành con bướm có đôi cánh rực rỡ bay lượn giữa vườn hoa. Đây là một trong những biến đổi ngoạn mục nhất của tự nhiên: **biến thái hoàn toàn**.

## Bốn giai đoạn của cuộc đời

1. **Trứng**: bướm mẹ đẻ trứng trên loại lá cây mà sâu non sẽ ăn.
2. **Sâu (ấu trùng)**: giai đoạn ăn và lớn. Sâu có thể tăng kích thước lên hàng nghìn lần, lột xác nhiều lần.
3. **Nhộng**: sâu ngừng ăn, tạo vỏ bọc cứng (ở bướm ngày) hoặc kén tơ (ở nhiều loài bướm đêm).
4. **Bướm trưởng thành**: chui ra khỏi nhộng, giao phối và đẻ trứng.

## "Món súp" trong nhộng

Bên trong nhộng, enzyme tiêu hóa phân giải phần lớn các mô của sâu như cơ, ống tiêu hóa thành một hỗn hợp dạng lỏng giàu dinh dưỡng. Nếu cắt một con nhộng ở giai đoạn này, bạn sẽ thấy chủ yếu là chất lỏng.

Nhưng không phải tất cả đều bị phân giải. Ngay từ khi còn là sâu, trong cơ thể đã có sẵn những nhóm tế bào nhỏ gọi là **đĩa mầm** (imaginal discs), chứa "bản thiết kế" cho các bộ phận của bướm: cánh, chân, râu, mắt. Trong nhộng, các đĩa mầm này lấy dinh dưỡng từ "món súp" và phát triển nhanh chóng, xây dựng nên cơ thể bướm hoàn toàn mới.

Một số cơ quan như hệ thần kinh không bị phân giải hoàn toàn mà được tái cấu trúc.

## Bướm có nhớ thời làm sâu?

Thí nghiệm năm 2008 của các nhà khoa học tại Đại học Georgetown (Mỹ) cho thấy điều thú vị. Họ huấn luyện sâu của một loài bướm đêm tránh một mùi hương bằng cách cho kèm với điện giật nhẹ. Sau khi biến thành bướm, nhiều con vẫn tránh mùi hương đó. Như vậy, một phần ký ức có thể "sống sót" qua quá trình biến thái.

## Vì sao phải biến thái?

Biến thái hoàn toàn giúp con non và con trưởng thành **không cạnh tranh** thức ăn và nơi ở với nhau. Sâu chuyên ăn lá để lớn, bướm hút mật hoa và di chuyển xa để tìm bạn đời, đẻ trứng. Đây có lẽ là lý do khoảng 3/4 số loài côn trùng, bao gồm bướm, bọ cánh cứng, ruồi, ong, kiến, đều có biến thái hoàn toàn.

## Đừng "giúp" bướm ra khỏi kén

Khi bướm chui ra, nó phải vật lộn khá lâu. Quá trình này giúp đẩy dịch từ thân vào các mạch trên cánh để cánh căng ra. Nếu ta cắt kén giúp, bướm có thể không bao giờ bay được.
'''),
dict(c='sinh-hoc', t='Cây ăn thịt bắt mồi như thế nào?', img='Venus flytrap',
d='Cây bắt ruồi có thể "đếm" số lần chạm, cây nắp ấm dùng bẫy trơn trượt. Chúng ăn côn trùng vì sống ở nơi đất nghèo dinh dưỡng.',
tags=['cây ăn thịt', 'cây nắp ấm', 'thực vật'], src=[E('Carnivorous_plant'), E('Venus_flytrap'), E('Nepenthes')],
b='''
Trong thế giới thực vật, thường là động vật ăn cây. Nhưng có hơn 800 loài cây đã "đảo ngược" luật chơi: chúng bẫy và tiêu hóa côn trùng, thậm chí cả ếch nhái, chuột nhỏ. Đó là **cây ăn thịt**.

## Vì sao cây phải ăn thịt?

Cây ăn thịt vẫn quang hợp để tạo năng lượng như cây bình thường. Nhưng chúng thường sống ở những nơi **đất rất nghèo dinh dưỡng**, như đầm lầy than bùn, đất cát chua, vách đá ẩm, nơi thiếu nitơ và phốt pho. Côn trùng là nguồn bổ sung những chất dinh dưỡng quý giá này.

## Cây bắt ruồi: chiếc bẫy biết "đếm"

Cây bắt ruồi (*Dionaea muscipula*) mọc tự nhiên chỉ ở một vùng nhỏ thuộc bang North Carolina và South Carolina (Mỹ). Mỗi chiếc lá có hai thùy như hàm răng, mặt trong có vài sợi lông cảm ứng.

- Khi côn trùng chạm vào **một** sợi lông, bẫy chưa đóng.
- Nếu có lần chạm **thứ hai** trong khoảng 20–30 giây, bẫy sập lại trong khoảng 0,1 giây.
- Sau khi đóng, nếu con mồi tiếp tục giãy giụa chạm vào lông thêm nhiều lần, cây mới đóng chặt và tiết dịch tiêu hóa.

Cơ chế "đếm" này giúp cây không lãng phí năng lượng vì những hạt mưa hay mảnh lá rơi vào. Các nhà khoa học đã phát hiện mỗi lần chạm tạo ra một tín hiệu điện trong lá, giống như xung thần kinh ở động vật.

## Cây nắp ấm: chiếc bình trơn trượt

Cây nắp ấm (*Nepenthes*) phổ biến ở vùng nhiệt đới châu Á, trong đó có Việt Nam. Đầu lá biến thành chiếc "bình" có nắp, chứa dịch tiêu hóa.

- Miệng bình có màu sắc hấp dẫn và tiết mật ngọt dụ côn trùng.
- Vành miệng bình cực kỳ trơn, đặc biệt khi ẩm. Côn trùng đậu lên sẽ trượt chân rơi vào bên trong.
- Thành trong bình trơn láng, côn trùng không thể bò ra.

Một số loài nắp ấm khổng lồ ở Borneo có bình đủ lớn để thỉnh thoảng bẫy cả chuột nhỏ. Thú vị hơn, có loài nắp ấm "hợp tác" với chuột chù núi: chuột ăn mật ở nắp rồi đi vệ sinh vào bình, cung cấp phân bón cho cây.

## Những kiểu bẫy khác

- **Cây gọng vó** (*Drosera*): lá có lông tiết giọt dính lấp lánh như sương, côn trùng dính vào sẽ bị lá từ từ cuộn lại.
- **Cây rong bắt mồi** (*Utricularia*): sống dưới nước, có những túi nhỏ hút con mồi vào trong khoảng một phần nghìn giây, một trong những chuyển động nhanh nhất của giới thực vật.

## Bảo tồn

Nhiều loài cây ăn thịt đang bị đe dọa do mất môi trường sống và bị khai thác quá mức để bán làm cây cảnh. Nếu muốn trồng, hãy mua cây được nhân giống trong vườn ươm hợp pháp.
'''),
dict(c='sinh-hoc', t='Vì sao chó thè lưỡi thở hổn hển khi nóng?', img='dog panting tongue',
d='Chó có rất ít tuyến mồ hôi trên da. Thở hổn hển giúp nước bay hơi từ lưỡi và đường hô hấp, mang nhiệt ra khỏi cơ thể.',
tags=['chó', 'điều hòa thân nhiệt', 'thú cưng'], src=[E('Panting'), E('Thermoregulation_in_dogs')],
b='''
Sau khi chạy nhảy hoặc vào ngày nắng nóng, chú chó nhà bạn thường thè dài lưỡi và thở hổn hển liên tục. Đó không phải chó đang mệt lả, mà là cách nó "bật điều hòa" cho cơ thể.

## Chó ít đổ mồ hôi

Con người có hàng triệu tuyến mồ hôi phân bố khắp cơ thể. Khi nóng, mồ hôi bay hơi trên da và mang theo nhiệt. Chó thì khác: chúng có rất ít tuyến mồ hôi có tác dụng làm mát, chủ yếu ở **đệm bàn chân**. Đó là lý do đôi khi bạn thấy dấu chân ướt của chó trên sàn trong ngày nóng. Lớp lông dày cũng khiến việc tỏa nhiệt qua da kém hiệu quả.

## Thở hổn hển: làm mát bằng bay hơi

Khi thở hổn hển, chó hít thở nhanh và nông, có thể lên tới hàng trăm nhịp mỗi phút. Luồng không khí liên tục đi qua lưỡi, khoang miệng và đường hô hấp ẩm ướt, làm nước bay hơi. Quá trình bay hơi lấy đi nhiệt, giúp hạ nhiệt độ máu chảy qua các khu vực này.

Thở nông giúp chó trao đổi không khí ở đường hô hấp trên mà không làm thay đổi quá nhiều lượng CO₂ trong máu.

## Mũi và tai cũng tham gia

Mũi chó có cấu trúc giúp làm mát không khí hít vào. Các mạch máu ở tai cũng giãn ra để tỏa nhiệt. Thân nhiệt bình thường của chó khoảng 38–39°C, cao hơn người một chút.

## Coi chừng sốc nhiệt

Chó dễ bị **sốc nhiệt** hơn người, đặc biệt là:

- Các giống mặt ngắn, mũi tịt như Pug, Bulldog, Shih Tzu, vì đường thở hẹp, khó làm mát.
- Chó lông dày, chó già, chó béo phì, chó con.

Dấu hiệu nguy hiểm: thở hổn hển dữ dội, chảy dãi nhiều, lưỡi và nướu đỏ sẫm hoặc tím tái, loạng choạng, nôn mửa, co giật. Khi đó, cần đưa chó vào chỗ mát, làm ướt cơ thể bằng nước mát (không dùng nước đá) và đưa ngay tới bác sĩ thú y.

## Bảo vệ thú cưng ngày nắng nóng

- **Tuyệt đối không để chó trong ô tô đóng cửa**, dù chỉ vài phút. Nhiệt độ trong xe có thể tăng rất nhanh.
- Luôn có nước sạch, chỗ râm mát.
- Dắt chó đi dạo vào sáng sớm hoặc chiều tối, tránh để chó đi trên mặt đường nhựa nóng có thể làm bỏng đệm chân.
- Không cạo trọc lông với các giống chó có lớp lông kép, vì lớp lông giúp cách nhiệt.
'''),
dict(c='sinh-hoc', t='Cú mèo xoay đầu gần 270 độ mà không bị đứt mạch máu', img='owl head rotation',
d='Mắt cú mèo hình ống, không đảo được trong hốc mắt. Để bù lại, chúng có cổ siêu linh hoạt và hệ thống mạch máu đặc biệt.',
tags=['cú mèo', 'chim', 'giải phẫu'], src=[E('Owl'), ('de Kok-Mercado et al., Science (2013) – Adaptations in the owl head', 'https://doi.org/10.1126/science.1230677')],
b='''
Cú mèo có thể quay đầu ra phía sau lưng, thậm chí xoay tới khoảng **270 độ** mà không cần di chuyển cơ thể. Nếu con người cố làm điều tương tự, mạch máu ở cổ có thể bị tổn thương nghiêm trọng. Cú mèo làm được nhờ những thích nghi đặc biệt.

## Mắt hình ống, không đảo được

Mắt cú mèo rất to so với hộp sọ, giúp thu nhận nhiều ánh sáng để săn mồi ban đêm. Nhưng mắt của chúng không tròn như mắt người mà có dạng **hình ống**, được giữ cố định bởi những vòng xương gọi là vòng xương củng mạc. Cú mèo gần như không thể đảo mắt sang hai bên.

Để nhìn xung quanh, cú buộc phải xoay cả đầu.

## Cổ siêu linh hoạt

- Cú mèo có **14 đốt sống cổ**, gấp đôi con người (7 đốt).
- Đầu nối với cột sống chỉ bằng một khớp chẩm, giúp xoay linh hoạt như trục quay.

## Bí mật nằm ở mạch máu

Năm 2013, nhóm nghiên cứu tại Đại học Johns Hopkins (Mỹ), dẫn đầu bởi họa sĩ minh họa y khoa Fabian de Kok-Mercado, đã nghiên cứu cú mèo bằng cách tiêm thuốc cản quang và chụp CT. Họ phát hiện những thích nghi đặc biệt:

- Các lỗ xương nơi động mạch đốt sống đi qua ở cổ cú mèo **rộng hơn nhiều** so với đường kính động mạch, tạo không gian đệm giúp mạch máu không bị chèn ép khi xoay.
- Ở đáy hộp sọ, mạch máu có những đoạn **phình to như túi chứa**, tích trữ máu để duy trì cung cấp cho não và mắt khi cú xoay đầu làm dòng chảy bị cản trở tạm thời.
- Hệ thống mạch máu có nhiều **kết nối thông nhau**, nếu một đường bị chèn ép thì máu vẫn đi qua đường khác.

Những phát hiện này còn giúp các bác sĩ hiểu thêm về chấn thương mạch máu cổ ở người do các cử động xoay đột ngột.

## Thợ săn ban đêm hoàn hảo

Ngoài đôi mắt tinh tường, cú mèo còn có:

- **Thính giác cực nhạy**: ở một số loài, hai tai nằm lệch nhau (một cao một thấp), giúp xác định chính xác vị trí con mồi theo cả chiều ngang lẫn chiều dọc, thậm chí bắt được chuột ẩn dưới lớp tuyết.
- **Mặt hình đĩa** hoạt động như chảo ăng-ten thu âm thanh.
- **Lông cánh có mép răng cưa** mềm mại, giúp bay gần như không tiếng động. Thiết kế này đã truyền cảm hứng cho các kỹ sư làm cánh quạt và cánh máy bay êm hơn.

Ở Việt Nam, cú mèo thường bị gắn với những điều xui xẻo trong dân gian. Thực ra, chúng là "thiên địch" bắt chuột rất hiệu quả, có ích cho nhà nông.
'''),
dict(c='sinh-hoc', t='Rùa biển tìm về đúng bãi biển nơi mình sinh ra như thế nào?', img='sea turtle hatchlings beach',
d='Sau hàng chục năm lang thang trên đại dương, rùa biển cái quay về gần đúng bãi biển nơi nó nở ra để đẻ trứng, nhờ "đọc" từ trường Trái Đất.',
tags=['rùa biển', 'định hướng', 'từ trường'], src=[E('Sea_turtle'), E('Magnetoreception'), ('Lohmann et al. (2008) – Magnetic maps in animals', 'https://doi.org/10.1073/pnas.0803092105')],
b='''
Một đêm trăng, hàng chục con rùa con vừa nở từ tổ trứng dưới cát, hối hả bò về phía biển. Chỉ khoảng 1 trong 1.000 con sống sót tới tuổi trưởng thành. Và khoảng 20–30 năm sau, những con rùa cái sống sót sẽ bơi hàng nghìn kilômét để trở về **gần đúng bãi biển nơi chúng sinh ra** để đẻ trứng.

## La bàn từ trường

Từ trường Trái Đất thay đổi theo vị trí địa lý: cường độ và góc nghiêng của đường sức từ khác nhau ở mỗi nơi. Mỗi vùng bờ biển vì thế có một **"dấu vân tay từ trường"** riêng.

Các nghiên cứu của nhà sinh học Kenneth Lohmann và cộng sự ở Đại học North Carolina (Mỹ) cho thấy rùa biển con có thể cảm nhận được những đặc điểm này. Khi đặt rùa con vào bể nước với từ trường mô phỏng các vị trí khác nhau ở Đại Tây Dương, chúng tự động bơi theo hướng giúp chúng ở lại trong dòng hải lưu an toàn.

Giả thuyết được nhiều nhà khoa học ủng hộ là rùa con **ghi nhớ** dấu vân tay từ trường của bãi biển nơi chúng nở ra, và dùng nó để tìm về khi trưởng thành.

## Bằng chứng thú vị

Từ trường Trái Đất thay đổi chậm theo thời gian. Một nghiên cứu năm 2015 phân tích dữ liệu làm tổ của rùa biển trong nhiều năm ở Florida (Mỹ) và phát hiện: khi dấu vân tay từ trường dọc bờ biển dịch chuyển, các tổ rùa cũng dịch chuyển theo. Điều này ủng hộ giả thuyết rùa "đọc" từ trường để tìm bãi đẻ.

## Những tín hiệu khác

Khi đến gần bờ, rùa có thể dùng thêm các tín hiệu khác như mùi nước, hướng sóng, ánh sáng. Rùa con mới nở bò về phía biển nhờ hướng về **vùng sáng hơn** ở đường chân trời trên biển, và tránh bóng tối của cây cối, cồn cát trên bờ.

## Đèn điện – mối nguy cho rùa con

Đèn đường, đèn khách sạn, nhà hàng ven biển khiến rùa con bị nhầm hướng, bò vào đất liền thay vì ra biển, chết vì kiệt sức, bị chim, chó ăn thịt hoặc bị xe cán. Nhiều nơi trên thế giới đã quy định tắt hoặc che chắn đèn gần bãi đẻ của rùa.

## Rùa biển ở Việt Nam

Vùng biển Việt Nam có 5 loài rùa biển, như vích (rùa xanh), đồi mồi, quản đồng. **Vườn quốc gia Côn Đảo** là nơi có số lượng rùa biển lên bờ đẻ trứng lớn nhất Việt Nam. Ở đây, cán bộ kiểm lâm và tình nguyện viên di dời trứng vào khu ấp an toàn và thả rùa con về biển. Tất cả các loài rùa biển ở Việt Nam đều được pháp luật bảo vệ; việc buôn bán, sử dụng sản phẩm từ rùa biển như đồ trang sức đồi mồi là vi phạm pháp luật.
'''),
dict(c='sinh-hoc', t='Lươn điện phóng điện mạnh tới mức nào?', img='electric eel',
d='Lươn điện có thể phóng ra điện áp tới khoảng 860 vôn, đủ làm choáng con mồi và cả kẻ thù lớn. Thực ra, chúng không phải là lươn.',
tags=['lươn điện', 'động vật', 'điện sinh học'], src=[E('Electric_eel'), E('Electric_organ_(fish)'), ('de Santana et al., Nature Communications (2019)', 'https://doi.org/10.1038/s41467-019-11690-z')],
b='''
Ở các con sông và đầm lầy vùng Amazon (Nam Mỹ) có một sinh vật có thể phóng ra dòng điện đủ mạnh để làm choáng một con ngựa: **lươn điện**.

## Không phải lươn

Dù tên gọi là lươn, lươn điện thực ra thuộc nhóm **cá dao** (họ Gymnotidae), có quan hệ gần với cá da trơn hơn là với các loài lươn thật. Chúng dài tới khoảng 2 mét, thân trụ, và thường ngoi lên mặt nước để thở không khí, vì phần lớn oxy chúng cần được lấy qua miệng.

## Pin sinh học sống

Khoảng 80% cơ thể lươn điện là **cơ quan phát điện**, được tạo thành từ hàng nghìn tế bào dẹt gọi là **tế bào điện** (electrocyte), xếp chồng lên nhau như những viên pin nối tiếp. Mỗi tế bào chỉ tạo ra khoảng 0,15 vôn, nhưng khi hàng nghìn tế bào cùng phóng điện đồng thời, điện áp được cộng dồn.

Lươn điện có ba cơ quan phát điện:

- Hai cơ quan lớn tạo ra **điện áp cao** để săn mồi và tự vệ.
- Một cơ quan nhỏ tạo **điện áp thấp** để định vị và "nhìn" xung quanh trong làn nước đục, giống như radar.

## Kỷ lục 860 vôn

Năm 2019, các nhà khoa học công bố rằng lươn điện thực ra gồm **ba loài** khác nhau, chứ không phải một như trước đây. Một loài mới, *Electrophorus voltai*, được ghi nhận phóng điện tới khoảng **860 vôn**, cao nhất trong các loài động vật từng biết. Để so sánh, điện lưới gia đình ở Việt Nam là 220 vôn.

## Chiến thuật săn mồi

- Lươn điện phát những xung điện ngắn khiến cơ của con mồi co giật, làm lộ vị trí con mồi đang ẩn nấp.
- Sau đó, nó phóng một loạt xung điện cao áp làm tê liệt con mồi.
- Với con mồi lớn, lươn điện có thể **cuộn thân** quanh con mồi để kẹp nó giữa hai đầu cực của cơ thể, tăng cường độ dòng điện.
- Khi bị đe dọa, lươn điện có thể **nhảy lên khỏi mặt nước**, áp cằm vào kẻ thù để truyền điện trực tiếp vào cơ thể đối phương mà không bị nước làm giảm.

## Cảm hứng cho khoa học

Từ thế kỷ 18, lươn điện đã giúp các nhà khoa học như Alessandro Volta nghiên cứu điện, góp phần vào việc phát minh ra pin điện đầu tiên. Ngày nay, các nhà nghiên cứu đang lấy cảm hứng từ tế bào điện để thiết kế nguồn điện mềm, có thể dùng cho các thiết bị y tế cấy ghép trong cơ thể.
'''),
dict(c='sinh-hoc', t='Những cây cổ thụ già nhất thế giới bao nhiêu tuổi?', img='Great Basin bristlecone pine',
d='Cây thông đuôi chồn ở California có thể hơn 4.800 năm tuổi, sống từ trước khi Kim tự tháp Giza được xây. Có những quần thể cây vô tính còn già hơn nhiều.',
tags=['cây cổ thụ', 'thực vật', 'kỷ lục'], src=[E('Methuselah_(tree)'), E('Pinus_longaeva'), E('Pando_(tree)'), E('Dendrochronology')],
b='''
Có những cây đã sống từ trước khi chữ viết được phổ biến, chứng kiến các đế chế hưng thịnh rồi sụp đổ. Cây cối là những sinh vật sống lâu nhất trên Trái Đất.

## Methuselah – hơn 4.800 năm tuổi

Trên dãy núi White ở bang California (Mỹ), có những cây **thông đuôi chồn Great Basin** (*Pinus longaeva*) mọc trên sườn núi đá vôi khô cằn, gió lạnh khắc nghiệt. Một cây trong số đó, được đặt tên **Methuselah** (theo nhân vật sống lâu nhất trong Kinh Thánh), có tuổi được ước tính hơn **4.800 năm**. Nó đã nảy mầm từ trước khi Đại kim tự tháp Giza được xây dựng.

Vị trí chính xác của Methuselah được giữ bí mật để bảo vệ cây khỏi bị phá hoại.

## Đếm tuổi cây thế nào?

Ở vùng có mùa rõ rệt, mỗi năm cây tạo ra một **vòng gỗ**: gỗ mùa xuân sáng màu, gỗ cuối mùa sẫm màu hơn. Đếm số vòng sẽ biết tuổi cây. Để không phải chặt cây, các nhà khoa học dùng một mũi khoan nhỏ rỗng ruột, lấy ra một lõi gỗ mảnh như chiếc đũa từ vỏ vào tâm.

Ngành nghiên cứu vòng gỗ gọi là **niên đại học vòng cây**. Độ dày mỏng của từng vòng còn cho biết khí hậu năm đó khô hạn hay mưa nhiều, giúp tái hiện lịch sử khí hậu hàng nghìn năm.

## Vì sao thông đuôi chồn sống lâu?

Nghịch lý là chính điều kiện khắc nghiệt giúp chúng sống lâu: cây lớn rất chậm, gỗ cực kỳ đặc và giàu nhựa, chống lại sâu bệnh và nấm mục. Môi trường khô lạnh cũng ít côn trùng, nấm. Khi một phần cây chết, phần còn lại vẫn tiếp tục sống nhờ một dải vỏ còn sống.

## Những "cây" còn già hơn

Nếu tính cả các quần thể cây **vô tính** (nhiều thân cây nối với nhau bằng cùng một hệ rễ, có chung bộ gen):

- **Pando** ở bang Utah (Mỹ) là một quần thể cây dương rung gồm khoảng 47.000 thân cây, nặng ước tính khoảng 6.000 tấn. Mỗi thân cây chỉ sống khoảng 100–130 năm, nhưng hệ rễ chung có thể đã tồn tại hàng nghìn năm, có ước tính lên tới hàng chục nghìn năm.
- **Old Tjikko** ở Thụy Điển là một cây vân sam có thân hiện tại khá trẻ, nhưng hệ rễ được xác định khoảng 9.500 năm tuổi.

## Cây cổ thụ ở Việt Nam

Việt Nam có nhiều cây di sản được công nhận, như những cây thông, cây dầu, cây đa, cây lim, cây sao hàng trăm năm tuổi ở các đình chùa, rừng quốc gia. Ở vùng núi phía Bắc như Hà Giang, Lào Cai có những cây chè Shan tuyết cổ thụ được cho là có tuổi hàng trăm năm. Những cây cổ thụ không chỉ có giá trị sinh thái mà còn gắn liền với văn hóa, ký ức của nhiều thế hệ.
'''),
dict(c='sinh-hoc', t='Vì sao rắn phải lột da?', img='snake shedding skin',
d='Lớp da ngoài của rắn không lớn theo cơ thể và bị mài mòn dần. Rắn lột bỏ cả lớp da cũ, kể cả lớp vảy trong suốt che mắt.',
tags=['rắn', 'lột da', 'bò sát'], src=[E('Moult'), E('Ecdysis'), E('Snake')],
b='''
Đôi khi đi trong vườn hay bụi rậm, bạn có thể bắt gặp một "chiếc áo" rắn trong suốt, nguyên vẹn cả hình dạng vảy. Đó là lớp da mà rắn vừa lột bỏ.

## Lớp áo không co giãn

Lớp ngoài cùng của da rắn được tạo từ **keratin**, chất cũng có trong móng tay, tóc người. Lớp này cứng, bền, bảo vệ rắn khi trườn trên mặt đất, nhưng **không lớn lên** theo cơ thể. Khi rắn lớn lên, lớp da cũ trở nên chật. Ngoài ra, nó cũng bị trầy xước, mài mòn và có thể mang theo ký sinh trùng.

Giải pháp là định kỳ lột bỏ toàn bộ lớp ngoài cũ, thay bằng lớp mới đã hình thành sẵn bên dưới.

## Quá trình lột da

1. **Chuẩn bị**: một lớp da mới phát triển bên dưới lớp cũ. Giữa hai lớp tiết ra một chất dịch giúp chúng tách rời.
2. **Mắt đục**: rắn có một lớp vảy trong suốt che mắt thay cho mí mắt. Khi chuẩn bị lột, chất dịch làm lớp vảy này đục xanh. Rắn lúc này nhìn kém, thường cáu kỉnh, ít ăn và tìm chỗ trốn.
3. **Lột**: vài ngày sau, mắt trong trở lại. Rắn cọ mõm vào đá, cành cây để làm rách lớp da cũ ở quanh miệng, rồi trườn ra, lộn lớp da cũ từ trong ra ngoài như ta lột chiếc tất.

Một lần lột da hoàn chỉnh thường để lại "chiếc áo" nguyên vẹn, có cả lớp vảy che mắt.

## Lột bao nhiêu lần?

Rắn non lớn nhanh nên lột da thường xuyên, có thể vài tuần một lần. Rắn trưởng thành lột ít hơn, khoảng vài lần mỗi năm, tùy loài, chế độ ăn và điều kiện môi trường.

## Không chỉ rắn

- **Thằn lằn** cũng lột da nhưng thường bong ra từng mảng.
- **Côn trùng, cua, tôm** có bộ xương ngoài cứng, cũng phải lột xác để lớn. Cua lột (cua vừa lột vỏ, vỏ còn mềm) là món ăn đặc sản ở nhiều nơi.
- **Con người** cũng liên tục thay da, nhưng theo cách khác: mỗi ngày, ta rụng hàng chục nghìn tế bào da chết, và lớp biểu bì được thay mới hoàn toàn sau khoảng một tháng. Phần lớn bụi trong nhà có chứa một phần tế bào da chết.

## Da rắn trong văn hóa

Vì rắn lột da và "trẻ lại", nhiều nền văn hóa xem rắn là biểu tượng của sự tái sinh, chữa lành. Biểu tượng ngành y với con rắn quấn quanh cây gậy (gậy của thần Asclepius trong thần thoại Hy Lạp) có liên quan đến ý nghĩa này.

> Nếu gặp rắn, hãy giữ khoảng cách, không cố bắt hay đánh. Ở Việt Nam có nhiều loài rắn độc như rắn hổ mang, cạp nia, lục xanh. Khi bị rắn cắn, cần giữ bình tĩnh, hạn chế cử động chi bị cắn và đến cơ sở y tế ngay, không tự rạch, hút nọc hay đắp lá.
'''),
]

write(items, '2026-11-30')
