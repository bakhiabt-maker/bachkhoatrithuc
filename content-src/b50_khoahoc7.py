from mk import write, E, W

C = 'khoa-hoc'
items = [
dict(c=C, t='Con người đã đo tốc độ ánh sáng như thế nào?', img='Fizeau speed of light apparatus',
d='Ánh sáng đi gần 300.000 km mỗi giây – nhanh đến mức Galileo từng không đo nổi. Từ mặt trăng của Sao Mộc đến bánh răng quay và gương, đây là hành trình đo "giới hạn tốc độ của vũ trụ".',
tags=['tốc độ ánh sáng', 'Rømer', 'Fizeau', 'vật lý'], src=[E('Speed_of_light'), W('Tốc_độ_ánh_sáng'), E('Rømer%27s_determination_of_the_speed_of_light')],
b='''
Bật đèn lên, căn phòng sáng ngay lập tức. Trong hàng nghìn năm, nhiều người tin rằng ánh sáng truyền đi **tức thời**. Nhưng ngày nay ta biết tốc độ ánh sáng trong chân không là đúng **299.792.458 m/s** – gần 300.000 km mỗi giây. Con người đã đo được con số khổng lồ ấy bằng cách nào?

## Galileo và hai chiếc đèn lồng

Đầu thế kỷ 17, **Galileo Galilei** thử đo bằng cách cho hai người đứng trên hai ngọn đồi cách nhau khoảng 1–2 km, mỗi người cầm một chiếc đèn có nắp che. Người thứ nhất mở đèn; người thứ hai thấy ánh sáng thì mở đèn của mình. Galileo không phát hiện được độ trễ nào đáng kể – vì ánh sáng đi quãng đường đó chỉ mất vài phần triệu giây, nhanh hơn rất nhiều so với phản xạ của con người.

## Rømer và mặt trăng của Sao Mộc (1676)

Nhà thiên văn Đan Mạch **Ole Rømer** quan sát mặt trăng **Io** của Sao Mộc. Io bị Sao Mộc che khuất theo chu kỳ đều đặn, nhưng ông nhận thấy: khi Trái Đất ở **xa** Sao Mộc, Io xuất hiện **muộn hơn** dự đoán vài phút; khi Trái Đất ở **gần**, nó xuất hiện sớm hơn.

Rømer kết luận rằng ánh sáng cần **thời gian** để vượt quãng đường chênh lệch đó. Đây là bằng chứng đầu tiên cho thấy ánh sáng có tốc độ hữu hạn. Từ dữ liệu của ông, nhà khoa học Christiaan Huygens ước tính tốc độ ánh sáng khoảng **220.000 km/s** – sai số đáng kể nhưng đúng bậc độ lớn.

## Fizeau và bánh răng quay (1849)

Nhà vật lý Pháp **Hippolyte Fizeau** lần đầu đo tốc độ ánh sáng **trên mặt đất**:

1. Chiếu chùm sáng qua khe hở giữa các răng của một **bánh răng quay nhanh**.
2. Ánh sáng đi tới một tấm gương cách khoảng **8,6 km** rồi dội lại.
3. Khi bánh răng quay đủ nhanh, ánh sáng quay về đúng lúc gặp một **răng** chắn ngang, nên bị che mất.

Biết tốc độ quay và khoảng cách, Fizeau tính được tốc độ ánh sáng khoảng **315.000 km/s**.

Sau đó, **Léon Foucault** dùng **gương quay** để đo chính xác hơn, và nhà vật lý Mỹ **Albert Michelson** liên tục cải tiến phương pháp này, đạt độ chính xác rất cao vào đầu thế kỷ 20.

## Từ đo lường đến định nghĩa

Từ năm **1983**, tốc độ ánh sáng được **cố định** chính xác là 299.792.458 m/s, và **mét** được định nghĩa ngược lại: là quãng đường ánh sáng đi được trong chân không trong 1/299.792.458 giây. Nói cách khác, ngày nay ta không đo tốc độ ánh sáng nữa – ta dùng nó để đo chiều dài.

## Nhanh đến mức nào?

- Ánh sáng có thể đi vòng quanh Trái Đất khoảng **7,5 lần mỗi giây**.
- Ánh sáng từ Mặt Trăng tới ta mất khoảng **1,3 giây**; từ Mặt Trời mất khoảng **8 phút 20 giây**.
- Theo thuyết tương đối của Einstein, không vật thể có khối lượng nào đạt tới tốc độ này.
'''),

dict(c=C, t='Sức căng bề mặt: vì sao con gọng vó đi được trên mặt nước?', img='water strider insect',
d='Kim khâu có thể nổi trên nước, giọt nước tròn như hạt ngọc, côn trùng chạy trên mặt ao. Tất cả nhờ một "lớp màng" vô hình gọi là sức căng bề mặt.',
tags=['sức căng bề mặt', 'phân tử nước', 'gọng vó', 'thí nghiệm'], src=[E('Surface_tension'), W('Sức_căng_bề_mặt'), E('Gerridae')],
b='''
Trên mặt ao hồ ở quê, bạn có thể bắt gặp những con **gọng vó** (còn gọi là con nhện nước) chạy thoăn thoắt trên mặt nước mà không chìm. Thả nhẹ một chiếc kim khâu lên mặt cốc nước, nó cũng có thể nổi. Bí mật là **sức căng bề mặt**.

## Các phân tử nước "nắm tay nhau"

Phân tử nước hút nhau rất mạnh nhờ **liên kết hydro**. Một phân tử ở giữa khối nước bị kéo đều về mọi phía, nên các lực cân bằng nhau. Nhưng phân tử ở **bề mặt** thì không có phân tử nước nào phía trên, nên chỉ bị kéo **xuống dưới và sang hai bên**.

Kết quả là lớp phân tử bề mặt co lại, chặt hơn, hoạt động giống như một **tấm màng đàn hồi** căng ra. Nước có sức căng bề mặt **thuộc loại cao nhất** trong các chất lỏng thông thường (chỉ thua một số chất như thủy ngân).

## Những hiện tượng quen thuộc

- **Giọt nước tròn**: sức căng bề mặt kéo nước về hình dạng có diện tích nhỏ nhất – hình cầu.
- **Cốc nước đầy "vồng" lên** trên miệng cốc mà chưa tràn.
- **Kim khâu, kẹp giấy nổi**: nếu đặt nhẹ, chúng chỉ làm mặt nước lõm xuống mà không xuyên thủng "màng".
- **Bong bóng xà phòng** giữ được hình dạng nhờ màng chất lỏng mỏng.

## Con gọng vó có "bí kíp" gì?

Chân con gọng vó dài, phân bố trọng lượng ra diện tích lớn và phủ **hàng nghìn sợi lông siêu nhỏ** có lớp sáp không thấm nước. Các sợi lông giữ những túi khí li ti, giúp chân không bị ướt và chỉ tạo vết lõm nhỏ trên mặt nước. Nhờ vậy, nó có thể đứng và chạy rất nhanh mà không làm vỡ "màng".

## Xà phòng phá vỡ sức căng bề mặt

Thử nghiệm vui: rắc một ít hạt tiêu lên mặt đĩa nước, rồi chạm đầu ngón tay có dính **nước rửa chén** vào giữa. Hạt tiêu lập tức "chạy" dạt ra rìa! Đó là vì xà phòng làm **giảm sức căng bề mặt** tại chỗ chạm, phần nước xung quanh với sức căng lớn hơn kéo hạt tiêu ra xa.

Đây cũng là lý do xà phòng giúp nước **thấm sâu** vào vải và kẽ bẩn khi giặt giũ. Nếu thả con gọng vó vào nước có xà phòng, nó sẽ bị chìm.

## Ứng dụng trong đời sống và y học

Sức căng bề mặt có mặt ở nhiều nơi: giúp nước leo lên các mao quản nhỏ trong thân cây, quyết định cách mực in thấm giấy. Trong phổi người, một chất đặc biệt gọi là **surfactant** làm giảm sức căng bề mặt bên trong các phế nang, giúp phổi không bị xẹp khi thở ra. Trẻ sinh non thiếu chất này có thể bị suy hô hấp, và bác sĩ có thể bổ sung surfactant để giúp trẻ thở.
'''),

dict(c=C, t='Vì sao ăn kẹo bạc hà lại thấy mát lạnh trong miệng?', img='mint leaves',
d='Kẹo bạc hà không hề lạnh hơn kẹo khác, nhưng miệng ta vẫn thấy mát rượi. Đó là vì tinh dầu bạc hà "đánh lừa" cảm biến nhiệt độ trên lưỡi.',
tags=['bạc hà', 'menthol', 'cảm giác lạnh', 'TRPM8'], src=[E('Menthol'), E('TRPM8')],
b='''
Ngậm một viên kẹo bạc hà rồi hít vào, cảm giác mát lạnh lan khắp miệng và mũi. Uống thêm ngụm nước lạnh, miệng còn "buốt" hơn nữa. Thế nhưng nếu đo bằng nhiệt kế, miệng bạn **không hề lạnh đi**. Vậy cảm giác mát ấy từ đâu ra?

## Cảm biến nhiệt độ trên cơ thể

Da, lưỡi và niêm mạc miệng có những **thụ thể** đặc biệt giúp cảm nhận nóng – lạnh. Một trong số đó là **TRPM8** – một "cánh cổng" nhỏ trên màng tế bào thần kinh:

- Khi nhiệt độ hạ xuống dưới khoảng **25–28°C**, cổng này mở ra.
- Các ion đi vào tế bào, tạo ra tín hiệu điện gửi lên não.
- Não hiểu rằng: "**Đang lạnh!**"

## Menthol "mở khóa" cảm biến lạnh

Tinh dầu bạc hà chứa nhiều **menthol**. Phân tử menthol có thể gắn vào thụ thể TRPM8 và **mở cổng** dù nhiệt độ vẫn bình thường. Não nhận được tín hiệu y hệt như khi gặp lạnh – nên ta thấy mát.

Hơn nữa, menthol còn làm thụ thể **nhạy hơn** với lạnh thật. Vì thế, sau khi ăn kẹo bạc hà, uống nước lạnh hay hít không khí sẽ thấy buốt hơn bình thường.

Nhà khoa học **David Julius** (Mỹ) và **Ardem Patapoutian** đã nhận **giải Nobel Sinh lý học hoặc Y học năm 2021** cho các khám phá về thụ thể cảm nhận nhiệt độ và chạm. Nhóm của Julius dùng **capsaicin** (chất cay trong ớt) để tìm ra thụ thể cảm nhận nóng; cả Julius và Patapoutian đều đóng góp vào việc xác định TRPM8 bằng menthol.

## Ớt cay "nóng", bạc hà "lạnh"

Hai hiện tượng này giống nhau như hai mặt của đồng xu:

- **Capsaicin** trong ớt kích hoạt thụ thể nóng **TRPV1** → thấy nóng rát.
- **Menthol** trong bạc hà kích hoạt thụ thể lạnh **TRPM8** → thấy mát lạnh.

Không có gì thật sự nóng lên hay lạnh đi – chỉ là "phần mềm" của cơ thể bị đánh lừa.

## Menthol được dùng ở đâu?

Nhờ tạo cảm giác mát và hơi giảm đau, menthol có trong: kem đánh răng, kẹo cao su, dầu gió, cao xoa bóp, thuốc ho, miếng dán giảm đau. Cảm giác mát giúp **xao lãng** cảm giác đau, ngứa ở vùng da đó.

**Lưu ý**: không bôi dầu có menthol hoặc long não lên **mũi, mặt trẻ sơ sinh và trẻ nhỏ**, vì có thể gây co thắt đường thở. Tinh dầu bạc hà đậm đặc cũng không được uống trực tiếp.
'''),

dict(c=C, t='Chảo chống dính hoạt động thế nào? Dùng sao cho an toàn?', img='non-stick frying pan',
d='Lớp phủ chống dính được làm từ một trong những chất trơn nhất thế giới. Nó an toàn ở nhiệt độ nấu thông thường, nhưng cần dùng đúng cách để không bị hỏng.',
tags=['chảo chống dính', 'PTFE', 'Teflon', 'an toàn thực phẩm'], src=[E('Polytetrafluoroethylene'), E('Non-stick_surface'), E('Perfluorooctanoic_acid')],
b='''
Chiên trứng bằng chảo chống dính, quả trứng trượt nhẹ ra đĩa mà không cần nhiều dầu. Bí mật nằm ở một lớp phủ mỏng làm từ chất **PTFE (polytetrafluoroethylene)**, được biết đến nhiều nhất qua tên thương mại **Teflon**.

## Một phát minh tình cờ

Năm **1938**, nhà hóa học **Roy Plunkett** ở công ty DuPont (Mỹ) đang nghiên cứu khí làm lạnh. Ông mở một bình khí ra và thấy khí đã biến thành một **chất bột trắng, trơn**. Đó chính là PTFE. Chất này về sau được dùng trong công nghiệp, quân sự, rồi đến những năm 1950–1960 bắt đầu được phủ lên chảo nấu ăn.

## Vì sao thức ăn không dính?

PTFE gồm một chuỗi dài nguyên tử **carbon**, mỗi nguyên tử được bao bọc bởi các nguyên tử **flo**. Liên kết carbon – flo thuộc loại **bền nhất** trong hóa học hữu cơ, và lớp flo bao quanh khiến phân tử:

- **Rất khó phản ứng** với chất khác.
- **Gần như không hút** các phân tử khác bám vào, kể cả nước và dầu.

Nhờ đó, PTFE là một trong những vật liệu có **hệ số ma sát thấp nhất**. Thức ăn không thể "bám" lên bề mặt chảo.

Thế làm sao PTFE dính được vào chảo? Nhà sản xuất làm nhám bề mặt kim loại, phủ lớp lót đặc biệt rồi nung ở nhiệt độ cao để PTFE bám chặt vào.

## Có an toàn không?

- Ở nhiệt độ **nấu ăn bình thường** (dưới khoảng 260°C), PTFE ổn định và an toàn. Nếu lỡ nuốt mảnh nhỏ bị bong, chúng thường đi qua đường tiêu hóa mà không bị hấp thụ.
- Khi chảo **rỗng bị đun quá nóng** (trên khoảng 260–300°C), lớp phủ bắt đầu phân hủy, giải phóng khí có thể gây triệu chứng giống cúm ở người (gọi là "sốt khói polymer") và rất độc với **chim cảnh** nuôi trong nhà.

Mối lo lớn hơn từng là **PFOA**, một hóa chất trước đây dùng trong quá trình sản xuất PTFE, khó phân hủy và tích tụ trong môi trường. PFOA đã bị loại bỏ dần và nay bị cấm ở nhiều nước; nhiều chảo hiện ghi rõ "**PFOA-free**".

## Dùng chảo chống dính đúng cách

- **Không đun chảo rỗng** trên lửa lớn; luôn cho dầu hoặc thức ăn vào.
- Nấu ở **lửa vừa và nhỏ** – lớp chống dính vốn không cần lửa lớn.
- Dùng **xẻng gỗ, silicon**, tránh dụng cụ kim loại cào xước.
- Rửa bằng miếng mềm, **không dùng búi sắt**.
- Thay chảo khi lớp phủ **bong tróc nhiều, trầy xước sâu**.
- Bật máy hút mùi khi nấu, và để chim cảnh xa khu vực bếp.
'''),

dict(c=C, t='Đòn bẩy: "Hãy cho tôi một điểm tựa, tôi sẽ nâng cả Trái Đất"', img='lever fulcrum',
d='Câu nói nổi tiếng gắn với Archimedes tóm gọn nguyên lý của đòn bẩy – một trong những máy cơ đơn giản nhất mà ta dùng mỗi ngày, từ cái kéo đến cánh tay.',
tags=['đòn bẩy', 'Archimedes', 'máy cơ đơn giản', 'vật lý'], src=[E('Lever'), W('Đòn_bẩy'), E('Archimedes')],
b='''
**"Hãy cho tôi một điểm tựa, tôi sẽ nâng cả Trái Đất."** Câu nói này được truyền lại là của nhà bác học Hy Lạp **Archimedes** (thế kỷ 3 TCN), người đã nghiên cứu nguyên lý **đòn bẩy** bằng toán học.

## Đòn bẩy là gì?

Đòn bẩy là một thanh cứng có thể quay quanh một điểm cố định gọi là **điểm tựa**. Có hai lực tác dụng lên nó:

- **Lực tác dụng** (lực ta bỏ ra).
- **Lực cản** (vật cần nâng, cần cắt, cần bẩy).

## Nguyên lý vàng

Archimedes phát hiện ra quy luật:

**Lực × cánh tay đòn (phía ta) = Tải × cánh tay đòn (phía vật)**

Nghĩa là nếu khoảng cách từ tay ta đến điểm tựa **dài gấp 10 lần** khoảng cách từ vật đến điểm tựa, ta chỉ cần dùng lực bằng **1/10** trọng lượng vật. Đổi lại, tay ta phải di chuyển **quãng đường dài gấp 10 lần**. Đòn bẩy không tạo ra năng lượng miễn phí – nó **đổi quãng đường lấy lực**.

## Ba loại đòn bẩy

**Loại 1 – điểm tựa ở giữa**: bập bênh, xà beng nhổ đinh, cái kéo, kìm. Có thể vừa lợi về lực vừa đổi hướng lực.

**Loại 2 – vật ở giữa**: xe cút kít, dụng cụ mở nắp chai, máy bấm hạt dẻ. Luôn được **lợi về lực**.

**Loại 3 – lực ở giữa**: cái gắp, cần câu cá, cái chổi. Thiệt về lực nhưng **lợi về tốc độ và quãng đường** – đầu cần câu vung rất nhanh và xa.

## Cơ thể người là "bộ sưu tập" đòn bẩy

Phần lớn cơ thể ta hoạt động như đòn bẩy loại 3. Ví dụ khi gập khuỷu tay:

- Điểm tựa là **khớp khuỷu**.
- Lực là **cơ nhị đầu** bám gần khớp.
- Tải là vật cầm ở **bàn tay**, xa khớp.

Cơ phải tạo ra lực lớn hơn vật nặng nhiều lần, nhưng bù lại bàn tay di chuyển nhanh và linh hoạt – rất có lợi khi ném, đánh, chạy.

Khi bạn **kiễng chân**, bàn chân lại giống đòn bẩy loại 2: các ngón chân là điểm tựa, trọng lượng cơ thể đè lên giữa bàn chân, còn bắp chân kéo gót lên.

## Có nâng được Trái Đất không?

Về lý thuyết, nếu có một đòn bẩy đủ dài và một điểm tựa ngoài vũ trụ, có thể. Nhưng tính toán cho thấy cánh tay đòn phải dài cỡ **hàng triệu năm ánh sáng**, và dù đẩy với tốc độ ánh sáng, Archimedes cũng chỉ nâng được Trái Đất lên một khoảng nhỏ xíu sau hàng tỷ năm. Câu nói ấy, rốt cuộc, là cách nói đầy hình ảnh về sức mạnh của nguyên lý đòn bẩy.
'''),

dict(c=C, t='Máy giặt vắt khô quần áo bằng cách nào?', img='washing machine drum spinning',
d='Khi máy giặt vắt, lồng giặt quay hơn nghìn vòng mỗi phút. Nước bị "văng" ra ngoài qua các lỗ nhỏ, còn quần áo bị giữ lại. Đây là ứng dụng quen thuộc của quán tính trong chuyển động tròn.',
tags=['máy giặt', 'lực ly tâm', 'quán tính', 'chuyển động tròn'], src=[E('Centrifugal_force'), E('Washing_machine'), E('Centrifuge')],
b='''
Sau khi giặt xả, máy giặt chuyển sang chế độ **vắt**: lồng giặt quay nhanh dần, tiếng ù lớn lên, và vài phút sau quần áo đã gần khô. Nước đã đi đâu, và vì sao quay nhanh lại làm khô được quần áo?

## Quán tính "muốn" đi thẳng

Theo định luật quán tính của Newton, mọi vật đang chuyển động đều **có xu hướng đi thẳng**. Khi lồng giặt quay, quần áo và nước bên trong bị buộc phải đi theo **đường tròn**. Thành lồng giặt phải liên tục "đẩy" chúng vào trong để giữ chúng trên quỹ đạo tròn – lực này gọi là **lực hướng tâm**.

- **Quần áo** bị thành lồng chặn lại, nên vẫn quay tròn và ép sát vào thành.
- **Nước** thì khác: thành lồng có hàng trăm **lỗ nhỏ**. Không có gì giữ, nước tiếp tục đi theo quán tính, **thoát ra ngoài qua các lỗ** và chảy vào thùng ngoài rồi theo ống thoát đi.

Đối với người đứng trong lồng giặt (nếu có thể), cảm giác như có một lực đẩy mọi thứ ra ngoài – ta quen gọi là **lực ly tâm**. Thực chất, đó là biểu hiện của quán tính.

## Quay càng nhanh, vắt càng khô

Máy giặt gia đình hiện nay vắt ở tốc độ khoảng **800–1.400 vòng/phút**. Với lồng giặt đường kính khoảng 50 cm, quay 1.200 vòng/phút, quần áo ở thành lồng chịu lực tương đương **hàng trăm lần trọng lượng** của chúng. Nước bị ép ra mạnh mẽ.

Tuy nhiên, vắt quá nhanh có thể làm **nhăn và giãn** vải mỏng. Vì vậy, đồ len, lụa nên chọn chế độ vắt nhẹ.

## Vì sao máy rung lắc mạnh?

Nếu quần áo dồn về **một phía** (ví dụ chăn to bị vón cục), lồng giặt mất cân bằng. Khi quay nhanh, sự lệch tâm này tạo ra lực rung rất lớn, khiến máy "nhảy" và kêu to. Máy giặt hiện đại có cảm biến phát hiện mất cân bằng, sẽ dừng lại, xoay nhẹ để dàn đều quần áo rồi mới vắt tiếp.

Mẹo nhỏ: không giặt **một món đồ lớn duy nhất**; nên giặt chăn cùng vài món nhỏ để phân bố đều, và đặt máy trên **mặt sàn bằng phẳng**.

## Cùng nguyên lý, nhiều ứng dụng

- **Máy ly tâm** trong phòng xét nghiệm tách huyết tương khỏi tế bào máu.
- **Máy vắt nước rau** (rổ quay) trong nhà bếp.
- **Máy tách mật ong** khỏi bánh tổ ong.
- **Máy tách kem** khỏi sữa.
- Phi công, phi hành gia luyện tập trong **máy ly tâm khổng lồ** để quen với gia tốc lớn.
'''),

dict(c=C, t='Vì sao mặc áo đen ngoài nắng lại nóng hơn áo trắng?', img='black and white clothing sun',
d='Hai chiếc áo cùng chất liệu, phơi nắng như nhau, chiếc đen nóng hơn rõ rệt. Nguyên nhân là màu sắc quyết định vật hấp thụ hay phản xạ ánh sáng.',
tags=['màu sắc', 'hấp thụ ánh sáng', 'nhiệt', 'quần áo mùa hè'], src=[E('Absorption_(electromagnetic_radiation)'), E('Albedo'), E('Black_body')],
b='''
Đi ngoài trời nắng gắt mùa hè, nếu mặc áo màu đen, bạn sẽ thấy lưng nóng ran chỉ sau vài phút. Ô tô màu đen để ngoài nắng cũng nóng hơn ô tô màu trắng. Vì sao màu sắc lại ảnh hưởng tới nhiệt độ?

## Màu sắc là ánh sáng bị phản xạ

Ánh sáng Mặt Trời gồm nhiều màu (và cả tia hồng ngoại, tử ngoại mà mắt không thấy). Khi chiếu vào một vật:

- Một phần ánh sáng bị **phản xạ** – đó là màu ta nhìn thấy.
- Phần còn lại bị **hấp thụ** và biến thành **nhiệt**.

Áo **trắng** phản xạ gần như mọi màu ánh sáng nhìn thấy, nên hấp thụ ít. Áo **đen** hấp thụ gần như toàn bộ ánh sáng nhìn thấy, nên năng lượng ấy biến thành nhiệt, làm áo nóng lên. Các màu khác nằm ở giữa: áo màu sẫm nóng hơn áo màu nhạt.

## Thí nghiệm đơn giản

Đặt hai tờ giấy (một đen, một trắng) ra nắng, sau 10–15 phút sờ vào hoặc đo bằng nhiệt kế, tờ đen sẽ nóng hơn rõ rệt. Bạn cũng có thể đặt hai viên đá cùng cỡ lên hai tờ giấy – viên trên giấy đen sẽ tan nhanh hơn.

## Vậy tại sao người sa mạc mặc áo đen?

Người **Bedouin** ở sa mạc Trung Đông thường mặc áo choàng **màu đen, rộng thùng thình**. Một nghiên cứu đăng trên tạp chí *Nature* năm 1980 cho thấy, nhiệt độ cơ thể của người mặc áo choàng đen và trắng **gần như không khác nhau**. Lý do:

- Áo đen nóng hơn ở **bề mặt ngoài**, nhưng áo rất **rộng và dày**, có lớp không khí cách nhiệt giữa áo và da.
- Không khí nóng bên trong áo bốc lên và thoát ra, tạo **dòng đối lưu** giúp thông thoáng.

Như vậy, **kiểu dáng và chất liệu** cũng quan trọng không kém màu sắc.

## Chọn áo mùa hè thế nào?

- Ưu tiên **màu sáng** nếu đứng lâu dưới nắng trực tiếp.
- Chọn vải **mỏng, thoáng**, thấm mồ hôi tốt như cotton, linen.
- Áo **rộng rãi** giúp không khí lưu thông.
- Khi cần chống tia cực tím (UV), vải **dệt dày, màu sẫm** thường cản UV tốt hơn vải mỏng màu nhạt – vì vậy áo chống nắng chuyên dụng có thể có màu sẫm. Hãy xem chỉ số **UPF** trên nhãn.

## Ứng dụng trong kiến trúc

Ở các nước nóng, nhiều thành phố khuyến khích **sơn mái nhà màu trắng** hoặc dùng vật liệu phản xạ nhiệt ("mái nhà mát") để giảm nhiệt độ trong nhà và giảm tiền điện điều hòa. Đây là cách áp dụng đơn giản cùng nguyên lý của chiếc áo trắng.
'''),
]
write(items, '2026-12-09')
