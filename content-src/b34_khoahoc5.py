from mk import write, E, W

items = [
dict(c='khoa-hoc', t='Vì sao dầu và nước không bao giờ hòa vào nhau?', img='oil and water separation',
d='Lắc mạnh đến mấy, dầu và nước vẫn tách thành hai lớp. Bí mật nằm ở "tính cách" khác nhau của các phân tử: phân cực và không phân cực.',
tags=['hóa học', 'phân tử', 'đời sống'], src=[E('Hydrophobe'), E('Chemical_polarity'), E('Emulsion')],
b='''
Rót dầu ăn vào cốc nước, dầu nổi lên thành lớp vàng óng phía trên. Khuấy thật mạnh, những giọt dầu tạm thời phân tán, nhưng chỉ vài phút sau lại tách ra. Vì sao hai chất lỏng quen thuộc này "không đội trời chung"?

## Phân tử nước "có hai cực"

Một phân tử nước (H2O) gồm một nguyên tử oxy và hai nguyên tử hydro. Oxy hút điện tử mạnh hơn, nên đầu oxy hơi **mang điện âm**, còn hai đầu hydro hơi **mang điện dương**. Ta gọi nước là chất **phân cực**.

Nhờ vậy, các phân tử nước hút nhau rất chặt bằng **liên kết hydro**, giống những thỏi nam châm nhỏ bám lấy nhau.

## Phân tử dầu "trung tính"

Dầu ăn gồm những chuỗi dài carbon và hydro. Điện tích phân bố khá đều, nên dầu là chất **không phân cực**.

Khi trộn vào nước, phân tử dầu không có "tay" để nắm lấy phân tử nước. Các phân tử nước thích bám vào nhau hơn, nên chúng **đẩy dầu ra**, gom dầu lại thành giọt rồi thành một lớp riêng. Các nhà hóa học có câu: **"Chất giống nhau thì hòa tan nhau."**

## Vì sao dầu nổi trên mặt?

Dầu ăn **nhẹ hơn nước**: khối lượng riêng khoảng **0,9 g/ml** so với 1 g/ml của nước. Vì vậy lớp dầu luôn nằm phía trên. Đó cũng là lý do váng dầu loang trên mặt biển khi xảy ra sự cố tràn dầu.

## Làm thế nào để dầu và nước "làm lành"?

Cần một chất trung gian gọi là **chất nhũ hóa**. Phân tử của nó có một đầu **ưa nước** và một đầu **ưa dầu**, đứng giữa làm cầu nối.

- **Xà phòng và nước rửa bát:** đầu ưa dầu bám vào vết dầu mỡ, đầu ưa nước kéo cả cụm vào nước để rửa trôi.
- **Lòng đỏ trứng** chứa **lecithin**, giúp trộn dầu với giấm thành **sốt mayonnaise** mịn mượt không bị tách lớp.
- **Sữa** là hỗn hợp giọt chất béo phân tán trong nước nhờ protein làm chất nhũ hóa.

## Ứng dụng của sự "không hòa tan"

Tính chất kỵ nước của dầu và sáp cũng có ích: **lá sen** có lớp sáp giúp nước lăn thành giọt, lông vịt được phủ dầu để không bị ướt, và nhiều loại **áo mưa** được tráng chất chống thấm.

Mẹo nhỏ: khi chảo dầu nóng bị cháy, **tuyệt đối không dội nước**. Nước chìm xuống đáy dầu nóng, bốc hơi tức thì và hất dầu đang cháy văng ra khắp nơi. Hãy tắt bếp và đậy kín nắp chảo.
'''),

dict(c='khoa-hoc', t='Vì sao chạm vào tay nắm cửa đôi khi bị giật "tách" một cái?', img='static electricity balloon hair',
d='Những cú giật nhẹ vào mùa hanh khô là do tĩnh điện. Cơ thể ta tích điện khi cọ xát với thảm, quần áo rồi phóng điện khi chạm vào kim loại.',
tags=['tĩnh điện', 'điện', 'vật lý'], src=[E('Static_electricity'), E('Triboelectric_effect')],
b='''
Bạn bước ra khỏi xe ô tô, chạm tay vào cửa và bị giật "tách" một cái. Hoặc khi cởi áo len, bạn nghe lách tách và thấy tóc dựng đứng. Đó là **tĩnh điện**, hiện tượng đã được người Hy Lạp cổ đại ghi nhận từ hơn 2.500 năm trước.

## Cọ xát làm "chuyển" điện tử

Mọi vật đều được tạo từ nguyên tử, gồm hạt nhân mang điện dương và các **electron** mang điện âm. Bình thường, điện tích dương và âm cân bằng nhau.

Khi hai vật **cọ xát** vào nhau, electron có thể nhảy từ vật này sang vật kia. Vật nhận thêm electron trở nên **mang điện âm**, vật mất electron **mang điện dương**. Hiện tượng này gọi là **hiệu ứng ma sát điện**.

Ví dụ, khi bạn đi dép cao su trên thảm len hoặc trượt người trên ghế nỉ, cơ thể bạn có thể tích tới **hàng nghìn vôn**.

## Cú giật xảy ra thế nào?

Điện tích tích tụ trên cơ thể không có đường thoát vì giày dép và không khí khô cách điện tốt. Khi tay tiến lại gần vật dẫn điện như **tay nắm cửa kim loại**, điện tích tìm được lối thoát và **phóng qua khe không khí** thành một tia lửa nhỏ.

Dù điện áp cao, lượng điện tích rất nhỏ và thời gian phóng cực ngắn, nên cú giật **không nguy hiểm** với người khỏe mạnh.

## Vì sao mùa khô hay bị hơn?

Hơi nước trong không khí giúp điện tích **rò rỉ** dần khỏi cơ thể. Vào mùa đông hanh khô ở miền Bắc hay trong phòng máy lạnh, không khí khô khiến điện tích tích tụ nhiều hơn.

## Cách hạn chế bị giật

- **Chạm vào kim loại bằng chìa khóa** hoặc đồng xu trước, để tia lửa phóng qua vật kim loại thay vì đầu ngón tay.
- Khi xuống xe, **giữ tay vào khung kim loại** của cửa trong lúc đặt chân xuống đất.
- Dùng **máy tạo độ ẩm** trong phòng.
- Thoa kem dưỡng ẩm cho da.
- Ưu tiên quần áo **cotton** thay vì len, sợi tổng hợp.

## Tĩnh điện cũng có ích

Tĩnh điện được dùng trong **máy photocopy, máy in laser** để hút mực bột lên giấy, trong **sơn tĩnh điện** giúp lớp sơn bám đều, và trong **bộ lọc bụi** ở ống khói nhà máy.

Tuy nhiên, tĩnh điện có thể gây cháy nổ ở **cây xăng**. Vì vậy, không nên quay lại xe khi đang bơm xăng, và nếu cần chạm vào vòi bơm, hãy chạm tay vào phần kim loại của xe trước.
'''),

dict(c='khoa-hoc', t='Độ C, độ F và độ K: ba thang nhiệt độ khác nhau thế nào?', img='thermometer Celsius Fahrenheit',
d='Người Việt quen dùng độ C, người Mỹ dùng độ F, còn các nhà khoa học dùng độ K. Mỗi thang đo ra đời với câu chuyện riêng.',
tags=['nhiệt độ', 'đơn vị đo', 'vật lý'], src=[E('Celsius'), E('Fahrenheit'), E('Kelvin')],
b='''
Dự báo thời tiết ở Việt Nam nói "Hà Nội 30 độ", trong khi bản tin Mỹ lại báo "86 độ" cho cùng mức nóng ấy. Còn các nhà khoa học nói về vũ trụ với nhiệt độ "2,7 K". Đó là ba thang nhiệt độ phổ biến nhất thế giới.

## Độ Fahrenheit (°F) – ra đời sớm nhất

Năm **1724**, nhà vật lý người Đức **Daniel Gabriel Fahrenheit**, người chế tạo nhiệt kế thủy ngân chính xác đầu tiên, đề xuất thang đo của mình.

- Ông lấy **0°F** là nhiệt độ của hỗn hợp nước đá, muối amoni và nước, nhiệt độ thấp nhất ông tạo được trong phòng thí nghiệm.
- Theo thang này, nước đóng băng ở **32°F** và sôi ở **212°F**.
- Nhiệt độ cơ thể người vào khoảng **98,6°F**.

Ngày nay, **Mỹ** là quốc gia lớn duy nhất vẫn dùng độ F trong đời sống hằng ngày.

## Độ Celsius (°C) – thang đo của thế giới

Năm **1742**, nhà thiên văn Thụy Điển **Anders Celsius** đề xuất thang đo chia khoảng giữa điểm đóng băng và điểm sôi của nước thành **100 phần**.

Điều bất ngờ: thang đo ban đầu của Celsius **ngược** với ngày nay. Ông đặt nước sôi là **0 độ** và nước đóng băng là **100 độ**. Sau khi ông mất, các nhà khoa học, trong đó có **Carl Linnaeus**, đã đảo ngược lại thành thang đo quen thuộc.

Thang Celsius dễ dùng và gắn với hệ mét, nên được hầu hết các nước áp dụng, kể cả Việt Nam.

## Độ Kelvin (K) – thang đo của khoa học

Năm **1848**, nhà vật lý người Anh **William Thomson**, sau này là **Lord Kelvin**, đề xuất thang đo tuyệt đối.

- **0 K** là **độ không tuyệt đối**, khoảng **-273,15°C**, nhiệt độ thấp nhất về lý thuyết, khi các hạt gần như ngừng chuyển động hoàn toàn.
- Mỗi bậc 1 K bằng đúng 1°C, nên nước đóng băng ở **273,15 K** và sôi ở **373,15 K**.
- Thang Kelvin **không có số âm**, rất tiện cho tính toán khoa học.

Lưu ý, ta viết "**300 K**", không viết "300 độ K".

## Công thức chuyển đổi

- **°F = °C × 1,8 + 32**
- **°C = (°F − 32) ÷ 1,8**
- **K = °C + 273,15**

Mẹo nhẩm nhanh từ °C sang °F: nhân đôi rồi cộng 30. Ví dụ 20°C ≈ 70°F (đúng là 68°F).

## Một điểm trùng hợp thú vị

Có một nhiệt độ mà hai thang Celsius và Fahrenheit **cho cùng một số**: **-40 độ**. Tức là -40°C = -40°F. Đó là cái lạnh khắc nghiệt của mùa đông Siberia.
'''),

dict(c='khoa-hoc', t='Nếu không có ma sát, thế giới sẽ ra sao?', img='friction tire road',
d='Ma sát khiến xe hao xăng và máy móc mòn hỏng. Nhưng nếu ma sát biến mất, ta không thể đi bộ, cầm nắm hay thậm chí buộc dây giày.',
tags=['ma sát', 'vật lý', 'lực'], src=[E('Friction'), E('Leonardo_da_Vinci')],
b='''
Ma sát thường bị coi là "kẻ phá hoại": nó làm mòn lốp xe, đế giày, khiến máy móc nóng lên và tốn năng lượng. Nhưng hãy tưởng tượng một ngày ma sát biến mất, bạn sẽ thấy nó quan trọng đến mức nào.

## Ma sát là gì?

Ma sát là **lực cản** xuất hiện khi hai bề mặt tiếp xúc và trượt hoặc có xu hướng trượt lên nhau.

Nhìn bằng mắt thường, một mặt bàn có vẻ phẳng lì. Nhưng dưới kính hiển vi, bề mặt nào cũng gồ ghề với vô số **"đồi núi" li ti**. Khi hai bề mặt áp vào nhau, những chỗ nhô ra va vào nhau, thậm chí dính vào nhau ở cấp độ phân tử.

## Các loại ma sát

- **Ma sát nghỉ:** giữ vật đứng yên khi bị đẩy nhẹ, như chiếc tủ nặng không nhúc nhích khi bạn mới đẩy.
- **Ma sát trượt:** khi vật đã trượt trên bề mặt. Nó thường **nhỏ hơn** ma sát nghỉ, đó là lý do đẩy tủ lúc đầu khó, sau thì dễ hơn.
- **Ma sát lăn:** nhỏ hơn nhiều so với ma sát trượt. Đó là lý do bánh xe là một trong những phát minh vĩ đại nhất.

**Leonardo da Vinci** là một trong những người đầu tiên nghiên cứu ma sát một cách khoa học từ cuối thế kỷ 15, nhưng ghi chép của ông bị lãng quên hàng trăm năm.

## Một thế giới không ma sát

- **Không thể đi bộ:** mỗi bước chân, ta đẩy mặt đất về phía sau nhờ ma sát. Không có nó, ta trượt tại chỗ như đi trên băng phủ dầu.
- **Không cầm được đồ vật:** cốc nước, cây bút sẽ tuột khỏi tay.
- **Ô tô không chạy và không phanh được:** bánh xe quay tít nhưng không bám đường.
- **Nút thắt bung ra**, ốc vít tự tuột, quần áo dệt sẽ rã thành sợi.
- Một vật đã chuyển động sẽ **trượt mãi**, không bao giờ dừng.

## Khi ta muốn tăng hay giảm ma sát

**Tăng ma sát:**
- Rãnh trên **lốp xe** và đế giày.
- Rắc **cát** lên đường đóng băng.
- Vận động viên thể dục xoa **bột magie** vào tay.

**Giảm ma sát:**
- Tra **dầu nhớt** cho động cơ.
- Dùng **ổ bi** trong bánh xe, quạt điện.
- Phủ chất chống dính **Teflon** cho chảo.

## Ma sát tạo ra nhiệt

Xoa hai bàn tay vào nhau, bạn thấy ấm lên. Người nguyên thủy đã tận dụng điều này để **tạo lửa** bằng cách cọ xát gỗ. Que diêm cũng hoạt động nhờ ma sát với vỏ hộp.

Khi tàu vũ trụ trở về Trái Đất, ma sát và nén ép không khí khiến lớp vỏ nóng tới hàng nghìn độ, cần tấm chắn nhiệt đặc biệt để bảo vệ phi hành gia.
'''),

dict(c='khoa-hoc', t='Vì sao thức ăn bị ôi thiu và tủ lạnh giữ được bao lâu?', img='food spoilage mold bread',
d='Thức ăn hỏng chủ yếu do vi khuẩn, nấm mốc và phản ứng oxy hóa. Tủ lạnh làm chậm chúng lại, nhưng không ngăn chặn được hoàn toàn.',
tags=['an toàn thực phẩm', 'vi khuẩn', 'tủ lạnh'], src=[E('Food_spoilage'), E('Danger_zone_(food_safety)')],
b='''
Nồi canh để qua đêm giữa mùa hè có mùi chua, ổ bánh mì sau vài ngày lốm đốm mốc xanh. Thức ăn hỏng không phải chuyện ngẫu nhiên, mà là kết quả của những "vị khách không mời" và các phản ứng hóa học.

## Ba thủ phạm chính

**1. Vi khuẩn**
Vi khuẩn có mặt khắp nơi: trong không khí, trên tay, trên bề mặt thớt. Trong điều kiện thuận lợi, một số loài có thể **nhân đôi sau khoảng 20 phút**. Từ một con vi khuẩn, sau 7 giờ có thể thành **hơn hai triệu** con.

Chúng phân hủy thức ăn, tạo ra mùi chua, mùi thối, nhớt. Nguy hiểm hơn, một số loài như **Salmonella, E. coli, Staphylococcus** gây ngộ độc thực phẩm mà **không làm thay đổi mùi vị** rõ rệt.

**2. Nấm mốc và nấm men**
Nấm mốc mọc thành những đốm xanh, trắng, đen trên bánh mì, trái cây, cơm. Phần ta nhìn thấy chỉ là "hoa", còn **sợi nấm** đã lan sâu vào bên trong. Một số loại nấm mốc tạo ra **độc tố**, như aflatoxin trong lạc, ngô bị mốc, có thể gây ung thư gan.

**3. Oxy hóa và enzyme**
Táo cắt ra chuyển nâu, dầu mỡ để lâu có mùi khét, là do phản ứng với **oxy** và các enzyme có sẵn trong thực phẩm.

## "Vùng nguy hiểm" 5–60°C

Vi khuẩn phát triển mạnh nhất trong khoảng **5°C đến 60°C**. Với khí hậu nóng ẩm ở Việt Nam, thức ăn chín để ở nhiệt độ phòng **không nên quá 2 giờ**.

## Tủ lạnh hoạt động thế nào?

Tủ lạnh không giết vi khuẩn mà chỉ **làm chậm** chúng.

- **Ngăn mát (0–5°C):** đồ ăn chín nên dùng trong khoảng **3–4 ngày**. Thịt cá sống chỉ nên để 1–2 ngày.
- **Ngăn đá (-18°C trở xuống):** vi khuẩn gần như "ngủ đông". Thực phẩm giữ được hàng tháng, nhưng chất lượng giảm dần. Khi rã đông, vi khuẩn lại hoạt động trở lại.

## Mẹo giữ thực phẩm an toàn

- Để thức ăn **nguội bớt** rồi cho vào tủ lạnh, nhưng đừng để quá 2 giờ ở ngoài.
- **Đậy kín** và tách riêng đồ sống, đồ chín.
- **Không nhồi nhét** tủ lạnh quá đầy để hơi lạnh lưu thông.
- **Rã đông trong ngăn mát**, không rã đông ở nhiệt độ phòng.
- **Đun sôi kỹ** đồ ăn để qua đêm trước khi ăn.
- Bánh mì, cơm, lạc đã mốc thì **bỏ đi**, đừng chỉ cắt bỏ phần mốc.

Câu "nghi ngờ thì bỏ đi" là nguyên tắc an toàn nhất trong bếp.
'''),

dict(c='khoa-hoc', t='Độ pH là gì? Vì sao chanh chua còn xà phòng lại nhờn?', img='pH scale indicator',
d='Thang pH từ 0 đến 14 cho biết một chất có tính axit hay bazơ. Nó quan trọng từ cốc nước chanh, dạ dày ta cho tới đất trồng và đại dương.',
tags=['pH', 'axit', 'bazơ', 'hóa học'], src=[E('PH'), E('Søren_Peder_Lauritz_Sørensen')],
b='''
Trên nhãn dầu gội có ghi "pH cân bằng", người trồng cây hay nói "đất chua", còn bác sĩ cảnh báo về "trào ngược axit". Tất cả đều liên quan đến một khái niệm hóa học: **độ pH**.

## pH đo cái gì?

pH cho biết nồng độ của **ion hydro (H⁺)** trong một dung dịch.

- Nhiều ion H⁺ → dung dịch có **tính axit**.
- Ít ion H⁺ (và nhiều ion OH⁻) → dung dịch có **tính bazơ** (kiềm).

Thang pH chạy từ **0 đến 14**:

- **pH < 7:** axit. Càng nhỏ càng chua mạnh.
- **pH = 7:** trung tính, như nước tinh khiết.
- **pH > 7:** bazơ. Càng lớn tính kiềm càng mạnh.

Thang pH là **thang logarit**: mỗi bậc chênh nhau **10 lần**. Dung dịch pH 3 có tính axit mạnh gấp 10 lần pH 4 và gấp 100 lần pH 5.

## Ai nghĩ ra thang pH?

Năm **1909**, nhà hóa học Đan Mạch **Søren Sørensen**, làm việc tại phòng thí nghiệm của hãng bia **Carlsberg**, đề xuất thang pH để kiểm soát chất lượng quá trình lên men bia.

## pH quanh ta

- **Axit dạ dày:** pH khoảng 1,5–3,5, đủ mạnh để tiêu hóa thức ăn và diệt vi khuẩn.
- **Nước chanh:** khoảng 2.
- **Giấm:** khoảng 2,5–3.
- **Cà phê:** khoảng 5.
- **Máu người:** khoảng 7,35–7,45, được cơ thể giữ rất ổn định.
- **Nước biển:** khoảng 8,1.
- **Baking soda:** khoảng 8–9.
- **Xà phòng:** khoảng 9–10.
- **Nước tẩy Javel:** khoảng 11–13.

## Vị chua và cảm giác nhờn

- **Axit** có vị **chua**: chanh, giấm, me, sữa chua.
- **Bazơ** thường có vị **đắng** và cảm giác **trơn nhờn** khi chạm vào, vì chúng phản ứng với chất béo trên da tạo ra một lớp giống xà phòng.

Tuyệt đối không nếm hay chạm vào hóa chất lạ để thử!

## Thí nghiệm với bắp cải tím

Bạn có thể tự làm **chất chỉ thị pH** tại nhà: luộc bắp cải tím lấy nước màu tím. Nhỏ vào giấm, nước chuyển **đỏ hồng**; nhỏ vào nước xà phòng hay baking soda, nó chuyển **xanh lá** hoặc **vàng**. Đó là do sắc tố anthocyanin đổi màu theo pH.

Hoa cẩm tú cầu cũng đổi màu theo đất: đất chua cho hoa **xanh lam**, đất kiềm cho hoa **hồng**.

## Vì sao pH quan trọng?

Đại dương đang hấp thụ CO2 từ khí quyển và trở nên **axit hơn**. Từ thời tiền công nghiệp, pH trung bình của nước biển bề mặt đã giảm khoảng **0,1**, tương đương lượng axit tăng khoảng 30%. Điều này đe dọa san hô và các loài sinh vật có vỏ.
'''),

dict(c='khoa-hoc', t='Hiệu ứng Mpemba: nước nóng có đóng băng nhanh hơn nước lạnh?', img='ice cubes freezing',
d='Một học sinh Tanzania năm 1963 phát hiện kem làm từ sữa nóng đông nhanh hơn sữa nguội. Đến nay, các nhà khoa học vẫn tranh cãi về hiện tượng kỳ lạ này.',
tags=['hiệu ứng Mpemba', 'nước', 'vật lý'], src=[E('Mpemba_effect')],
b='''
Nghe có vẻ vô lý: nước nóng phải nguội xuống bằng nước lạnh trước rồi mới đóng băng, vậy sao lại có thể đông nhanh hơn? Thế nhưng, hiện tượng này đã được ghi nhận từ thời **Aristotle** và đến nay vẫn còn là một câu đố.

## Cậu học sinh tò mò

Năm **1963**, **Erasto Mpemba**, một học sinh trung học ở **Tanzania**, làm kem trong giờ học nấu ăn. Vì vội, cậu cho hỗn hợp sữa đường **còn nóng** vào ngăn đá, trong khi các bạn chờ nguội. Bất ngờ thay, phần kem của cậu đông trước.

Khi Mpemba hỏi thầy giáo vật lý, cậu bị chế giễu. Nhưng năm 1969, cậu cùng giáo sư **Denis Osborne** công bố kết quả thí nghiệm trên một tạp chí khoa học. Từ đó, hiện tượng được gọi là **hiệu ứng Mpemba**.

## Những người đi trước

- **Aristotle** (thế kỷ 4 TCN) viết rằng người ta làm nóng nước trước để nó đông nhanh hơn.
- **Francis Bacon** và **René Descartes** ở thế kỷ 17 cũng ghi nhận hiện tượng tương tự.

## Các giả thuyết giải thích

**1. Bay hơi:** nước nóng bay hơi nhiều hơn, nên **lượng nước còn lại ít hơn** và đông nhanh hơn.

**2. Khí hòa tan:** nước nóng chứa ít khí hòa tan hơn, có thể làm thay đổi điểm đóng băng.

**3. Đối lưu:** trong cốc nước nóng, dòng đối lưu mạnh giúp nhiệt thoát ra nhanh từ bề mặt.

**4. Lớp băng cách nhiệt:** nước lạnh có thể nhanh chóng tạo một lớp băng mỏng trên mặt, cản nhiệt thoát ra.

**5. Môi trường:** cốc nước nóng có thể làm tan lớp tuyết trong ngăn đá, tạo tiếp xúc tốt hơn với bề mặt lạnh.

**6. Siêu lạnh:** nước có thể bị **làm lạnh dưới 0°C mà chưa đóng băng**. Mức độ siêu lạnh có thể khác nhau giữa nước ban đầu nóng và lạnh.

## Khoa học nói gì?

Hiện tượng này **rất khó tái hiện ổn định**. Kết quả thay đổi tùy theo hình dạng cốc, loại tủ đông, cách đo "đóng băng" (lúc xuất hiện tinh thể đầu tiên hay khi đông cứng hoàn toàn).

Năm 2016, một nghiên cứu cẩn thận **không quan sát được** hiệu ứng Mpemba trong điều kiện kiểm soát chặt chẽ. Tuy nhiên, những năm gần đây, các nhà vật lý lại phát hiện các hiện tượng tương tự trong một số hệ khác như chất keo và hệ lượng tử.

Như vậy, câu trả lời trung thực là: **đôi khi có, đôi khi không**, và cơ chế vẫn đang được tranh luận. Câu chuyện của Mpemba là bài học đẹp: đừng ngại đặt câu hỏi, kể cả khi người khác cho rằng nó ngớ ngẩn.
'''),

dict(c='khoa-hoc', t='Thủy tinh là chất rắn hay chất lỏng chảy rất chậm?', img='glass window old church',
d='Có lời đồn kính cửa sổ nhà thờ cổ dày ở đáy vì thủy tinh chảy xuống qua hàng trăm năm. Sự thật là thủy tinh là một chất rắn đặc biệt: chất rắn vô định hình.',
tags=['thủy tinh', 'vật liệu', 'vật lý'], src=[E('Glass'), E('Amorphous_solid'), E('Glass_transition')],
b='''
Có một "sự thật thú vị" được lan truyền rộng rãi: thủy tinh thực ra là **chất lỏng chảy cực chậm**, bằng chứng là những ô kính cửa sổ ở nhà thờ châu Âu cổ thường **dày ở phía dưới hơn phía trên**. Nhưng đó là một **hiểu lầm**.

## Chất rắn không giống chất rắn

Phần lớn chất rắn như muối, kim loại, đá quý có cấu trúc **tinh thể**: các nguyên tử xếp thành mạng lưới đều đặn, lặp đi lặp lại như những viên gạch xếp thẳng hàng.

Thủy tinh thì khác. Các nguyên tử của nó sắp xếp **lộn xộn**, giống như chất lỏng bị "đóng băng" tức thời. Các nhà khoa học gọi thủy tinh là **chất rắn vô định hình**.

## Thủy tinh hình thành thế nào?

Thủy tinh thông thường được làm từ **cát (silica)**, sô-đa và đá vôi, nấu chảy ở khoảng **1.500°C**.

Khi làm nguội chất lỏng này đủ nhanh, các nguyên tử **không kịp** sắp xếp thành tinh thể. Độ nhớt tăng vọt, cho đến khi mọi chuyển động gần như dừng lại. Vật liệu trở nên cứng như chất rắn nhưng vẫn giữ cấu trúc hỗn loạn của chất lỏng. Quá trình này gọi là **chuyển pha thủy tinh**.

## Vậy kính nhà thờ cổ thì sao?

Lý do kính cửa sổ cổ dày không đều nằm ở **cách làm kính** thời đó. Thợ thủy tinh thời Trung Cổ dùng phương pháp **thổi và quay** tạo thành đĩa kính lớn. Kính tạo ra không thể đều độ dày. Khi lắp, thợ thường đặt cạnh dày xuống dưới cho chắc chắn.

Thực tế, người ta cũng tìm thấy những ô kính cổ có **phía dày nằm ở trên** hoặc ở bên cạnh.

Các nhà khoa học đã tính toán: ở nhiệt độ phòng, thủy tinh cần thời gian **dài hơn rất nhiều tuổi của vũ trụ** để chảy được một lượng nhìn thấy bằng mắt thường. Hàng nghìn năm tuổi của những đồ thủy tinh La Mã, Ai Cập cổ vẫn giữ nguyên hình dạng.

## Thủy tinh trong tự nhiên

- **Đá obsidian:** thủy tinh núi lửa đen bóng, hình thành khi dung nham nguội rất nhanh. Người tiền sử dùng nó làm dao vì rất sắc.
- **Fulgurite:** những ống thủy tinh hình thành khi **sét đánh** xuống cát.
- **Thủy tinh sa mạc Libya:** có thể tạo ra từ va chạm thiên thạch hàng triệu năm trước.

## Câu trả lời

Thủy tinh là **chất rắn**, chỉ là một chất rắn đặc biệt với cấu trúc nguyên tử giống chất lỏng. Nhờ cấu trúc này, ánh sáng đi qua thủy tinh mà không bị tán xạ bởi ranh giới giữa các tinh thể, khiến nó **trong suốt**.
'''),

dict(c='khoa-hoc', t='Ảo ảnh trên sa mạc và mặt đường nóng: nhìn thấy nước mà không có nước', img='mirage road heat',
d='Giữa trưa hè, đoạn đường nhựa phía xa như có vũng nước loang loáng, đến gần lại biến mất. Đó là ảo ảnh do ánh sáng bị bẻ cong khi đi qua các lớp không khí nóng lạnh khác nhau.',
tags=['ảo ảnh', 'ánh sáng', 'khúc xạ'], src=[E('Mirage'), E('Fata_Morgana_(mirage)')],
b='''
Lái xe trên đường cao tốc vào trưa hè, bạn thấy phía xa như có **vũng nước** loang loáng phản chiếu bầu trời và những chiếc xe. Nhưng khi tới gần, mặt đường lại khô ráo. Đây không phải ảo giác của mắt, mà là một hiện tượng quang học có thật: **ảo ảnh**.

## Ánh sáng bị bẻ cong

Ánh sáng truyền với tốc độ khác nhau trong không khí có **nhiệt độ khác nhau**. Không khí nóng loãng hơn, ánh sáng đi nhanh hơn một chút so với trong không khí lạnh.

Khi ánh sáng đi từ lớp không khí này sang lớp khác, nó bị **khúc xạ**, tức là đổi hướng. Nếu có nhiều lớp không khí với nhiệt độ thay đổi dần, tia sáng sẽ bị **uốn cong** dần dần.

## Ảo ảnh "dưới": vũng nước giả

Vào ngày nắng, mặt đường nhựa hay cát sa mạc **nóng lên rất mạnh**, làm nóng lớp không khí sát mặt đất. Lớp không khí phía trên mát hơn.

Ánh sáng từ **bầu trời** chiếu xiên xuống, khi gặp lớp không khí nóng sát mặt đất thì bị bẻ cong **ngược lên trên**, đi vào mắt ta. Não bộ luôn cho rằng ánh sáng đi thẳng, nên ta thấy hình ảnh bầu trời như nằm **trên mặt đất**, giống như phản chiếu từ một vũng nước.

Không khí nóng lại luôn chuyển động lăn tăn, khiến "vũng nước" trông **lung linh** như mặt nước gợn sóng. Đó là lý do người lữ hành trên sa mạc khát nước thường bị đánh lừa.

## Ảo ảnh "trên": thuyền bay lơ lửng

Ở vùng biển lạnh hoặc vùng cực, hiện tượng ngược lại xảy ra: không khí sát mặt nước **lạnh hơn** phía trên. Ánh sáng bị bẻ cong xuống dưới, khiến những vật ở xa như con tàu, hòn đảo trông như **lơ lửng trên không** hoặc cao hơn thực tế. Đôi khi ta còn thấy được những vật vốn **khuất dưới đường chân trời**.

## Fata Morgana – lâu đài trên biển

Khi có nhiều lớp không khí nóng lạnh xen kẽ, ảo ảnh trở nên phức tạp: hình ảnh bị kéo dài, chồng chất, đảo ngược liên tục, tạo nên những "tòa lâu đài" kỳ ảo trên mặt biển. Hiện tượng này được đặt tên là **Fata Morgana**, theo tên nàng tiên phù thủy Morgan le Fay trong truyền thuyết vua Arthur.

Nhiều nhà nghiên cứu cho rằng truyền thuyết về **"Người Hà Lan bay"**, con tàu ma lơ lửng trên biển, có thể bắt nguồn từ ảo ảnh Fata Morgana.

## Có thể chụp ảnh được

Vì ảo ảnh là hiện tượng quang học thật, **máy ảnh** cũng ghi lại được, khác hẳn với ảo giác chỉ có trong đầu. Lần tới khi thấy "vũng nước" trên đường nhựa nóng, bạn đã biết đó thực ra là hình ảnh của bầu trời.
'''),
]

write(items, '2026-12-09')
