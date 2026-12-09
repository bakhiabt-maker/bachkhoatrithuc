from mk import write, E, W

C = 'vu-tru'
items = [
dict(c=C, t='Vì sao phi hành gia lơ lửng trên trạm ISS dù trọng lực ở đó vẫn rất mạnh?', img='astronauts floating ISS',
d='Ở độ cao của Trạm Vũ trụ Quốc tế, lực hấp dẫn vẫn còn khoảng 90% so với mặt đất. Vậy tại sao các phi hành gia lại bay lơ lửng? Câu trả lời là họ đang… rơi liên tục.',
tags=['không trọng lượng', 'ISS', 'trọng lực', 'quỹ đạo'], src=[E('Weightlessness'), E('Micro-g_environment'), W('Trạm_Vũ_trụ_Quốc_tế')],
b='''
Hình ảnh phi hành gia bay lơ lửng, giọt nước trôi tròn vo trong Trạm Vũ trụ Quốc tế (**ISS**) khiến nhiều người nghĩ rằng "trên vũ trụ không có trọng lực". Thực tế hoàn toàn khác.

## Trọng lực ở ISS vẫn còn khoảng 90%

ISS bay ở độ cao khoảng **400 km**. Bán kính Trái Đất khoảng 6.371 km, nên ISS chỉ xa tâm Trái Đất hơn mặt đất khoảng 6%. Theo định luật hấp dẫn của Newton, lực hút ở đó vẫn còn khoảng **90%** so với mặt đất.

Nếu dựng một tòa tháp cao 400 km và đứng trên đỉnh, bạn vẫn cảm thấy mình nặng gần như bình thường.

## Họ đang rơi tự do… mãi mãi

Bí mật là ISS và mọi thứ bên trong đang **rơi tự do** về phía Trái Đất. Khi mọi vật rơi cùng nhau với cùng gia tốc, chúng không đè lên nhau – nên phi hành gia không cảm thấy sức nặng. Cảm giác này giống như khoảnh khắc thang máy đột ngột lao xuống, hoặc khi tàu lượn siêu tốc đổ dốc.

Vậy sao ISS không rơi xuống đất? Vì nó đồng thời bay ngang với vận tốc khổng lồ, khoảng **28.000 km/h**. Trong lúc rơi xuống, nó cũng tiến về phía trước đủ xa để **bề mặt cong của Trái Đất "lùi" đi** đúng bằng quãng đã rơi. Kết quả là ISS cứ rơi mà không bao giờ chạm đất – đó chính là **quỹ đạo**.

Isaac Newton đã minh họa ý tưởng này bằng thí nghiệm tưởng tượng "khẩu pháo trên đỉnh núi": bắn viên đạn đủ nhanh, nó sẽ bay vòng quanh Trái Đất.

## Vì sao gọi là "vi trọng lực"?

Các nhà khoa học thường dùng từ **vi trọng lực** (microgravity) thay vì "không trọng lực", vì vẫn còn những lực rất nhỏ như lực cản của lớp khí quyển mỏng, lực từ động cơ điều chỉnh quỹ đạo… khiến các vật không hoàn toàn "lơ lửng tuyệt đối".

## Ảnh hưởng tới cơ thể

Sống lâu trong môi trường vi trọng lực, cơ thể phi hành gia thay đổi:

- **Cơ và xương yếu đi**: mất khoảng 1–2% khối lượng xương mỗi tháng nếu không tập luyện.
- **Dịch cơ thể dồn lên đầu**: mặt phù, mũi nghẹt, thị lực có thể thay đổi.
- **Cột sống giãn ra**: phi hành gia có thể cao thêm vài centimet.

Vì vậy, trên ISS, mỗi người phải tập thể dục khoảng **2 giờ mỗi ngày** bằng máy chạy bộ có dây đai giữ người, xe đạp tập và máy tập sức mạnh đặc biệt.
'''),

dict(c=C, t='Proxima Centauri – ngôi sao gần nhất và hành tinh có thể có sự sống?', img='Proxima Centauri Hubble',
d='Cách chúng ta 4,24 năm ánh sáng, Proxima Centauri là ngôi sao gần Mặt Trời nhất. Quanh nó có ít nhất một hành tinh nằm trong "vùng có thể sống được".',
tags=['Proxima Centauri', 'ngoại hành tinh', 'Alpha Centauri', 'sao lùn đỏ'], src=[E('Proxima_Centauri'), E('Proxima_Centauri_b'), E('Alpha_Centauri')],
b='''
Ngoài Mặt Trời, ngôi sao gần chúng ta nhất là **Proxima Centauri**, cách khoảng **4,24 năm ánh sáng** – tức hơn **40 nghìn tỷ km**. Dù "gần nhất", ta không thể nhìn thấy nó bằng mắt thường.

## Một sao lùn đỏ mờ nhạt

Proxima Centauri là một **sao lùn đỏ**, loại sao phổ biến nhất trong Dải Ngân Hà:

- Khối lượng chỉ khoảng **12%** Mặt Trời.
- Độ sáng bằng chưa tới **1%** Mặt Trời (tính cả ánh sáng hồng ngoại), nên rất mờ.
- Nhiệt độ bề mặt khoảng 3.000°C, nên ánh sáng có màu đỏ cam.

Proxima là thành viên thứ ba của hệ **Alpha Centauri**, cùng hai ngôi sao lớn hơn là Alpha Centauri A và B. Cặp A–B sáng rực trên bầu trời phương Nam, là một trong những "ngôi sao" sáng nhất mà mắt thường thấy được từ Nam bán cầu và vùng nhiệt đới như miền Nam Việt Nam.

## Hành tinh Proxima b

Năm **2016**, các nhà thiên văn công bố phát hiện hành tinh **Proxima Centauri b**:

- Khối lượng tối thiểu khoảng **1,07 lần Trái Đất**.
- Quay quanh sao chỉ trong **11,2 ngày**.
- Nằm trong **"vùng có thể sống được"**: khoảng cách mà nước có thể tồn tại ở dạng lỏng trên bề mặt (nếu có khí quyển phù hợp).

Sau đó, các nhà khoa học tìm thêm dấu hiệu về một hành tinh nhỏ khác là Proxima d.

## Nhưng có sống được không?

Có nhiều trở ngại:

- **Bùng nổ sao dữ dội**: sao lùn đỏ thường phóng ra các đợt bùng phát tia X và tia cực tím mạnh, có thể thổi bay khí quyển của hành tinh.
- **Khóa thủy triều**: hành tinh có thể luôn quay một mặt về phía sao – một nửa nóng mãi, một nửa tối và lạnh mãi.

Hiện chưa có cách nào biết chắc Proxima b có khí quyển hay nước.

## Bao lâu mới tới được đó?

Với công nghệ hiện nay, tàu **Voyager 1** (khoảng 17 km/s) sẽ cần khoảng **70.000 năm** để tới Proxima Centauri. Dự án **Breakthrough Starshot** đề xuất phóng những "con tàu" chỉ nặng vài gram, đẩy bằng chùm laser khổng lồ, để đạt khoảng 20% tốc độ ánh sáng và tới nơi trong khoảng 20 năm – nhưng đây vẫn mới là ý tưởng trên giấy.
'''),

dict(c=C, t='Đám mây Oort – "biên giới" xa xôi nhất của Hệ Mặt Trời', img='Oort cloud illustration',
d='Bao quanh Hệ Mặt Trời có thể là một đám mây gồm hàng nghìn tỷ khối băng, trải dài tới gần nửa đường đến ngôi sao gần nhất. Đó là quê hương của nhiều sao chổi.',
tags=['đám mây Oort', 'sao chổi', 'Hệ Mặt Trời', 'vành đai Kuiper'], src=[E('Oort_cloud'), W('Đám_mây_Oort'), E('Kuiper_belt')],
b='''
Hệ Mặt Trời không kết thúc ở Sao Hải Vương. Xa hơn rất nhiều, theo các nhà thiên văn, có một lớp vỏ khổng lồ bao quanh gồm **hàng nghìn tỷ khối băng**: **đám mây Oort**.

## Ai nghĩ ra đám mây Oort?

Năm **1950**, nhà thiên văn Hà Lan **Jan Oort** nhận thấy nhiều sao chổi có quỹ đạo rất dài, đến từ mọi hướng trên bầu trời, chứ không chỉ từ mặt phẳng các hành tinh. Ông đề xuất rằng chúng xuất phát từ một "kho chứa" hình cầu ở rất xa. Ý tưởng tương tự cũng từng được nhà thiên văn Estonia **Ernst Öpik** nêu ra từ năm 1932.

## Xa đến mức nào?

Để dễ hình dung, ta dùng đơn vị **AU** – khoảng cách Trái Đất – Mặt Trời (khoảng 150 triệu km):

- Sao Hải Vương: khoảng **30 AU**.
- **Vành đai Kuiper** (nơi có Sao Diêm Vương): khoảng **30–50 AU**.
- **Đám mây Oort**: ước tính từ khoảng **2.000 đến 100.000 AU** hoặc hơn – tức có thể trải tới **1,5 năm ánh sáng**, gần nửa đường đến ngôi sao gần nhất.

Ánh sáng Mặt Trời phải đi nhiều tháng mới tới được rìa của nó.

## Nó có hình dạng thế nào?

Các nhà khoa học hình dung đám mây Oort gồm hai phần:

- **Đám mây trong** (mây Hills): dạng đĩa dày hơn.
- **Đám mây ngoài**: dạng **vỏ cầu**, bao quanh Hệ Mặt Trời từ mọi phía.

Các vật thể ở đây là những khối băng, đá, bụi còn sót lại từ thời Hệ Mặt Trời hình thành, sau đó bị lực hấp dẫn của Sao Mộc và các hành tinh lớn "hất văng" ra xa.

## Lò sinh ra sao chổi chu kỳ dài

Thỉnh thoảng, lực hút của một ngôi sao đi ngang qua hoặc lực thủy triều của Dải Ngân Hà làm xáo trộn một khối băng, đẩy nó rơi về phía Mặt Trời. Khi tới gần, băng bốc hơi, tạo ra đầu và đuôi rực rỡ – ta có một **sao chổi chu kỳ dài**, có thể mất hàng nghìn đến hàng triệu năm mới quay lại.

## Chưa ai nhìn thấy trực tiếp

Điều thú vị là **chưa có kính thiên văn nào chụp được trực tiếp** đám mây Oort – các vật thể quá nhỏ, quá xa và quá mờ. Sự tồn tại của nó được suy ra từ quỹ đạo của sao chổi. Ngay cả tàu **Voyager 1**, vật thể nhân tạo xa nhất, cũng cần khoảng **300 năm** nữa mới tới được rìa trong của đám mây này.
'''),

dict(c=C, t='Betelgeuse – ngôi sao khổng lồ đỏ có thể bùng nổ thành siêu tân tinh', img='Betelgeuse Orion',
d='Ngôi sao màu cam đỏ ở vai chòm Lạp Hộ lớn đến mức nếu đặt vào vị trí Mặt Trời, nó có thể nuốt cả quỹ đạo Sao Hỏa. Một ngày nào đó, nó sẽ nổ tung.',
tags=['Betelgeuse', 'sao siêu khổng lồ đỏ', 'chòm Lạp Hộ', 'siêu tân tinh'], src=[E('Betelgeuse'), W('Betelgeuse'), E('Orion_(constellation)')],
b='''
Vào những đêm mùa đông, khi nhìn lên bầu trời phía đông, bạn dễ dàng nhận ra **chòm Lạp Hộ** (Orion) với ba ngôi sao thẳng hàng ở giữa – thường được gọi vui là "ba ông sao". Ở góc trên bên trái chòm sao là một ngôi sao màu **cam đỏ** nổi bật: **Betelgeuse**.

## Một gã khổng lồ thực sự

Betelgeuse là một **sao siêu khổng lồ đỏ**, cách Trái Đất khoảng **500–650 năm ánh sáng** (các ước tính vẫn còn chênh lệch).

- Bán kính của nó ước tính khoảng **700–1.000 lần Mặt Trời**.
- Nếu đặt vào vị trí Mặt Trời, bề mặt của Betelgeuse có thể vượt qua quỹ đạo **Sao Hỏa**, thậm chí gần tới Sao Mộc.
- Khối lượng khoảng **15–20 lần** Mặt Trời.

Betelgeuse cũng là một trong số ít ngôi sao mà kính thiên văn có thể chụp được **bề mặt** dưới dạng một chiếc đĩa, chứ không chỉ là một chấm sáng.

## Vì sao nó có màu đỏ?

Màu sắc của sao cho biết nhiệt độ bề mặt. Betelgeuse "chỉ" nóng khoảng **3.300–3.600°C**, thấp hơn Mặt Trời (khoảng 5.500°C), nên phát ánh sáng đỏ cam. Dù bề mặt nguội hơn, nó vẫn sáng gấp **hàng chục nghìn lần** Mặt Trời vì kích thước quá lớn.

## "Sự kiện mờ đi" năm 2019–2020

Cuối năm 2019, Betelgeuse bất ngờ **mờ đi hơn một nửa**, khiến nhiều người đồn đoán nó sắp nổ. Sau đó, các nhà khoa học xác định nguyên nhân chính là ngôi sao đã **phun ra một đám khí lớn**, khí nguội đi tạo thành **bụi** che bớt ánh sáng. Vài tháng sau, nó sáng trở lại.

## Khi nào Betelgeuse phát nổ?

Betelgeuse đã ở giai đoạn cuối đời. Một ngày nào đó, lõi của nó sẽ sụp đổ và ngôi sao bùng nổ thành **siêu tân tinh**. Nhưng "sắp" trong thiên văn có nghĩa là trong vòng khoảng **100.000 năm tới** – có thể ngày mai, cũng có thể rất lâu nữa.

Khi nổ, Betelgeuse có thể sáng ngang **Mặt Trăng nửa vầng**, nhìn thấy cả ban ngày trong nhiều tuần, rồi mờ dần trong vài năm. Chòm Lạp Hộ sẽ mất đi một "bờ vai".

## Có nguy hiểm cho Trái Đất?

**Không.** Một siêu tân tinh chỉ có thể gây hại đáng kể cho Trái Đất nếu ở rất gần, chừng vài chục năm ánh sáng. Ở khoảng cách hàng trăm năm ánh sáng, Betelgeuse sẽ chỉ là một màn trình diễn ánh sáng ngoạn mục.
'''),

dict(c=C, t='Vì sao Sao Hỏa có màu đỏ?', img='Mars true color',
d='Sao Hỏa được gọi là "hành tinh đỏ" từ thời cổ đại. Màu đỏ ấy đến từ lớp bụi chứa oxit sắt – nói nôm na là cả hành tinh bị "gỉ sét".',
tags=['Sao Hỏa', 'hành tinh đỏ', 'oxit sắt', 'bão bụi'], src=[E('Mars'), W('Sao_Hỏa'), E('Martian_soil')],
b='''
Ngay cả bằng mắt thường, Sao Hỏa đã hiện lên như một chấm **màu cam đỏ** trên bầu trời đêm. Người La Mã đặt tên nó theo thần chiến tranh **Mars**, người phương Đông gọi là **Hỏa tinh** – ngôi sao lửa. Nhưng vì sao hành tinh này lại đỏ?

## Cả hành tinh "bị gỉ"

Bề mặt Sao Hỏa phủ một lớp **bụi và đất** chứa nhiều **oxit sắt** – cùng loại hợp chất tạo nên vết gỉ sét trên thanh sắt cũ hay màu đỏ của đất đỏ bazan. Oxit sắt hấp thụ ánh sáng xanh lam và phản xạ ánh sáng đỏ, cam, nên hành tinh có màu đỏ.

Lớp bụi này **rất mịn**, mịn như bột talc, nên dễ dàng bị gió cuốn lên.

## Sắt bị oxy hóa từ đâu?

Câu hỏi này vẫn đang được nghiên cứu. Các giả thuyết chính:

- Trong quá khứ, Sao Hỏa từng có **nước lỏng**. Nước và oxy (dù rất ít) đã từ từ phản ứng với sắt trong đá, giống quá trình gỉ sét trên Trái Đất.
- Tia cực tím từ Mặt Trời cũng có thể phá vỡ các phân tử trong khí quyển, tạo ra chất oxy hóa làm sắt "gỉ".

Năm 2025, một nghiên cứu dựa trên dữ liệu tàu vũ trụ và thí nghiệm trong phòng thí nghiệm gợi ý rằng oxit sắt chủ yếu trong bụi Sao Hỏa có thể là **ferrihydrite** – khoáng chất thường hình thành khi có **nước**. Nếu đúng, màu đỏ là thêm một bằng chứng cho thấy Sao Hỏa từng ẩm ướt.

## Bầu trời màu vàng nâu, hoàng hôn màu xanh

Bụi đỏ bay lơ lửng trong khí quyển khiến **bầu trời ban ngày** trên Sao Hỏa có màu **vàng nâu, hồng nhạt**. Ngược lại, **hoàng hôn** trên Sao Hỏa lại có quầng **xanh lam** quanh Mặt Trời – vì các hạt bụi mịn tán xạ ánh sáng xanh về phía trước theo hướng ánh sáng Mặt Trời. Các tàu tự hành như **Curiosity** đã chụp được những bức ảnh hoàng hôn xanh tuyệt đẹp.

## Bên dưới lớp bụi không hẳn là đỏ

Khi các tàu tự hành **khoan hoặc cào** bề mặt, lớp đất bên dưới thường có màu **xám, nâu sẫm**. Màu đỏ chủ yếu chỉ là một lớp "áo" bụi mỏng. Các **chỏm băng hai cực** thì có màu trắng, gồm băng nước và băng CO₂.

## Bão bụi phủ kín cả hành tinh

Sao Hỏa thường có những **cơn bão bụi** lớn, đôi khi bao trùm **toàn bộ hành tinh** trong nhiều tuần. Năm 2018, một cơn bão bụi như vậy đã che khuất ánh nắng, khiến tàu tự hành chạy bằng năng lượng mặt trời **Opportunity** mất điện và ngừng liên lạc vĩnh viễn, kết thúc hành trình gần 15 năm.
'''),

dict(c=C, t='Vì sao Mặt Trăng có lúc tròn, lúc khuyết?', img='Moon phases',
d='Mặt Trăng không tự phát sáng và không hề bị "ăn mất" một phần. Tuần trăng thay đổi chỉ vì góc nhìn của chúng ta tới nửa được Mặt Trời chiếu sáng.',
tags=['tuần trăng', 'Mặt Trăng', 'âm lịch', 'trăng rằm'], src=[E('Lunar_phase'), W('Pha_Mặt_Trăng')],
b='''
Ngày rằm, trăng tròn vành vạnh; đầu tháng âm lịch, trăng chỉ là một vệt cong mảnh như lưỡi liềm; có những đêm không thấy trăng đâu. Vì sao Mặt Trăng lại "thay hình đổi dạng" như vậy?

## Mặt Trăng luôn sáng một nửa

Mặt Trăng **không tự phát sáng**, nó chỉ phản chiếu ánh sáng Mặt Trời. Ở bất kỳ thời điểm nào, luôn có **một nửa** Mặt Trăng được chiếu sáng – nửa hướng về phía Mặt Trời.

Mặt Trăng quay quanh Trái Đất khoảng **29,5 ngày** (tính từ trăng non tới trăng non). Trong hành trình đó, góc nhìn của ta tới nửa được chiếu sáng thay đổi liên tục, nên ta thấy phần sáng **lớn dần rồi nhỏ dần**.

## Các tuần trăng

1. **Trăng non** (mùng 1 âm lịch): Mặt Trăng nằm giữa Trái Đất và Mặt Trời, nửa sáng quay đi hướng khác. Ta gần như không thấy trăng.
2. **Trăng lưỡi liềm đầu tháng**: một vệt sáng mảnh xuất hiện ở phía tây sau hoàng hôn.
3. **Trăng thượng huyền** (khoảng mùng 7–8): thấy **nửa** đĩa trăng sáng.
4. **Trăng khuyết lồi** rồi **trăng tròn** (rằm, ngày 15): Trái Đất nằm giữa, ta nhìn thấy trọn nửa được chiếu sáng.
5. Sau rằm, trăng khuyết dần: **trăng hạ huyền** (khoảng 22–23), rồi lưỡi liềm cuối tháng mọc lúc gần sáng.

Một mẹo nhỏ ở Bắc bán cầu: phần sáng ở **bên phải** là trăng đang **lớn dần**, phần sáng ở **bên trái** là trăng đang **khuyết dần**.

## Không phải do bóng Trái Đất

Nhiều người nghĩ trăng khuyết là do **bóng Trái Đất** che lên. Thực ra, bóng Trái Đất chỉ phủ lên Mặt Trăng trong hiện tượng **nguyệt thực**, và chỉ xảy ra vào đêm trăng tròn, vài lần mỗi năm. Tuần trăng hằng ngày chỉ là vấn đề **góc nhìn**.

## Vì sao không có nguyệt thực mỗi tháng?

Quỹ đạo Mặt Trăng **nghiêng khoảng 5 độ** so với quỹ đạo Trái Đất quanh Mặt Trời. Vì vậy, vào hầu hết các đêm rằm, Mặt Trăng đi ngang hơi cao hoặc hơi thấp so với bóng Trái Đất, nên không bị che.

## Âm lịch dựa vào tuần trăng

Tháng âm lịch của người Việt dựa vào chu kỳ trăng khoảng 29,5 ngày, nên có tháng **đủ (30 ngày)** và tháng **thiếu (29 ngày)**. Mười hai tháng âm lịch chỉ khoảng 354 ngày, ngắn hơn năm dương lịch khoảng 11 ngày, vì thế cứ vài năm lại có **tháng nhuận** để âm lịch không bị lệch khỏi các mùa.

Ánh trăng tròn từng giúp người xưa đi đêm, gặt hái và tổ chức lễ hội – đó cũng là lý do **Tết Trung thu** rơi vào đêm rằm tháng Tám, khi trăng sáng đẹp nhất trong năm.
'''),

dict(c=C, t='Mặt Trời thật ra có màu gì? Không phải vàng như ta vẫn vẽ', img='Sun photographed from space',
d='Trẻ em thường tô Mặt Trời màu vàng hoặc đỏ. Nhưng nhìn từ không gian, Mặt Trời có màu trắng. Bầu khí quyển mới là "họa sĩ" nhuộm vàng nó.',
tags=['Mặt Trời', 'màu sắc', 'quang phổ', 'khí quyển'], src=[E('Sun'), E('Sunlight'), E('Rayleigh_scattering')],
b='''
Hỏi một đứa trẻ Mặt Trời màu gì, câu trả lời gần như chắc chắn là **vàng** hoặc **đỏ cam**. Nhưng nếu đứng trên Trạm Vũ trụ Quốc tế, các phi hành gia sẽ nói với bạn: **Mặt Trời có màu trắng**.

## Ánh sáng Mặt Trời là "hỗn hợp" mọi màu

Mặt Trời phát ra ánh sáng ở **mọi màu** của cầu vồng, từ tím, lam, lục, vàng đến đỏ. Khi các màu này trộn lẫn với tỷ lệ gần đều nhau, mắt ta thấy **màu trắng** – giống như khi chiếu ánh sáng trắng qua lăng kính, nó tách ra thành dải bảy màu.

Mặt Trời phát mạnh nhất ở vùng ánh sáng **lục – lam**, nhưng điều đó không làm nó "màu xanh lá", vì mắt người cảm nhận tổng hợp toàn bộ dải quang phổ, và kết quả là trắng.

## Bầu khí quyển "nhuộm vàng" Mặt Trời

Khi ánh sáng đi qua khí quyển Trái Đất, các phân tử khí **tán xạ ánh sáng xanh lam** mạnh hơn nhiều so với ánh sáng đỏ, vàng. Hiện tượng này gọi là **tán xạ Rayleigh**:

- Ánh sáng xanh bị "rải" khắp bầu trời – đó là lý do **bầu trời có màu xanh**.
- Phần ánh sáng đi thẳng từ Mặt Trời tới mắt ta bị **bớt đi một ít màu xanh**, nên Mặt Trời trông hơi **vàng**.
- Lúc bình minh và hoàng hôn, ánh sáng phải đi qua lớp khí quyển dày hơn nhiều lần, màu xanh bị tán xạ gần hết, nên Mặt Trời chuyển **cam, đỏ**.

## Vì sao ảnh NASA có Mặt Trời màu khác nhau?

Nhiều bức ảnh Mặt Trời của NASA có màu **vàng, cam, xanh lục, tím**… Đó thường là ảnh chụp ở **một bước sóng cụ thể** (như tia cực tím) rồi được tô màu giả để các nhà khoa học dễ phân biệt các lớp khí và cấu trúc từ trường. Đó không phải màu ta nhìn thấy bằng mắt.

## Mặt Trời là "sao lùn vàng"?

Trong thiên văn, Mặt Trời được xếp vào nhóm **sao loại G**, đôi khi được gọi là "sao lùn vàng". Cái tên này mang tính quy ước, không có nghĩa là nó thực sự có màu vàng khi nhìn ngoài khí quyển.

## Lời nhắc an toàn quan trọng

**Không bao giờ nhìn thẳng vào Mặt Trời**, kể cả khi trời hơi mờ hay lúc có nhật thực một phần, và tuyệt đối không nhìn qua ống nhòm, kính thiên văn không có kính lọc chuyên dụng. Ánh sáng mạnh có thể gây **tổn thương võng mạc vĩnh viễn** mà không gây đau. Muốn quan sát Mặt Trời, hãy dùng **kính lọc đạt chuẩn ISO 12312-2** hoặc phương pháp chiếu ảnh qua lỗ nhỏ.
'''),
]
write(items, '2026-12-09')
