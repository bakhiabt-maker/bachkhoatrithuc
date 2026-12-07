from mk import write, E, W

items = [
dict(c='trai-dat', t='Độ lớn động đất được đo như thế nào? Thang Richter có còn dùng?', img='seismograph earthquake recording',
d='Mỗi bậc độ lớn động đất tương ứng năng lượng gấp khoảng 32 lần. Ngày nay, các nhà địa chấn dùng thang độ lớn mô-men thay cho thang Richter gốc.',
tags=['động đất', 'thang richter', 'địa chấn'], src=[E('Richter_scale'), E('Moment_magnitude_scale'), ('USGS – Earthquake magnitude, energy release, and shaking intensity', 'https://www.usgs.gov/programs/earthquake-hazards/earthquake-magnitude-energy-release-and-shaking-intensity')],
b='''
Khi có động đất, tin tức thường đưa: "Động đất mạnh 7,8 độ richter". Nhưng con số đó nghĩa là gì, và vì sao chênh nhau 1 độ lại khác biệt khủng khiếp đến vậy?

## Thang Richter ra đời

Năm 1935, nhà địa chấn học người Mỹ **Charles Richter** cùng Beno Gutenberg xây dựng một thang đo để so sánh các trận động đất ở miền nam California. Thang đo dựa trên biên độ dao động lớn nhất mà máy đo địa chấn ghi được, có điều chỉnh theo khoảng cách tới tâm chấn.

## Thang logarit

Thang Richter là thang **logarit**:

- Mỗi bậc tăng 1 đơn vị, biên độ sóng trên máy ghi tăng **10 lần**.
- Năng lượng giải phóng tăng khoảng **32 lần**.

Như vậy, một trận động đất 7 độ giải phóng năng lượng gấp khoảng 1.000 lần trận 5 độ. Trận 9 độ gấp khoảng 1 triệu lần trận 5 độ.

## Thang độ lớn mô-men

Thang Richter gốc có hạn chế: nó "bão hòa" với những trận động đất rất lớn, không phân biệt được trận 8 với trận 9. Từ những năm 1970, các nhà khoa học phát triển **thang độ lớn mô-men** (ký hiệu Mw), dựa trên diện tích đứt gãy, độ dịch chuyển của đá và độ cứng của đá. Thang này cho kết quả gần với Richter ở mức trung bình, nhưng chính xác hơn với các trận lớn.

Hiện nay, hầu hết cơ quan địa chấn lớn như USGS (Mỹ) dùng thang mô-men. Báo chí vẫn quen gọi chung là "độ richter".

## Độ lớn khác cường độ

- **Độ lớn** (magnitude): đo năng lượng của trận động đất, mỗi trận chỉ có một giá trị.
- **Cường độ** (intensity): đo mức độ rung lắc và thiệt hại tại từng địa điểm, có thể khác nhau tùy nơi. Thang cường độ phổ biến là thang Mercalli cải tiến (MMI) với các cấp từ I đến XII.

Một trận động đất độ lớn vừa phải nhưng nông và gần thành phố có thể gây thiệt hại nặng hơn trận lớn hơn ở sâu dưới đáy biển xa.

## Những trận động đất mạnh nhất

- **Chile, 1960**: khoảng 9,5, mạnh nhất từng được ghi nhận bằng máy đo.
- **Alaska (Mỹ), 1964**: 9,2.
- **Sumatra (Indonesia), 2004**: khoảng 9,1, gây sóng thần Ấn Độ Dương.
- **Tōhoku (Nhật Bản), 2011**: 9,0–9,1, gây sóng thần và sự cố nhà máy điện hạt nhân Fukushima.

## Việt Nam có động đất không?

Có, nhưng thường ở mức nhỏ và vừa. Khu vực Tây Bắc có nhiều đứt gãy hoạt động. Trận động đất Điện Biên năm 1935 được ghi nhận khoảng 6,75 độ, trận Tuần Giáo (Điện Biên) năm 1983 khoảng 6,7 độ. Gần đây, khu vực Kon Tum ghi nhận nhiều trận động đất nhỏ liên tiếp, được các nhà khoa học theo dõi chặt chẽ.
'''),
dict(c='trai-dat', t='Hiệu ứng nhà kính là gì? Vì sao cần có, nhưng không nên quá nhiều?', img='greenhouse effect diagram',
d='Không có hiệu ứng nhà kính, Trái Đất sẽ lạnh khoảng −18°C. Nhưng khi khí nhà kính tăng quá mức, hành tinh nóng lên nhanh chóng.',
tags=['hiệu ứng nhà kính', 'biến đổi khí hậu', 'co2'], src=[E('Greenhouse_effect'), ('IPCC – Sixth Assessment Report', 'https://www.ipcc.ch/assessment-report/ar6/'), ('NASA – Evidence of climate change', 'https://science.nasa.gov/climate-change/evidence/')],
b='''
"Hiệu ứng nhà kính" thường được nhắc đến như một điều xấu. Nhưng thực ra, nếu không có nó, Trái Đất sẽ là một hành tinh băng giá với nhiệt độ trung bình khoảng **−18°C**, thay vì khoảng 15°C như hiện nay.

## Tấm chăn vô hình

Ánh sáng Mặt Trời xuyên qua khí quyển, làm nóng mặt đất và đại dương. Mặt đất nóng lên lại tỏa nhiệt dưới dạng **tia hồng ngoại**. Một số khí trong khí quyển, gọi là **khí nhà kính**, hấp thụ tia hồng ngoại này rồi phát xạ lại theo mọi hướng, trong đó có hướng xuống mặt đất. Kết quả là nhiệt bị giữ lại, giống như một tấm chăn.

Các khí nhà kính chính gồm: hơi nước, **carbon dioxide (CO₂)**, metan (CH₄), nitơ oxit (N₂O) và các khí công nghiệp có chứa flo.

## Ai phát hiện ra?

- Năm 1824, nhà toán học Pháp Joseph Fourier cho rằng khí quyển giữ nhiệt cho Trái Đất.
- Năm 1856, nhà khoa học Mỹ Eunice Foote thí nghiệm cho thấy bình chứa CO₂ nóng lên nhiều hơn dưới ánh nắng.
- Năm 1859, John Tyndall (Anh) đo được khả năng hấp thụ nhiệt của hơi nước và CO₂.
- Năm 1896, Svante Arrhenius (Thụy Điển) tính toán rằng việc tăng CO₂ có thể làm Trái Đất ấm lên.

## Khi tấm chăn dày thêm

Từ thời kỳ Cách mạng Công nghiệp, con người đốt than, dầu, khí đốt và chặt phá rừng, đưa thêm lượng lớn CO₂ vào khí quyển. Nồng độ CO₂ đã tăng từ khoảng 280 ppm (phần triệu) trước thời công nghiệp lên hơn **420 ppm** hiện nay, mức cao nhất trong ít nhất hàng trăm nghìn năm, theo dữ liệu từ lõi băng.

Theo Ủy ban Liên chính phủ về Biến đổi Khí hậu (IPCC), nhiệt độ trung bình toàn cầu đã tăng khoảng **1,1°C** so với cuối thế kỷ 19 (giai đoạn 2011–2020), và hoạt động của con người là nguyên nhân chính.

## Hậu quả

- Băng ở Bắc Cực, Greenland, các sông băng trên núi tan nhanh.
- Mực nước biển dâng, đe dọa vùng ven biển và đồng bằng như đồng bằng sông Cửu Long.
- Nắng nóng, hạn hán, mưa cực đoan xảy ra thường xuyên và dữ dội hơn.
- Đại dương nóng lên và bị axit hóa, gây tẩy trắng san hô.

## Ta có thể làm gì?

Giảm phát thải là chìa khóa: chuyển sang năng lượng tái tạo, sử dụng điện tiết kiệm, đi lại bằng phương tiện công cộng hoặc xe điện, giảm lãng phí thực phẩm, trồng và bảo vệ rừng. Nhiều quốc gia, trong đó có Việt Nam, đã cam kết hướng tới phát thải ròng bằng 0 vào khoảng giữa thế kỷ này.
'''),
dict(c='trai-dat', t='Tầng ozone: tấm khiên của Trái Đất và câu chuyện hồi phục', img='ozone hole Antarctica NASA',
d='Tầng ozone hấp thụ phần lớn tia cực tím nguy hiểm. Lỗ thủng ozone từng gây báo động toàn cầu, và nay đang dần liền lại nhờ hợp tác quốc tế.',
tags=['tầng ozone', 'tia cực tím', 'môi trường'], src=[E('Ozone_layer'), E('Montreal_Protocol'), ('UNEP – Ozone layer recovery (2023)', 'https://www.unep.org/news-and-stories/press-release/ozone-layer-recovery-track-helping-avoid-global-warming-05degc')],
b='''
Ở độ cao khoảng 15–35 km, trong tầng bình lưu, có một lớp khí đặc biệt bảo vệ sự sống trên Trái Đất: **tầng ozone**.

## Ozone là gì?

Phân tử oxy ta hít thở gồm 2 nguyên tử oxy (O₂). Ozone là phân tử gồm 3 nguyên tử oxy (O₃). Ở tầng bình lưu, tia cực tím từ Mặt Trời tách O₂ thành các nguyên tử oxy riêng lẻ, rồi chúng kết hợp với O₂ khác tạo thành ozone.

Dù được gọi là "tầng", ozone thực ra rất loãng. Nếu nén toàn bộ ozone trong khí quyển về áp suất mặt đất, nó chỉ tạo thành một lớp dày khoảng **3 mm**.

## Tấm khiên chống tia cực tím

Tầng ozone hấp thụ phần lớn tia cực tím **UVB** và gần như toàn bộ **UVC** từ Mặt Trời. Không có nó, tia cực tím sẽ gây ung thư da, đục thủy tinh thể, suy giảm miễn dịch ở người, và gây hại cho thực vật, sinh vật phù du dưới biển.

## Lỗ thủng ozone

Năm 1985, các nhà khoa học Anh tại Nam Cực công bố phát hiện gây chấn động: lượng ozone trên Nam Cực giảm mạnh vào mỗi mùa xuân ở Nam bán cầu (khoảng tháng 9–11). Vệ tinh của NASA sau đó xác nhận một vùng suy giảm ozone rộng lớn, được gọi là **lỗ thủng tầng ozone**.

Thủ phạm chính là các hợp chất **CFC** (chlorofluorocarbon), từng được dùng rộng rãi trong tủ lạnh, điều hòa, bình xịt. Khi lên tầng bình lưu, CFC bị tia cực tím phá vỡ, giải phóng nguyên tử clo. Một nguyên tử clo có thể phá hủy hàng nghìn phân tử ozone.

Các nhà khoa học Mario Molina, Sherwood Rowland và Paul Crutzen đã nhận giải Nobel Hóa học năm 1995 cho những nghiên cứu về sự phá hủy tầng ozone.

## Câu chuyện thành công hiếm có

Năm 1987, thế giới ký **Nghị định thư Montreal** nhằm loại bỏ dần các chất làm suy giảm tầng ozone. Đây là hiệp ước môi trường duy nhất được tất cả các quốc gia thành viên Liên Hợp Quốc phê chuẩn. Việt Nam tham gia từ năm 1994.

Theo đánh giá khoa học năm 2023 do Liên Hợp Quốc hỗ trợ, nếu các chính sách hiện hành được duy trì, tầng ozone dự kiến sẽ phục hồi về mức năm 1980 vào khoảng năm **2040** ở hầu hết các khu vực, khoảng năm 2045 ở Bắc Cực và khoảng năm 2066 ở Nam Cực.

## Ozone ở mặt đất thì có hại

Thú vị là ozone ở trên cao bảo vệ ta, nhưng ozone ở gần mặt đất (sinh ra từ khí thải xe cộ, nhà máy dưới ánh nắng) lại là chất ô nhiễm gây hại cho phổi.
'''),
dict(c='trai-dat', t='Vịnh Hạ Long được hình thành như thế nào?', img='Ha Long Bay karst',
d='Gần 2.000 hòn đảo đá vôi của vịnh Hạ Long là kết quả của hàng trăm triệu năm trầm tích, nâng lên, mưa bào mòn và nước biển dâng.',
tags=['vịnh hạ long', 'karst', 'di sản unesco'], src=[E('Hạ_Long_Bay'), E('Karst'), ('UNESCO – Ha Long Bay - Cat Ba Archipelago', 'https://whc.unesco.org/en/list/672')],
b='''
Truyền thuyết kể rằng khi người Việt bị giặc ngoại xâm, Ngọc Hoàng sai Rồng Mẹ cùng đàn rồng con xuống giúp. Rồng nhả ngọc, ngọc biến thành muôn vàn hòn đảo chặn đứng thuyền giặc. Nơi Rồng Mẹ đáp xuống gọi là Hạ Long. Còn theo khoa học, câu chuyện về vịnh Hạ Long kéo dài hàng trăm triệu năm.

## Từ đáy biển cổ

Phần lớn các đảo ở vịnh Hạ Long được tạo thành từ **đá vôi**. Đá vôi hình thành từ xác vỏ, xương của sinh vật biển tích tụ dưới đáy biển nông qua hàng chục triệu năm, chủ yếu trong các kỷ Carbon và Permi (khoảng 360–250 triệu năm trước).

Về sau, các chuyển động kiến tạo nâng khối đá vôi này lên khỏi mặt nước, tạo thành một vùng núi đá vôi rộng lớn.

## Mưa "điêu khắc" đá

Nước mưa hòa tan CO₂ trở thành axit yếu, có thể hòa tan đá vôi. Suốt hàng triệu năm, nước mưa và nước ngầm đã bào mòn, khoét sâu khối đá theo các khe nứt, tạo nên dạng địa hình đặc trưng gọi là **karst**: những ngọn núi hình nón, hình tháp, xen giữa là các thung lũng, hang động.

Vịnh Hạ Long là ví dụ tiêu biểu nhất thế giới về **karst dạng tháp** đã bị nước biển nhấn chìm một phần.

## Biển tiến vào

Trong thời kỳ băng hà cuối cùng, mực nước biển thấp hơn hiện nay hàng chục mét, vịnh Hạ Long khi đó là vùng đồng bằng karst trên đất liền. Khoảng 7.000–8.000 năm trước, khi băng tan, nước biển dâng lên tràn vào các thung lũng, chỉ để lại các đỉnh núi đá vôi nhô lên thành đảo.

Sóng biển tiếp tục gặm mòn chân các đảo, tạo nên những **ngấn sóng** (vết lõm) đặc trưng ở chân đảo.

## Kho báu hang động

Vịnh có nhiều hang động đẹp như Sửng Sốt, Thiên Cung, Đầu Gỗ, Trinh Nữ. Các hang này được hình thành khi khối đá vôi còn ở trên đất liền, do nước ngầm hòa tan đá, sau đó nhũ đá, măng đá dần phát triển.

## Di sản thế giới

Vịnh Hạ Long được UNESCO công nhận là Di sản thiên nhiên thế giới năm 1994 (giá trị thẩm mỹ) và năm 2000 (giá trị địa chất, địa mạo). Năm 2023, di sản được mở rộng thành **Vịnh Hạ Long – Quần đảo Cát Bà**, di sản thiên nhiên thế giới liên tỉnh đầu tiên của Việt Nam.
'''),
dict(c='trai-dat', t='Sa mạc Sahara từng là đồng cỏ xanh với hồ và hà mã', img='Sahara rock art Tassili',
d='Khoảng 11.000–5.000 năm trước, Sahara từng xanh tươi với hồ nước, đồng cỏ, voi và hà mã. Thay đổi nhỏ của quỹ đạo Trái Đất đã biến nó thành sa mạc.',
tags=['sahara', 'khí hậu cổ', 'sa mạc'], src=[E('African_humid_period'), E('Sahara'), E('Tassili_n%27Ajjer')],
b='''
Sahara là sa mạc nóng lớn nhất thế giới, rộng khoảng 9 triệu km², gần bằng diện tích nước Mỹ. Nhưng những bức tranh khắc trên đá giữa lòng sa mạc lại vẽ hươu cao cổ, voi, hà mã và cả người bơi lội. Chúng kể về một Sahara rất khác.

## "Sahara xanh"

Khoảng 11.000 đến 5.000 năm trước, trong giai đoạn mà các nhà khoa học gọi là **Thời kỳ Ẩm châu Phi**, phần lớn Sahara là thảo nguyên, rừng thưa với nhiều hồ nước lớn. Hồ Mega-Chad khi đó có thể rộng hàng trăm nghìn km², lớn hơn biển Caspi ngày nay.

Bằng chứng gồm:

- Trầm tích hồ, xương cá, cá sấu, hà mã nằm giữa vùng cát khô hạn.
- Phấn hoa cổ của các loài cây cần nhiều nước.
- Các bức **tranh đá** ở Tassili n'Ajjer (Algeria) và nhiều nơi khác vẽ cảnh chăn gia súc, săn bắn, và những con vật sống ở vùng có nước.
- Trầm tích bụi dưới đáy Đại Tây Dương cho thấy lượng bụi từ Sahara thổi ra biển giảm mạnh trong giai đoạn này.

## Vì sao Sahara xanh rồi khô?

Nguyên nhân chính là sự thay đổi nhỏ trong **quỹ đạo và trục quay** của Trái Đất. Khoảng 10.000 năm trước, Bắc bán cầu nhận nhiều nắng hơn vào mùa hè. Đất liền nóng lên mạnh, kéo theo gió mùa châu Phi mạnh hơn, đưa mưa từ Đại Tây Dương vào sâu trong lục địa.

Khi quỹ đạo thay đổi dần, lượng nắng mùa hè giảm, gió mùa yếu đi và lùi về phía nam. Các cơ chế khuếch đại như mất thảm thực vật (đất trống phản xạ nhiều ánh nắng hơn, ít bốc hơi hơn) có thể đã khiến Sahara khô đi khá nhanh ở một số vùng, khoảng 5.000–5.500 năm trước.

## Ảnh hưởng tới con người

Khi Sahara khô hạn, các cộng đồng chăn nuôi phải di cư về các vùng có nước như thung lũng sông Nile. Một số nhà nghiên cứu cho rằng điều này góp phần vào sự hình thành những khu định cư đông đúc ở Ai Cập, tiền đề cho nền văn minh Ai Cập cổ đại.

## Sahara sẽ xanh trở lại?

Theo chu kỳ quỹ đạo, Sahara đã nhiều lần chuyển đổi giữa xanh và khô trong hàng trăm nghìn năm qua, khoảng mỗi 20.000 năm. Về lâu dài, nó có thể xanh trở lại, nhưng điều đó sẽ không xảy ra trong hàng nghìn năm tới.
'''),
dict(c='trai-dat', t='El Niño và La Niña ảnh hưởng tới thời tiết Việt Nam ra sao?', img='El Nino sea surface temperature',
d='El Niño là hiện tượng nước biển ở xích đạo Thái Bình Dương nóng lên bất thường, có thể gây hạn hán ở Việt Nam. La Niña thì ngược lại.',
tags=['el niño', 'la niña', 'thời tiết'], src=[E('El_Niño–Southern_Oscillation'), ('NOAA Climate.gov – What is El Niño?', 'https://www.climate.gov/enso')],
b='''
Những năm hạn mặn nghiêm trọng ở đồng bằng sông Cửu Long như 2015–2016 hay 2019–2020 thường được nhắc đến cùng một cái tên: **El Niño**. Vậy El Niño là gì mà ảnh hưởng tới tận ruộng lúa của chúng ta?

## "Cậu bé" từ Peru

Từ hàng trăm năm trước, ngư dân Peru nhận thấy cứ vài năm một lần, vào khoảng dịp Giáng sinh, dòng nước ấm bất thường xuất hiện ngoài khơi khiến cá biến mất. Họ gọi hiện tượng này là **El Niño**, tiếng Tây Ban Nha nghĩa là "cậu bé", ám chỉ Chúa Hài Đồng.

## Chuyện gì xảy ra ở Thái Bình Dương?

Bình thường, **gió mậu dịch** thổi từ đông sang tây dọc xích đạo Thái Bình Dương, đẩy lớp nước ấm bề mặt dồn về phía Indonesia, Úc. Ở phía đông, gần Nam Mỹ, nước lạnh giàu dinh dưỡng từ dưới sâu trồi lên.

- **El Niño**: gió mậu dịch yếu đi, nước ấm tràn ngược về phía đông. Vùng mưa nhiều dịch chuyển theo, gây mưa lớn ở Peru, Ecuador nhưng khô hạn ở Đông Nam Á, Úc.
- **La Niña**: gió mậu dịch mạnh lên, nước ở phía đông lạnh hơn bình thường, còn vùng tây Thái Bình Dương ấm hơn và mưa nhiều hơn.

Hai pha này luân phiên không đều đặn, mỗi đợt thường kéo dài 9–12 tháng, đôi khi lâu hơn, cách nhau khoảng 2–7 năm. Các nhà khoa học gọi chung là **ENSO** (El Niño – Dao động Nam).

## Ảnh hưởng tới Việt Nam

Ảnh hưởng không giống nhau ở mọi nơi và mọi lần, nhưng xu hướng chung là:

**Khi có El Niño:**
- Nhiệt độ thường cao hơn trung bình, nắng nóng gay gắt.
- Lượng mưa ở nhiều vùng thiếu hụt, dễ gây hạn hán, xâm nhập mặn ở Nam Bộ, Tây Nguyên.
- Số cơn bão ở Biển Đông có xu hướng ít hơn.

**Khi có La Niña:**
- Mưa nhiều hơn, dễ gây lũ lụt, nhất là ở miền Trung.
- Bão và áp thấp nhiệt đới hoạt động trên Biển Đông có thể nhiều hơn.
- Mùa đông ở miền Bắc có thể rét hơn.

## Ảnh hưởng toàn cầu

El Niño mạnh thường làm nhiệt độ trung bình toàn cầu tăng thêm. Năm 2016 và 2023–2024, khi có El Niño mạnh kết hợp với xu hướng nóng lên toàn cầu, thế giới liên tục lập kỷ lục nhiệt độ.

## Dự báo trước để chủ động

Ngày nay, nhờ hệ thống phao đo nhiệt độ biển và vệ tinh, các cơ quan khí tượng có thể dự báo El Niño, La Niña trước nhiều tháng. Điều này giúp nông dân chủ động lịch thời vụ, trữ nước ngọt, chọn giống cây trồng phù hợp.
'''),
dict(c='trai-dat', t='Dãy Himalaya vẫn đang cao lên mỗi năm', img='Himalayas Mount Everest',
d='Himalaya được tạo ra từ cú va chạm giữa mảng Ấn Độ và mảng Á – Âu. Trên đỉnh Everest có cả hóa thạch sinh vật biển.',
tags=['himalaya', 'everest', 'kiến tạo mảng'], src=[E('Himalayas'), E('Mount_Everest'), E('Indian_Plate')],
b='''
Đỉnh Everest cao **8.849 mét**, nóc nhà của thế giới. Nhưng ít ai biết rằng đá ở gần đỉnh Everest chứa hóa thạch của những sinh vật từng sống dưới đáy biển. Làm sao đáy biển lại lên tới độ cao gần 9 km?

## Cuộc hành trình của tiểu lục địa Ấn Độ

Khoảng 200 triệu năm trước, Ấn Độ là một phần của siêu lục địa Gondwana ở Nam bán cầu, cùng với châu Phi, Nam Cực, Úc. Khi Gondwana tách ra, mảng Ấn Độ bắt đầu di chuyển về phía bắc với tốc độ rất nhanh theo tiêu chuẩn địa chất, có thời điểm lên tới khoảng 15–20 cm mỗi năm.

Giữa Ấn Độ và lục địa châu Á khi đó là **đại dương Tethys**.

## Cú va chạm khổng lồ

Khoảng **50 triệu năm trước**, mảng Ấn Độ va vào mảng Á – Âu. Vì cả hai đều là lục địa, có đá nhẹ, không mảng nào dễ dàng chìm xuống dưới mảng kia. Thay vào đó, vỏ Trái Đất bị ép, uốn nếp, xô lên cao như hai chiếc xe đâm nhau khiến mui xe nhăn lại.

Trầm tích đáy đại dương Tethys bị đẩy lên, trở thành đá trên các đỉnh núi. Đó là lý do người ta tìm thấy hóa thạch sinh vật biển như **huệ biển, tay cuộn** trong lớp đá vôi gần đỉnh Everest.

## Vẫn đang cao lên

Mảng Ấn Độ đến nay vẫn tiếp tục đẩy về phía bắc khoảng 4–5 cm mỗi năm. Dãy Himalaya vì vậy vẫn đang được nâng lên, ở một số nơi khoảng vài milimet mỗi năm. Tuy nhiên, quá trình xói mòn do băng, sông suối cũng liên tục bào mòn núi, và các trận động đất lớn có thể làm thay đổi độ cao cục bộ.

Một nghiên cứu năm 2024 còn cho rằng dòng sông Arun ở gần đó đã bào mòn một lượng lớn đất đá, khiến vỏ Trái Đất "bật" lên nhẹ, góp phần làm Everest cao thêm khoảng 15–50 m trong 89.000 năm qua.

## Động đất – mặt trái của núi cao

Sự va chạm liên tục giữa hai mảng cũng khiến khu vực Himalaya thường xuyên có động đất mạnh. Trận động đất 7,8 độ ở Nepal năm 2015 đã cướp đi gần 9.000 sinh mạng và gây lở tuyết trên Everest.

## "Tháp nước của châu Á"

Himalaya và cao nguyên Tây Tạng có lượng băng tuyết khổng lồ, là nguồn nước của nhiều con sông lớn: sông Hằng, sông Ấn, Brahmaputra, Dương Tử, Mê Kông. Gần hai tỷ người phụ thuộc vào nguồn nước từ khu vực này. Băng tan do biến đổi khí hậu đang đặt ra nhiều lo ngại cho tương lai.
'''),
dict(c='trai-dat', t='Vì sao có thủy triều lên xuống mỗi ngày?', img='tide low high harbor',
d='Thủy triều chủ yếu do lực hấp dẫn của Mặt Trăng kéo nước đại dương, tạo ra hai "chỗ phình" ở hai phía đối diện của Trái Đất.',
tags=['thủy triều', 'mặt trăng', 'đại dương'], src=[E('Tide'), ('NOAA – What causes tides?', 'https://oceanservice.noaa.gov/facts/tides.html')],
b='''
Ở các bãi biển như Sầm Sơn, Vũng Tàu hay ở các cửa sông miền Tây, người dân biết rõ giờ nước lên, nước ròng. Ngư dân đi biển, người nuôi tôm, người làm muối đều phải theo lịch thủy triều. Vậy điều gì khiến cả đại dương "thở" lên xuống đều đặn như vậy?

## Mặt Trăng kéo nước

Lực hấp dẫn của Mặt Trăng tác dụng lên mọi vật trên Trái Đất, nhưng không đều nhau:

- Phần đại dương **hướng về phía Mặt Trăng** ở gần hơn, bị kéo mạnh hơn, nên nước phình lên về phía Mặt Trăng.
- Phần đại dương **ở phía đối diện** ở xa hơn, bị kéo yếu hơn so với tâm Trái Đất. Nói cách khác, Trái Đất bị kéo "ra khỏi" lớp nước ở phía bên kia, tạo ra chỗ phình thứ hai.

Như vậy, Trái Đất có **hai chỗ phình nước** ở hai phía đối diện. Khi Trái Đất tự quay, mỗi điểm trên bờ biển lần lượt đi qua hai chỗ phình và hai chỗ trũng, nên nhiều nơi có hai lần triều lên và hai lần triều xuống mỗi ngày.

## Vì sao giờ triều thay đổi mỗi ngày?

Mặt Trăng cũng đang di chuyển trên quỹ đạo quanh Trái Đất. Vì vậy, một "ngày Mặt Trăng" dài khoảng **24 giờ 50 phút**. Đó là lý do giờ nước lên mỗi ngày đến muộn hơn khoảng 50 phút so với hôm trước.

## Triều cường và triều kém

Mặt Trời cũng tạo ra thủy triều, nhưng chỉ bằng khoảng một nửa so với Mặt Trăng vì ở quá xa.

- Vào ngày **trăng tròn và trăng mới** (khoảng rằm và mùng 1 âm lịch), Mặt Trời, Mặt Trăng và Trái Đất gần thẳng hàng, lực kéo cộng hưởng, tạo ra **triều cường** với mức nước lên rất cao và rút rất thấp.
- Vào ngày **trăng thượng huyền, hạ huyền**, hai lực kéo vuông góc nhau, tạo ra **triều kém**, chênh lệch nước thấp.

Ở TP. Hồ Chí Minh, các đợt triều cường vào giữa và cuối tháng âm lịch, nhất là những tháng cuối năm, thường gây ngập ở nhiều tuyến đường.

## Mỗi nơi một kiểu

Hình dạng bờ biển và đáy biển ảnh hưởng mạnh đến thủy triều. Vịnh Bắc Bộ có chế độ **nhật triều** điển hình, mỗi ngày chỉ một lần nước lên và một lần nước xuống. Vịnh Fundy ở Canada có chênh lệch thủy triều lớn nhất thế giới, có thể tới khoảng 16 mét.

## Năng lượng thủy triều

Dòng nước lên xuống mang năng lượng lớn và có thể dự báo trước chính xác. Một số nước như Pháp, Hàn Quốc đã xây nhà máy điện thủy triều để khai thác nguồn năng lượng sạch này.
'''),
dict(c='trai-dat', t='Rừng Amazon có thật là "lá phổi của Trái Đất"?', img='Amazon rainforest aerial',
d='Amazon là rừng mưa nhiệt đới lớn nhất thế giới, nhưng phần lớn oxy chúng ta thở đến từ sinh vật phù du dưới đại dương. Vai trò thật sự của Amazon còn quan trọng hơn thế.',
tags=['amazon', 'rừng mưa nhiệt đới', 'đa dạng sinh học'], src=[E('Amazon_rainforest'), E('Deforestation_of_the_Amazon_rainforest')],
b='''
Mỗi khi rừng Amazon cháy lớn, mạng xã hội lại lan truyền câu nói: "Amazon tạo ra 20% oxy của Trái Đất". Con số này thực ra không chính xác, nhưng Amazon vẫn vô cùng quan trọng với hành tinh.

## Khu rừng khổng lồ

Rừng Amazon trải rộng khoảng 5,5 triệu km² trên lãnh thổ chín quốc gia Nam Mỹ, phần lớn ở Brazil. Đây là rừng mưa nhiệt đới lớn nhất thế giới, chứa khoảng 390 tỷ cây thuộc khoảng 16.000 loài. Sông Amazon chảy qua đây là con sông có lưu lượng nước lớn nhất thế giới.

## Vì sao không phải "lá phổi"?

Đúng là cây xanh ở Amazon quang hợp và tạo ra rất nhiều oxy. Nhưng gần như toàn bộ lượng oxy đó cũng bị **tiêu thụ ngay trong rừng**: bởi cây (hô hấp vào ban đêm), động vật, và đặc biệt là vô số vi sinh vật phân hủy lá rụng, gỗ mục. Vì vậy, lượng oxy "ròng" mà Amazon đóng góp cho khí quyển gần như bằng không.

Ngoài ra, khí quyển chứa một lượng oxy khổng lồ, tích lũy qua hàng trăm triệu năm. Dù tất cả các khu rừng biến mất, ta vẫn không bị "ngạt thở" ngay. Phần lớn oxy được tạo ra hiện nay đến từ **sinh vật phù du** và tảo dưới đại dương.

## Vai trò thật sự của Amazon

**1. Kho chứa carbon khổng lồ.** Cây và đất rừng Amazon lưu giữ hàng trăm tỷ tấn CO₂. Khi rừng bị đốt hay chặt phá, lượng carbon này thoát vào khí quyển, làm trầm trọng thêm biến đổi khí hậu.

**2. "Máy bơm" nước.** Cây rừng hút nước từ đất và thoát hơi nước qua lá, tạo thành những "dòng sông bay" trong khí quyển, mang mưa đến nhiều vùng nông nghiệp của Nam Mỹ.

**3. Kho tàng đa dạng sinh học.** Amazon là nơi sinh sống của khoảng 10% số loài đã biết trên Trái Đất, và còn vô số loài chưa được khám phá.

**4. Nhà của con người.** Hàng trăm cộng đồng người bản địa sinh sống trong rừng Amazon, với kho tri thức về cây thuốc, sinh thái.

## Điểm tới hạn

Nạn phá rừng để chăn nuôi gia súc, trồng đậu tương, khai thác gỗ và khoáng sản đã khiến Amazon mất khoảng 17–20% diện tích rừng. Các nhà khoa học cảnh báo nếu mất thêm, một phần rừng có thể vượt qua **"điểm tới hạn"**, khô đi và biến thành thảo nguyên, không thể tự phục hồi. Một số khu vực ở đông nam Amazon đã có dấu hiệu thải ra nhiều carbon hơn hấp thụ.
'''),
dict(c='trai-dat', t='Vì sao miền Bắc có những ngày "nồm" ẩm ướt?', img='condensation wet floor humidity',
d='Nồm xảy ra khi không khí nóng ẩm từ biển tràn về gặp nền nhà, tường vẫn còn lạnh sau đợt rét, khiến hơi nước ngưng tụ thành nước đọng khắp nơi.',
tags=['nồm ẩm', 'thời tiết miền bắc', 'điểm sương'], src=[E('Dew_point'), E('Condensation'), E('Climate_of_Vietnam')],
b='''
Cuối đông, đầu xuân, người dân miền Bắc quen với cảnh nền nhà ướt sũng như vừa lau, tường "đổ mồ hôi", quần áo phơi mãi không khô, gương mờ hơi nước. Đó là hiện tượng **nồm**, một đặc sản thời tiết của vùng đồng bằng Bắc Bộ và Bắc Trung Bộ.

## Hai yếu tố gặp nhau

Nồm xảy ra khi có đủ hai điều kiện:

**1. Bề mặt vẫn còn lạnh.** Sau những đợt gió mùa đông bắc, nền nhà, tường gạch, đồ vật bị lạnh đi và giữ lạnh khá lâu.

**2. Không khí nóng ẩm tràn về.** Khi gió mùa đông bắc suy yếu, gió đông nam từ biển thổi vào, mang theo không khí ấm và rất ẩm, độ ẩm có thể lên tới 90–100%.

## Hiện tượng ngưng tụ

Mỗi khối không khí có một nhiệt độ gọi là **điểm sương**: nếu bị làm lạnh xuống dưới mức này, hơi nước trong không khí sẽ ngưng tụ thành giọt nước. Khi không khí ẩm gặp bề mặt có nhiệt độ thấp hơn điểm sương, hơi nước đọng lại thành nước trên bề mặt đó.

Giống như khi bạn lấy chai nước đá từ tủ lạnh ra, bên ngoài chai nhanh chóng đọng đầy giọt nước. Trong những ngày nồm, cả ngôi nhà giống như một "chai nước lạnh" khổng lồ.

## Vì sao miền Nam ít bị nồm?

Miền Nam không có mùa đông lạnh, nhiệt độ nền nhà và không khí luôn gần nhau, nên ít khi có hiện tượng nồm như miền Bắc.

## Nồm gây hại gì?

- Sàn nhà trơn trượt, dễ ngã, nhất là với người già và trẻ nhỏ.
- Nấm mốc phát triển trên tường, quần áo, đồ gỗ, có thể gây dị ứng, bệnh hô hấp.
- Đồ điện tử dễ bị ẩm, chập cháy.
- Thực phẩm khô dễ bị mốc.

## Mẹo chống nồm

1. **Đóng kín cửa** vào những ngày nồm, nhất là cửa hướng đông nam, để hạn chế không khí ẩm tràn vào. Nhiều người mở cửa cho "thoáng" lại làm nồm nặng thêm.
2. Dùng **máy hút ẩm**, hoặc chế độ "Dry" của điều hòa.
3. Lau nhà bằng khăn khô, có thể bật quạt để làm khô sàn.
4. Bảo quản thực phẩm khô, đồ điện tử trong hộp kín, có gói hút ẩm.
5. Khi thời tiết khô ráo trở lại, mới mở cửa để thông gió.

Nồm thường kết thúc khi có đợt không khí lạnh mới tràn về làm không khí khô đi, hoặc khi trời ấm lên đủ để nền nhà không còn lạnh hơn điểm sương.
'''),
]

write(items, '2026-11-30')
