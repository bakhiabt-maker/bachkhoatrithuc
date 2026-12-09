from mk import write, E, W

items = [
dict(c='khoa-hoc', t='Nồi áp suất nấu chín thức ăn nhanh hơn bằng cách nào?', img='pressure cooker',
d='Trong nồi áp suất, nước sôi ở khoảng 120°C thay vì 100°C. Chỉ thêm 20 độ nhưng thời gian ninh hầm có thể rút ngắn còn một phần ba.',
tags=['nồi áp suất', 'nhiệt độ sôi', 'vật lý'], src=[E('Pressure_cooking'), E('Denis_Papin'), E('Boiling_point')],
b='''
Món chân giò hầm, sườn ninh hay đậu đỏ thường mất hàng giờ trên bếp. Với nồi áp suất, chỉ khoảng **20–40 phút**. Bí quyết nằm ở mối quan hệ giữa **áp suất** và **nhiệt độ sôi** của nước.

## Nhiệt độ sôi không cố định

Ta thường học "nước sôi ở 100°C". Điều đó chỉ đúng ở **áp suất khí quyển tiêu chuẩn**, tức ở mực nước biển.

Nước sôi khi các phân tử có đủ năng lượng để thoát ra thành hơi, thắng được áp suất của không khí đè lên mặt nước.

- **Áp suất thấp hơn** → nước sôi ở **nhiệt độ thấp hơn**. Trên đỉnh Everest, nước sôi ở khoảng **70°C**, nên rất khó nấu chín thức ăn.
- **Áp suất cao hơn** → nước sôi ở **nhiệt độ cao hơn**.

## Bên trong nồi áp suất

Nồi áp suất có **nắp đậy kín** với gioăng cao su. Khi đun, hơi nước không thoát ra được, tích tụ lại và làm **áp suất tăng** lên khoảng **gấp đôi** áp suất khí quyển.

Ở áp suất này, nước chỉ sôi khi đạt khoảng **120°C**. Thức ăn được nấu trong nước và hơi nước nóng hơn hẳn bình thường.

## Chỉ 20 độ mà nhanh vậy sao?

Tốc độ các phản ứng hóa học trong quá trình nấu (làm mềm thớ thịt, phân hủy chất xơ, hồ hóa tinh bột) tăng rất nhanh theo nhiệt độ. Theo một quy tắc gần đúng trong hóa học, cứ tăng khoảng **10°C**, tốc độ nhiều phản ứng có thể tăng gần **gấp đôi**.

Vì vậy, nấu ở 120°C có thể giúp rút ngắn thời gian còn khoảng **một phần ba đến một phần tư**. Ngoài ra, hơi nước áp suất cao còn thấm vào thức ăn tốt hơn.

## Người phát minh

Năm **1679**, nhà vật lý Pháp **Denis Papin** chế tạo **"máy hấp xương"**, có thể nấu xương mềm đến mức ăn được. Ông cũng phát minh ra **van an toàn** để ngăn nồi phát nổ. Thiết bị của ông còn góp phần truyền cảm hứng cho việc phát triển **máy hơi nước** sau này.

## An toàn khi dùng nồi áp suất

- **Không đổ quá 2/3** nồi, với đậu và thực phẩm nở nhiều thì không quá 1/2.
- Kiểm tra **van xả và gioăng cao su** trước mỗi lần dùng.
- **Không mở nắp** khi nồi còn áp suất. Chờ xả hết hơi hoặc để nguội tự nhiên.
- Không dùng nồi bị móp méo, van bị tắc.

## Ứng dụng khác

Nguyên lý tương tự được dùng trong **nồi hấp tiệt trùng** ở bệnh viện, phòng thí nghiệm (khoảng 121°C), giúp tiêu diệt cả những bào tử vi khuẩn chịu nhiệt mà nước sôi thông thường không diệt được. Ngành đồ hộp cũng dùng nhiệt độ cao dưới áp suất để tiệt trùng thực phẩm.
'''),

dict(c='khoa-hoc', t='Hiệu ứng Leidenfrost: vì sao giọt nước "nhảy múa" trên chảo nóng?', img='Leidenfrost effect water droplet',
d='Nhỏ nước lên chảo vừa ấm, nó sôi xèo xèo và bay hơi ngay. Nhưng trên chảo thật nóng, giọt nước lại lăn tròn và tồn tại lâu hơn nhiều. Lý do là một lớp hơi mỏng làm "đệm".',
tags=['hiệu ứng Leidenfrost', 'nhiệt', 'vật lý'], src=[E('Leidenfrost_effect')],
b='''
Một mẹo của đầu bếp để kiểm tra chảo đã đủ nóng chưa: nhỏ vài giọt nước lên chảo. Nếu giọt nước **lăn tròn, nhảy nhót** như hạt thủy ngân thay vì sôi xèo xèo, chảo đã đủ nóng. Hiện tượng này gọi là **hiệu ứng Leidenfrost**.

## Nghịch lý nóng hơn mà lâu bay hơi hơn

Hãy tưởng tượng thí nghiệm sau:

- Chảo ở khoảng **100–150°C**: giọt nước sôi bùng lên và **bay hơi trong tích tắc**.
- Chảo ở khoảng **200°C trở lên**: giọt nước tách thành những giọt tròn, **lướt đi** trên mặt chảo và có thể tồn tại **hàng chục giây** đến hơn một phút.

Chảo nóng hơn mà nước lại bay hơi chậm hơn. Nghe có vẻ vô lý!

## Lớp đệm hơi nước

Khi giọt nước chạm vào bề mặt **rất nóng**, phần đáy của giọt nước bốc hơi **ngay lập tức**, tạo thành một **lớp hơi nước mỏng**, chỉ dày khoảng **0,1 mm**.

Lớp hơi này:

1. **Nâng** giọt nước lên, không cho nó chạm trực tiếp vào chảo. Giọt nước "bay" trên đệm hơi giống chiếc tàu đệm khí.
2. **Cách nhiệt**: hơi nước dẫn nhiệt kém hơn nhiều so với tiếp xúc trực tiếp với kim loại. Nhiệt từ chảo truyền vào giọt nước chậm hơn, nên nó bay hơi chậm hơn.
3. Không còn ma sát, giọt nước **trượt đi** mọi hướng.

Nhiệt độ mà hiện tượng này bắt đầu xảy ra gọi là **điểm Leidenfrost**, với nước trên kim loại thường vào khoảng **190–200°C**, tùy bề mặt.

## Người phát hiện

Hiện tượng được bác sĩ người Đức **Johann Gottlob Leidenfrost** mô tả chi tiết năm **1756**, dù trước đó đã có người quan sát được.

## Những màn trình diễn táo bạo

Hiệu ứng Leidenfrost là lý do một số người có thể làm những trò mạo hiểm như:

- Nhúng nhanh **ngón tay ướt** vào chì nóng chảy.
- Đổ **nitơ lỏng** (-196°C) lên tay mà không bị bỏng lạnh ngay, vì da ấm làm nitơ bốc hơi tạo thành lớp đệm.

**Tuyệt đối không thử** những trò này. Chỉ cần sai sót một chút về thời gian hay điều kiện, hậu quả có thể là bỏng nặng.

## Ứng dụng thực tế

- **Đầu bếp** dùng nó để kiểm tra nhiệt độ chảo trước khi xào, áp chảo, giúp thức ăn ít dính hơn.
- Trong công nghiệp, hiệu ứng này lại là **rắc rối**: khi làm nguội kim loại nóng hoặc lò phản ứng bằng nước, lớp hơi cách nhiệt làm quá trình làm mát kém hiệu quả.
- Các nhà khoa học đang nghiên cứu những bề mặt có **rãnh đặc biệt** để điều khiển giọt nước chạy theo hướng mong muốn, ứng dụng trong làm mát thiết bị điện tử.
'''),

dict(c='khoa-hoc', t='Vì sao kim loại dẫn điện tốt còn nhựa thì không?', img='copper wire electrical cable',
d='Trong kim loại có một "biển electron" tự do di chuyển, sẵn sàng tạo thành dòng điện. Nhựa, gỗ, cao su giữ electron rất chặt nên gần như không dẫn điện.',
tags=['dẫn điện', 'electron', 'vật lý'], src=[E('Electrical_conductor'), E('Metallic_bonding'), E('Insulator_(electricity)')],
b='''
Dây điện trong nhà luôn có **lõi đồng** bên trong và **vỏ nhựa** bên ngoài. Đồng dẫn điện, nhựa cách điện. Sự khác biệt này bắt nguồn từ cách các electron "sống" trong mỗi vật liệu.

## Dòng điện là gì?

**Dòng điện** là dòng chuyển động có hướng của các **hạt mang điện**. Trong dây kim loại, đó là các **electron**.

Để có dòng điện, vật liệu phải có những electron **tự do di chuyển** được.

## Kim loại: một "biển electron"

Nguyên tử kim loại như đồng, nhôm, bạc có những electron ở lớp ngoài cùng **liên kết rất lỏng lẻo** với hạt nhân.

Khi các nguyên tử kim loại kết hợp lại với nhau, những electron này **rời khỏi** nguyên tử của mình và di chuyển tự do khắp khối kim loại. Các nhà khoa học hình dung đó như một **"biển electron"** bao quanh các ion kim loại mang điện dương.

Khi nối hai đầu dây kim loại với pin, các electron tự do đồng loạt **trôi về một hướng**, tạo thành dòng điện.

Thú vị là bản thân mỗi electron trôi đi rất chậm, chỉ **vài phần mười milimét mỗi giây**. Nhưng "tín hiệu" điện lan truyền gần với tốc độ ánh sáng, nên đèn sáng ngay khi bật công tắc, giống như nước chảy ra khỏi vòi ngay lập tức khi ống đã đầy nước.

## Chất cách điện: electron bị "khóa chặt"

Trong **nhựa, cao su, thủy tinh, gỗ khô, sứ**, các electron bị **giữ chặt** trong liên kết giữa các nguyên tử. Không có electron tự do nên dòng điện gần như không thể chạy qua.

Tuy nhiên, khi điện áp đủ cao, ngay cả chất cách điện cũng có thể bị **đánh thủng**. Không khí là chất cách điện, nhưng tia sét với điện áp hàng trăm triệu vôn vẫn xuyên qua được.

## Bạc dẫn điện tốt nhất

Trong các kim loại, **bạc** dẫn điện tốt nhất, tiếp theo là **đồng**, **vàng** và **nhôm**.

- **Đồng** được dùng phổ biến nhất vì dẫn điện tốt mà giá hợp lý hơn bạc nhiều.
- **Nhôm** nhẹ, rẻ, được dùng cho **đường dây điện cao thế**.
- **Vàng** dẫn điện kém hơn đồng một chút nhưng **không bị gỉ**, nên được mạ ở các đầu tiếp xúc trong thiết bị điện tử.

## Chất bán dẫn: ở giữa hai thái cực

**Silicon** và **germani** là **chất bán dẫn**: dẫn điện kém hơn kim loại nhưng tốt hơn chất cách điện. Đặc biệt, khả năng dẫn điện của chúng có thể **điều chỉnh** được bằng cách pha thêm một lượng nhỏ nguyên tố khác hoặc tác động điện áp.

Chính đặc tính này cho phép chế tạo **bóng bán dẫn**, nền tảng của mọi con chip máy tính và điện thoại.

## Vì sao nước dẫn điện?

**Nước tinh khiết** dẫn điện rất kém. Nhưng nước máy, nước mưa, mồ hôi chứa các **ion muối khoáng** hòa tan, chính chúng giúp nước dẫn điện. Vì vậy, tuyệt đối không chạm vào thiết bị điện khi tay ướt hay đứng trên sàn ẩm.
'''),

dict(c='khoa-hoc', t='Kính lúp phóng to hình ảnh bằng cách nào?', img='magnifying glass lens',
d='Kính lúp là một thấu kính lồi bẻ cong ánh sáng, khiến mắt ta nhìn thấy ảnh ảo lớn hơn vật thật. Nguyên lý đơn giản này là nền tảng của kính hiển vi và kính thiên văn.',
tags=['kính lúp', 'thấu kính', 'quang học'], src=[E('Magnifying_glass'), E('Lens'), E('Refraction')],
b='''
Thám tử Sherlock Holmes luôn mang theo một chiếc **kính lúp**. Từ thời xa xưa, con người đã biết rằng một mảnh thủy tinh cong có thể làm vật nhỏ trông to hơn. Vậy điều gì đã xảy ra với ánh sáng?

## Ánh sáng bị bẻ cong

Khi ánh sáng đi từ không khí vào thủy tinh, rồi từ thủy tinh ra không khí, nó **đổi hướng**. Hiện tượng này gọi là **khúc xạ**, giống như chiếc đũa cắm trong cốc nước trông như bị gãy.

Kính lúp là một **thấu kính lồi**: dày ở giữa, mỏng ở mép. Hình dạng này khiến các tia sáng song song đi qua sẽ bị bẻ cong và **hội tụ** lại tại một điểm gọi là **tiêu điểm**.

## Ảnh ảo phóng to

Khi bạn đặt vật **gần kính lúp hơn tiêu điểm**:

1. Các tia sáng từ vật đi qua thấu kính bị bẻ cong nhưng chưa đủ để hội tụ, nên chúng **loe ra**.
2. Mắt bạn nhận các tia sáng này và não "truy ngược" theo đường thẳng.
3. Não cho rằng các tia sáng xuất phát từ một vật **lớn hơn** nằm phía sau.

Thứ bạn nhìn thấy là một **ảnh ảo**: cùng chiều với vật, to hơn vật, và không thể hứng được trên màn.

Thấu kính càng **cong** (tiêu cự càng ngắn), độ phóng đại càng lớn. Kính lúp thông thường phóng đại khoảng **2–10 lần**.

## Kính lúp làm bùng cháy giấy

Nếu đưa kính lúp ra **xa vật hơn** và hướng về phía Mặt Trời, các tia sáng song song sẽ hội tụ tại tiêu điểm thành một **chấm sáng nhỏ**. Toàn bộ năng lượng ánh sáng dồn vào điểm đó, đủ để làm **cháy giấy khô**, lá khô.

Vì vậy, đừng để kính lúp, chai thủy tinh tròn hay bể cá ở nơi có ánh nắng chiếu trực tiếp lên đồ dễ cháy. Không bao giờ dùng kính lúp nhìn thẳng vào Mặt Trời.

## Lịch sử

- Người La Mã cổ đại đã biết dùng **quả cầu thủy tinh đựng nước** để phóng to chữ viết.
- Khoảng **năm 1000**, nhà khoa học Ả Rập **Ibn al-Haytham** viết cuốn sách về quang học mô tả thấu kính phóng đại.
- Thế kỷ 13, **kính đọc sách** xuất hiện ở Ý, tiền thân của **kính mắt** ngày nay.

## Từ kính lúp đến kính hiển vi, kính thiên văn

Kết hợp nhiều thấu kính, người ta tạo ra những dụng cụ mạnh mẽ hơn nhiều:

- **Kính hiển vi:** nhà khoa học Hà Lan **Antonie van Leeuwenhoek** ở thế kỷ 17 tự mài những thấu kính nhỏ, phóng đại hàng trăm lần và lần đầu tiên nhìn thấy **vi khuẩn**, tế bào máu.
- **Kính thiên văn:** năm 1609, **Galileo** dùng kính thiên văn khám phá các mặt trăng của Sao Mộc và những hố trên Mặt Trăng.

Kính mắt cho người **viễn thị** và **lão thị** cũng là thấu kính lồi, hoạt động theo nguyên lý giống kính lúp.
'''),

dict(c='khoa-hoc', t='Có thể chế tạo máy chuyển động vĩnh cửu không?', img='perpetual motion machine drawing',
d='Suốt hàng trăm năm, nhiều nhà phát minh mơ về cỗ máy chạy mãi mà không cần năng lượng. Các định luật nhiệt động lực học cho thấy điều đó là không thể.',
tags=['chuyển động vĩnh cửu', 'nhiệt động lực học', 'năng lượng'], src=[E('Perpetual_motion'), E('Laws_of_thermodynamics'), E('Conservation_of_energy')],
b='''
Một cỗ máy tự chạy mãi mãi mà không cần nạp điện, đổ xăng hay bất kỳ nguồn năng lượng nào. Đó là giấc mơ của các nhà phát minh suốt hàng trăm năm: **máy chuyển động vĩnh cửu**. Đến nay, chưa ai thành công, và khoa học cho biết lý do.

## Những thiết kế nổi tiếng

**Bánh xe mất cân bằng:** từ thế kỷ 12, nhà toán học Ấn Độ **Bhaskara II** mô tả một bánh xe có các nan chứa thủy ngân, được cho là sẽ quay mãi vì một bên luôn nặng hơn. Thế kỷ 17–18, nhiều người châu Âu thiết kế những bánh xe gắn quả nặng trên cần gập, với ý tưởng tương tự.

**Bơm nước tự tuần hoàn:** dùng bánh xe nước quay một chiếc bơm, bơm nước lên cao để chảy xuống quay chính bánh xe đó.

**Nam châm:** dùng nam châm hút nhau liên tục để tạo chuyển động không ngừng.

Tất cả đều thất bại. Có những người còn **lừa đảo**: năm 1812, **Charles Redheffer** trưng bày một "máy vĩnh cửu" ở Philadelphia. Sau đó người ta phát hiện có một sợi dây ngầm nối máy với một ông già quay tay trong phòng kín bên cạnh.

## Định luật thứ nhất: năng lượng không tự sinh ra

**Định luật bảo toàn năng lượng** (định luật thứ nhất của nhiệt động lực học) nói rằng: năng lượng không tự sinh ra cũng không tự mất đi, nó chỉ **chuyển từ dạng này sang dạng khác**.

Một cỗ máy muốn sinh công (làm việc có ích) mà không nhận năng lượng từ đâu cả là vi phạm định luật này. Đây là **máy vĩnh cửu loại một**.

## Định luật thứ hai: luôn có hao phí

Ngay cả cỗ máy chỉ muốn **chạy mãi** mà không sinh thêm công cũng không thể tồn tại.

Trong thực tế, luôn có **ma sát**, lực cản không khí, điện trở... Mỗi lần năng lượng chuyển hóa, một phần luôn biến thành **nhiệt** tỏa ra môi trường và không thể thu hồi hoàn toàn. Đây là nội dung của **định luật thứ hai** của nhiệt động lực học, liên quan đến khái niệm **entropy**.

Vì vậy, mọi cỗ máy nếu không được cấp năng lượng sẽ **dừng lại** sau một thời gian.

## Cơ quan sáng chế "từ chối thẳng"

Từ năm **1775**, Viện Hàn lâm Khoa học Pháp tuyên bố sẽ **không xem xét** các đề xuất về máy chuyển động vĩnh cửu nữa. Ngày nay, Cơ quan Sáng chế và Thương hiệu Mỹ thường yêu cầu người nộp đơn sáng chế loại này phải trình **mô hình hoạt động thực tế**, điều mà chưa ai làm được.

## Vậy những thứ "chạy mãi" thì sao?

- **Trái Đất quay quanh Mặt Trời** hàng tỷ năm. Nhưng nó không sinh công có ích, và trong không gian gần như không có ma sát. Thực tế, ngay cả tốc độ tự quay của Trái Đất cũng đang chậm dần do thủy triều.
- **Dòng điện trong vòng siêu dẫn** có thể chạy rất lâu, nhưng nếu lấy năng lượng ra để sử dụng, nó cũng sẽ cạn.
- **Đồng hồ tự động** chạy nhờ chuyển động của cổ tay người đeo.

Những quảng cáo về **"máy phát điện miễn phí"**, động cơ chạy bằng nước không cần nhiên liệu, thiết bị "tiết kiệm 100% điện" thường là lừa đảo. Hãy nhớ: trong vũ trụ này, không có bữa trưa nào miễn phí.
'''),

dict(c='khoa-hoc', t='Vì sao thấy chớp trước rồi mới nghe tiếng sấm? Cách đoán khoảng cách cơn dông', img='lightning thunderstorm night',
d='Ánh sáng đi nhanh gần một triệu lần âm thanh. Đếm số giây giữa tia chớp và tiếng sấm, bạn có thể ước tính cơn dông đang cách mình bao xa.',
tags=['sấm sét', 'âm thanh', 'thời tiết'], src=[E('Thunder'), E('Lightning_safety'), E('Speed_of_sound')],
b='''
Trong cơn dông, bầu trời bỗng lóe sáng. Vài giây sau, tiếng sấm mới ầm ầm vọng tới. Thực ra **chớp** (ánh sáng) và **sấm** (âm thanh) xảy ra **cùng lúc**, nhưng chúng đến tai và mắt ta ở những thời điểm khác nhau.

## Sấm là gì?

Khi tia sét phóng qua, nó đốt nóng không khí trên đường đi tới khoảng **30.000°C** chỉ trong một phần nhỏ của giây.

Không khí bị nung nóng đột ngột **giãn nở cực nhanh**, tạo ra một **sóng xung kích** giống như vụ nổ. Sóng này lan ra thành tiếng **sấm**.

- Nghe **"tách" hay "đoàng"** sắc gọn: tia sét ở rất gần.
- Nghe **ầm ì kéo dài**: tia sét ở xa. Vì tia sét dài nhiều km, âm thanh từ các đoạn khác nhau đến tai ta vào những thời điểm khác nhau, và còn bị phản xạ qua địa hình, mây.

## Ánh sáng nhanh hơn âm thanh rất nhiều

- **Ánh sáng** đi với tốc độ khoảng **300.000 km/giây**. Với khoảng cách vài km, ánh sáng đến gần như **tức thì**.
- **Âm thanh** trong không khí chỉ đi khoảng **343 m/giây**, tức khoảng **1 km trong 3 giây**.

Vì vậy, ta luôn thấy chớp trước khi nghe sấm.

## Quy tắc đếm giây

Khi thấy tia chớp, hãy **đếm số giây** cho đến khi nghe tiếng sấm:

- **Chia số giây cho 3** → khoảng cách tính bằng **km**.
- Ví dụ: đếm được **9 giây** → tia sét cách bạn khoảng **3 km**.

Nếu khoảng thời gian **ngắn dần** giữa các lần, cơn dông đang tiến lại gần.

## Quy tắc 30–30

Các tổ chức an toàn khí tượng khuyến nghị:

- Nếu khoảng cách giữa chớp và sấm **dưới 30 giây** (tức sét trong phạm vi khoảng 10 km), hãy **vào nơi trú ẩn an toàn ngay**.
- Đợi ít nhất **30 phút** sau tiếng sấm cuối cùng rồi mới ra ngoài.

Sét có thể đánh xa trung tâm cơn dông tới **15 km** hoặc hơn, ngay cả khi trên đầu bạn trời vẫn còn quang. Câu nói phổ biến: **"Khi sấm rền, hãy vào nhà."**

## Nơi trú ẩn an toàn

**An toàn:**
- **Nhà kiên cố** có hệ thống điện, nước, chống sét.
- **Ô tô có mui kim loại** đóng kín cửa. Lớp vỏ kim loại dẫn dòng điện chạy quanh bên ngoài xe (hiệu ứng **lồng Faraday**), không phải nhờ lốp cao su như nhiều người lầm tưởng.

**Không an toàn:**
- Đứng dưới **gốc cây cao** đơn độc.
- Ngoài **đồng trống**, bãi biển, mặt nước.
- Chòi, lán nhỏ, nhà chờ không có chống sét.
- Gần **hàng rào kim loại**, cột điện.

## Nếu đang ở ngoài trời

Không có chỗ trú, hãy tránh xa vật cao và vật kim loại, **ngồi xổm**, hai chân chụm lại, cúi đầu, hai tay bịt tai, giảm tối đa diện tích tiếp xúc với mặt đất. **Không nằm** xuống đất. Ở Việt Nam, mỗi năm vẫn có nhiều người thiệt mạng do sét đánh khi làm đồng, đánh cá trong mùa mưa.
'''),

dict(c='khoa-hoc', t='Huỳnh quang và lân quang: vì sao có những vật phát sáng trong bóng tối?', img='glow in the dark phosphorescence',
d='Kim đồng hồ dạ quang, áo phản quang, nước bổ có ga dưới đèn tím... Các chất này hấp thụ năng lượng rồi nhả ra dưới dạng ánh sáng, nhanh hoặc chậm.',
tags=['huỳnh quang', 'lân quang', 'ánh sáng'], src=[E('Fluorescence'), E('Phosphorescence'), E('Strontium_aluminate')],
b='''
Những ngôi sao dán trần nhà phát sáng xanh lục sau khi tắt đèn, chiếc áo trắng sáng rực dưới đèn tím ở vũ trường, hay vạch kẻ trên áo của công nhân vệ sinh lấp lánh trong đêm. Tất cả là nhờ hiện tượng **phát quang**.

## Hấp thụ rồi nhả lại ánh sáng

Cả **huỳnh quang** và **lân quang** đều hoạt động theo nguyên lý chung:

1. Chất phát quang **hấp thụ năng lượng** từ ánh sáng, thường là ánh sáng có năng lượng cao như tia cực tím hay ánh sáng xanh.
2. Các electron trong phân tử **nhảy lên** mức năng lượng cao hơn (trạng thái kích thích).
3. Khi quay trở về mức ban đầu, chúng **nhả năng lượng** ra dưới dạng ánh sáng, thường có màu với năng lượng thấp hơn ánh sáng đã hấp thụ.

Điểm khác nhau là **tốc độ** nhả ánh sáng.

## Huỳnh quang: sáng ngay, tắt ngay

Với chất **huỳnh quang**, electron quay về trạng thái ban đầu **gần như ngay lập tức**, chỉ trong khoảng một phần tỷ giây. Vật chỉ phát sáng khi đang được chiếu sáng, tắt nguồn sáng là tắt.

Ví dụ:
- **Bút dạ quang** để đánh dấu chữ.
- **Áo phản quang**, vạch kẻ đường màu vàng chanh, cam rực.
- **Bột giặt** chứa chất làm trắng quang học, hấp thụ tia cực tím và phát ánh sáng xanh lam, khiến áo trắng trông trắng sáng hơn.
- **Nước bổ** (tonic) có chứa **quinine** phát sáng xanh lam dưới đèn tím.
- **Tiền giấy** có những chi tiết bảo an chỉ hiện ra dưới đèn cực tím.
- **Bóng đèn huỳnh quang** (đèn tuýp): hơi thủy ngân phát tia cực tím, lớp bột phủ trong ống biến nó thành ánh sáng trắng.

## Lân quang: sáng lâu sau khi tắt đèn

Với chất **lân quang**, electron bị "kẹt" ở một trạng thái trung gian, và chỉ từ từ quay trở về. Ánh sáng được nhả ra **chậm rãi**, kéo dài từ vài giây đến **nhiều giờ**.

Ví dụ:
- **Sao dán trần**, đồ chơi dạ quang.
- **Biển báo lối thoát hiểm** không dùng điện.
- **Kim và số đồng hồ** dạ quang.

Chất lân quang phổ biến ngày nay là **stronti aluminat** pha nguyên tố đất hiếm, có thể phát sáng nhiều giờ và an toàn.

## Bài học đau thương về "sơn radium"

Đầu thế kỷ 20, mặt đồng hồ dạ quang được sơn bằng **radium**, một chất phóng xạ có thể tự phát sáng mà không cần được chiếu sáng trước. Những nữ công nhân sơn mặt đồng hồ ở Mỹ được dặn **dùng môi vuốt nhọn đầu cọ**. Họ đã nuốt phải radium mỗi ngày.

Nhiều người trong số những công nhân này, được gọi là **"Những cô gái Radium"**, sau đó mắc bệnh nặng như hoại tử xương hàm, thiếu máu, ung thư. Vụ kiện của họ những năm 1920–1930 góp phần thúc đẩy các luật bảo vệ an toàn lao động.

## Sinh vật cũng phát sáng

**Đom đóm**, nhiều loài **sứa**, cá biển sâu phát sáng nhờ phản ứng hóa học trong cơ thể, gọi là **phát quang sinh học**. Đây là hiện tượng khác với huỳnh quang và lân quang, vì nó không cần hấp thụ ánh sáng trước.
'''),

dict(c='khoa-hoc', t='Vì sao sữa đun sôi dễ trào mà nước thì không?', img='milk boiling over pot',
d='Khi đun sữa, protein và chất béo tạo thành một lớp váng trên mặt, nhốt hơi nước lại thành bọt. Khi bọt phồng lên, sữa trào ra ngoài trong chớp mắt.',
tags=['sữa', 'hóa học', 'nấu ăn'], src=[E('Milk'), E('Casein'), E('Foam')],
b='''
Đun nồi nước, bạn có thể để đó vài phút cũng không sao. Nhưng đun sữa, chỉ cần quay đi một chút là sữa **trào lên** tràn khắp mặt bếp. Vì sao sữa lại "khó tính" như vậy?

## Thành phần của sữa

Sữa bò gồm khoảng **87% là nước**, phần còn lại là:

- **Chất béo** dưới dạng những giọt nhỏ li ti.
- **Protein**, chủ yếu là **casein** và **whey** (đạm váng sữa).
- **Đường lactose**, khoáng chất, vitamin.

## Lớp váng "nắp đậy"

Khi đun nóng, một phần protein ở bề mặt, đặc biệt là đạm whey, bị **biến tính** và kết hợp với chất béo. Nước ở bề mặt bay hơi, khiến protein và chất béo cô đặc lại, tạo thành một **lớp váng mỏng** trên mặt sữa.

## Bẫy hơi nước thành bọt

Khi sữa gần sôi, **bọt hơi nước** hình thành từ đáy nồi và nổi lên.

- Trong **nước**, bọt hơi nổi lên mặt rồi **vỡ ngay**, hơi thoát ra ngoài.
- Trong **sữa**, protein và chất béo bao quanh bọt khí, làm thành bọt **bền vững** hơn. Thêm vào đó, lớp váng trên mặt **giữ hơi nước lại** như một chiếc nắp.

Hơi nước tích tụ dưới lớp váng, đẩy lớp bọt **phồng lên rất nhanh**. Chỉ trong vài giây, bọt dâng cao hơn miệng nồi và tràn ra ngoài.

## Mẹo đun sữa không trào

- **Đun lửa nhỏ** và khuấy đều để phá lớp váng và giúp nhiệt phân bố đều.
- **Đặt một chiếc thìa gỗ** ngang miệng nồi. Khi bọt chạm vào thìa gỗ khô, mát hơn, nhiều bọt bị vỡ và hơi nước thoát ra.
- Dùng **nồi to** hơn lượng sữa.
- **Thoa một chút bơ** quanh miệng nồi: chất béo làm bọt khó bám và dễ vỡ.
- Đun **cách thủy** nếu cần hâm nóng lâu.
- Trông chừng và **tắt bếp ngay** khi thấy bọt bắt đầu dâng lên.

## Cùng nguyên lý quanh ta

- **Nước luộc mì, nồi cháo, cơm** cũng dễ trào vì tinh bột hòa tan tạo bọt bền.
- **Bia, nước ngọt có ga** sủi bọt nhờ protein, carbon dioxide và các chất tạo bọt khác.
- Nồi canh xương nổi **bọt váng** do protein từ thịt xương bị đông tụ.

## Cháy khét đáy nồi

Sữa còn dễ **khê, cháy đáy** vì protein và đường lactose bám vào đáy nồi nóng, bị cháy sém. Vì vậy, khi đun sữa nên dùng **nồi đáy dày**, lửa vừa phải và khuấy thường xuyên.
'''),

dict(c='khoa-hoc', t='Carbon-14: các nhà khoa học xác định tuổi cổ vật bằng cách nào?', img='radiocarbon dating laboratory',
d='Mọi sinh vật đều hấp thụ một lượng nhỏ carbon phóng xạ khi còn sống. Sau khi chết, lượng carbon-14 giảm đi một nửa sau khoảng 5.730 năm, như một chiếc đồng hồ tự nhiên.',
tags=['carbon-14', 'định tuổi', 'khảo cổ'], src=[E('Radiocarbon_dating'), E('Willard_Libby'), E('Half-life')],
b='''
Khi các nhà khảo cổ tìm thấy một mẩu xương, mảnh gỗ hay hạt lúa cháy, họ có thể biết nó có niên đại bao nhiêu năm. Một trong những công cụ quan trọng nhất của họ là phương pháp **định tuổi bằng carbon-14**.

## Carbon có nhiều "phiên bản"

Nguyên tử carbon nào cũng có **6 proton**, nhưng số **neutron** có thể khác nhau. Các phiên bản đó gọi là **đồng vị**:

- **Carbon-12** (6 neutron): chiếm khoảng **99%**, bền vững.
- **Carbon-13** (7 neutron): khoảng 1%, bền vững.
- **Carbon-14** (8 neutron): cực hiếm, chỉ khoảng **một phần nghìn tỷ**, và có tính **phóng xạ**.

## Carbon-14 sinh ra từ trên trời

**Tia vũ trụ** va vào bầu khí quyển, tạo ra neutron. Các neutron này va chạm với nguyên tử **nitơ**, biến chúng thành **carbon-14**.

Carbon-14 kết hợp với oxy thành **khí CO2**. Cây cối hấp thụ CO2 qua quang hợp, động vật ăn cây, con người ăn cả hai. Vì vậy, khi còn sống, mọi sinh vật đều có tỷ lệ carbon-14 **gần giống với khí quyển**.

## Đồng hồ bắt đầu chạy khi sinh vật chết

Khi sinh vật chết, nó **ngừng hấp thụ** carbon mới. Lượng carbon-14 trong cơ thể bắt đầu **phân rã** dần thành nitơ.

Carbon-14 có **chu kỳ bán rã** khoảng **5.730 năm**:

- Sau 5.730 năm, còn lại **một nửa**.
- Sau 11.460 năm, còn **một phần tư**.
- Sau 17.190 năm, còn **một phần tám**...

Đo lượng carbon-14 còn lại trong mẫu vật và so sánh với lượng carbon-12, các nhà khoa học tính được nó đã chết **bao lâu**.

## Người phát minh

Phương pháp này được nhà hóa học Mỹ **Willard Libby** cùng cộng sự phát triển vào cuối những năm **1940**. Ông thử nghiệm trên các mẫu gỗ từ lăng mộ Ai Cập cổ đại đã biết rõ niên đại, và kết quả trùng khớp. Libby nhận **giải Nobel Hóa học năm 1960**.

## Giới hạn của phương pháp

- Chỉ dùng được cho vật liệu **từng là sinh vật sống**: gỗ, than, xương, vỏ sò, vải, giấy, hạt... Không dùng được cho đá hay kim loại.
- Chỉ hiệu quả cho mẫu vật dưới khoảng **50.000 năm** tuổi. Sau đó, lượng carbon-14 còn lại quá ít để đo chính xác. Để định tuổi **khủng long** hay đá hàng triệu năm, các nhà khoa học dùng những đồng vị khác như kali-argon, urani-chì.
- Lượng carbon-14 trong khí quyển **không hoàn toàn cố định** qua các thời kỳ. Vì vậy, kết quả cần được **hiệu chỉnh** bằng dữ liệu từ **vòng gỗ cây** cổ thụ, trầm tích và các nguồn khác.

## Những ứng dụng nổi tiếng

- Xác định niên đại **Cuộn sách Biển Chết** khoảng hơn 2.000 năm tuổi.
- Định tuổi **Ötzi**, xác ướp băng khoảng **5.300 năm** tuổi được tìm thấy trên dãy Alps năm 1991.
- Tại Việt Nam, phương pháp này được dùng để định tuổi nhiều di chỉ khảo cổ như các bãi cọc **Bạch Đằng**, hay các di tích văn hóa Hòa Bình, Đông Sơn.
'''),
]

write(items, '2026-12-09')
