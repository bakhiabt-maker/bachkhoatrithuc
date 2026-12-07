from mk import write, E, W

items = [
dict(c='trai-dat', t='Vì sao nước biển lại mặn?', img='sea salt evaporation pond',
d='Mỗi lít nước biển chứa khoảng 35 gam muối. Lượng muối khổng lồ ấy đến từ đá trên đất liền, từ miệng núi lửa dưới đáy biển và hàng trăm triệu năm tích tụ.',
tags=['đại dương', 'muối', 'địa chất'], src=[E('Seawater'), ('NOAA – Why is the ocean salty?', 'https://oceanservice.noaa.gov/facts/whysalty.html')],
b='''
Nếu làm bay hơi hết nước trong đại dương, lớp muối còn lại có thể phủ kín toàn bộ đất liền với độ dày hơn 150 mét. Vậy muối ở đâu ra, và vì sao sông thì ngọt còn biển lại mặn?

## Muối bắt đầu từ mưa và đá

Nước mưa hòa tan một ít khí CO₂ trong không khí nên có tính axit rất nhẹ. Khi rơi xuống và chảy trên mặt đất, nước mưa chậm rãi bào mòn đá, hòa tan các khoáng chất như natri, canxi, magie, kali. Sông suối mang những ion này ra biển.

Nước sông vẫn có muối, nhưng nồng độ rất thấp nên ta thấy ngọt. Điều khác biệt nằm ở chỗ: khi ra đến biển, nước bốc hơi lên trời, còn muối thì **ở lại**. Chu trình này lặp lại suốt hàng trăm triệu năm, khiến muối tích tụ dần.

## Nguồn muối từ đáy biển

Ngoài sông ngòi, các miệng phun thủy nhiệt dưới đáy đại dương và núi lửa ngầm cũng đưa khoáng chất vào nước biển. Nước biển thấm xuống các khe nứt của vỏ Trái Đất, bị đun nóng bởi magma, hòa tan kim loại rồi phun trở lại.

## Thành phần của muối biển

Hai ion phổ biến nhất trong nước biển là **clorua** và **natri**, chiếm khoảng 85% lượng muối hòa tan. Đó cũng chính là thành phần của muối ăn (NaCl). Phần còn lại là sunfat, magie, canxi, kali…

## Biển nào mặn nhất?

Độ mặn trung bình của đại dương khoảng 3,5%. Biển Đỏ và vùng Địa Trung Hải mặn hơn do nắng nóng, bốc hơi mạnh mà ít sông đổ vào. Ngược lại, biển Baltic khá nhạt vì nhận nhiều nước ngọt. Còn Biển Chết – thực ra là một hồ nước mặn – có độ mặn gần 34%, mặn tới mức người có thể nổi bồng bềnh mà không cần bơi.

## Biển có ngày càng mặn hơn không?

Không đáng kể. Các nhà khoa học cho rằng độ mặn của đại dương đã gần ổn định trong rất lâu, vì muối cũng bị lấy đi: lắng xuống trầm tích đáy biển, tạo thành các mỏ muối, hoặc bị sinh vật sử dụng để xây vỏ.
'''),
dict(c='trai-dat', t='Sóng thần hình thành như thế nào?', img='tsunami 2004 Indian Ocean',
d='Sóng thần ngoài khơi chỉ cao vài chục centimet nhưng lao đi nhanh như máy bay. Khi vào gần bờ, nó dựng đứng thành bức tường nước hủy diệt.',
tags=['sóng thần', 'động đất', 'thiên tai'], src=[E('Tsunami'), E('2004_Indian_Ocean_earthquake_and_tsunami')],
b='''
Ngày 26/12/2004, một trận động đất mạnh khoảng 9,1 độ ngoài khơi Sumatra (Indonesia) tạo ra những đợt sóng thần càn quét bờ biển của hơn chục quốc gia quanh Ấn Độ Dương, cướp đi khoảng 230.000 sinh mạng. Đó là một trong những thảm họa thiên nhiên chết chóc nhất lịch sử hiện đại.

## Không phải sóng gió bình thường

Sóng biển thường ngày do gió tạo ra và chỉ làm chuyển động lớp nước gần mặt. Sóng thần thì khác: nó làm dịch chuyển **toàn bộ cột nước** từ đáy biển lên tới mặt.

Nguyên nhân phổ biến nhất là động đất dưới đáy biển, khi một mảng kiến tạo đột ngột trồi lên hoặc sụt xuống, đẩy một khối nước khổng lồ. Ngoài ra, sóng thần có thể do lở đất dưới biển, núi lửa phun trào, hiếm hơn là thiên thạch rơi.

## Nhanh như máy bay phản lực

Ở vùng biển sâu khoảng 4.000 mét, sóng thần di chuyển với tốc độ có thể đạt 700–800 km/h. Thế nhưng độ cao sóng ngoài khơi thường chỉ vài chục centimet, còn khoảng cách giữa hai đỉnh sóng lên tới hàng trăm kilômét. Tàu thuyền ngoài khơi gần như không nhận ra.

## Dựng đứng khi vào bờ

Khi tiến vào vùng nước nông, phần đáy sóng bị ma sát làm chậm lại, còn năng lượng bị dồn lên phía trên. Sóng co ngắn lại và cao vọt lên, có thể tới hơn chục mét, ập vào bờ như một bức tường nước kèm dòng chảy cực mạnh.

## Dấu hiệu cảnh báo

- Mặt đất rung mạnh khi đang ở gần biển.
- Nước biển **rút ra xa bất thường**, để lộ đáy biển. Đây là phần lõm của sóng đến trước.
- Tiếng gầm lớn từ phía biển.

Khi thấy những dấu hiệu này, cần chạy ngay lên vùng đất cao, không đứng lại xem hay nhặt cá. Sóng thần thường đến thành nhiều đợt, đợt sau có thể lớn hơn đợt đầu.

## Hệ thống cảnh báo

Sau năm 2004, Ấn Độ Dương đã có hệ thống cảnh báo sóng thần với các phao đo áp suất đáy biển và trạm địa chấn. Việt Nam cũng xây dựng các trạm cảnh báo ven biển và tập huấn sơ tán cho người dân.
'''),
dict(c='trai-dat', t='Núi lửa phun trào: điều gì diễn ra dưới lòng đất?', img='volcano eruption lava',
d='Bên dưới mỗi ngọn núi lửa là một buồng magma nóng hơn 1.000°C. Khí bị nén trong đó quyết định núi lửa chảy dung nham êm ả hay nổ tung dữ dội.',
tags=['núi lửa', 'magma', 'địa chất'], src=[E('Volcano'), ('USGS – Volcano Hazards Program', 'https://www.usgs.gov/programs/VHP')],
b='''
Trên Trái Đất có khoảng 1.350 núi lửa có khả năng hoạt động, chưa kể rất nhiều núi lửa ẩn dưới đáy đại dương. Mỗi lần phun trào, chúng cho ta thấy Trái Đất bên dưới chân mình vẫn đang sôi sục.

## Magma từ đâu ra?

Phần lớn lớp phủ bên dưới vỏ Trái Đất là đá rắn nhưng nóng và dẻo. Ở một số nơi, đá này bị nóng chảy một phần thành **magma**, thường xảy ra khi:

- Hai mảng kiến tạo tách xa nhau (như sống núi giữa Đại Tây Dương, Iceland), áp suất giảm làm đá dễ nóng chảy.
- Một mảng đại dương chìm xuống dưới mảng khác (như vùng "Vành đai lửa" Thái Bình Dương), nước mang theo làm hạ nhiệt độ nóng chảy của đá.
- Các "điểm nóng" nơi dòng vật chất nóng trồi lên từ sâu bên dưới (như quần đảo Hawaii).

Magma nhẹ hơn đá xung quanh nên từ từ nổi lên, tích tụ trong buồng magma cách mặt đất vài kilômét.

## Khí – "ngòi nổ" của núi lửa

Magma chứa hơi nước, CO₂, khí lưu huỳnh hòa tan, giống như CO₂ trong chai nước ngọt. Khi magma đi lên gần mặt đất, áp suất giảm, khí thoát ra thành bọt. Nếu magma loãng, bọt khí thoát dễ dàng, dung nham chảy tràn tương đối êm như ở Hawaii. Nếu magma đặc quánh, giàu silic, khí bị kẹt lại cho tới khi áp suất phá vỡ tất cả, tạo ra vụ nổ dữ dội như núi St. Helens (Mỹ, 1980) hay Pinatubo (Philippines, 1991).

## Nguy hiểm không chỉ ở dung nham

Dung nham thường chảy chậm, con người có thể tránh được. Nguy hiểm hơn là **dòng chảy vụn núi lửa**: hỗn hợp khí nóng, tro và đá lao xuống sườn núi với tốc độ hàng trăm km/h. Tro bụi phun cao có thể làm tê liệt đường hàng không, còn khí lưu huỳnh lên tầng bình lưu có thể làm mát khí hậu toàn cầu, như sau vụ Pinatubo.

## Việt Nam có núi lửa không?

Có, nhưng đã ngừng hoạt động từ lâu. Tây Nguyên và Lý Sơn có nhiều dấu tích núi lửa cổ, chính lớp đất đỏ bazan màu mỡ trồng cà phê, hồ tiêu là sản phẩm phong hóa từ dung nham xưa.
'''),
dict(c='trai-dat', t='Hang Sơn Đoòng được hình thành như thế nào?', img='Son Doong cave',
d='Hang động lớn nhất thế giới ở Quảng Bình hình thành nhờ dòng sông ngầm bào mòn đá vôi suốt hàng triệu năm, rồi trần hang sập tạo nên những khu rừng trong lòng núi.',
tags=['sơn đoòng', 'hang động', 'quảng bình'], src=[E('Sơn_Đoòng_cave'), E('Phong_Nha-Kẻ_Bàng_National_Park')],
b='''
Hang Sơn Đoòng thuộc Vườn quốc gia Phong Nha – Kẻ Bàng (Quảng Bình) được một người dân địa phương, ông Hồ Khanh, tìm thấy cửa hang vào năm 1990, rồi được đoàn thám hiểm Hội Hang động Hoàng gia Anh khảo sát năm 2009. Kể từ đó, nó được biết đến là hang động tự nhiên có lòng hang lớn nhất thế giới.

## Lớn đến mức nào?

Một số đoạn của Sơn Đoòng cao hơn 200 mét và rộng tới 150 mét. Người ta thường ví rằng một chiếc máy bay Boeing 747 có thể bay qua một số đoạn hang, và có thể đặt vừa cả một dãy nhà chọc trời trong đó. Tổng chiều dài hang khoảng 9 km.

## Nước tạo nên hang

Vùng Phong Nha – Kẻ Bàng là khối núi đá vôi rất cổ, hình thành từ trầm tích biển cách đây hàng trăm triệu năm. Nước mưa thấm CO₂ trở thành axit cacbonic yếu, có thể hòa tan đá vôi. Theo thời gian, nước len lỏi theo các khe nứt, mở rộng chúng thành đường hầm.

Ở Sơn Đoòng, một dòng sông ngầm chảy dọc theo đường đứt gãy yếu trong đá đã bào mòn khối đá vôi suốt khoảng 2–5 triệu năm, khoét nên lòng hang khổng lồ.

## Giếng trời và rừng trong hang

Ở một số đoạn, trần hang bị sụt xuống, tạo thành **hố sụt** khổng lồ. Ánh sáng Mặt Trời chiếu qua đây nuôi dưỡng cả một khu rừng nhiệt đới bên trong hang, với cây cao hàng chục mét. Đoàn thám hiểm đặt tên cho một khu vực là "Vườn Địa Đàng".

## Những "kỷ lục" bên trong

- Những bức tường thạch nhũ cao lớn, trong đó có một khối được đặt tên là "Bức tường Việt Nam" cao khoảng 90 mét.
- Những "ngọc trai hang động": các viên canxit tròn hình thành khi nước nhỏ giọt làm canxit bám quanh một hạt nhân, liên tục lăn đều.
- Mây hình thành ngay trong hang do chênh lệch nhiệt độ giữa các khu vực.

## Bảo tồn

Sơn Đoòng nằm trong Di sản thiên nhiên thế giới Phong Nha – Kẻ Bàng được UNESCO công nhận. Số lượng khách thám hiểm mỗi năm được giới hạn chặt chẽ để bảo vệ hệ sinh thái mong manh trong hang.
'''),
dict(c='trai-dat', t='Vì sao Trái Đất có bốn mùa?', img='Earth axial tilt seasons diagram',
d='Nhiều người nghĩ mùa hè là lúc Trái Đất gần Mặt Trời hơn. Thực ra nguyên nhân chính là trục quay nghiêng khoảng 23,4 độ.',
tags=['các mùa', 'trục trái đất', 'khí hậu'], src=[E('Season'), E('Axial_tilt')],
b='''
Một quan niệm sai phổ biến là: mùa hè nóng vì Trái Đất ở gần Mặt Trời, mùa đông lạnh vì ở xa. Thực tế, Trái Đất ở gần Mặt Trời nhất vào khoảng **đầu tháng 1**, đúng lúc Bắc bán cầu đang mùa đông.

## Thủ phạm là độ nghiêng

Trục quay của Trái Đất nghiêng khoảng 23,4 độ so với phương vuông góc với mặt phẳng quỹ đạo. Trục này luôn hướng về cùng một phía trong không gian (gần sao Bắc Cực) suốt năm.

Vì vậy, khi Trái Đất đi quanh Mặt Trời:

- Có nửa năm, Bắc bán cầu nghiêng **về phía** Mặt Trời: nắng chiếu gần thẳng góc hơn, ngày dài hơn đêm. Đó là mùa hè ở Bắc bán cầu.
- Nửa năm còn lại, Bắc bán cầu nghiêng **ra xa**: nắng chiếu xiên, ngày ngắn. Đó là mùa đông.

Nam bán cầu thì ngược lại. Khi Hà Nội đang rét, Úc đang đón Giáng sinh giữa mùa hè.

## Vì sao nắng xiên lại kém nóng?

Hãy tưởng tượng chiếu đèn pin thẳng xuống bàn: vệt sáng nhỏ và sáng. Nghiêng đèn đi, vệt sáng loang rộng và mờ hơn. Cùng một lượng năng lượng nhưng phân bố trên diện tích lớn hơn, nên mỗi mét vuông nhận ít nhiệt hơn. Ánh nắng xiên còn phải đi qua lớp khí quyển dày hơn.

## Những mốc đặc biệt

- **Hạ chí** (khoảng 21/6): ngày dài nhất năm ở Bắc bán cầu.
- **Đông chí** (khoảng 21–22/12): ngày ngắn nhất.
- **Xuân phân, thu phân** (khoảng 20/3 và 22–23/9): ngày và đêm gần dài bằng nhau trên khắp Trái Đất.

## Vì sao miền Nam Việt Nam chỉ có hai mùa?

Càng gần xích đạo, góc chiếu của Mặt Trời thay đổi càng ít trong năm, nên nhiệt độ ít chênh lệch. Ở vùng nhiệt đới như miền Nam, khí hậu được chi phối nhiều hơn bởi gió mùa, tạo ra mùa mưa và mùa khô thay vì bốn mùa rõ rệt như miền Bắc.
'''),
dict(c='trai-dat', t='Bão hình thành như thế nào và vì sao lại xoáy tròn?', img='typhoon satellite image eye',
d='Bão nhiệt đới là cỗ máy nhiệt khổng lồ được nuôi bằng nước biển ấm. Lực Coriolis do Trái Đất tự quay khiến chúng xoáy tròn.',
tags=['bão', 'thời tiết', 'khí tượng'], src=[E('Tropical_cyclone'), E('Coriolis_force')],
b='''
Mỗi năm, Biển Đông có trung bình khoảng 10 cơn bão và áp thấp nhiệt đới, nhiều cơn đổ bộ vào Việt Nam. Từ ảnh vệ tinh, một cơn bão mạnh trông như chiếc đĩa mây khổng lồ với "con mắt" tĩnh lặng ở giữa.

## Nhiên liệu: nước biển ấm

Bão nhiệt đới chỉ hình thành trên vùng biển có nhiệt độ mặt nước khoảng 26–27°C trở lên. Nước ấm bốc hơi mạnh, không khí ẩm nóng bay lên cao, nguội đi và ngưng tụ thành mây. Quá trình ngưng tụ **giải phóng nhiệt**, làm không khí nóng thêm và bay lên mạnh hơn, hút thêm không khí ẩm từ mặt biển vào. Một vòng lặp tự khuếch đại ra đời.

## Vì sao bão xoáy?

Không khí ở xung quanh bị hút vào vùng áp thấp ở trung tâm. Nhưng vì Trái Đất tự quay, các dòng khí bị lệch hướng bởi **lực Coriolis**. Ở Bắc bán cầu, kết quả là bão xoáy ngược chiều kim đồng hồ; ở Nam bán cầu thì cùng chiều kim đồng hồ.

Lực Coriolis gần như bằng không ở xích đạo, vì vậy bão hiếm khi hình thành ở vùng sát xích đạo (trong khoảng 5 vĩ độ).

## Mắt bão

Ở tâm những cơn bão mạnh có vùng **mắt bão** rộng vài chục kilômét, trời có thể quang đãng và gió nhẹ. Bao quanh là **thành mắt bão** với gió mạnh nhất và mưa dữ dội nhất. Khi mắt bão đi qua, nhiều người tưởng bão đã tan và ra ngoài, rồi bị bất ngờ khi thành bão phía bên kia ập tới với gió đổi chiều.

## Bão yếu đi khi vào đất liền

Khi đổ bộ, bão mất nguồn hơi nước ấm và gặp ma sát với địa hình nên suy yếu dần. Tuy vậy, lượng mưa lớn sau bão vẫn có thể gây lũ lụt, sạt lở nghiêm trọng.

## Bão, hurricane, typhoon

Đây là cùng một hiện tượng nhưng có tên khác nhau theo khu vực: "hurricane" ở Đại Tây Dương và đông Thái Bình Dương, "typhoon" ở tây bắc Thái Bình Dương (gồm Biển Đông), "cyclone" ở Ấn Độ Dương và Nam Thái Bình Dương.
'''),
dict(c='trai-dat', t='San hô tẩy trắng: vì sao rạn san hô đang "mất màu"?', img='coral bleaching Great Barrier Reef',
d='San hô sống nhờ những tảo nhỏ cộng sinh. Khi nước biển quá nóng, mối quan hệ ấy tan vỡ và cả rạn san hô trắng bệch.',
tags=['san hô', 'đại dương', 'biến đổi khí hậu'], src=[E('Coral_bleaching'), ('NOAA – What is coral bleaching?', 'https://oceanservice.noaa.gov/facts/coral_bleach.html')],
b='''
Rạn san hô chỉ chiếm chưa tới 1% diện tích đáy đại dương nhưng là nơi sinh sống của khoảng một phần tư các loài sinh vật biển. Chúng được ví như "rừng mưa nhiệt đới của đại dương".

## San hô là động vật

Mỗi khối san hô là tập hợp hàng nghìn **polyp**, những con vật nhỏ họ hàng với sứa. Polyp tiết ra bộ xương đá vôi, tích tụ qua nhiều thế hệ thành rạn san hô khổng lồ.

Bí mật của san hô là những tảo cực nhỏ tên **zooxanthellae** sống bên trong mô của chúng. Tảo quang hợp và chia sẻ đến phần lớn chất dinh dưỡng cho san hô, đổi lại được chỗ ở an toàn. Tảo cũng chính là thứ mang lại màu sắc rực rỡ cho san hô.

## Khi nước quá nóng

Nếu nhiệt độ nước biển cao hơn mức bình thường khoảng 1°C trong nhiều tuần, tảo bị "căng thẳng" và sinh ra chất có hại. San hô buộc phải tống tảo ra ngoài. Không còn tảo, mô san hô trở nên trong suốt, lộ bộ xương trắng bên dưới. Đó là hiện tượng **tẩy trắng**.

San hô bị tẩy trắng chưa chết ngay. Nếu nhiệt độ sớm trở lại bình thường, tảo có thể quay lại. Nhưng nếu tình trạng kéo dài, san hô sẽ chết đói và bị rong tảo phủ kín.

## Những đợt tẩy trắng toàn cầu

Các nhà khoa học đã ghi nhận nhiều đợt tẩy trắng hàng loạt trên toàn cầu, trong đó có các đợt 1998, 2010, 2014–2017 và đợt bắt đầu từ năm 2023. Rạn san hô Great Barrier ở Úc, hệ thống rạn lớn nhất thế giới, đã chịu nhiều đợt tẩy trắng nặng.

Ngoài nhiệt độ, ô nhiễm, nước đục, axit hóa đại dương do hấp thụ CO₂ và đánh bắt bằng chất nổ cũng khiến san hô suy yếu.

## Việt Nam có san hô không?

Có. Vùng biển Việt Nam có hàng trăm loài san hô, tập trung ở Nha Trang (Hòn Mun), Côn Đảo, Phú Quốc, Cù Lao Chàm, Lý Sơn và quần đảo Trường Sa. Nhiều khu bảo tồn biển được thành lập để bảo vệ những rạn san hô này.

## Có thể cứu san hô?

Các nhà khoa học đang thử nghiệm nuôi trồng và cấy ghép san hô, chọn lọc các dòng chịu nhiệt tốt. Nhưng giải pháp căn bản vẫn là hạn chế sự nóng lên của đại dương.
'''),
dict(c='trai-dat', t='Bên trong Trái Đất có gì?', img='Earth interior layers diagram',
d='Chưa ai khoan xuyên được lớp vỏ Trái Đất, nhưng nhờ sóng động đất, các nhà khoa học biết bên dưới có lớp phủ, lõi ngoài lỏng và lõi trong rắn nóng như bề mặt Mặt Trời.',
tags=['cấu tạo trái đất', 'lõi trái đất', 'địa chất'], src=[E('Structure_of_Earth'), E('Kola_Superdeep_Borehole')],
b='''
Lỗ khoan sâu nhất mà con người từng tạo ra là **lỗ khoan siêu sâu Kola** ở Nga, sâu khoảng 12,2 km. Con số đó chưa bằng 0,2% quãng đường tới tâm Trái Đất (khoảng 6.371 km). Vậy làm sao chúng ta biết bên dưới có gì?

## "Siêu âm" Trái Đất bằng động đất

Mỗi trận động đất phát ra sóng địa chấn lan xuyên qua Trái Đất. Sóng truyền nhanh, chậm, bị bẻ cong hoặc phản xạ tùy theo loại vật chất mà nó đi qua. Đặc biệt, **sóng S** (sóng ngang) không thể đi qua chất lỏng. Bằng cách ghi lại sóng ở hàng nghìn trạm khắp thế giới, các nhà khoa học vẽ được "bản đồ" bên trong hành tinh.

## Các lớp của Trái Đất

**1. Vỏ Trái Đất**: lớp ngoài cùng mỏng nhất, dày khoảng 5–10 km dưới đại dương và 30–70 km dưới các lục địa. Vỏ bị chia thành các mảng kiến tạo.

**2. Lớp phủ (manti)**: dày gần 2.900 km, chiếm khoảng 84% thể tích Trái Đất. Lớp phủ là đá rắn nhưng nóng, có thể "chảy" cực chậm, chỉ vài centimet mỗi năm. Dòng đối lưu chậm chạp ấy là động lực đẩy các mảng kiến tạo.

**3. Lõi ngoài**: lớp sắt và niken **lỏng**, dày khoảng 2.200 km. Kim loại lỏng chuyển động tạo ra từ trường Trái Đất, tấm khiên bảo vệ ta khỏi gió Mặt Trời.

**4. Lõi trong**: quả cầu sắt – niken **rắn**, bán kính khoảng 1.220 km. Nhiệt độ ở đây được ước tính khoảng 5.000–6.000°C, tương đương bề mặt Mặt Trời. Dù nóng như vậy, áp suất khổng lồ giữ cho nó ở thể rắn.

## Người phát hiện ra lõi trong

Năm 1936, nhà địa chấn học người Đan Mạch **Inge Lehmann** phân tích sóng động đất và nhận ra có những tín hiệu chỉ có thể giải thích nếu tồn tại một lõi rắn bên trong lõi lỏng. Phát hiện của bà là một trong những cột mốc quan trọng của khoa học Trái Đất.

## Sức nóng từ đâu?

Nhiệt bên trong Trái Đất đến từ hai nguồn chính: nhiệt còn sót lại từ thời hành tinh hình thành cách đây khoảng 4,5 tỷ năm, và nhiệt sinh ra do sự phân rã của các nguyên tố phóng xạ như urani, thori, kali.
'''),
dict(c='trai-dat', t='Kỷ băng hà: khi Trái Đất bị phủ băng', img='Last Glacial Maximum ice sheet',
d='Cách đây khoảng 20.000 năm, băng phủ dày hàng kilômét trên Bắc Mỹ và Bắc Âu, mực nước biển thấp hơn hiện nay khoảng 120 mét.',
tags=['kỷ băng hà', 'khí hậu cổ', 'băng hà'], src=[E('Last_Glacial_Maximum'), E('Milankovitch_cycles')],
b='''
Nếu quay ngược thời gian khoảng 20.000 năm, bạn sẽ thấy một Trái Đất rất khác: các dải băng dày tới 3–4 km phủ kín Canada, bắc nước Mỹ và Bắc Âu. Đây là thời kỳ cực đại băng hà cuối cùng.

## Kỷ băng hà là gì?

Theo nghĩa rộng, Trái Đất đang ở trong một kỷ băng hà, vì vẫn còn các dải băng lớn ở Nam Cực và Greenland. Kỷ băng hà hiện tại bắt đầu khoảng 2,6 triệu năm trước. Trong đó có những **thời kỳ băng giá** kéo dài khoảng chục vạn năm, xen kẽ với các **thời kỳ gian băng** ấm hơn. Chúng ta đang sống trong một thời kỳ gian băng bắt đầu khoảng 11.700 năm trước.

## Vì sao băng tiến rồi lùi?

Năm 1920–1940, nhà khoa học Serbia **Milutin Milanković** tính toán rằng quỹ đạo và trục quay của Trái Đất thay đổi theo chu kỳ:

- Quỹ đạo dao động giữa gần tròn và hơi dẹt (chu kỳ khoảng 100.000 năm).
- Độ nghiêng của trục thay đổi trong khoảng 22,1–24,5 độ (khoảng 41.000 năm).
- Trục quay "lắc" như con quay sắp đổ (khoảng 26.000 năm).

Những thay đổi này làm lượng nắng chiếu tới các vĩ độ cao vào mùa hè thay đổi. Khi mùa hè ở Bắc bán cầu quá mát, băng tuyết mùa đông không tan hết và tích tụ dần. Các cơ chế khuếch đại như nồng độ CO₂ và băng trắng phản xạ ánh nắng khiến biến đổi trở nên lớn hơn.

## Thế giới thời băng hà

- Mực nước biển thấp hơn hiện nay khoảng 120 mét, vì rất nhiều nước bị khóa trong băng. Thềm lục địa lộ ra, nối liền nhiều vùng đất: Siberia nối với Alaska qua cầu đất Bering; vùng vịnh Bắc Bộ và phần lớn thềm Sunda ở Đông Nam Á là đất liền.
- Voi ma mút lông, tê giác lông, hổ răng kiếm sống trên những thảo nguyên lạnh giá.
- Con người đã có mặt, săn bắn và vẽ tranh hang động như ở Lascaux (Pháp).

## Băng hà để lại dấu vết

Những hồ lớn ở Bắc Mỹ, các vịnh hẹp (fjord) ở Na Uy, những tảng đá lớn nằm lạc lõng giữa đồng cỏ đều là "dấu vân tay" của băng hà. Ngày nay, các lõi băng khoan ở Nam Cực lưu giữ bọt khí cổ, cho các nhà khoa học biết nồng độ CO₂ và nhiệt độ suốt khoảng 800.000 năm qua.
'''),
dict(c='trai-dat', t='Đồng bằng sông Cửu Long được bồi đắp ra sao và vì sao đang "chìm"?', img='Mekong Delta aerial',
d='Đồng bằng sông Cửu Long là món quà phù sa của sông Mê Kông. Nhưng việc thiếu phù sa, khai thác cát và nước ngầm đang khiến vùng đất này sụt lún.',
tags=['đồng bằng sông cửu long', 'mê kông', 'sụt lún'], src=[E('Mekong_Delta'), E('Mekong')],
b='''
Sông Mê Kông dài khoảng 4.800 km, bắt nguồn từ cao nguyên Tây Tạng, chảy qua Trung Quốc, Myanmar, Lào, Thái Lan, Campuchia rồi đổ ra biển ở Việt Nam qua nhiều cửa sông, vì thế mới có tên "Cửu Long" – chín con rồng.

## Một vùng đất sinh ra từ phù sa

Đồng bằng sông Cửu Long khá trẻ về mặt địa chất. Sau thời kỳ băng hà cuối cùng, khi mực nước biển dâng cao rồi ổn định lại khoảng vài nghìn năm trước, phù sa do sông Mê Kông mang về bắt đầu lấn dần ra biển, bồi đắp nên đồng bằng như ngày nay.

Mỗi mùa lũ, nước sông tràn đồng mang theo phù sa màu mỡ và nguồn cá tôm dồi dào. Nhờ vậy, đồng bằng trở thành vựa lúa, vựa trái cây và thủy sản lớn nhất của Việt Nam.

## Vì sao đồng bằng đang thấp dần?

Phần lớn đồng bằng chỉ cao hơn mực nước biển khoảng 1 mét. Trầm tích trẻ, nhiều nước tự nhiên lún nén xuống theo thời gian. Trước đây, phù sa mới bồi đắp đủ để bù lại. Hiện nay, cán cân này đang bị phá vỡ vì:

- **Khai thác nước ngầm**: hút nước từ các tầng sâu làm lớp đất bên trên bị nén lại. Đây được nhiều nghiên cứu xác định là nguyên nhân chính gây sụt lún, với tốc độ ở nhiều nơi lên tới vài centimet mỗi năm.
- **Thiếu phù sa**: các đập thủy điện ở thượng nguồn giữ lại một phần lớn phù sa.
- **Khai thác cát** dưới lòng sông làm lòng sông sâu hơn, gây sạt lở bờ.
- **Nước biển dâng** do biến đổi khí hậu.

## Hậu quả

Sụt lún cộng với nước biển dâng khiến xâm nhập mặn vào sâu hơn trong mùa khô, ảnh hưởng tới lúa và nước sinh hoạt. Sạt lở bờ sông, bờ biển cũng ngày càng nghiêm trọng ở nhiều tỉnh.

## Thích nghi với nước

Nhiều địa phương đang chuyển đổi mô hình sản xuất "thuận thiên": luân canh lúa – tôm ở vùng nhiễm mặn, trữ nước ngọt, giảm dần khai thác nước ngầm và trồng rừng ngập mặn để giữ bờ biển. Bảo vệ đồng bằng là bài toán cần sự hợp tác của cả các quốc gia trong lưu vực Mê Kông.
'''),
]

write(items, '2026-11-30')
