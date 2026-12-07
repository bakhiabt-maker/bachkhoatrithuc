from mk import write, E, W

items = [
dict(c='suc-khoe', t='Vì sao ăn ớt thấy nóng rát và uống nước không đỡ?', img='red chili peppers',
d='Chất capsaicin trong ớt "đánh lừa" thụ thể cảm nhận nhiệt trên lưỡi. Nó không tan trong nước nên uống nước lạnh gần như vô ích.',
tags=['ớt', 'capsaicin', 'vị cay'], src=[E('Capsaicin'), E('TRPV1'), E('Scoville_scale'), ('Nobel Prize in Physiology or Medicine 2021', 'https://www.nobelprize.org/prizes/medicine/2021/summary/')],
b='''
Người Việt có nhiều món ăn không thể thiếu ớt: bún bò Huế, mì Quảng, gỏi, nước chấm. Cảm giác cay xé lưỡi, chảy nước mắt, toát mồ hôi khiến nhiều người "nghiện". Nhưng vì sao ớt lại gây ra cảm giác như đang bị bỏng?

## Cay không phải là vị

Lưỡi người cảm nhận năm vị cơ bản: ngọt, mặn, chua, đắng và umami (vị ngọt thịt). Cay **không phải là vị**, mà là cảm giác **đau và nóng**.

## Capsaicin đánh lừa thụ thể nhiệt

Hoạt chất gây cay trong ớt là **capsaicin**. Trên lưỡi và khắp cơ thể có các thụ thể tên là **TRPV1**, vốn có nhiệm vụ phát hiện nhiệt độ cao (trên khoảng 43°C) để cảnh báo nguy cơ bỏng.

Capsaicin bám vào thụ thể TRPV1 và kích hoạt nó, dù thực tế chẳng có gì nóng cả. Não nhận được tín hiệu "nóng, nguy hiểm" và phản ứng như thể miệng bạn đang bị bỏng: tim đập nhanh, toát mồ hôi, chảy nước mũi, nước mắt.

Nhà khoa học David Julius đã dùng chính capsaicin để tìm ra thụ thể TRPV1, công trình góp phần mang lại cho ông giải Nobel Sinh lý học hoặc Y học năm 2021.

## Vì sao uống nước không đỡ cay?

Capsaicin là phân tử **tan trong dầu mỡ**, gần như không tan trong nước. Uống nước lạnh chỉ làm dịu tạm thời, rồi capsaicin vẫn bám lại trên lưỡi, thậm chí bị nước làm lan rộng hơn.

**Cách giải cay hiệu quả hơn:**
- **Sữa** hoặc sữa chua: chứa chất béo và protein casein, có thể giúp "gỡ" capsaicin ra khỏi thụ thể.
- Ăn một ít cơm, bánh mì để "lau" capsaicin khỏi lưỡi.
- Chất có đường cũng có thể giúp giảm cảm giác cay.

## Đo độ cay

Năm 1912, dược sĩ người Mỹ Wilbur Scoville tạo ra **thang Scoville** để đo độ cay. Phương pháp ban đầu là pha loãng chiết xuất ớt cho tới khi người nếm không còn thấy cay. Ngày nay, người ta đo trực tiếp nồng độ capsaicin bằng máy.

- Ớt chuông: 0 đơn vị Scoville.
- Ớt jalapeño: khoảng 2.500–8.000.
- Ớt hiểm, ớt chỉ thiên: có thể hàng chục nghìn.
- Một số giống ớt siêu cay được lai tạo: trên 2 triệu.

## Vì sao cây ớt lại cay?

Capsaicin giúp ớt **xua đuổi động vật có vú** ăn quả, vì động vật có vú thường nhai nát hạt. Trong khi đó, chim không cảm nhận được vị cay do thụ thể của chúng khác, nên ăn ớt thoải mái và phát tán hạt ớt đi xa nguyên vẹn qua phân.

## Ăn cay có lợi hay hại?

Một số nghiên cứu quan sát cho thấy người thường xuyên ăn ớt có thể có một số lợi ích sức khỏe, nhưng mối quan hệ nhân quả chưa rõ ràng. Capsaicin còn được dùng trong một số loại thuốc bôi giảm đau. Tuy nhiên, người bị viêm loét dạ dày, trào ngược, trĩ nên hạn chế ăn cay vì có thể làm triệu chứng nặng hơn.
'''),
dict(c='suc-khoe', t='Sâu răng hình thành như thế nào?', img='tooth decay dental',
d='Vi khuẩn trong mảng bám ăn đường và thải ra axit, hòa tan dần men răng. Men răng không tự mọc lại, nên phòng ngừa là quan trọng nhất.',
tags=['sâu răng', 'răng miệng', 'vệ sinh răng'], src=[E('Tooth_decay'), E('Streptococcus_mutans'), ('WHO – Oral health', 'https://www.who.int/news-room/fact-sheets/detail/oral-health')],
b='''
Theo Tổ chức Y tế Thế giới, sâu răng là một trong những bệnh phổ biến nhất trên thế giới, ảnh hưởng tới hàng tỷ người. Nhiều người nghĩ sâu răng là do "con sâu" ăn răng. Thực ra, thủ phạm là vi khuẩn và axit.

## Men răng – chất cứng nhất cơ thể

Lớp ngoài cùng của răng là **men răng**, chất cứng nhất trong cơ thể người, chủ yếu cấu tạo từ khoáng chất **hydroxyapatite** chứa canxi và phốt phát. Tuy cứng, men răng lại rất "sợ" axit.

## Ba yếu tố gây sâu răng

**1. Vi khuẩn.** Trong miệng có hàng trăm loài vi khuẩn. Chúng tạo thành lớp màng dính trên răng gọi là **mảng bám**. Một số loài, đặc biệt là *Streptococcus mutans*, đóng vai trò quan trọng trong sâu răng.

**2. Đường.** Khi ta ăn đồ ngọt, tinh bột, vi khuẩn trong mảng bám "ăn" đường và thải ra **axit**.

**3. Thời gian.** Sau mỗi lần ăn, độ pH trong mảng bám giảm mạnh trong khoảng 20–30 phút. Axit hòa tan khoáng chất từ men răng, gọi là quá trình **khử khoáng**.

## Cuộc giằng co mỗi ngày

May mắn là **nước bọt** có khả năng trung hòa axit và đưa canxi, phốt phát trở lại men răng, gọi là **tái khoáng**. Răng chỉ bị sâu khi quá trình khử khoáng thắng thế, ví dụ khi ta ăn vặt liên tục, nhấm nháp nước ngọt cả ngày, không cho nước bọt kịp "sửa chữa".

Ban đầu, sâu răng là những đốm trắng đục trên men răng. Ở giai đoạn này, nếu được chăm sóc tốt và dùng florua, tổn thương có thể phục hồi. Nếu tiếp tục, men răng bị phá vỡ tạo thành **lỗ sâu**, lan vào lớp ngà và có thể vào tủy răng, gây đau nhức, viêm tủy, áp xe.

## Florua – "lá chắn" của răng

Florua trong kem đánh răng giúp tái khoáng men răng và tạo ra dạng khoáng chất bền hơn, chống axit tốt hơn. Đây là một trong những tiến bộ quan trọng nhất của nha khoa phòng ngừa.

## Phòng ngừa sâu răng

- **Chải răng 2 lần/ngày** bằng kem đánh răng có florua, mỗi lần khoảng 2 phút. Sau khi chải, chỉ nhổ bọt, không cần súc miệng quá nhiều để florua lưu lại lâu hơn.
- Làm sạch kẽ răng bằng chỉ nha khoa.
- **Hạn chế ăn vặt và đồ uống có đường**, đặc biệt là nhấm nháp liên tục. Không cho trẻ ngậm bình sữa khi ngủ.
- Khám răng định kỳ khoảng 6 tháng một lần.
- Với trẻ em, có thể trám bít hố rãnh răng hàm theo tư vấn của nha sĩ.

Men răng không tự mọc lại khi đã bị phá hủy, nên phát hiện và điều trị sớm giúp giữ răng lâu dài, tiết kiệm chi phí.
'''),
dict(c='suc-khoe', t='Vì sao trẻ em bị cận thị ngày càng nhiều?', img='child myopia glasses',
d='Cận thị ở trẻ em tăng nhanh trên toàn thế giới, đặc biệt ở Đông Á. Nghiên cứu cho thấy thời gian ở ngoài trời có tác dụng phòng ngừa rõ rệt.',
tags=['cận thị', 'trẻ em', 'mắt'], src=[E('Near-sightedness'), ('Holden et al., Ophthalmology (2016) – Global prevalence of myopia', 'https://doi.org/10.1016/j.ophtha.2016.01.006'), ('WHO – World report on vision', 'https://www.who.int/publications/i/item/9789241516570')],
b='''
Ở nhiều lớp học tại các thành phố lớn, số học sinh đeo kính cận đã chiếm tỷ lệ đáng kể. Một nghiên cứu công bố năm 2016 dự báo đến năm 2050, khoảng **một nửa dân số thế giới** có thể bị cận thị.

## Cận thị là gì?

Ở mắt bình thường, ánh sáng từ vật ở xa được hội tụ đúng trên võng mạc. Ở mắt cận thị, ảnh hội tụ **trước võng mạc**, khiến nhìn xa bị mờ, trong khi nhìn gần vẫn rõ.

Nguyên nhân chủ yếu ở trẻ em là **nhãn cầu dài ra** quá mức trong quá trình phát triển. Một khi nhãn cầu đã dài ra, nó không thể ngắn lại, nên cận thị thường tăng dần trong suốt tuổi học sinh rồi ổn định ở tuổi trưởng thành.

## Gen và môi trường

Cha mẹ bị cận thị thì con có nguy cơ cao hơn. Tuy nhiên, gen không giải thích được tốc độ tăng nhanh như hiện nay chỉ trong vài thế hệ. Các yếu tố môi trường đóng vai trò lớn:

- **Ít thời gian ở ngoài trời.**
- Học tập, đọc sách, dùng điện thoại, máy tính bảng ở khoảng cách gần trong thời gian dài.

## Ánh sáng ngoài trời là "thuốc" phòng cận

Nhiều nghiên cứu ở Trung Quốc, Đài Loan, Singapore, Úc cho thấy trẻ em dành nhiều thời gian ngoài trời có nguy cơ bị cận thị thấp hơn rõ rệt. Ở Đài Loan, chương trình khuyến khích học sinh ra ngoài trời khoảng 2 giờ mỗi ngày đã giúp đảo ngược xu hướng tăng cận thị ở học sinh tiểu học.

Các nhà khoa học cho rằng ánh sáng ngoài trời mạnh hơn trong nhà hàng chục, hàng trăm lần, kích thích võng mạc giải phóng **dopamine**, chất có thể làm chậm sự kéo dài của nhãn cầu. Nhìn xa ngoài trời cũng giúp mắt được thư giãn.

## Cách bảo vệ mắt cho trẻ

1. **Cho trẻ ra ngoài trời** khoảng 2 giờ mỗi ngày (có thể cộng dồn), kể cả khi trời râm.
2. Áp dụng **quy tắc 20-20-20**: cứ 20 phút nhìn gần, nhìn xa khoảng 6 mét (20 feet) trong 20 giây.
3. Giữ khoảng cách đọc sách khoảng 30–40 cm, ngồi đúng tư thế, đủ ánh sáng.
4. Hạn chế thời gian dùng điện thoại, máy tính bảng, nhất là với trẻ nhỏ.
5. **Khám mắt định kỳ** để phát hiện sớm, ít nhất mỗi năm một lần với học sinh.

## Có kiểm soát được cận thị?

Ngoài đeo kính đúng độ, bác sĩ nhãn khoa có thể chỉ định các biện pháp giúp làm chậm tiến triển cận thị ở trẻ, như thuốc nhỏ mắt atropine nồng độ thấp, kính áp tròng chỉnh hình giác mạc đeo ban đêm, hoặc tròng kính thiết kế đặc biệt. Các biện pháp này cần được bác sĩ chuyên khoa thăm khám và theo dõi.

Cận thị nặng không chỉ bất tiện mà còn làm tăng nguy cơ các bệnh mắt nghiêm trọng khi về già như bong võng mạc, glôcôm. Vì vậy, phòng ngừa từ sớm rất quan trọng.
'''),
dict(c='suc-khoe', t='Huyết áp là gì? Vì sao gọi tăng huyết áp là "kẻ giết người thầm lặng"', img='blood pressure monitor',
d='Tăng huyết áp thường không có triệu chứng nhưng làm tăng nguy cơ đột quỵ, nhồi máu cơ tim. Nhiều người chỉ phát hiện khi đã có biến chứng.',
tags=['huyết áp', 'tim mạch', 'đột quỵ'], src=[E('Blood_pressure'), E('Hypertension'), ('WHO – Hypertension', 'https://www.who.int/news-room/fact-sheets/detail/hypertension')],
b='''
Theo Tổ chức Y tế Thế giới, trên thế giới có khoảng **1,3 tỷ người** trưởng thành bị tăng huyết áp, và gần một nửa không biết mình mắc bệnh. Ở Việt Nam, tăng huyết áp cũng là bệnh mạn tính rất phổ biến.

## Huyết áp là gì?

Mỗi khi tim co bóp, nó đẩy máu vào động mạch, tạo ra áp lực lên thành mạch. Đó là **huyết áp**. Kết quả đo gồm hai con số, đơn vị mmHg:

- **Huyết áp tâm thu** (số trên): áp lực khi tim co bóp.
- **Huyết áp tâm trương** (số dưới): áp lực khi tim nghỉ giữa hai nhịp đập.

Ví dụ, 120/80 mmHg nghĩa là tâm thu 120, tâm trương 80.

## Bao nhiêu là cao?

Các hướng dẫn khác nhau một chút, nhưng nhìn chung, huyết áp đo tại phòng khám từ **140/90 mmHg** trở lên (ở nhiều lần đo, nhiều ngày khác nhau) được chẩn đoán là tăng huyết áp. Một số hướng dẫn quốc tế dùng ngưỡng thấp hơn, khoảng 130/80. Bác sĩ sẽ đánh giá cụ thể cho từng người.

## "Kẻ giết người thầm lặng"

Phần lớn người tăng huyết áp **không có triệu chứng** rõ rệt. Một số người có thể đau đầu, chóng mặt, nhưng nhiều người cảm thấy hoàn toàn khỏe mạnh. Trong khi đó, áp lực cao kéo dài âm thầm gây tổn thương:

- **Não**: tăng nguy cơ đột quỵ (nhồi máu não, xuất huyết não).
- **Tim**: nhồi máu cơ tim, suy tim.
- **Thận**: suy thận mạn.
- **Mắt**: tổn thương võng mạc.
- **Mạch máu**: xơ vữa, phình động mạch.

## Ai có nguy cơ?

- Người lớn tuổi, có người thân bị tăng huyết áp.
- Ăn mặn, ít rau quả.
- Thừa cân, béo phì, ít vận động.
- Uống nhiều rượu bia, hút thuốc lá.
- Căng thẳng kéo dài, ngủ không đủ.
- Mắc bệnh đái tháo đường, bệnh thận.

## Phòng và kiểm soát

- **Ăn nhạt**: WHO khuyến nghị dưới 5 gam muối mỗi ngày (khoảng một thìa cà phê), tính cả muối trong nước mắm, nước chấm, đồ ăn chế biến sẵn. Người Việt thường ăn mặn hơn nhiều so với mức này.
- Ăn nhiều rau xanh, trái cây, ngũ cốc nguyên hạt.
- Vận động thể lực đều đặn, giữ cân nặng hợp lý.
- Không hút thuốc, hạn chế rượu bia.
- **Đo huyết áp định kỳ**, kể cả khi thấy khỏe.

Nếu đã được chẩn đoán tăng huyết áp, cần **uống thuốc đều đặn** theo chỉ định của bác sĩ, kể cả khi huyết áp đã về bình thường. Tự ý bỏ thuốc khi thấy "khỏe rồi" là sai lầm thường gặp, có thể dẫn tới biến chứng nguy hiểm.
'''),
dict(c='suc-khoe', t='Đái tháo đường type 2: khi cơ thể "lờn" insulin', img='blood glucose meter',
d='Ở đái tháo đường type 2, tế bào phản ứng kém với insulin nên đường ứ lại trong máu. Lối sống lành mạnh có thể phòng ngừa hoặc làm chậm bệnh.',
tags=['đái tháo đường', 'tiểu đường', 'insulin'], src=[E('Type_2_diabetes'), E('Insulin_resistance'), ('WHO – Diabetes', 'https://www.who.int/news-room/fact-sheets/detail/diabetes')],
b='''
Đái tháo đường (tiểu đường) đang gia tăng nhanh trên toàn thế giới. Trong đó, **type 2** chiếm phần lớn các trường hợp và có liên quan chặt chẽ tới lối sống.

## Insulin – chiếc chìa khóa

Khi ta ăn, tinh bột và đường được tiêu hóa thành **glucose** đi vào máu. Glucose là nguồn năng lượng chính của tế bào. Để glucose đi vào được tế bào, cần có **insulin**, một hormone do tuyến tụy tiết ra. Insulin giống như chiếc chìa khóa mở cửa tế bào cho glucose đi vào.

## Type 1 và type 2 khác nhau thế nào?

- **Type 1**: hệ miễn dịch tấn công nhầm và phá hủy tế bào sản xuất insulin ở tụy. Cơ thể gần như không còn insulin, người bệnh cần tiêm insulin suốt đời. Thường khởi phát ở trẻ em, người trẻ.
- **Type 2**: cơ thể vẫn tạo ra insulin, nhưng các tế bào **phản ứng kém** với insulin, gọi là **kháng insulin**. Tụy phải làm việc quá sức, lâu dần suy giảm khả năng tiết insulin. Glucose ứ đọng trong máu.

## Ai có nguy cơ?

- Thừa cân, béo phì, đặc biệt là **béo bụng**.
- Ít vận động.
- Ăn nhiều tinh bột tinh chế, đồ ngọt, nước ngọt.
- Tuổi trên 40 (nhưng ngày càng nhiều người trẻ mắc bệnh).
- Có người thân mắc đái tháo đường.
- Phụ nữ từng bị đái tháo đường thai kỳ.

Đáng chú ý, người châu Á có thể mắc đái tháo đường type 2 ở mức cân nặng thấp hơn so với người châu Âu, nên dù trông không béo vẫn cần cảnh giác.

## Dấu hiệu

Bệnh thường tiến triển âm thầm trong nhiều năm. Một số dấu hiệu có thể gặp:

- Khát nước nhiều, đi tiểu nhiều, nhất là ban đêm.
- Ăn nhiều nhưng vẫn sụt cân, mệt mỏi.
- Nhìn mờ, vết thương lâu lành, hay bị nhiễm trùng.
- Tê bì, châm chích ở bàn tay, bàn chân.

## Biến chứng

Đường huyết cao kéo dài làm tổn thương mạch máu và dây thần kinh, gây bệnh tim mạch, đột quỵ, suy thận, mù lòa, tổn thương thần kinh, loét bàn chân có thể phải cắt cụt chi.

## Phòng ngừa được

Các nghiên cứu lớn cho thấy thay đổi lối sống có thể giảm đáng kể nguy cơ tiến triển thành đái tháo đường ở người có nguy cơ cao:

- Giảm cân nếu thừa cân, dù chỉ khoảng 5–7% cân nặng.
- Vận động ít nhất 150 phút mỗi tuần.
- Ăn nhiều rau, chất xơ; giảm cơm trắng, bánh kẹo, đồ uống có đường.
- **Xét nghiệm đường huyết định kỳ** nếu có yếu tố nguy cơ.

Với người đã mắc bệnh, kiểm soát tốt đường huyết bằng chế độ ăn, vận động và thuốc theo chỉ định của bác sĩ giúp phòng ngừa biến chứng và sống khỏe mạnh lâu dài.
'''),
dict(c='suc-khoe', t='Sơ cứu bỏng đúng cách: đừng bôi kem đánh răng hay nước mắm', img='burn first aid cool water',
d='Việc đầu tiên khi bị bỏng nhiệt là xả nước mát trong khoảng 20 phút. Nhiều mẹo dân gian như bôi kem đánh răng, mỡ, nước mắm có thể làm vết bỏng nặng hơn.',
tags=['sơ cứu', 'bỏng', 'an toàn gia đình'], src=[E('Burn'), ('WHO – Burns', 'https://www.who.int/news-room/fact-sheets/detail/burns'), ('NHS – Burns and scalds', 'https://www.nhs.uk/conditions/burns-and-scalds/')],
b='''
Bỏng là tai nạn thường gặp trong gia đình, đặc biệt ở trẻ nhỏ: bỏng nước sôi, bỏng dầu ăn, bỏng bô xe máy, bỏng điện. Sơ cứu đúng trong những phút đầu tiên có thể giảm đáng kể mức độ tổn thương và sẹo.

## Bước 1: Tách khỏi nguồn nhiệt

- Đưa người bị nạn ra khỏi nguồn gây bỏng.
- Với bỏng điện: **ngắt nguồn điện** trước khi chạm vào nạn nhân.
- Nếu quần áo bị cháy: dập lửa bằng cách cho nạn nhân lăn trên mặt đất hoặc trùm chăn dày ("Dừng lại – Nằm xuống – Lăn").

## Bước 2: Làm mát bằng nước mát

**Xả nước mát** (nước máy sạch ở nhiệt độ bình thường) lên vùng bỏng trong khoảng **20 phút**, càng sớm càng tốt. Làm mát giúp:

- Ngăn nhiệt tiếp tục làm tổn thương các lớp da sâu hơn.
- Giảm đau, giảm sưng.

**Không dùng nước đá, đá lạnh** áp trực tiếp, vì có thể làm co mạch, tổn thương da thêm. Với vết bỏng rộng, đặc biệt ở trẻ nhỏ, cần chú ý giữ ấm phần cơ thể còn lại để tránh hạ thân nhiệt.

## Bước 3: Tháo bỏ vật dụng

Nhẹ nhàng tháo nhẫn, vòng, đồng hồ, quần áo ở vùng bỏng trước khi sưng nề. **Không cố gỡ** phần vải đã dính chặt vào da.

## Bước 4: Che phủ

Che vết bỏng bằng gạc sạch, hoặc màng bọc thực phẩm đặt nhẹ nhàng lên (không quấn chặt). Không chọc vỡ các bóng nước.

## Những điều KHÔNG nên làm

Nhiều mẹo dân gian có thể gây hại:

- **Kem đánh răng**: không làm mát, có thể gây kích ứng, nhiễm trùng và khiến bác sĩ khó đánh giá vết bỏng.
- **Nước mắm, mỡ, dầu ăn, bơ**: giữ nhiệt lại trong da, tăng nguy cơ nhiễm trùng.
- **Lòng trắng trứng, bột, lá cây giã nát**: dễ gây nhiễm trùng.
- **Đắp đá lạnh trực tiếp**.

## Khi nào cần đến bệnh viện?

- Vết bỏng rộng hơn lòng bàn tay của nạn nhân.
- Bỏng ở mặt, bàn tay, bàn chân, vùng sinh dục, khớp.
- Da trắng bệch, cháy đen hoặc mất cảm giác (bỏng sâu).
- Bỏng điện, bỏng hóa chất, bỏng do hít phải khói nóng.
- Nạn nhân là trẻ nhỏ, người cao tuổi, phụ nữ mang thai.

Gọi **cấp cứu 115** với các trường hợp bỏng nặng.

## Phòng bỏng cho trẻ

- Để phích nước, nồi canh nóng xa tầm tay trẻ, quay cán chảo vào trong bếp.
- Kiểm tra nhiệt độ nước tắm trước khi cho trẻ tắm.
- Cẩn thận với bô xe máy vừa chạy.
- Che ổ điện, không để trẻ chơi gần bếp.
'''),
dict(c='suc-khoe', t='Nghiệm pháp Heimlich: cứu người bị hóc dị vật đường thở', img='Heimlich maneuver first aid',
d='Hóc dị vật có thể gây tử vong chỉ sau vài phút. Biết cách vỗ lưng, ấn bụng đúng kỹ thuật có thể cứu sống người thân.',
tags=['sơ cứu', 'hóc dị vật', 'heimlich'], src=[E('Choking'), E('Abdominal_thrusts'), ('American Red Cross – Choking', 'https://www.redcross.org/take-a-class/first-aid/performing-first-aid/choking')],
b='''
Một miếng thịt, viên kẹo, hạt nhãn, đồng xu, đồ chơi nhỏ có thể chặn đường thở chỉ trong tích tắc. Khi đường thở bị tắc hoàn toàn, não có thể bị tổn thương sau vài phút thiếu oxy. Biết sơ cứu đúng cách là kỹ năng có thể cứu sống người thân.

## Nhận biết hóc dị vật

- Người bị nạn **ôm lấy cổ** (dấu hiệu phổ biến).
- Không nói được, không ho được hoặc ho rất yếu.
- Khó thở, thở rít, môi và mặt tím tái.
- Có thể ngã gục, bất tỉnh.

Nếu người đó vẫn **ho mạnh, nói được**, đường thở chỉ bị tắc một phần: hãy khuyến khích họ tiếp tục ho mạnh để tự đẩy dị vật ra, và theo dõi sát.

## Với người lớn và trẻ trên 1 tuổi còn tỉnh

**Gọi người hỗ trợ và gọi cấp cứu 115.** Sau đó:

**1. Vỗ lưng 5 lần:** đứng hơi lệch phía sau, đỡ ngực người bị nạn bằng một tay, cho họ cúi người ra phía trước. Dùng gốc bàn tay vỗ mạnh 5 lần vào giữa hai bả vai.

**2. Ấn bụng 5 lần (nghiệm pháp Heimlich):**
- Đứng phía sau, vòng hai tay ôm quanh bụng người bị nạn.
- Một tay nắm lại, đặt phía ngón cái vào vị trí **trên rốn, dưới xương ức**.
- Tay kia ôm lấy nắm tay, ấn mạnh và nhanh theo hướng **vào trong và lên trên**, như muốn nhấc người đó lên.

**3. Lặp lại** xen kẽ 5 lần vỗ lưng, 5 lần ấn bụng cho tới khi dị vật bật ra hoặc người bị nạn bất tỉnh.

Với phụ nữ mang thai hoặc người quá béo, ấn ở vị trí **ngực** (giữa xương ức) thay vì bụng.

## Với trẻ dưới 1 tuổi

**Không dùng nghiệm pháp ấn bụng** cho trẻ dưới 1 tuổi vì có thể làm tổn thương nội tạng.

- **Vỗ lưng 5 lần**: đặt trẻ nằm sấp dọc theo cẳng tay, đầu thấp hơn thân, đỡ chắc cằm và đầu. Dùng gốc bàn tay vỗ 5 lần vào giữa hai bả vai.
- **Ấn ngực 5 lần**: lật ngửa trẻ, đầu vẫn thấp. Dùng 2 ngón tay ấn mạnh 5 lần vào giữa ngực, ngay dưới đường nối hai núm vú.
- Lặp lại cho tới khi dị vật ra ngoài hoặc có hỗ trợ y tế.

## Khi nạn nhân bất tỉnh

Đặt nạn nhân nằm ngửa trên mặt phẳng cứng, gọi cấp cứu và bắt đầu **ép tim ngoài lồng ngực (CPR)** nếu đã được huấn luyện. Mỗi lần mở đường thở, kiểm tra xem có thấy dị vật trong miệng không; chỉ lấy ra nếu nhìn thấy rõ. **Không dùng ngón tay móc mù** vào họng vì có thể đẩy dị vật vào sâu hơn.

## Sau khi sơ cứu

Dù dị vật đã ra ngoài, người được ấn bụng nên được bác sĩ kiểm tra vì có thể bị tổn thương bên trong.

## Phòng ngừa

- Cắt nhỏ thức ăn cho trẻ, bỏ hạt các loại quả như nhãn, chôm chôm, vải.
- Không cho trẻ nhỏ ăn kẹo cứng, thạch rau câu dạng cốc nhỏ, các loại hạt nguyên.
- Không để trẻ vừa ăn vừa chạy nhảy, cười đùa.
- Để đồ chơi nhỏ, pin cúc áo, nam châm nhỏ xa tầm tay trẻ.

Nên tham gia các lớp sơ cấp cứu có thực hành để thực hiện đúng kỹ thuật khi cần.
'''),
dict(c='suc-khoe', t='Nhận biết đột quỵ nhanh với quy tắc BE FAST', img='stroke brain CT',
d='Mỗi phút đột quỵ không được điều trị, hàng triệu tế bào não chết đi. Nhận biết sớm bằng quy tắc BE FAST và gọi 115 ngay có thể cứu mạng.',
tags=['đột quỵ', 'cấp cứu', 'tim mạch'], src=[E('Stroke'), E('FAST_(stroke)'), ('Saver (2006) – Time is brain', 'https://doi.org/10.1161/01.STR.0000196957.55928.ab')],
b='''
Đột quỵ (tai biến mạch máu não) là một trong những nguyên nhân hàng đầu gây tử vong và tàn tật ở Việt Nam cũng như trên thế giới. Điều đáng lo là đột quỵ ngày càng gặp nhiều ở người trẻ.

## Đột quỵ là gì?

Đột quỵ xảy ra khi dòng máu nuôi não bị gián đoạn:

- **Nhồi máu não** (chiếm phần lớn): mạch máu não bị tắc do cục máu đông.
- **Xuất huyết não**: mạch máu não bị vỡ, máu tràn vào nhu mô não.

Không có oxy, tế bào não bắt đầu chết rất nhanh. Một nghiên cứu nổi tiếng ước tính trong một cơn đột quỵ nhồi máu điển hình, mỗi phút không được điều trị, não mất khoảng **1,9 triệu tế bào thần kinh**. Vì vậy, các bác sĩ có câu: **"Thời gian là não"**.

## Quy tắc BE FAST

Hãy nhớ các chữ cái **BE FAST** để nhận biết dấu hiệu đột quỵ:

- **B – Balance (Thăng bằng)**: đột ngột chóng mặt, mất thăng bằng, đi loạng choạng.
- **E – Eyes (Mắt)**: đột ngột nhìn mờ, mất thị lực một hoặc hai mắt, nhìn đôi.
- **F – Face (Mặt)**: méo miệng, một bên mặt bị xệ. Hãy yêu cầu người đó cười, xem nụ cười có lệch không.
- **A – Arm (Tay)**: yếu, tê một bên tay hoặc chân. Yêu cầu người đó giơ hai tay lên, xem một bên tay có rơi xuống không.
- **S – Speech (Lời nói)**: nói khó, nói ngọng, nói lắp, không hiểu lời người khác.
- **T – Time (Thời gian)**: **gọi cấp cứu 115 ngay lập tức** và ghi nhớ thời điểm bắt đầu có triệu chứng.

## Vì sao thời gian quan trọng?

Với nhồi máu não, các bệnh viện có thể dùng **thuốc tiêu sợi huyết** làm tan cục máu đông trong vòng vài giờ đầu (thường khoảng 4,5 giờ kể từ khi khởi phát), hoặc **can thiệp lấy huyết khối** bằng dụng cụ đưa qua mạch máu trong một khung thời gian nhất định. Đến viện càng sớm, khả năng phục hồi càng cao.

Đó là lý do việc biết chính xác **thời điểm bắt đầu triệu chứng** rất quan trọng. Nếu người bệnh thức dậy với triệu chứng, thời điểm được tính là lần cuối cùng thấy họ bình thường.

## Những sai lầm cần tránh

- **Chờ xem có đỡ không**, hoặc cho nằm nghỉ ở nhà.
- **Chích máu đầu ngón tay, cạo gió, bấm huyệt**: không có tác dụng và làm mất thời gian vàng.
- Tự ý cho uống thuốc hạ huyết áp, aspirin, an cung khi chưa biết là nhồi máu hay xuất huyết não.
- Cho ăn uống khi người bệnh nuốt khó, dễ gây sặc.

## Phòng ngừa đột quỵ

- Kiểm soát huyết áp, đường huyết, mỡ máu.
- Không hút thuốc lá, hạn chế rượu bia.
- Vận động đều đặn, ăn nhạt, nhiều rau quả.
- Điều trị bệnh rung nhĩ và các bệnh tim mạch theo chỉ định.
- Khám sức khỏe định kỳ.
'''),
dict(c='suc-khoe', t='Đeo tai nghe nghe nhạc to có làm điếc tai?', img='earphones headphones music',
d='Âm thanh quá lớn trong thời gian dài làm tổn thương vĩnh viễn các tế bào lông trong tai trong. Hơn 1 tỷ người trẻ có nguy cơ mất thính lực vì thói quen nghe không an toàn.',
tags=['thính lực', 'tai nghe', 'tiếng ồn'], src=[E('Noise-induced_hearing_loss'), ('WHO – Deafness and hearing loss', 'https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss'), ('WHO – Make Listening Safe', 'https://www.who.int/activities/making-listening-safe')],
b='''
Tai nghe giúp ta tận hưởng âm nhạc, podcast mọi lúc mọi nơi. Nhưng theo Tổ chức Y tế Thế giới, hơn **1 tỷ người trẻ** từ 12–35 tuổi có nguy cơ bị mất thính lực do thói quen nghe âm thanh lớn, trong đó có việc dùng tai nghe.

## Tai nghe âm thanh như thế nào?

Sóng âm đi vào ống tai, làm rung màng nhĩ và chuỗi xương con ở tai giữa. Rung động được truyền vào **ốc tai** ở tai trong, một ống xoắn chứa dịch và khoảng **15.000–16.000 tế bào lông** nhỏ xíu. Các tế bào lông chuyển rung động thành tín hiệu điện gửi về não.

## Tế bào lông không mọc lại

Âm thanh quá lớn khiến các tế bào lông bị rung quá mạnh, có thể bị gãy, tổn thương hoặc chết. Ở người, **tế bào lông bị chết không thể tái tạo**. Mất thính lực do tiếng ồn vì thế là **vĩnh viễn**.

Sau khi nghe nhạc lớn hay đi xem hòa nhạc, nếu bạn thấy ù tai, nghe kém tạm thời, đó là dấu hiệu tai đã bị "quá tải". Lặp lại nhiều lần sẽ dẫn tới tổn thương lâu dài.

## Bao nhiêu là quá to?

Âm lượng được đo bằng **decibel (dB)**. Mức nguy hiểm phụ thuộc vào cả âm lượng và thời gian nghe:

- Trò chuyện bình thường: khoảng 60 dB.
- Giao thông đông đúc: khoảng 80–85 dB.
- Tai nghe ở mức âm lượng tối đa, quán bar, karaoke: có thể 100 dB hoặc hơn.

Theo khuyến nghị của WHO, người lớn có thể nghe an toàn ở mức 80 dB trong khoảng 40 giờ mỗi tuần. Cứ tăng thêm khoảng 3 dB, thời gian nghe an toàn giảm đi một nửa. Ở mức 100 dB, thời gian an toàn chỉ còn khoảng 25 phút mỗi tuần.

## Dấu hiệu cảnh báo

- Ù tai, nghe thấy tiếng rít, tiếng ve kêu trong tai.
- Phải mở TV, điện thoại to hơn người khác.
- Khó nghe rõ lời nói ở nơi ồn ào.
- Hay phải hỏi lại người đối diện.

## Nghe an toàn

1. **Quy tắc 60/60**: nghe ở mức không quá 60% âm lượng tối đa, không quá 60 phút liên tục, rồi cho tai nghỉ.
2. Dùng **tai nghe chống ồn** để không phải tăng âm lượng át tiếng ồn xung quanh.
3. Bật tính năng giới hạn âm lượng, cảnh báo mức nghe trên điện thoại.
4. Nếu người bên cạnh nghe được âm thanh từ tai nghe của bạn, nghĩa là bạn đang mở quá to.
5. Đeo nút bịt tai khi làm việc ở môi trường ồn hoặc đi sự kiện âm nhạc lớn.
6. Khám thính lực nếu có dấu hiệu nghe kém, ù tai kéo dài.

Mất thính lực không chỉ ảnh hưởng tới giao tiếp mà còn có liên quan tới cô lập xã hội, trầm cảm và suy giảm nhận thức khi về già. Bảo vệ đôi tai từ hôm nay là đầu tư cho tương lai.
'''),
]

write(items, '2026-11-30')
