from mk import write, E, W

items = [
dict(c='khoa-hoc', t='Siêu dẫn là gì? Khi dòng điện chạy mãi không mất năng lượng', img='superconductor levitation magnet',
d='Ở nhiệt độ cực thấp, một số vật liệu mất hoàn toàn điện trở. Hiện tượng siêu dẫn đang được dùng trong máy MRI, tàu đệm từ và máy gia tốc hạt.',
tags=['siêu dẫn', 'vật lý', 'điện'], src=[E('Superconductivity'), E('Meissner_effect')],
b='''
Dây điện bình thường luôn có **điện trở**: một phần năng lượng biến thành nhiệt khi dòng điện chạy qua. Nhưng có những vật liệu, khi được làm lạnh đủ sâu, điện trở bỗng rơi về đúng bằng **0**. Đó là hiện tượng siêu dẫn.

## Phát hiện tình cờ năm 1911

Nhà vật lý Hà Lan **Heike Kamerlingh Onnes** làm lạnh thủy ngân bằng heli lỏng. Ở khoảng **4,2 K** (tức -269°C), điện trở của thủy ngân đột ngột biến mất. Ông nhận giải Nobel Vật lý năm 1913.

Trong các thí nghiệm sau này, người ta cho dòng điện chạy trong một vòng dây siêu dẫn và thấy nó vẫn chạy sau nhiều năm mà gần như không suy giảm.

## Hiệu ứng Meissner: nam châm lơ lửng

Siêu dẫn không chỉ là "không có điện trở". Vật liệu siêu dẫn còn **đẩy từ trường ra khỏi lòng nó**. Hiện tượng này được phát hiện năm 1933 và mang tên hiệu ứng Meissner.

Nhờ đó, một viên nam châm đặt trên tấm siêu dẫn được làm lạnh sẽ **bay lơ lửng** trong không khí. Đây là thí nghiệm nổi tiếng thường thấy trong các bảo tàng khoa học.

## Siêu dẫn "nhiệt độ cao"

Năm 1986, các nhà khoa học tìm ra những gốm oxit đồng siêu dẫn ở nhiệt độ cao hơn nhiều. Một số loại hoạt động trên **77 K**, mức có thể làm lạnh bằng **nitơ lỏng** vốn rẻ và dễ kiếm. Dù vẫn rất lạnh (khoảng -196°C), đây là bước tiến lớn.

Giấc mơ lớn nhất của ngành là **siêu dẫn ở nhiệt độ phòng**. Nhiều tuyên bố "đột phá" đã xuất hiện, như vụ vật liệu LK-99 năm 2023, nhưng đến nay chưa có kết quả nào được kiểm chứng.

## Ứng dụng quanh ta

- **Máy chụp cộng hưởng từ (MRI)** dùng cuộn dây siêu dẫn để tạo từ trường rất mạnh.
- **Máy gia tốc hạt lớn LHC** dùng hơn 1.200 nam châm siêu dẫn để bẻ cong chùm hạt.
- **Tàu đệm từ SCMaglev** của Nhật dùng nam châm siêu dẫn, đạt kỷ lục 603 km/h.

Nếu tìm ra vật liệu siêu dẫn ở nhiệt độ thường, lưới điện có thể truyền tải không hao hụt và công nghệ sẽ thay đổi tận gốc.
'''),

dict(c='khoa-hoc', t='Tia laser khác ánh sáng bóng đèn ở điểm nào?', img='laser beam experiment',
d='Laser là ánh sáng "kỷ luật": cùng màu, cùng nhịp và đi thẳng một hướng. Nhờ vậy nó có thể đọc đĩa, cắt thép và đo khoảng cách tới Mặt Trăng.',
tags=['laser', 'ánh sáng', 'vật lý'], src=[E('Laser'), E('Lunar_Laser_Ranging_experiment')],
b='''
Ánh sáng bóng đèn tỏa ra mọi hướng, gồm nhiều màu trộn lẫn. Tia laser thì khác hẳn: nó là một chùm sáng hẹp, gần như chỉ có một màu và có thể đi rất xa mà không loe rộng.

## Tên gọi nói lên tất cả

"Laser" là viết tắt tiếng Anh của cụm từ **"khuếch đại ánh sáng bằng phát xạ kích thích"**. Ý tưởng phát xạ kích thích do **Albert Einstein** đề xuất từ năm 1917. Nhưng phải đến năm **1960**, nhà vật lý Mỹ **Theodore Maiman** mới chế tạo chiếc laser đầu tiên bằng một thanh hồng ngọc.

## Laser hoạt động thế nào?

1. Năng lượng (điện hoặc ánh sáng) được bơm vào môi trường như tinh thể, khí hoặc chất bán dẫn, làm các nguyên tử bị "kích thích".
2. Một hạt ánh sáng (photon) đi ngang qua nguyên tử bị kích thích sẽ khiến nó phát ra một photon **giống hệt**: cùng màu, cùng hướng, cùng nhịp.
3. Hai gương ở hai đầu phản xạ ánh sáng qua lại, tạo ra hiệu ứng dây chuyền ngày càng mạnh.
4. Một gương cho một phần ánh sáng thoát ra, tạo thành tia laser.

## Ba đặc điểm đặc biệt

- **Đơn sắc:** gần như chỉ một bước sóng.
- **Kết hợp:** các sóng ánh sáng dao động đồng nhịp như đoàn quân bước đều.
- **Định hướng:** chùm tia rất ít loe ra theo khoảng cách.

## Từ siêu thị đến Mặt Trăng

Laser có mặt ở khắp nơi: máy quét mã vạch, đầu đọc đĩa, cáp quang Internet, phẫu thuật mắt, máy cắt kim loại và máy in.

Ấn tượng nhất là thí nghiệm **đo khoảng cách tới Mặt Trăng**. Các phi hành gia Apollo đã đặt những tấm gương phản xạ trên Mặt Trăng. Đến nay, các đài quan sát vẫn bắn laser lên đó và đo thời gian ánh sáng quay về. Nhờ vậy, người ta biết Mặt Trăng đang **xa dần Trái Đất khoảng 3,8 cm mỗi năm**.

Lưu ý: không bao giờ chiếu bút laser vào mắt người hoặc vào máy bay. Ngay cả laser công suất nhỏ cũng có thể gây tổn thương võng mạc.
'''),

dict(c='khoa-hoc', t='Trong vũ trụ có nghe được âm thanh không?', img='sound wave oscilloscope',
d='Phim ảnh hay cho tàu vũ trụ nổ "ầm" giữa không gian, nhưng thực tế vũ trụ gần như im lặng tuyệt đối. Lý do nằm ở bản chất của âm thanh.',
tags=['âm thanh', 'vật lý', 'vũ trụ'], src=[E('Sound'), E('Speed_of_sound')],
b='''
Trong nhiều bộ phim, những vụ nổ giữa không gian vang lên ầm ầm. Thực tế, nếu bạn đứng giữa vũ trụ (trong bộ đồ bảo hộ), bạn sẽ không nghe thấy gì cả.

## Âm thanh cần "người đưa tin"

Âm thanh là **sóng cơ học**. Khi ta nói, dây thanh quản rung lên, đẩy các phân tử không khí va vào nhau, tạo thành những đợt nén và giãn lan truyền đến tai người nghe.

Nghĩa là âm thanh cần một môi trường vật chất như **khí, lỏng hoặc rắn** để truyền đi. Không gian giữa các hành tinh gần như là **chân không**, có rất ít phân tử nên sóng âm không có gì để "đi nhờ".

Thí nghiệm kinh điển chứng minh điều này: đặt một chiếc chuông điện trong bình thủy tinh rồi hút dần không khí ra. Tiếng chuông nhỏ dần rồi gần như tắt hẳn, dù ta vẫn thấy búa gõ.

## Âm thanh đi nhanh ở đâu?

- Trong **không khí**: khoảng **343 m/s** (ở 20°C).
- Trong **nước**: khoảng **1.480 m/s**, nhanh hơn hơn 4 lần.
- Trong **thép**: khoảng **5.900 m/s**.

Đó là lý do người xưa áp tai xuống đường ray để nghe tàu từ xa.

## Phi hành gia nói chuyện bằng cách nào?

Bên trong trạm vũ trụ có không khí, nên các phi hành gia vẫn nói chuyện bình thường. Khi ra ngoài, họ dùng **sóng vô tuyến**. Sóng vô tuyến là sóng điện từ giống ánh sáng, nên không cần môi trường để truyền.

Nếu hai phi hành gia chạm mũ vào nhau, họ có thể nghe được tiếng nhau, vì âm thanh truyền qua lớp vỏ mũ.

## Vũ trụ không hoàn toàn "im lặng"

Năm 2022, NASA công bố "âm thanh" của hố đen trong cụm thiên hà Perseus. Thực ra đó là sóng áp suất trong đám khí nóng, rất trầm, được các nhà khoa học **nâng tần số** lên hàng triệu tỷ lần để tai người nghe được. Còn tàu vũ trụ nổ thì vẫn lặng im.
'''),

dict(c='khoa-hoc', t='Thời gian có thật sự trôi chậm hơn khi bạn di chuyển nhanh?', img='Albert Einstein 1921',
d='Thuyết tương đối của Einstein nói rằng thời gian không giống nhau với mọi người. Điều nghe như khoa học viễn tưởng này được kiểm chứng mỗi ngày, kể cả trong GPS.',
tags=['thuyết tương đối', 'Einstein', 'thời gian'], src=[E('Time_dilation'), E('Hafele–Keating_experiment')],
b='''
Ta thường nghĩ một giây ở đâu cũng là một giây. Nhưng theo **Albert Einstein**, thời gian có thể "co giãn" tùy vào tốc độ di chuyển và lực hấp dẫn nơi bạn đứng.

## Chạy càng nhanh, đồng hồ càng chậm

Năm 1905, trong **thuyết tương đối hẹp**, Einstein chỉ ra rằng tốc độ ánh sáng là như nhau với mọi người quan sát. Hệ quả kỳ lạ là: với một vật chuyển động rất nhanh, thời gian của nó trôi **chậm hơn** so với người đứng yên. Hiện tượng này gọi là **giãn nở thời gian**.

Ở tốc độ đời thường, chênh lệch nhỏ đến mức không thể cảm nhận. Nhưng khi gần tốc độ ánh sáng, nó trở nên rất lớn.

## Trọng lực cũng làm chậm thời gian

Năm 1915, **thuyết tương đối rộng** cho biết thêm: ở nơi lực hấp dẫn mạnh hơn, thời gian trôi chậm hơn. Vì vậy, đồng hồ ở mặt đất chạy chậm hơn một chút so với đồng hồ trên đỉnh núi.

## Bằng chứng thực tế

- **Năm 1971**, hai nhà khoa học Hafele và Keating mang **đồng hồ nguyên tử** bay vòng quanh thế giới trên máy bay chở khách. Khi so với đồng hồ ở mặt đất, kết quả lệch đúng như dự đoán của Einstein, chỉ vài chục phần tỷ giây.
- **Hạt muon** sinh ra ở tầng cao khí quyển lẽ ra phải phân rã trước khi tới mặt đất. Nhờ bay gần tốc độ ánh sáng, "đồng hồ" của chúng chậm lại nên nhiều hạt vẫn đến được mặt đất.
- Các phi hành gia ở trạm ISS sau 6 tháng già đi **chậm hơn** người dưới đất khoảng 0,005 giây.

## GPS sẽ sai nếu bỏ qua Einstein

Đồng hồ trên vệ tinh GPS chịu cả hai hiệu ứng: chạy chậm vì bay nhanh, nhưng chạy nhanh vì trọng lực yếu hơn. Tổng cộng, chúng **nhanh hơn khoảng 38 micro giây mỗi ngày**. Nếu không hiệu chỉnh, vị trí GPS sẽ lệch thêm khoảng **10 km mỗi ngày**.

Vậy nên, mỗi lần bạn mở bản đồ trên điện thoại, bạn đang dùng thuyết tương đối.
'''),

dict(c='khoa-hoc', t='Kim cương và than chì đều là carbon, vì sao một cứng một mềm?', img='diamond graphite structure',
d='Viên kim cương lấp lánh và ruột bút chì đều làm từ cùng một nguyên tố. Khác biệt duy nhất là cách các nguyên tử carbon nắm tay nhau.',
tags=['kim cương', 'than chì', 'hóa học', 'carbon'], src=[E('Diamond'), E('Graphite'), E('Allotropes_of_carbon')],
b='''
Kim cương là vật liệu tự nhiên cứng nhất, còn than chì mềm đến mức để lại vệt trên giấy khi ta viết bút chì. Thế nhưng cả hai đều gồm **100% nguyên tử carbon**. Bí mật nằm ở cấu trúc.

## Kim cương: mạng lưới khóa chặt

Trong kim cương, mỗi nguyên tử carbon liên kết với **bốn nguyên tử** xung quanh theo hình tứ diện. Các liên kết này rất mạnh và trải đều theo mọi hướng, tạo thành một mạng lưới ba chiều vững chắc.

Muốn làm xước kim cương, bạn phải bẻ gãy hàng loạt liên kết cùng lúc. Vì vậy, kim cương đứng đầu **thang độ cứng Mohs** với điểm 10, và được dùng làm mũi khoan, lưỡi cưa cắt đá.

## Than chì: những tờ giấy chồng lên nhau

Trong than chì, mỗi nguyên tử carbon chỉ liên kết chặt với **ba nguyên tử** khác, tạo thành những **lớp phẳng** hình tổ ong. Bên trong mỗi lớp liên kết rất bền, nhưng giữa các lớp chỉ có lực hút yếu.

Kết quả là các lớp **trượt lên nhau** dễ dàng, như một xấp giấy. Khi ta viết, những lớp than chì mỏng bong ra và bám lên giấy. Than chì cũng dùng làm chất bôi trơn và dẫn điện tốt, nên có mặt trong pin và điện cực.

## Graphene: lớp than chì mỏng nhất

Năm 2004, hai nhà khoa học Andre Geim và Konstantin Novoselov dùng **băng dính** bóc than chì đến khi chỉ còn một lớp nguyên tử. Vật liệu đó là **graphene**, mỏng nhất thế giới nhưng bền hơn thép nhiều lần. Họ nhận giải Nobel Vật lý năm 2010.

## Kim cương có "mãi mãi"?

Ở điều kiện thường, than chì mới là dạng **bền vững hơn**. Về lý thuyết, kim cương sẽ dần biến thành than chì, nhưng quá trình này chậm đến mức mất hàng tỷ năm. Còn nếu bị nung nóng trên khoảng 700°C có oxy, kim cương sẽ **cháy** như than.

Kim cương tự nhiên hình thành ở độ sâu khoảng **150 km** dưới lòng đất, nơi áp suất và nhiệt độ cực lớn ép carbon thành mạng lưới chặt chẽ.
'''),

dict(c='khoa-hoc', t='Vì sao trời lạnh thì hơi thở hóa thành "khói"?', img='breath condensation cold',
d='Hơi thở ra luôn chứa hơi nước, nhưng chỉ khi trời lạnh ta mới thấy nó thành làn khói trắng. Đây chính là một đám mây tí hon do bạn tạo ra.',
tags=['ngưng tụ', 'hơi nước', 'vật lý'], src=[E('Condensation'), E('Dew_point')],
b='''
Vào những buổi sáng mùa đông ở miền Bắc hay trên Đà Lạt, chỉ cần thở ra là thấy một làn khói trắng. Nhưng giữa trưa hè, cùng hơi thở đó lại vô hình. Vì sao?

## Hơi thở luôn chứa nước

Phổi của chúng ta ẩm ướt. Không khí ta thở ra được làm ấm tới khoảng **35°C** và gần như **bão hòa hơi nước**. Hơi nước này là chất khí trong suốt, mắt ta không nhìn thấy được.

## Không khí lạnh "chứa" được ít hơi nước

Lượng hơi nước tối đa mà không khí giữ được phụ thuộc vào nhiệt độ. Không khí càng ấm thì chứa được càng nhiều. Khi hơi thở ấm gặp không khí lạnh bên ngoài, nó bị **làm lạnh rất nhanh**.

Lúc nhiệt độ hạ xuống dưới **điểm sương**, phần hơi nước dư thừa không thể ở dạng khí được nữa. Nó **ngưng tụ** thành vô số giọt nước li ti. Những giọt này tán xạ ánh sáng nên ta thấy một làn khói trắng.

Nói cách khác, bạn vừa tạo ra một **đám mây mini**. Mây trên trời hình thành theo đúng nguyên lý này.

## Cùng một nguyên lý quanh ta

- **Hơi nước bốc lên từ nồi canh**: phần "khói" trắng là những giọt nước nhỏ, còn sát miệng nồi lại trong suốt vì hơi còn nóng.
- **Cốc nước đá "đổ mồ hôi"**: hơi nước trong không khí ngưng tụ trên thành cốc lạnh.
- **Vệt trắng sau máy bay**: hơi nước từ động cơ ngưng tụ và đóng băng ở độ cao lạnh giá.
- **Kính cận bị mờ** khi bước từ phòng máy lạnh ra ngoài trời nóng ẩm.

## Bao nhiêu độ thì thấy?

Không có một mốc cố định. Ta dễ thấy "khói" khi trời dưới khoảng **10°C**, nhưng điều này còn tùy vào độ ẩm. Không khí càng ẩm thì càng dễ thấy, ngay cả khi trời chưa quá lạnh. Ngược lại, ở vùng sa mạc lạnh khô, hơi thở nhanh chóng tan đi.
'''),

dict(c='khoa-hoc', t='Kính cường lực vì sao vỡ thành hạt nhỏ mà không thành mảnh sắc?', img='tempered glass shattered',
d='Kính cửa xe ô tô khi vỡ tan thành những hạt nhỏ gần như không cắt tay. Đó là nhờ một "ứng suất ẩn" được tạo ra bằng cách nung nóng rồi làm lạnh thật nhanh.',
tags=['kính cường lực', 'vật liệu', 'vật lý'], src=[E('Tempered_glass'), E('Prince_Rupert%27s_drop')],
b='''
Kính thường khi vỡ tạo ra những mảnh lớn, sắc như dao. Kính cường lực thì khác: nó cứng gấp nhiều lần và khi vỡ lại tan thành **hàng nghìn hạt nhỏ** cạnh tù. Đó là lý do nó được dùng cho cửa xe, cửa phòng tắm và màn hình điện thoại.

## Cách làm: nung rồi "sốc nhiệt"

1. Tấm kính được cắt đúng kích thước trước, vì sau khi tôi thì không thể cắt được nữa.
2. Kính được nung tới khoảng **620°C**, gần mức mềm ra.
3. Ngay sau đó, người ta thổi luồng khí lạnh mạnh vào cả hai mặt.

Bề mặt kính nguội và cứng lại trước. Phần lõi bên trong nguội sau và co lại, kéo hai lớp bề mặt về phía nó. Kết quả là bề mặt luôn ở trạng thái **bị nén**, còn lõi ở trạng thái **bị kéo căng**.

## Vì sao cứng hơn?

Kính thường vỡ vì những vết nứt li ti trên bề mặt bị kéo toác ra. Ở kính cường lực, lớp bề mặt đang bị nén chặt nên vết nứt khó mở ra. Nhờ vậy, kính cường lực chịu lực tốt hơn kính thường khoảng **4–5 lần**.

## Vì sao vỡ thành hạt?

Khi một vết nứt xuyên qua được lớp nén và chạm tới phần lõi, toàn bộ năng lượng tích trữ trong tấm kính được giải phóng cùng lúc. Vết nứt lan đi khắp nơi với tốc độ rất cao, chia tấm kính thành vô số hạt nhỏ.

Điểm yếu của kính cường lực là **mép và góc**. Một cú va nhẹ vào cạnh kính có thể khiến cả tấm vỡ vụn. Thỉnh thoảng kính còn "tự vỡ" do tạp chất nhỏ bên trong giãn nở theo thời gian.

## Giọt nước mắt Hoàng tử Rupert

Hiện tượng này có từ thế kỷ 17 với **giọt Rupert**: thả thủy tinh nóng chảy vào nước lạnh, tạo ra giọt hình nòng nọc. Đầu giọt chịu được cả búa đập, nhưng chỉ cần bẻ nhẹ phần đuôi, cả giọt nổ tung thành bột. Nguyên lý giống hệt kính cường lực.

Lưu ý: kính chắn gió phía trước ô tô thường không phải kính cường lực mà là **kính dán nhiều lớp**, có màng nhựa ở giữa để giữ các mảnh vỡ dính lại.
'''),
dict(c='khoa-hoc', t='Chất lỏng phi Newton: vì sao hỗn hợp bột năng và nước vừa lỏng vừa rắn?', img='oobleck cornstarch non-Newtonian',
d='Khuấy nhẹ thì nó chảy như nước, đấm mạnh thì nó cứng như đá. Hỗn hợp bột và nước là ví dụ dễ làm nhất về chất lỏng phi Newton.',
tags=['chất lỏng phi Newton', 'vật lý', 'thí nghiệm'], src=[E('Non-Newtonian_fluid'), E('Oobleck')],
b='''
Hãy trộn khoảng **2 phần bột năng (hoặc bột bắp) với 1 phần nước**. Bạn sẽ có một hỗn hợp kỳ lạ: thả ngón tay từ từ thì lún xuống như vào nước, nhưng đấm mạnh thì nó cứng lại như mặt đất. Đó là **chất lỏng phi Newton**.

## Chất lỏng "bình thường" là thế nào?

**Isaac Newton** mô tả rằng chất lỏng như nước hay dầu có **độ nhớt** gần như không đổi, dù ta khuấy nhanh hay chậm. Chúng được gọi là chất lỏng Newton.

Chất lỏng phi Newton thì khác: độ nhớt của nó **thay đổi theo lực tác động**.

## Vì sao bột và nước lại cứng lên?

Hỗn hợp gồm vô số hạt tinh bột nhỏ lơ lửng trong nước.

- Khi tác động **chậm**, nước có đủ thời gian len giữa các hạt, giúp chúng trượt qua nhau. Hỗn hợp chảy như chất lỏng.
- Khi tác động **mạnh và nhanh**, các hạt bị ép sát, nước không kịp chảy vào. Các hạt kẹt cứng vào nhau, tạo thành một khối tạm thời giống chất rắn.

Hiện tượng này gọi là **đặc lại khi bị cắt**. Người ta từng đổ đầy bể hỗn hợp này và **chạy bộ trên mặt** nó. Chỉ cần dừng lại, người chạy sẽ từ từ lún xuống.

## Những chất lỏng phi Newton quanh ta

Có loại lại làm ngược lại: **loãng ra khi bị khuấy**.

- **Tương cà**: đứng yên thì đặc, lắc mạnh hoặc vỗ đáy chai thì chảy ra ào ạt.
- **Sơn tường**: loãng khi quét bằng cọ nhưng đặc lại trên tường nên không chảy nhỏ giọt.
- **Máu** cũng là chất lỏng phi Newton, giúp nó chảy dễ hơn trong mạch máu nhỏ.
- **Cát lún** vừa có tính chất đặc lại vừa loãng ra, khiến người bị sa lầy càng giãy càng khó thoát.

## Ứng dụng bất ngờ

Các nhà nghiên cứu đã tạo ra **áo giáp lỏng**, tẩm vải bằng chất lỏng đặc lại khi bị va đập. Bình thường vải mềm mại, nhưng khi bị đâm hoặc bắn, lớp chất lỏng cứng lại trong tích tắc để hấp thụ lực. Một số thương hiệu đồ bảo hộ thể thao cũng dùng vật liệu tương tự cho miếng đệm gối và khuỷu tay.

Đây là một thí nghiệm an toàn để làm cùng trẻ nhỏ. Chỉ cần nhớ không đổ hỗn hợp xuống bồn rửa vì nó dễ làm tắc ống.
'''),

dict(c='khoa-hoc', t='Áp suất khí quyển: không khí đang đè lên ta nặng cỡ nào?', img='Magdeburg hemispheres',
d='Mỗi centimet vuông trên cơ thể ta đang chịu sức nặng khoảng 1 kg của không khí. Thí nghiệm hai bán cầu Magdeburg năm 1654 đã cho thấy sức mạnh ấy.',
tags=['áp suất khí quyển', 'vật lý', 'thí nghiệm'], src=[E('Atmospheric_pressure'), E('Magdeburg_hemispheres')],
b='''
Không khí tuy vô hình nhưng có khối lượng. Cả lớp khí quyển dày hàng trăm km đang đè lên mặt đất, tạo ra **áp suất khí quyển**. Ở mực nước biển, áp lực này vào khoảng **10 tấn trên mỗi mét vuông**, tương đương 1 kg trên mỗi centimet vuông.

## Vì sao ta không bị đè bẹp?

Áp suất không chỉ đè từ trên xuống mà tác động **đều theo mọi hướng**. Bên trong cơ thể, máu và các khoang khí cũng có áp suất cân bằng với bên ngoài. Vì vậy ta không cảm thấy gì.

## Thí nghiệm hai bán cầu Magdeburg

Năm **1654**, thị trưởng thành Magdeburg (Đức) là **Otto von Guericke** ghép hai nửa quả cầu bằng đồng, đường kính khoảng 50 cm. Ông dùng máy bơm do chính mình chế tạo để hút bớt không khí bên trong.

Sau đó, ông cho **hai đội ngựa**, mỗi bên 8 con, kéo hai nửa cầu theo hai hướng ngược nhau. Lũ ngựa không thể kéo chúng tách ra. Nhưng khi mở van cho không khí tràn vào, hai nửa cầu rời nhau dễ dàng. Áp suất khí quyển bên ngoài chính là thứ đã ép chúng dính chặt.

## Quanh ta có rất nhiều ví dụ

- **Uống nước bằng ống hút**: ta không "hút" nước lên, mà làm giảm áp suất trong miệng để áp suất khí quyển đẩy nước vào ống.
- **Móc treo hút chân không** dính chặt vào tường kính nhờ không khí bên ngoài ép vào.
- **Tai ù khi đi máy bay** do áp suất bên ngoài thay đổi nhanh hơn áp suất trong tai giữa.
- **Gói bánh snack phồng lên** khi mang lên vùng núi cao vì áp suất bên ngoài thấp hơn.

## Càng lên cao, áp suất càng giảm

Trên đỉnh Everest, áp suất chỉ còn khoảng **một phần ba** so với mặt biển. Mỗi hơi thở đưa vào ít oxy hơn hẳn, nên hầu hết người leo núi phải mang bình oxy.

Dụng cụ đo áp suất là **khí áp kế**, do **Evangelista Torricelli** phát minh năm 1643 với một ống thủy ngân. Áp suất chuẩn ở mực nước biển đẩy cột thủy ngân cao **760 mm**, nên đến nay đơn vị "mmHg" vẫn được dùng để đo huyết áp.
'''),

]

write(items, '2026-12-09')
