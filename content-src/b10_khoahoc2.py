from mk import write, E, W

items = [
dict(c='khoa-hoc', t='Vì sao gương đảo trái phải mà không đảo trên dưới?', img='mirror reflection',
d='Đứng trước gương, bạn giơ tay phải thì "người trong gương" giơ tay trái. Nhưng đầu vẫn ở trên, chân vẫn ở dưới. Thực ra gương không đảo trái phải.',
tags=['gương', 'quang học', 'hỏi đáp vì sao'], src=[E('Mirror_image'), ('Richard Feynman – BBC interview (1983)', 'https://www.youtube.com/watch?v=msN87y-iEx0')],
b='''
Đây là câu hỏi từng khiến cả nhà vật lý nổi tiếng Richard Feynman thích thú giải thích trên truyền hình. Câu trả lời ngắn gọn: **gương không đảo trái phải, cũng không đảo trên dưới. Gương đảo trước sau.**

## Gương làm gì thật sự?

Hãy đứng quay mặt về hướng bắc trước một tấm gương. Tay phải của bạn chỉ về hướng đông; tay phải "của hình ảnh" cũng nằm ở phía đông. Đầu ở trên, đầu của hình ảnh cũng ở trên. Điều duy nhất bị đảo là hướng **trước – sau**: bạn nhìn về phía bắc, còn hình ảnh nhìn về phía nam.

Nói cách khác, gương lật hình ảnh theo trục vuông góc với mặt gương, giống như lộn một chiếc găng tay từ trong ra ngoài.

## Vậy tại sao ta thấy trái phải bị đảo?

Vấn đề nằm ở cách não ta diễn giải. Khi nhìn hình trong gương, ta vô thức tưởng tượng đó là một người thật đang đứng đối diện. Để quay mặt về phía ta, một người thật phải **xoay quanh trục thẳng đứng** (vì con người đối xứng trái phải và ta quen xoay người như vậy). Khi đó, tay phải của người ấy sẽ nằm ở phía tay trái của ta.

Vì hình ảnh trong gương không phải là người đã xoay, mà là người bị "lộn trước sau", nên ta có cảm giác trái phải bị đảo.

## Thử nghiệm nhỏ

- Cầm một tờ giấy có chữ, quay mặt chữ vào gương: chữ bị ngược. Nhưng đó là vì chính bạn đã xoay tờ giấy quanh trục đứng để chữ hướng vào gương.
- Nếu bạn lật tờ giấy theo trục ngang (từ dưới lên), chữ trong gương sẽ bị lộn ngược trên dưới thay vì trái phải.

## Ứng dụng thú vị

Chữ "AMBULANCE" trên đầu xe cứu thương thường được viết ngược, để người lái xe phía trước nhìn qua gương chiếu hậu sẽ đọc được bình thường.
'''),
dict(c='khoa-hoc', t='Vì sao chạm vào kim loại thấy lạnh hơn gỗ dù cùng nhiệt độ?', img='metal spoon wooden spoon',
d='Một chiếc thìa kim loại và một chiếc thìa gỗ để trong cùng căn phòng có nhiệt độ như nhau. Nhưng da ta không đo nhiệt độ, mà đo tốc độ mất nhiệt.',
tags=['dẫn nhiệt', 'vật lý đời sống', 'nhiệt độ'], src=[E('Thermal_conductivity'), E('Thermal_effusivity')],
b='''
Buổi sáng mùa đông, bạn đặt tay lên lan can sắt thấy lạnh buốt, nhưng chạm vào chiếc ghế gỗ bên cạnh lại thấy bình thường. Thế nhưng nếu đo bằng nhiệt kế, cả hai có thể có cùng nhiệt độ với không khí xung quanh.

## Da không phải nhiệt kế

Các thụ thể nhiệt trên da không đo nhiệt độ của vật. Chúng cảm nhận **nhiệt độ của chính lớp da** và tốc độ thay đổi của nó. Khi chạm vào một vật lạnh hơn cơ thể (khoảng 32–34°C ở bề mặt da), nhiệt sẽ chảy từ tay sang vật. Vật lấy nhiệt càng nhanh, da càng nguội nhanh, và ta càng thấy lạnh.

## Kim loại "hút" nhiệt rất nhanh

Kim loại có **độ dẫn nhiệt** rất cao. Nhiệt từ tay truyền vào kim loại lập tức được dẫn đi khắp khối kim loại, nên vùng tiếp xúc luôn giữ lạnh và tiếp tục lấy nhiệt từ da.

Gỗ, nhựa, vải dẫn nhiệt kém. Lớp gỗ ngay dưới tay nhanh chóng ấm lên gần bằng nhiệt độ da, và dòng nhiệt gần như ngừng lại. Vì vậy ta thấy gỗ "ấm" hơn.

Để so sánh: đồng dẫn nhiệt tốt hơn gỗ hàng nghìn lần.

## Ngược lại khi trời nóng

Hiệu ứng này cũng đúng theo chiều ngược lại. Giữa trưa hè, ghế kim loại phơi nắng có thể khiến bạn bỏng tay, còn ghế gỗ cùng nhiệt độ thì chỉ thấy nóng. Kim loại đổ nhiệt vào da rất nhanh.

Trong phòng xông hơi khô ở nhiệt độ 80–90°C, người ta vẫn ngồi được trên ghế gỗ, nhưng không ai dám chạm vào đinh kim loại trên ghế.

## Ứng dụng trong đời sống

- Tay cầm nồi, chảo thường làm bằng gỗ hoặc nhựa chịu nhiệt để không bị bỏng.
- Áo len, áo lông giữ ấm vì giữ lại lớp không khí, một chất dẫn nhiệt rất kém.
- Gạch lát nền thấy mát chân hơn sàn gỗ dù cùng nhiệt độ phòng.
'''),
dict(c='khoa-hoc', t='Vì sao bong bóng xà phòng có màu cầu vồng?', img='soap bubble colors',
d='Màng xà phòng mỏng hơn sợi tóc hàng trăm lần. Ánh sáng phản xạ ở hai mặt màng giao thoa với nhau, tạo ra những dải màu lấp lánh.',
tags=['bong bóng xà phòng', 'giao thoa ánh sáng', 'quang học'], src=[E('Soap_bubble'), E('Thin-film_interference')],
b='''
Bong bóng xà phòng là một trong những thí nghiệm vật lý đẹp nhất mà trẻ em nào cũng từng chơi. Những dải màu xanh, tím, vàng uốn lượn trên bề mặt bong bóng không đến từ chất tạo màu nào cả.

## Một lớp màng siêu mỏng

Bong bóng xà phòng là một lớp nước mỏng kẹp giữa hai lớp phân tử xà phòng. Độ dày của màng chỉ khoảng vài trăm nanomet, tương đương bước sóng của ánh sáng nhìn thấy, mỏng hơn sợi tóc hàng trăm lần.

## Ánh sáng "chồng" lên nhau

Khi ánh sáng chiếu vào bong bóng, một phần phản xạ ở mặt ngoài của màng, phần còn lại đi xuyên qua và phản xạ ở mặt trong. Hai tia phản xạ này đi những quãng đường hơi khác nhau rồi gặp lại nhau.

- Với một số màu (bước sóng), hai tia **cùng pha**, cộng hưởng làm màu đó sáng rực.
- Với những màu khác, hai tia **ngược pha**, triệt tiêu nhau làm màu đó yếu đi.

Hiện tượng này gọi là **giao thoa màng mỏng**. Màu ta thấy phụ thuộc vào độ dày của màng tại từng điểm và góc nhìn.

## Màu sắc chuyển động

Trọng lực kéo nước chảy xuống, nên màng ở đỉnh bong bóng mỏng dần, phần đáy dày hơn. Gió và sự bay hơi cũng làm độ dày thay đổi liên tục. Vì thế, các dải màu xoáy và trôi không ngừng.

Ngay trước khi vỡ, phần đỉnh bong bóng có thể trở nên **tối hoặc trong suốt**. Đó là khi màng mỏng tới mức ánh sáng phản xạ từ hai mặt gần như triệt tiêu hoàn toàn.

## Giao thoa màng mỏng ở quanh ta

- Vệt dầu loang trên mặt đường ướt có màu cầu vồng.
- Mặt đĩa CD, cánh một số loài bướm, lông chim công lấp lánh cũng nhờ những cấu trúc siêu nhỏ tạo giao thoa ánh sáng.
- Lớp phủ chống chói trên mắt kính dùng chính nguyên lý này để triệt tiêu ánh sáng phản xạ.

## Vì sao bong bóng có hình cầu?

Màng xà phòng luôn có xu hướng thu nhỏ diện tích bề mặt do **sức căng bề mặt**. Với cùng một thể tích không khí bên trong, hình cầu là hình có diện tích bề mặt nhỏ nhất.
'''),
dict(c='khoa-hoc', t='Độ không tuyệt đối: nhiệt độ thấp nhất có thể là bao nhiêu?', img='Bose-Einstein condensate',
d='Không thể có gì lạnh hơn −273,15°C. Ở gần nhiệt độ ấy, vật chất bắt đầu thể hiện những tính chất kỳ lạ.',
tags=['độ không tuyệt đối', 'nhiệt độ', 'vật lý'], src=[E('Absolute_zero'), E('Bose–Einstein_condensate')],
b='''
Nhiệt độ có thể tăng lên hàng triệu, hàng tỷ độ như trong lõi các ngôi sao. Nhưng theo chiều ngược lại, có một giới hạn không thể vượt qua: **độ không tuyệt đối**, bằng −273,15°C, hay 0 kelvin (0 K).

## Nhiệt độ thực chất là gì?

Mọi vật chất được tạo từ nguyên tử và phân tử luôn chuyển động: rung, quay, bay lung tung. Nhiệt độ là thước đo mức độ chuyển động hỗn loạn ấy. Vật càng nóng, các hạt chuyển động càng mạnh.

Khi làm lạnh, chuyển động chậm dần. Độ không tuyệt đối là trạng thái mà vật chất có năng lượng thấp nhất có thể. Theo cơ học lượng tử, các hạt vẫn còn một chút dao động tối thiểu, nhưng không thể lấy thêm năng lượng nào ra được nữa.

## Thang nhiệt độ kelvin

Nhà vật lý người Anh William Thomson, sau này là Huân tước Kelvin, đề xuất thang nhiệt độ bắt đầu từ độ không tuyệt đối. Mỗi độ kelvin bằng một độ C, chỉ khác điểm bắt đầu: 0°C = 273,15 K. Các nhà khoa học thường dùng kelvin vì nó không có giá trị âm.

## Không bao giờ chạm tới

Theo định luật thứ ba của nhiệt động lực học, không thể làm lạnh một vật đến đúng 0 K bằng một số hữu hạn bước. Ta chỉ có thể tiến **gần hơn mãi**. Các phòng thí nghiệm đã làm lạnh nguyên tử tới khoảng một phần tỷ độ trên độ không tuyệt đối, bằng cách dùng tia laser và bẫy từ.

## Thế giới kỳ lạ gần 0 K

- **Siêu dẫn**: một số vật liệu mất hoàn toàn điện trở, dòng điện chạy mãi không hao hụt. Nam châm siêu dẫn được dùng trong máy chụp cộng hưởng từ (MRI) ở bệnh viện.
- **Siêu lỏng**: heli lỏng ở khoảng 2 K có thể chảy không ma sát, thậm chí tự leo lên thành cốc và tràn ra ngoài.
- **Ngưng tụ Bose – Einstein**: hàng nghìn nguyên tử "hòa làm một", hành xử như một siêu nguyên tử duy nhất. Trạng thái này được dự đoán từ những năm 1920 và lần đầu tạo ra được năm 1995.

## Nơi lạnh nhất vũ trụ

Không gian giữa các thiên hà có nhiệt độ khoảng 2,7 K, do bức xạ nền vũ trụ. Tinh vân Boomerang, cách khoảng 5.000 năm ánh sáng, được xem là nơi tự nhiên lạnh nhất từng biết, khoảng 1 K. Còn những nơi lạnh nhất vũ trụ mà ta biết thực ra lại nằm trong các phòng thí nghiệm trên Trái Đất.
'''),
dict(c='khoa-hoc', t='Vì sao nước sôi ở núi cao lại không đủ nóng để nấu chín?', img='boiling water pot mountain',
d='Trên đỉnh Everest, nước sôi ở chỉ khoảng 70°C. Nhiệt độ sôi của nước phụ thuộc vào áp suất không khí.',
tags=['điểm sôi', 'áp suất', 'vật lý đời sống'], src=[E('Boiling_point'), E('Pressure_cooking')],
b='''
Ai từng leo núi cao và nấu mì, nấu cơm đều biết: nước sôi sùng sục nhưng mì mãi không chín mềm, cơm dễ bị sống. Không phải bếp yếu, mà là nước sôi ở trên núi "nguội" hơn.

## Sôi là gì?

Nước sôi khi các phân tử nước có đủ năng lượng để tạo thành bong bóng hơi ngay trong lòng chất lỏng. Để bong bóng hình thành và không bị bẹp lại, áp suất hơi nước bên trong phải bằng áp suất không khí đè lên mặt nước.

Ở mực nước biển, áp suất không khí khoảng 1 atmotphe, và nước cần được đun tới **100°C** mới đạt áp suất hơi tương ứng.

## Lên cao, không khí loãng hơn

Càng lên cao, lớp không khí phía trên càng mỏng, áp suất càng giảm. Áp suất thấp thì nước chỉ cần ít năng lượng hơn để sôi. Một số con số tham khảo:

- Đà Lạt (khoảng 1.500 m): nước sôi ở khoảng 95°C.
- Đỉnh Fansipan (3.143 m): khoảng 90°C.
- Đỉnh Everest (8.849 m): chỉ khoảng 70°C.

Khi nước đã sôi, có đun mạnh lửa thế nào nhiệt độ cũng không tăng thêm, năng lượng chỉ dùng để biến nước thành hơi. Vì vậy, thức ăn chỉ được nấu ở nhiệt độ thấp hơn và cần lâu hơn để chín.

## Nồi áp suất: làm ngược lại

Nồi áp suất giữ hơi nước bên trong, khiến áp suất tăng lên khoảng 1,5–2 lần áp suất khí quyển. Khi đó, nước chỉ sôi ở khoảng **115–120°C**. Nhiệt độ cao hơn giúp hầm xương, nấu đậu nhanh hơn nhiều. Vì thế, nồi áp suất là "vật bất ly thân" của nhiều người sống ở vùng núi cao.

## Nước sôi ở nhiệt độ phòng?

Nếu đặt một cốc nước vào buồng hút chân không, khi áp suất giảm đủ thấp, nước sẽ sôi sùng sục ngay ở nhiệt độ phòng. Hiện tượng này được ứng dụng trong công nghệ sấy thăng hoa (như làm cà phê hòa tan, trái cây sấy), giúp làm khô thực phẩm mà không cần đun nóng nhiều.
'''),
dict(c='khoa-hoc', t='Một đám mây nặng hàng trăm tấn, vì sao vẫn lơ lửng trên trời?', img='cumulus clouds',
d='Một đám mây tích nhỏ có thể chứa hàng trăm tấn nước. Bí mật nằm ở những giọt nước siêu nhỏ và luồng khí nâng đỡ.',
tags=['mây', 'khí tượng', 'hỏi đáp vì sao'], src=[E('Cloud'), ('USGS – How much does a cloud weigh?', 'https://www.usgs.gov/special-topics/water-science-school/science/how-much-does-a-cloud-weigh')],
b='''
Những đám mây trắng bồng bềnh trông nhẹ như bông. Nhưng theo ước tính được Cơ quan Khảo sát Địa chất Mỹ (USGS) giới thiệu, một đám mây tích cỡ trung bình có thể chứa khoảng **500 tấn** nước, nặng ngang vài con cá voi xanh. Vậy sao nó không rơi xuống?

## Giọt nước siêu nhỏ

Mây được tạo thành từ hàng tỷ tỷ giọt nước (hoặc tinh thể băng) cực nhỏ, đường kính chỉ khoảng 0,01–0,02 mm, nhỏ hơn hạt mưa hàng trăm lần. Với kích thước ấy, lực cản của không khí gần như cân bằng với trọng lực. Mỗi giọt rơi cực chậm, chỉ khoảng vài milimet đến một centimet mỗi giây.

## Luồng khí nâng đỡ

Mây thường hình thành ở nơi có dòng không khí ấm đi lên. Dòng khí này chỉ cần chậm thôi cũng đủ đỡ những giọt nước nhỏ xíu, thậm chí đẩy chúng lên cao hơn. Đó là lý do mây có thể lơ lửng hàng giờ.

## Mây nặng nhưng không khí còn nặng hơn

Một điều thú vị: 500 tấn nước được phân tán trong một thể tích khổng lồ, có thể hàng tỷ mét khối. Khối không khí chứa đám mây ấy còn nặng hơn rất nhiều so với nước trong mây. Tính trung bình, không khí ẩm trong mây chỉ đậm đặc hơn không khí xung quanh một chút, và nó được giữ lơ lửng như bất kỳ khối không khí nào.

## Khi nào thì mưa?

Trong mây, các giọt nước va chạm và nhập lại với nhau, hoặc tinh thể băng lớn dần nhờ hút hơi nước. Khi một giọt lớn tới khoảng 0,5 mm trở lên, nó đủ nặng để thắng luồng khí nâng và rơi xuống thành mưa. Cần khoảng một triệu giọt mây để tạo nên một hạt mưa.

## Vì sao mây trắng, còn mây mưa thì đen?

Các giọt nước trong mây tán xạ đều mọi màu ánh sáng, nên mây có màu trắng. Khi mây rất dày và chứa nhiều giọt lớn, ánh sáng khó xuyên qua, phần đáy mây bị tối đi. Vì vậy, những đám mây xám đen thường báo hiệu sắp có mưa.
'''),
dict(c='khoa-hoc', t='Ngọn lửa thực chất là gì?', img='candle flame',
d='Ngọn lửa không phải chất rắn, lỏng hay khí thông thường. Đó là vùng phản ứng hóa học nóng sáng, nơi nhiên liệu kết hợp với oxy.',
tags=['lửa', 'hóa học', 'sự cháy'], src=[E('Fire'), E('Flame'), ('NASA – Flames in microgravity', 'https://www.nasa.gov/mission/flame-design/')],
b='''
Con người đã sử dụng lửa từ hàng trăm nghìn năm trước, nhưng câu hỏi "lửa là gì?" vẫn khiến nhiều người lúng túng. Lửa không phải một chất, mà là một **quá trình**.

## Tam giác lửa

Để có lửa cần ba yếu tố:

1. **Nhiên liệu**: gỗ, giấy, sáp nến, khí gas…
2. **Oxy** trong không khí.
3. **Nhiệt** đủ cao để khởi động phản ứng.

Thiếu một trong ba, lửa sẽ tắt. Đó là nguyên lý của chữa cháy: phun nước để hạ nhiệt, phủ chăn ướt hoặc bọt để ngăn oxy, chặt dải cây làm đường băng cản lửa để cắt nhiên liệu.

## Điều gì xảy ra trong ngọn nến?

Nhiệt của ngọn lửa làm sáp nến tan chảy, sáp lỏng theo bấc đi lên rồi bốc hơi. Chính **hơi sáp** chứ không phải sáp rắn mới cháy. Hơi này phản ứng với oxy, giải phóng năng lượng dưới dạng nhiệt và ánh sáng, đồng thời tạo ra CO₂ và hơi nước.

## Màu sắc của ngọn lửa

- Phần **vàng sáng** của ngọn nến đến từ những hạt muội than nhỏ bị nung nóng tới phát sáng, giống dây tóc bóng đèn.
- Phần **xanh lam** ở đáy là nơi khí cháy hoàn toàn hơn, phát ra ánh sáng từ các phân tử bị kích thích.

Ngọn lửa bếp gas có màu xanh vì gas được trộn sẵn với nhiều không khí, cháy gần hoàn toàn và ít muội. Nếu bếp gas cháy lửa vàng đỏ, có thể bếp đang thiếu oxy hoặc cần vệ sinh.

## Vì sao lửa luôn bốc lên?

Khí nóng trong ngọn lửa nhẹ hơn không khí xung quanh nên bay lên, kéo không khí lạnh giàu oxy từ dưới vào. Dòng đối lưu này tạo ra hình dạng giọt nước quen thuộc của ngọn lửa.

## Lửa trong không gian

Trên Trạm Vũ trụ Quốc tế, nơi không có "trên" và "dưới", khí nóng không bốc lên. Các thí nghiệm của NASA cho thấy ngọn lửa ở đó có **hình cầu**, màu xanh mờ, cháy chậm hơn vì oxy chỉ đến được bằng khuếch tán. Hiểu được cách lửa cháy trong vi trọng lực rất quan trọng để bảo đảm an toàn cháy nổ cho tàu vũ trụ.
'''),
dict(c='khoa-hoc', t='Pháo hoa lấy màu sắc từ đâu?', img='fireworks colors',
d='Mỗi màu pháo hoa đến từ một nguyên tố kim loại: stronti cho màu đỏ, bari cho màu xanh lục, đồng cho màu xanh lam.',
tags=['pháo hoa', 'hóa học', 'màu sắc'], src=[E('Fireworks'), E('Flame_test')],
b='''
Mỗi dịp Tết hay lễ lớn, bầu trời rực rỡ những chùm pháo hoa đủ màu. Đằng sau màn trình diễn ấy là một bài học hóa học thú vị mà học sinh có thể thấy trong phòng thí nghiệm: **phép thử màu ngọn lửa**.

## Nguyên tử phát sáng như thế nào?

Khi một nguyên tử kim loại bị nung nóng, các electron của nó nhận năng lượng và "nhảy" lên mức năng lượng cao hơn. Trạng thái này không bền, electron nhanh chóng rơi trở lại và giải phóng phần năng lượng thừa dưới dạng ánh sáng.

Mỗi nguyên tố có các mức năng lượng riêng, nên phát ra ánh sáng với những màu đặc trưng, giống như "dấu vân tay" ánh sáng.

## Bảng màu của pháo hoa

- **Đỏ**: hợp chất của stronti.
- **Cam**: canxi.
- **Vàng**: natri (cùng màu với đèn đường cao áp natri).
- **Xanh lục**: bari.
- **Xanh lam**: đồng. Đây là màu khó tạo nhất, vì hợp chất đồng dễ bị phân hủy nếu ngọn lửa quá nóng.
- **Tím**: kết hợp stronti (đỏ) và đồng (xanh lam).
- **Trắng bạc, lấp lánh**: bột nhôm, magie hoặc titan cháy rất nóng và sáng.

## Bên trong một quả pháo hoa

Một quả pháo hoa trình diễn thường gồm:

1. **Thuốc phóng** ở đáy, đẩy quả pháo lên cao.
2. **Ngòi hẹn giờ** cháy chậm, quyết định độ cao lúc nổ.
3. **Thuốc nổ** ở trung tâm để phá vỡ vỏ.
4. Những viên "sao" chứa hợp chất kim loại tạo màu, được sắp xếp có chủ ý. Cách xếp các viên sao quyết định pháo nổ thành hình cầu, hình hoa, trái tim hay mặt cười.

## Lịch sử pháo hoa

Pháo được cho là ra đời ở Trung Quốc từ hàng nghìn năm trước, ban đầu là đốt ống tre để tạo tiếng nổ xua đuổi tà ma. Sau khi thuốc súng được phát minh, pháo hoa dần phát triển. Mãi đến thế kỷ 19, khi các nhà hóa học tìm ra những hợp chất tạo màu, pháo hoa mới có được bảng màu rực rỡ như ngày nay.

> Pháo hoa là chất nổ nguy hiểm. Ở Việt Nam, việc sử dụng pháo hoa được quy định chặt chẽ; chỉ nên xem pháo hoa tại các điểm bắn do cơ quan chức năng tổ chức.
'''),
dict(c='khoa-hoc', t='Nguyên tử gần như trống rỗng – vậy sao ta không đi xuyên qua tường?', img='atom model Rutherford',
d='Nếu hạt nhân nguyên tử to bằng hạt đậu đặt giữa sân vận động, electron sẽ ở tận khán đài. Vậy điều gì khiến vật chất rắn chắc?',
tags=['nguyên tử', 'vật lý lượng tử', 'hạt nhân'], src=[E('Atom'), E('Geiger–Marsden_experiments'), E('Pauli_exclusion_principle')],
b='''
Năm 1909, trong phòng thí nghiệm của Ernest Rutherford ở Anh, hai nhà khoa học Hans Geiger và Ernest Marsden bắn các hạt alpha vào một lá vàng mỏng. Phần lớn hạt bay xuyên thẳng qua, nhưng thỉnh thoảng có hạt bị bật ngược trở lại. Rutherford sau này nói rằng điều đó khó tin như thể bắn một viên đạn pháo vào tờ giấy và đạn dội ngược lại.

## Nguyên tử là khoảng trống mênh mông

Từ thí nghiệm này, Rutherford kết luận: gần như toàn bộ khối lượng nguyên tử tập trung trong một **hạt nhân** cực nhỏ ở trung tâm, còn các electron ở rất xa bên ngoài.

Để hình dung: nếu hạt nhân to bằng hạt đậu đặt giữa sân vận động, các electron sẽ ở đâu đó quanh khán đài. Phần còn lại là khoảng trống. Nếu ép hết khoảng trống trong mọi nguyên tử của toàn bộ loài người, khối vật chất còn lại có thể chỉ nhỏ cỡ một viên đường.

## Thế sao bàn tay không xuyên qua mặt bàn?

Có hai lý do chính:

**1. Lực điện từ.** Lớp ngoài của mọi nguyên tử là các electron mang điện âm. Khi bàn tay tiến sát mặt bàn, electron của tay và electron của bàn đẩy nhau rất mạnh. Thực ra, khi "chạm" vào vật gì đó, các nguyên tử của bạn chưa bao giờ thực sự chạm vào nguyên tử của vật, cảm giác chạm chính là lực đẩy điện từ này.

**2. Nguyên lý loại trừ Pauli.** Theo cơ học lượng tử, hai electron không thể cùng ở một trạng thái giống hệt nhau. Khi các nguyên tử bị ép vào nhau, electron buộc phải chiếm những trạng thái có năng lượng cao hơn, đòi hỏi rất nhiều năng lượng. Điều này tạo ra "sức chống nén" khiến vật chất có thể tích và độ cứng.

## Electron không phải "hành tinh nhỏ"

Hình ảnh electron quay quanh hạt nhân như hành tinh quanh Mặt Trời chỉ là mô hình đơn giản. Theo cơ học lượng tử, electron tồn tại như một **đám mây xác suất** bao quanh hạt nhân. "Khoảng trống" trong nguyên tử vì vậy không hoàn toàn trống, mà được lấp bởi đám mây ấy.

## Khi vật chất bị ép tới giới hạn

Trong lõi các ngôi sao neutron, lực hấp dẫn khổng lồ ép electron vào hạt nhân, tạo nên vật chất đặc đến khó tin: một thìa cà phê vật chất sao neutron có thể nặng hàng trăm triệu tấn.
'''),
dict(c='khoa-hoc', t='Vì sao con tàu bằng thép nặng hàng nghìn tấn vẫn nổi?', img='container ship',
d='Một chiếc đinh sắt chìm ngay, nhưng con tàu thép khổng lồ lại nổi. Bí mật nằm ở nguyên lý Archimedes và hình dạng thân tàu.',
tags=['archimedes', 'lực đẩy', 'vật lý đời sống'], src=[E('Archimedes%27_principle'), E('Buoyancy')],
b='''
Thả một chiếc đinh sắt vào chậu nước, nó chìm ngay. Nhưng những con tàu container bằng thép dài gần 400 mét, chở hàng chục nghìn container, vẫn nổi bồng bềnh giữa đại dương. Điều này có vẻ ngược đời, cho đến khi ta hiểu nguyên lý Archimedes.

## Câu chuyện "Eureka!"

Theo giai thoại, nhà bác học Hy Lạp Archimedes (thế kỷ 3 TCN) được nhà vua nhờ kiểm tra xem chiếc vương miện có phải vàng nguyên chất không. Khi bước vào bồn tắm và thấy nước dâng lên, ông chợt nghĩ ra cách giải và chạy ra đường kêu lên "Eureka!" ("Tìm ra rồi!"). Câu chuyện có thể đã được thêm thắt, nhưng nguyên lý ông tìm ra thì hoàn toàn có thật.

## Nguyên lý Archimedes

Một vật nhúng trong chất lỏng chịu một **lực đẩy hướng lên** bằng trọng lượng của phần chất lỏng mà nó chiếm chỗ.

- Nếu vật nặng hơn lượng nước nó chiếm chỗ khi chìm hoàn toàn, nó chìm.
- Nếu vật có thể chiếm chỗ một lượng nước có trọng lượng bằng chính nó trước khi chìm hẳn, nó nổi.

## Bí quyết: hình dạng rỗng

Chiếc đinh sắt đặc, thể tích nhỏ nên chỉ chiếm chỗ một chút nước, nhẹ hơn nhiều so với nó. Còn thân tàu được thiết kế như một chiếc **vỏ rỗng khổng lồ** chứa đầy không khí. Thể tích lớn giúp nó chiếm chỗ một lượng nước rất lớn. Tính trung bình cả thép lẫn không khí bên trong, con tàu "nhẹ" hơn nước.

Bạn có thể thử: một lá nhôm vo tròn sẽ chìm, nhưng nếu gấp thành chiếc thuyền nhỏ, nó lại nổi.

## Vì sao tàu có thể chìm?

Nếu thân tàu bị thủng, nước tràn vào thế chỗ không khí. Khi đó, tàu nặng dần lên mà không chiếm chỗ thêm nước, và cuối cùng chìm. Vì vậy, tàu hiện đại được chia thành nhiều khoang kín nước, để nếu một vài khoang bị thủng thì tàu vẫn còn nổi.

## Nước biển nâng tốt hơn nước ngọt

Nước biển chứa muối nên đặc hơn nước ngọt. Cùng một con tàu sẽ nổi cao hơn một chút khi ra biển so với khi ở trên sông. Trên thân tàu buôn có vạch kẻ gọi là **vạch Plimsoll** đánh dấu mức tải tối đa an toàn cho từng loại nước và mùa khác nhau.
'''),
]

write(items, '2026-11-30')
