from mk import write, E, W

items = [
dict(c='khoa-hoc', t='Vì sao xà phòng "đánh bại" được virus và vi khuẩn?', img='washing hands soap foam',
d='Phân tử xà phòng có một đầu ưa nước, một đầu ưa dầu. Chúng phá vỡ lớp vỏ chất béo của nhiều loại virus và cuốn vi khuẩn trôi theo dòng nước.',
tags=['xà phòng', 'rửa tay', 'hóa học đời sống'], src=[E('Soap'), E('Micelle'), ('WHO – Hand hygiene', 'https://www.who.int/campaigns/world-hand-hygiene-day')],
b='''
Rửa tay bằng xà phòng là một trong những cách đơn giản và rẻ nhất để phòng bệnh. Nhưng một bánh xà phòng bình thường làm thế nào để chống lại vi trùng?

## Phân tử "hai mặt"

Mỗi phân tử xà phòng có hình dạng giống một chiếc que diêm:

- **Đầu ưa nước** (thích nước, tan được trong nước).
- **Đuôi kỵ nước** (ghét nước nhưng ưa dầu mỡ).

Dầu mỡ và nước vốn không hòa vào nhau. Xà phòng đóng vai trò "cầu nối": đuôi bám vào dầu mỡ, đầu hướng ra nước.

## Bao vây và cuốn trôi

Khi bạn xoa tay với xà phòng, các phân tử xà phòng bao quanh những giọt dầu mỡ, bụi bẩn, vi khuẩn, tạo thành những quả cầu siêu nhỏ gọi là **mixen**: đuôi chĩa vào trong ôm lấy chất bẩn, đầu hướng ra ngoài. Khi xả nước, các mixen bị cuốn trôi đi cùng chất bẩn.

## Phá vỡ lớp vỏ virus

Nhiều loại virus như virus cúm, virus corona có một lớp vỏ bên ngoài làm từ **chất béo** (lipid). Đuôi ưa dầu của phân tử xà phòng chen vào lớp vỏ này, phá vỡ nó như kéo rời các viên gạch của một bức tường. Khi lớp vỏ bị phá, virus mất khả năng lây nhiễm.

## Vì sao phải rửa ít nhất 20 giây?

Xà phòng cần thời gian để tiếp xúc và phá vỡ cấu trúc của vi trùng, cũng như để làm bong các chất bẩn bám trong các nếp nhăn da, kẽ móng. Tổ chức Y tế Thế giới khuyên rửa tay trong khoảng **40–60 giây** với đầy đủ các bước: lòng bàn tay, mu bàn tay, kẽ ngón, mu ngón, ngón cái, đầu ngón và móng tay.

Một mẹo dễ nhớ: hát hai lần bài "Chúc mừng sinh nhật" trong khi rửa tay.

## Xà phòng thường hay xà phòng diệt khuẩn?

Với sinh hoạt hằng ngày, xà phòng thường đã đủ hiệu quả. Năm 2016, Cục Quản lý Thực phẩm và Dược phẩm Mỹ (FDA) đã cấm một số hoạt chất diệt khuẩn như triclosan trong xà phòng rửa tay tiêu dùng, vì không có bằng chứng chúng tốt hơn xà phòng thường, trong khi có thể có rủi ro.

## Còn nước rửa tay khô?

Nước rửa tay chứa ít nhất 60% cồn cũng diệt được nhiều vi trùng và tiện lợi khi không có nước. Tuy nhiên, nó không làm sạch được chất bẩn, dầu mỡ, và kém hiệu quả với một số mầm bệnh. Khi tay bẩn rõ ràng, rửa bằng xà phòng và nước sạch vẫn là lựa chọn tốt nhất.
'''),
dict(c='khoa-hoc', t='Vì sao sắt bị gỉ mà vàng thì không?', img='rusty iron chain',
d='Gỉ sắt là kết quả của phản ứng giữa sắt, oxy và nước. Vàng gần như không phản ứng với oxy nên sáng bóng hàng nghìn năm.',
tags=['gỉ sét', 'oxi hóa', 'hóa học'], src=[E('Rust'), E('Corrosion'), E('Noble_metal')],
b='''
Một chiếc đinh sắt bỏ ngoài trời mưa chỉ sau vài ngày đã lấm tấm gỉ nâu đỏ. Trong khi đó, những đồ trang sức bằng vàng trong mộ cổ Ai Cập vẫn sáng lấp lánh sau hơn 3.000 năm. Sự khác biệt nằm ở "tính cách hóa học" của mỗi kim loại.

## Gỉ sắt hình thành thế nào?

Gỉ là kết quả của quá trình **oxi hóa**: sắt nhường electron cho oxy. Để sắt bị gỉ, cần có đồng thời **sắt, oxy và nước** (hoặc hơi ẩm). Phản ứng diễn ra qua nhiều bước, tạo ra các oxit sắt ngậm nước, có màu nâu đỏ quen thuộc.

Muối làm tăng tốc độ gỉ vì nước muối dẫn điện tốt hơn, giúp các electron di chuyển dễ dàng. Đó là lý do xe cộ, cầu cống ở vùng ven biển gỉ nhanh hơn nhiều.

## Gỉ sắt "ăn mòn" tận gốc

Một số kim loại như nhôm cũng bị oxi hóa, nhưng lớp oxit nhôm tạo thành rất mỏng, đặc và bám chắc, như một lớp áo giáp bảo vệ kim loại bên trong. Ngược lại, gỉ sắt xốp, dễ bong tróc, để lộ lớp sắt mới bên dưới tiếp tục bị gỉ. Dần dần, cả miếng sắt có thể bị ăn mòn hoàn toàn.

## Vàng – kim loại "quý tộc"

Vàng, bạch kim được gọi là **kim loại quý** (kim loại trơ) vì chúng rất khó nhường electron, nên hầu như không phản ứng với oxy, nước hay hầu hết các axit thông thường. Chỉ có một số hỗn hợp đặc biệt như **nước cường toan** (hỗn hợp axit nitric và axit clohydric đặc) mới hòa tan được vàng.

Chính vì không bị gỉ, vàng được dùng làm trang sức, tiền tệ, và cả trong các mạch điện tử cao cấp để làm tiếp điểm.

## Chống gỉ cho sắt thép

- **Sơn, phủ dầu mỡ**: ngăn sắt tiếp xúc với không khí và nước.
- **Mạ kẽm**: kẽm hoạt động mạnh hơn sắt, nên bị oxi hóa trước, "hy sinh" để bảo vệ sắt. Tôn lợp mái, ống nước mạ kẽm dùng nguyên lý này.
- **Thép không gỉ (inox)**: hợp kim của sắt với crom (ít nhất khoảng 10,5%) và thường có niken. Crom tạo ra một lớp oxit mỏng, bền vững trên bề mặt giống như nhôm.
- **Gắn kim loại hy sinh**: thân tàu biển thường được gắn những khối kẽm hoặc nhôm để chúng bị ăn mòn thay cho thân tàu.

## Cột sắt không gỉ ở Delhi

Ở Delhi (Ấn Độ) có một cột sắt cao khoảng 7 mét, được dựng từ khoảng 1.600 năm trước, gần như không bị gỉ. Các nhà khoa học cho rằng hàm lượng phốt pho cao trong sắt cổ đã giúp hình thành một lớp màng bảo vệ đặc biệt, kết hợp với khí hậu tương đối khô.
'''),
dict(c='khoa-hoc', t='Vì sao đèn LED tiết kiệm điện hơn bóng đèn sợi đốt?', img='LED light bulb',
d='Bóng đèn sợi đốt biến phần lớn điện năng thành nhiệt. Đèn LED tạo ánh sáng trực tiếp từ chất bán dẫn, hiệu suất cao hơn nhiều lần.',
tags=['đèn led', 'tiết kiệm điện', 'bán dẫn'], src=[E('Light-emitting_diode'), E('Incandescent_light_bulb'), ('Nobel Prize in Physics 2014', 'https://www.nobelprize.org/prizes/physics/2014/summary/')],
b='''
Một bóng đèn LED 9 W có thể sáng tương đương bóng đèn sợi đốt 60 W, và bền hơn hàng chục lần. Bí mật nằm ở cách chúng tạo ra ánh sáng.

## Bóng đèn sợi đốt: "lò sưởi phát sáng"

Bóng đèn sợi đốt, loại phổ biến từ thời Thomas Edison, cho dòng điện chạy qua một sợi dây vonfram mảnh. Sợi dây nóng lên tới khoảng 2.500°C và phát sáng, giống như thanh sắt nung đỏ trong lò rèn.

Vấn đề là phần lớn năng lượng bị phát ra dưới dạng **tia hồng ngoại** (nhiệt) mà mắt không nhìn thấy. Chỉ khoảng **5%** điện năng được biến thành ánh sáng nhìn thấy. Chạm vào bóng đèn sợi đốt đang sáng, bạn sẽ bị bỏng.

## LED: ánh sáng từ chất bán dẫn

LED (diode phát quang) là một linh kiện bán dẫn nhỏ gồm hai lớp vật liệu: một lớp thừa electron, một lớp thiếu electron (có "lỗ trống"). Khi dòng điện chạy qua, electron di chuyển và kết hợp với lỗ trống, giải phóng năng lượng **trực tiếp dưới dạng ánh sáng**.

Màu của ánh sáng phụ thuộc vào vật liệu bán dẫn. Vì ánh sáng được tạo ra trực tiếp chứ không qua nung nóng, LED đạt hiệu suất cao hơn nhiều, tỏa ít nhiệt hơn.

## Bài toán ánh sáng xanh lam

LED đỏ và xanh lục đã có từ những năm 1960–1970, nhưng để tạo ra ánh sáng trắng, cần thêm **LED xanh lam**, thứ mà các nhà khoa học loay hoay suốt nhiều thập kỷ. Đầu những năm 1990, ba nhà khoa học Nhật Bản **Isamu Akasaki, Hiroshi Amano và Shuji Nakamura** đã chế tạo thành công LED xanh lam hiệu suất cao từ vật liệu gali nitrua. Họ được trao giải Nobel Vật lý năm 2014.

Ngày nay, hầu hết đèn LED trắng là LED xanh lam được phủ một lớp **chất huỳnh quang** màu vàng. Ánh sáng xanh lam kết hợp với ánh sáng vàng tạo thành ánh sáng trắng.

## Lợi ích của đèn LED

- Tiết kiệm điện nhiều lần so với bóng sợi đốt, đáng kể so với đèn huỳnh quang.
- Tuổi thọ dài, có thể hàng chục nghìn giờ.
- Bật sáng tức thì, không chứa thủy ngân như đèn huỳnh quang compact.
- Nhỏ gọn, được dùng trong màn hình điện thoại, TV, đèn xe, đèn giao thông.

## Mẹo chọn đèn LED

Hãy để ý **lumen** (lm) để biết độ sáng, thay vì chỉ nhìn công suất (W). Chú ý **nhiệt độ màu**: khoảng 2.700–3.000K cho ánh sáng vàng ấm, phù hợp phòng ngủ; khoảng 4.000K trung tính; khoảng 6.500K ánh sáng trắng lạnh, phù hợp nơi làm việc. Nên chọn sản phẩm có chỉ số hoàn màu (CRI) cao để màu sắc đồ vật trông tự nhiên hơn.
'''),
dict(c='khoa-hoc', t='Vì sao tiếng còi xe cứu thương thay đổi khi chạy qua?', img='ambulance siren street',
d='Khi nguồn âm lao về phía bạn, sóng âm bị nén lại và nghe cao hơn. Khi nó đi xa, sóng giãn ra và nghe trầm hơn. Đó là hiệu ứng Doppler.',
tags=['hiệu ứng doppler', 'âm thanh', 'vật lý đời sống'], src=[E('Doppler_effect'), E('Christian_Doppler'), E('Redshift')],
b='''
Đứng bên đường khi xe cứu thương bật còi lao tới, bạn nghe tiếng còi cao vút, rồi khi xe vượt qua, âm thanh đột ngột trầm xuống. Người lái xe thì nghe tiếng còi không hề thay đổi. Hiện tượng này gọi là **hiệu ứng Doppler**.

## Sóng âm bị "ép" và "giãn"

Âm thanh là sóng lan truyền trong không khí. Độ cao của âm (âm bổng hay trầm) phụ thuộc vào **tần số**, tức số đỉnh sóng đến tai mỗi giây.

- Khi xe chạy **về phía bạn**, mỗi đỉnh sóng mới được phát ra từ vị trí gần bạn hơn đỉnh trước. Các đỉnh sóng bị dồn sát nhau, nhiều đỉnh sóng đến tai hơn mỗi giây, nên âm thanh nghe **cao hơn**.
- Khi xe chạy **ra xa**, các đỉnh sóng bị giãn cách, ít đỉnh sóng đến tai hơn, âm thanh nghe **trầm hơn**.

Hãy tưởng tượng bạn thả những viên đá xuống mặt nước trong khi đi bộ dọc bờ ao: các vòng sóng phía trước bạn dày đặc hơn, phía sau thưa hơn.

## Christian Doppler và ban nhạc trên tàu hỏa

Năm 1842, nhà vật lý người Áo **Christian Doppler** đề xuất hiệu ứng này khi nghiên cứu màu sắc của ánh sáng từ các ngôi sao đôi. Năm 1845, nhà khoa học Hà Lan Buys Ballot kiểm chứng bằng một thí nghiệm thú vị: ông cho một nhóm nhạc công thổi kèn một nốt cố định trên toa tàu hỏa đang chạy, trong khi những người có khả năng cảm âm tốt đứng bên đường ray ghi lại cao độ họ nghe được.

## Ứng dụng khắp nơi

- **Súng bắn tốc độ** của cảnh sát giao thông phát sóng vô tuyến hoặc laser vào xe, đo sự thay đổi tần số của sóng phản xạ để tính vận tốc.
- **Radar thời tiết Doppler** đo chuyển động của hạt mưa, giúp phát hiện vùng gió xoáy trong cơn bão.
- **Siêu âm Doppler** trong y khoa đo tốc độ dòng máu chảy trong tim và mạch máu, giúp phát hiện hẹp mạch, hở van tim.

## Vũ trụ đang giãn nở

Hiệu ứng Doppler cũng xảy ra với ánh sáng. Ánh sáng từ một thiên thể đang tiến lại gần bị dịch về phía xanh lam, còn từ thiên thể đang rời xa thì bị dịch về phía đỏ (**dịch chuyển đỏ**). Khi quan sát thấy ánh sáng từ hầu hết các thiên hà đều bị dịch chuyển đỏ, các nhà thiên văn đầu thế kỷ 20 kết luận rằng vũ trụ đang giãn nở (về bản chất, đây là sự giãn nở của không gian, có khác với hiệu ứng Doppler thông thường).
'''),
dict(c='khoa-hoc', t='Phóng xạ là gì và có đáng sợ như ta nghĩ?', img='Geiger counter radiation',
d='Phóng xạ có ở khắp nơi trong tự nhiên, từ đất đá đến cơ thể người. Mức độ nguy hiểm phụ thuộc vào loại phóng xạ và liều lượng.',
tags=['phóng xạ', 'hạt nhân', 'marie curie'], src=[E('Radioactive_decay'), E('Marie_Curie'), E('Background_radiation')],
b='''
Chỉ nghe tới từ "phóng xạ", nhiều người đã liên tưởng đến bom nguyên tử, Chernobyl hay Fukushima. Nhưng thực tế, mỗi chúng ta đều tiếp xúc với phóng xạ hằng ngày, và phóng xạ cũng cứu sống rất nhiều người trong y học.

## Phóng xạ là gì?

Hạt nhân của một số nguyên tử không ổn định. Để trở nên ổn định hơn, chúng tự phát ra năng lượng và hạt dưới dạng **bức xạ**, quá trình gọi là **phân rã phóng xạ**. Có ba loại chính:

- **Alpha**: hạt nặng, chỉ đi được vài centimet trong không khí, bị chặn bởi một tờ giấy hoặc lớp da ngoài. Nhưng nguy hiểm nếu chất phát alpha lọt vào bên trong cơ thể.
- **Beta**: electron năng lượng cao, bị chặn bởi một tấm nhôm mỏng.
- **Gamma**: sóng điện từ năng lượng rất cao, xuyên qua cơ thể, cần lớp chì hoặc bê tông dày để chặn.

## Những người khám phá

Năm 1896, nhà vật lý Pháp **Henri Becquerel** tình cờ phát hiện muối urani làm đen phim ảnh dù được bọc kín. Sau đó, **Marie Curie** và chồng là Pierre Curie nghiên cứu sâu hơn, phát hiện hai nguyên tố mới là poloni và radi. Marie Curie là người đặt ra thuật ngữ "phóng xạ", và là người đầu tiên đoạt hai giải Nobel ở hai lĩnh vực khác nhau (Vật lý 1903, Hóa học 1911).

Thời đó, người ta chưa biết tác hại của phóng xạ. Sổ tay ghi chép của Marie Curie đến nay vẫn còn nhiễm phóng xạ và được bảo quản trong hộp chì.

## Phóng xạ quanh ta

Phóng xạ tự nhiên có ở khắp nơi:

- Khí **radon** từ đất đá, là nguồn phóng xạ tự nhiên lớn nhất với nhiều người.
- **Tia vũ trụ** từ không gian; đi máy bay ở độ cao lớn nhận thêm một ít.
- Thực phẩm: chuối, khoai tây, các loại hạt chứa kali-40.
- Chính cơ thể người cũng chứa một lượng nhỏ kali-40 và cacbon-14.

Trung bình, mỗi người trên thế giới nhận khoảng **2,4 millisievert** mỗi năm từ phóng xạ tự nhiên.

## Liều lượng mới là vấn đề

Như câu nói "liều lượng tạo nên chất độc", ở liều thấp, cơ thể có khả năng sửa chữa các tổn thương nhỏ. Liều rất cao trong thời gian ngắn có thể gây bỏng phóng xạ, hội chứng nhiễm xạ cấp tính. Phơi nhiễm kéo dài làm tăng nguy cơ ung thư.

## Phóng xạ có ích

- **Y học**: chụp X-quang, CT, xạ trị diệt tế bào ung thư, y học hạt nhân chẩn đoán bệnh tuyến giáp, tim.
- **Khảo cổ học**: phương pháp định tuổi bằng cacbon-14.
- **Năng lượng**: nhà máy điện hạt nhân sản xuất điện ít phát thải CO₂.
- **Nông nghiệp, thực phẩm**: chiếu xạ diệt khuẩn, kéo dài thời gian bảo quản.

Biểu tượng cảnh báo phóng xạ hình cánh quạt ba lá màu vàng đen xuất hiện ở những khu vực cần thận trọng. Khi thấy biểu tượng này, hãy tuân thủ hướng dẫn an toàn.
'''),
dict(c='khoa-hoc', t='Bê tông La Mã: vì sao bền hơn 2.000 năm?', img='Pantheon Rome dome',
d='Mái vòm Pantheon bằng bê tông không cốt thép vẫn đứng vững sau gần 1.900 năm. Bí quyết có thể nằm ở tro núi lửa và những cục vôi "tự chữa lành".',
tags=['bê tông la mã', 'vật liệu', 'la mã cổ đại'], src=[E('Roman_concrete'), E('Pantheon,_Rome'), ('Seymour et al., Science Advances (2023) – Hot mixing', 'https://doi.org/10.1126/sciadv.add1602')],
b='''
Nhiều công trình bê tông hiện đại bắt đầu nứt vỡ chỉ sau vài chục năm. Trong khi đó, đền **Pantheon** ở Rome với mái vòm bê tông không cốt thép lớn nhất thế giới vẫn đứng vững sau gần 1.900 năm. Những bến cảng La Mã ngâm trong nước biển hàng thế kỷ còn trở nên bền chắc hơn. Người La Mã đã làm thế nào?

## Thành phần đặc biệt

Bê tông La Mã được làm từ:

- **Vôi** (từ đá vôi nung).
- **Tro núi lửa**, đặc biệt là loại tro ở vùng Pozzuoli gần núi Vesuvius, gọi là **pozzolana**.
- Đá dăm, gạch vụn làm cốt liệu.
- Nước, kể cả nước biển cho các công trình ven biển.

Tro núi lửa phản ứng với vôi tạo ra các khoáng chất kết dính rất bền.

## Bê tông "lớn lên" trong nước biển

Năm 2017, nhóm nghiên cứu của nhà địa chất Marie Jackson phân tích bê tông từ các bến cảng La Mã cổ. Họ phát hiện nước biển thấm vào bê tông, phản ứng với tro núi lửa và vôi, tạo ra các tinh thể khoáng hiếm như **tobermorit nhôm** và phillipsit. Những tinh thể này phát triển trong các lỗ rỗng và vết nứt, làm bê tông chắc thêm theo thời gian. Bê tông hiện đại thì ngược lại, nước biển thường làm nó xuống cấp.

## Những cục vôi "tự chữa lành"

Năm 2023, các nhà khoa học tại Viện Công nghệ Massachusetts (MIT) và các cộng sự nghiên cứu những **cục vôi trắng nhỏ** thường thấy trong bê tông La Mã, trước đây bị cho là do trộn không đều. Họ đề xuất rằng người La Mã dùng phương pháp **"trộn nóng"**: trộn vôi sống trực tiếp với các nguyên liệu, tạo ra nhiệt và những cục vôi này.

Khi bê tông bị nứt và nước thấm vào, nước hòa tan canxi từ các cục vôi, rồi canxi kết tủa thành canxi cacbonat lấp đầy vết nứt. Nói cách khác, bê tông có khả năng **tự chữa lành**. Nhóm nghiên cứu đã thử nghiệm và cho thấy vết nứt trong mẫu bê tông trộn nóng tự liền lại sau khoảng hai tuần tiếp xúc với nước.

## Vì sao không dùng lại bê tông La Mã?

Bê tông La Mã có độ bền nén thấp hơn bê tông hiện đại, đông kết chậm hơn, và không thích hợp cho các tòa nhà chọc trời hay cầu lớn cần chịu lực cao. Ngoài ra, bê tông hiện đại thường có cốt thép bên trong. Thép bị gỉ khi nước thấm vào, nở ra và làm nứt bê tông, đây là một trong những nguyên nhân chính khiến công trình hiện đại xuống cấp.

## Bài học cho tương lai

Các nhà khoa học đang nghiên cứu kết hợp ý tưởng từ bê tông La Mã để tạo ra bê tông bền hơn, tự chữa lành, và ít phát thải CO₂ hơn. Ngành sản xuất xi măng hiện chiếm khoảng 8% lượng phát thải CO₂ toàn cầu, nên một loại bê tông bền gấp nhiều lần sẽ góp phần đáng kể bảo vệ môi trường.
'''),
dict(c='khoa-hoc', t='Đá khô là gì và vì sao "bốc khói" mà không tan chảy?', img='dry ice fog',
d='Đá khô là CO₂ ở thể rắn, lạnh khoảng −78,5°C. Nó chuyển thẳng từ rắn sang khí, tạo hiệu ứng sương mù trên sân khấu.',
tags=['đá khô', 'co2', 'thăng hoa'], src=[E('Dry_ice'), E('Sublimation_(phase_transition)')],
b='''
Trên sân khấu ca nhạc, những làn sương trắng bồng bềnh lan tỏa dưới chân ca sĩ. Trong các bữa tiệc, ly nước "bốc khói" đầy bí ẩn. Đằng sau là **đá khô**, một chất có tên gọi rất đúng: nó là "đá" nhưng không bao giờ làm ướt.

## Đá khô là gì?

Đá khô là **carbon dioxide (CO₂) ở thể rắn**, chính là khí ta thở ra và khí tạo bọt trong nước ngọt có ga. Để làm đá khô, người ta nén khí CO₂ dưới áp suất cao thành chất lỏng, rồi cho giãn nở đột ngột. Một phần CO₂ bay hơi lấy đi nhiệt mạnh, phần còn lại đông lại thành "tuyết" CO₂, sau đó được ép thành viên hoặc khối.

Ở áp suất khí quyển, đá khô có nhiệt độ khoảng **−78,5°C**, lạnh hơn nhiều so với đá thường (0°C).

## Thăng hoa: bỏ qua thể lỏng

Ở áp suất bình thường, CO₂ không thể tồn tại ở dạng lỏng. Khi ấm lên, đá khô chuyển trực tiếp từ thể rắn sang thể khí, quá trình gọi là **thăng hoa**. Vì vậy, nó không để lại vũng nước nào, và được gọi là "đá khô".

## "Khói" thực ra là gì?

Khí CO₂ bản thân trong suốt, không nhìn thấy được. Làn "khói" trắng ta thấy thực chất là **hơi nước trong không khí** bị CO₂ lạnh làm ngưng tụ thành những giọt nước li ti, giống như sương mù. Khi thả đá khô vào nước ấm, quá trình thăng hoa diễn ra mạnh, tạo ra lượng sương dày đặc.

Vì khí CO₂ lạnh nặng hơn không khí, làn sương lan sát mặt đất, tạo hiệu ứng sân khấu đẹp mắt.

## Đá khô dùng để làm gì?

- Bảo quản và vận chuyển thực phẩm đông lạnh, kem, hải sản.
- Vận chuyển vắc-xin, mẫu xét nghiệm, mẫu sinh học cần nhiệt độ thấp.
- Làm sạch bề mặt máy móc công nghiệp bằng cách phun hạt đá khô.
- Tạo hiệu ứng sương mù trên sân khấu, trong phim ảnh.

## Lưu ý an toàn

Đá khô hấp dẫn nhưng có thể gây nguy hiểm nếu dùng sai cách:

- **Không chạm tay trần**: nhiệt độ cực thấp có thể gây bỏng lạnh chỉ trong vài giây. Hãy dùng găng tay cách nhiệt hoặc kẹp gắp.
- **Không nuốt hay ngậm** đá khô, kể cả những viên trong đồ uống "bốc khói". Đá khô có thể gây bỏng lạnh miệng, thực quản, dạ dày. Hãy đợi đá khô thăng hoa hết trước khi uống.
- **Không đậy kín** trong hộp, chai: khí CO₂ tích tụ có thể làm vật chứa phát nổ.
- **Dùng nơi thông thoáng**: CO₂ có thể chiếm chỗ oxy trong phòng kín hoặc xe ô tô đóng cửa, gây ngạt.
'''),
dict(c='khoa-hoc', t='Cơ thể ta 37°C, sao trời 37°C lại thấy nóng bức?', img='heat wave thermometer city',
d='Cơ thể luôn sinh ra nhiệt và cần thải bớt ra môi trường. Khi không khí nóng gần bằng thân nhiệt, nhiệt khó thoát ra, nhất là khi trời nồm ẩm.',
tags=['nắng nóng', 'thân nhiệt', 'vật lý đời sống'], src=[E('Thermoregulation'), E('Heat_index'), E('Wet-bulb_temperature')],
b='''
Nhiệt độ cơ thể người khoảng 37°C. Nghe có vẻ hợp lý khi nghĩ rằng ngày 37°C sẽ thật dễ chịu, không nóng không lạnh. Nhưng thực tế, 37°C là một ngày nóng như "đổ lửa". Vì sao vậy?

## Cơ thể là một "lò sưởi" luôn bật

Mọi hoạt động sống, từ nhịp tim, hô hấp đến tiêu hóa, đều sinh ra nhiệt. Ngay cả khi nằm yên, cơ thể người trưởng thành tỏa ra nhiệt tương đương một bóng đèn sợi đốt khoảng 80–100 W. Khi vận động, con số này tăng lên nhiều lần.

Để giữ thân nhiệt ổn định quanh 37°C, cơ thể phải **liên tục thải nhiệt** ra môi trường.

## Thải nhiệt cần chênh lệch

Nhiệt truyền từ nơi nóng sang nơi lạnh. Lớp da của chúng ta thường có nhiệt độ khoảng 32–35°C, thấp hơn thân nhiệt bên trong. Khi trời khoảng 22–26°C, nhiệt từ da dễ dàng thoát ra không khí, ta thấy dễ chịu.

Khi không khí nóng 35–37°C, gần bằng hoặc cao hơn nhiệt độ da, cơ thể gần như **không thể tỏa nhiệt** bằng cách truyền nhiệt thông thường, thậm chí còn nhận thêm nhiệt từ không khí. Cảm giác nóng bức là tín hiệu cơ thể đang "quá tải".

## Mồ hôi – hệ thống làm mát cuối cùng

Lúc này, cơ thể dựa chủ yếu vào **đổ mồ hôi**. Khi mồ hôi bay hơi, nó lấy đi nhiệt từ da. Nhưng nếu không khí quá ẩm, như những ngày nồm hay trước cơn mưa, mồ hôi khó bay hơi, chỉ chảy ròng ròng mà không làm mát được. Đó là lý do 35°C ở Hà Nội ẩm ướt có thể khó chịu hơn 40°C ở vùng sa mạc khô.

Các nhà khí tượng dùng **chỉ số nhiệt** (heat index) hay "nhiệt độ cảm nhận" để tính cả độ ẩm. Ngày 35°C với độ ẩm cao có thể cho cảm giác như trên 45°C.

## Giới hạn sinh tồn

Các nhà khoa học dùng **nhiệt độ bầu ướt**, kết hợp nhiệt độ và độ ẩm, để đánh giá khả năng làm mát bằng mồ hôi. Khi nhiệt độ bầu ướt quá cao, cơ thể không còn tự làm mát được, có thể dẫn tới sốc nhiệt, đe dọa tính mạng, kể cả với người khỏe mạnh ngồi trong bóng râm.

## Phòng tránh sốc nhiệt

- Uống đủ nước, kể cả khi chưa khát; bổ sung điện giải khi ra nhiều mồ hôi.
- Tránh ra ngoài nắng và lao động nặng vào khoảng 11–15 giờ.
- Mặc quần áo rộng, sáng màu, thoáng mát; đội mũ rộng vành.
- Không để trẻ em, người già, thú cưng trong ô tô đóng kín cửa.
- Chú ý dấu hiệu sốc nhiệt: da nóng đỏ, đau đầu, chóng mặt, buồn nôn, lú lẫn. Cần đưa người bệnh vào chỗ mát, làm mát cơ thể và gọi **cấp cứu 115**.
'''),
dict(c='khoa-hoc', t='Kính râm phân cực hoạt động như thế nào?', img='polarized sunglasses glare water',
d='Ánh sáng phản chiếu từ mặt nước, mặt đường thường dao động theo phương ngang. Kính phân cực có "hàng rào" chỉ cho ánh sáng dao động dọc đi qua.',
tags=['kính phân cực', 'ánh sáng', 'quang học'], src=[E('Polarizer'), E('Polarization_(waves)'), E('Edwin_H._Land')],
b='''
Đeo kính râm phân cực khi đi câu cá hay lái xe, bạn sẽ thấy ánh chói lóa trên mặt nước, mặt đường biến mất, có thể nhìn rõ cả đá cuội dưới đáy suối. Đây là một ứng dụng thú vị của tính chất ánh sáng mà mắt thường không nhận ra: **sự phân cực**.

## Ánh sáng là sóng dao động

Ánh sáng là sóng điện từ, có điện trường dao động vuông góc với hướng truyền. Ánh sáng Mặt Trời là **ánh sáng không phân cực**: điện trường dao động theo mọi phương, ngang, dọc, chéo một cách ngẫu nhiên.

## Phản xạ tạo ra ánh sáng phân cực

Khi ánh sáng chiếu xiên lên một bề mặt phẳng như mặt nước, mặt kính, mặt đường ướt, ánh sáng phản xạ có xu hướng dao động chủ yếu theo **phương nằm ngang**, song song với bề mặt. Đây là ánh sáng đã bị phân cực, và chính là nguồn gây chói mắt.

## "Hàng rào" phân tử

Tròng kính phân cực có một lớp màng đặc biệt chứa các chuỗi phân tử dài xếp song song, giống như những thanh hàng rào. Lớp màng chỉ cho ánh sáng dao động theo một phương đi qua.

Kính râm phân cực được thiết kế để chỉ cho **ánh sáng dao động dọc** đi qua, chặn phần lớn ánh sáng dao động ngang. Kết quả là ánh chói từ mặt nước, mặt đường bị loại bỏ, trong khi ta vẫn nhìn rõ các vật khác.

## Thử nghiệm đơn giản

- Đeo kính phân cực và nghiêng đầu 90 độ khi nhìn mặt nước: ánh chói sẽ xuất hiện trở lại.
- Nhìn màn hình điện thoại hoặc máy tính qua kính phân cực rồi xoay kính: màn hình có thể tối đen ở một góc nhất định, vì nhiều màn hình LCD phát ra ánh sáng đã phân cực.
- Chồng hai tròng kính phân cực lên nhau rồi xoay một tròng 90 độ: ánh sáng gần như bị chặn hoàn toàn.

## Người đưa kính phân cực vào đời sống

Năm 1929, nhà phát minh người Mỹ **Edwin Land** tạo ra tấm phân cực bằng nhựa giá rẻ, và sau đó thành lập công ty Polaroid. Kính râm phân cực bắt đầu phổ biến từ những năm 1930. Land sau này còn nổi tiếng với máy ảnh chụp lấy ngay.

## Phân cực trong tự nhiên

Nhiều loài động vật như ong mật, kiến, một số loài chim nhìn thấy được ánh sáng phân cực của bầu trời và dùng nó như la bàn để định hướng. Người Viking có thể đã dùng "đá Mặt Trời", một loại tinh thể có khả năng phân cực ánh sáng, để xác định vị trí Mặt Trời trong những ngày nhiều mây trên biển.

## Lưu ý

Kính phân cực có thể làm khó đọc một số màn hình LCD trên ô tô, máy rút tiền, đồng hồ trên máy bay. Ngoài ra, phân cực chỉ chống chói, còn khả năng chống tia UV phụ thuộc vào lớp lọc UV riêng của kính.
'''),
]

write(items, '2026-11-30')
