from urllib.parse import quote
from mk import write, E, W

items = [
dict(c='khoa-hoc', t='Vì sao chiếc đũa nhúng vào cốc nước trông như bị gãy?', img='refraction pencil in glass of water',
d='Đặt chiếc đũa vào cốc nước, nó như gãy gập ở mặt nước. Đó là hiện tượng khúc xạ ánh sáng – thứ cũng làm hồ bơi trông nông hơn thực tế.',
tags=['vật lý', 'ánh sáng', 'hỏi đáp vì sao', 'vật lý đời sống'], src=[W(quote('Khúc_xạ')), E('Refraction'), E('Total_internal_reflection')],
b='''
Thử đặt một chiếc đũa hoặc cây bút chì nghiêng trong cốc nước, rồi nhìn từ bên cạnh: phần chìm dưới nước như bị **lệch đi**, chiếc đũa trông như **gãy gập** ngay ở mặt nước. Tất nhiên chiếc đũa vẫn thẳng. Thứ bị "bẻ cong" ở đây chính là **ánh sáng**.

## Ánh sáng đi chậm lại trong nước

Trong chân không, ánh sáng đi với tốc độ khoảng **300.000 km/giây**. Nhưng khi đi qua nước, thủy tinh hay kim cương, nó **chậm lại**:

- Trong **nước**, ánh sáng chỉ còn khoảng **225.000 km/giây**.
- Trong **thủy tinh**, khoảng **200.000 km/giây**.
- Trong **kim cương**, chỉ còn khoảng **124.000 km/giây**.

Tỉ số giữa tốc độ ánh sáng trong chân không và trong một chất được gọi là **chiết suất**. Nước có chiết suất khoảng **1,33**, thủy tinh khoảng **1,5**, còn kim cương tới **2,42**.

## Đổi tốc độ thì đổi hướng

Khi một tia sáng đi **xiên** từ nước sang không khí, nó đổi tốc độ và vì thế **đổi hướng** ngay tại mặt phân cách. Hiện tượng này gọi là **khúc xạ ánh sáng**.

Hãy hình dung một chiếc xe đẩy lăn xiên từ nền gạch trơn vào bãi cát. Bánh xe chạm cát trước sẽ bị chậm lại trước, khiến cả chiếc xe **xoay hướng**. Ánh sáng cũng vậy.

Quy luật chính xác của khúc xạ được nhà khoa học Ba Tư **Ibn Sahl** mô tả từ năm **984**, và về sau được nhà toán học Hà Lan **Willebrord Snellius** tìm lại vào năm **1621**, nên ngày nay thường gọi là **định luật Snell**.

## Vì sao đũa trông như bị gãy?

Ánh sáng từ phần đũa dưới nước đi lên, đến mặt nước thì bị bẻ lệch rồi mới tới mắt ta. Nhưng não bộ luôn "mặc định" rằng ánh sáng đi theo **đường thẳng**. Nó lần ngược tia sáng theo đường thẳng và "thấy" phần đũa ở một vị trí **cao hơn và lệch** so với thực tế. Phần đũa trên mặt nước thì không bị lệch, thế là hai nửa không còn khớp nhau và chiếc đũa trông như gãy.

## Hồ bơi "sâu hơn ta tưởng"

Cũng vì khúc xạ, đáy hồ, đáy suối luôn trông **nông hơn** thực tế. Khi nhìn thẳng từ trên xuống, độ sâu biểu kiến chỉ bằng khoảng **3/4** độ sâu thật. Một hồ bơi sâu 2 m sẽ trông như chỉ sâu khoảng 1,5 m. Đây là lý do nhiều người, nhất là trẻ em, đánh giá sai độ sâu và gặp nguy hiểm khi nhảy xuống nước.

Người đâm cá truyền thống biết phải phóng xiên **thấp hơn** chỗ con cá mình nhìn thấy. Loài **cá mang rổ** (cá phun nước) ở Đông Nam Á còn giỏi hơn: chúng phun tia nước từ dưới lên bắn rơi côn trùng đậu trên lá, tự "bù trừ" độ lệch do khúc xạ một cách rất chính xác.

## Khi ánh sáng không thoát ra được

Nếu tia sáng từ nước đi ra không khí với góc **quá xiên** (lệch quá khoảng **48,6°** so với phương thẳng đứng ở mặt nước), nó không thể thoát ra mà **bị phản xạ toàn bộ** trở lại trong nước. Hiện tượng này gọi là **phản xạ toàn phần**.

Chính phản xạ toàn phần giúp:

- **Cáp quang** dẫn ánh sáng đi hàng nghìn km trong sợi thủy tinh mảnh như sợi tóc, mang dữ liệu Internet.
- **Kim cương** lấp lánh: vì chiết suất rất cao, góc tới hạn của nó chỉ khoảng **24°**, ánh sáng bị "nhốt" và phản xạ nhiều lần bên trong trước khi lóe ra.

## Khúc xạ ở khắp quanh ta

Khúc xạ là nguyên lý của **kính mắt, kính lúp, ống nhòm, máy ảnh** và cả **thủy tinh thể** trong mắt người. Cầu vồng, ảo ảnh "vũng nước" trên mặt đường nóng hay việc ta vẫn thấy Mặt Trời vài phút sau khi nó đã thực sự lặn xuống dưới đường chân trời cũng đều có bàn tay của hiện tượng khúc xạ ánh sáng.
'''),

dict(c='lich-su', t='Địa đạo Củ Chi – "thành phố dưới lòng đất" dài khoảng 250 km', img='Cu Chi tunnels',
d='Đào bằng cuốc, xẻng và sọt tre suốt hơn 20 năm, địa đạo Củ Chi có nhiều tầng, đủ chỗ ở, bếp, trạm phẫu thuật và trở thành biểu tượng của "đất thép thành đồng".',
tags=['lịch sử Việt Nam', 'Việt Nam', 'khảo cổ'], src=[W(quote('Địa_đạo_Củ_Chi')), E('Củ_Chi_tunnels'), E('Tunnel_rat')],
b='''
Cách trung tâm Thành phố Hồ Chí Minh khoảng **70 km** về phía tây bắc, dưới những cánh rừng cao su và vườn cây ở Củ Chi là một mạng lưới đường hầm chằng chịt, tổng chiều dài ước tính khoảng **250 km**. Đó là **địa đạo Củ Chi** – công trình được ví như một "thành phố dưới lòng đất" của quân và dân ta trong hai cuộc kháng chiến.

## Từ hầm bí mật đến mạng lưới khổng lồ

Những đoạn địa đạo đầu tiên được đào từ khoảng **năm 1948**, trong kháng chiến chống Pháp, ban đầu chỉ là các hầm bí mật để cất giấu tài liệu, vũ khí và ẩn nấp.

Bước sang kháng chiến chống Mỹ, nhất là từ đầu những năm **1960**, địa đạo được mở rộng nhanh chóng. Các xã nối hầm với nhau, tạo thành hệ thống liên hoàn chạy dọc ngang huyện Củ Chi, có đoạn vươn tới gần **sông Sài Gòn**. Củ Chi nằm ở vị trí chiến lược, án ngữ cửa ngõ tây bắc Sài Gòn, nên đây là nơi đóng quân, hội họp và xuất phát của nhiều đơn vị.

Toàn bộ địa đạo được đào **bằng tay**: cuốc, xẻng nhỏ, đất được đựng trong sọt, thúng đem đi rải ra ruộng hoặc đổ xuống sông để địch không phát hiện. Đất ở Củ Chi là **đất sét pha đá ong**, khô cứng, ít sụt lở, nên rất phù hợp để đào hầm.

## Bên trong địa đạo có gì?

Địa đạo có thể gồm **ba tầng**, tầng sâu nhất cách mặt đất khoảng **10–12 m**. Lối đi rất hẹp và thấp, nhiều đoạn chỉ đủ cho một người **khom lưng hoặc bò**. Kích thước này phù hợp với vóc người Việt nhưng gây khó khăn lớn cho lính đối phương to cao.

Dưới lòng đất có đủ "công trình" của một làng chiến đấu:

- **Hầm ở, phòng họp, kho lương thực, kho vũ khí**.
- **Trạm phẫu thuật** để cứu chữa thương binh.
- **Bếp Hoàng Cầm** với hệ thống ống dẫn khói đi xa, tỏa ra sát mặt đất như sương mù, giúp nấu ăn mà không lộ vị trí.
- **Lỗ thông hơi** ngụy trang trong gốc cây, ụ mối.
- **Giếng nước**, đường thoát bí mật ra sông.
- Các **cửa sập** ngụy trang kín đáo và hầm chông, bẫy ở lối vào.

Cuộc sống dưới địa đạo cực kỳ gian khổ: thiếu ánh sáng, thiếu không khí, nóng bức, nhiều muỗi, rắn rết và bệnh sốt rét.

## Thử thách trước những cuộc càn quét

Tháng **1/1966**, quân Mỹ và Úc mở chiến dịch **Crimp** để tìm và phá địa đạo. Phía Mỹ còn lập những nhóm lính chuyên chui xuống hầm, được gọi là **"chuột cống"** (tunnel rats). Họ dùng chó nghiệp vụ, bơm khói, khí độc, nước và thuốc nổ, nhưng không thể triệt phá hệ thống đường hầm.

Cuối thập niên 1960, Củ Chi trở thành một trong những vùng bị **bom đạn tàn phá nặng nề** nhất, có thời điểm máy bay B-52 rải thảm liên tục. Dù vậy, địa đạo vẫn trụ vững, góp phần vào các trận đánh lớn, trong đó có cuộc **Tổng tiến công Tết Mậu Thân 1968**. Với những chiến công ấy, Củ Chi được gọi là vùng **"đất thép thành đồng"**.

## Địa đạo hôm nay

Sau năm 1975, một số đoạn địa đạo được trùng tu và mở cửa cho khách tham quan, chủ yếu ở hai khu **Bến Dược** và **Bến Đình**. Một số đoạn được nới rộng để du khách có thể đi lại. Địa đạo Củ Chi đã được xếp hạng **Di tích quốc gia đặc biệt** và là một trong những điểm đến lịch sử thu hút đông khách quốc tế nhất ở miền Nam.

Bò qua vài chục mét đường hầm chật chội, nóng ngột, ai cũng phần nào cảm nhận được sức chịu đựng và ý chí phi thường của những con người đã sống và chiến đấu nhiều năm dưới lòng đất.
'''),

dict(c='sinh-hoc', t='Vì sao chim hồng hạc có màu hồng?', img='Phoenicopterus roseus',
d='Chim hồng hạc mới nở có lông màu xám trắng. Màu hồng rực rỡ của chúng đến từ thức ăn – những con tôm nhỏ và tảo chứa sắc tố carotenoid.',
tags=['động vật', 'hỏi đáp vì sao', 'chim', 'hóa học'], src=[W(quote('Họ_Hồng_hạc')), E('Flamingo'), E('Canthaxanthin')],
b='''
Với đôi chân dài mảnh khảnh, chiếc cổ cong và bộ lông hồng rực, **chim hồng hạc** (flamingo) là một trong những loài chim dễ nhận ra nhất thế giới. Nhưng điều thú vị là chúng **không sinh ra đã có màu hồng**.

## Chim non màu xám

Hồng hạc con nở ra với bộ lông tơ **màu xám hoặc trắng xám** và chiếc mỏ thẳng. Phải mất khoảng **2–3 năm**, chúng mới khoác lên bộ lông hồng hoặc đỏ cam như bố mẹ, và chiếc mỏ cũng dần cong gập xuống.

Vậy màu hồng đến từ đâu? Câu trả lời nằm trong **bữa ăn** của chúng.

## "Ăn gì, mang màu nấy"

Hồng hạc sống ở các hồ nước mặn, hồ kiềm, đầm phá ven biển. Thức ăn chính của chúng là **tảo**, vi khuẩn lam và các loài giáp xác nhỏ như **tôm ngâm nước mặn** (Artemia). Những sinh vật này chứa nhiều **carotenoid** – nhóm sắc tố màu vàng, cam, đỏ, cũng là chất tạo màu cho cà rốt, cà chua hay vỏ tôm luộc.

Khi hồng hạc ăn vào, gan của chúng **chuyển hóa carotenoid** thành các sắc tố hồng, đỏ như **canthaxanthin**, rồi đưa vào da, mỏ, lòng đỏ trứng và đặc biệt là **lông** mới mọc. Vì vậy:

- Con nào ăn nhiều thức ăn giàu sắc tố sẽ **hồng đậm**, khỏe mạnh.
- Con ăn ít hoặc bị bệnh sẽ **nhạt màu** dần qua mỗi lần thay lông.

Hồng hạc nuôi trong vườn thú trước đây thường bị **bạc màu** vì thiếu thức ăn tự nhiên. Ngày nay, người ta bổ sung carotenoid vào khẩu phần ăn để giữ màu cho chúng.

Màu sắc còn có vai trò trong **"hẹn hò"**: lông càng hồng đậm càng chứng tỏ con chim được ăn uống đầy đủ, khỏe mạnh – một tín hiệu hấp dẫn bạn tình.

## Ăn bằng cách lộn ngược đầu

Cách kiếm ăn của hồng hạc cũng rất đặc biệt. Chúng cúi đầu xuống nước sao cho mỏ **lộn ngược**, rồi dùng lưỡi như chiếc pít-tông hút nước vào, đẩy ra. Mép mỏ có những phiến lọc nhỏ giống như **tấm lược**, giữ lại tảo và tôm tép nhỏ – cách ăn khá giống cá voi tấm sừng.

## Nuôi con bằng "sữa" màu đỏ

Không chỉ chim mẹ, cả **chim bố** cũng tiết ra một loại dịch đặc biệt từ diều gọi là **"sữa diều"** để mớm cho con. Thứ "sữa" này giàu chất béo, protein và có **màu đỏ** do chứa carotenoid. Việc nuôi con tốn nhiều sắc tố đến mức lông của bố mẹ thường **nhạt hẳn đi** trong mùa sinh sản.

## Vài điều thú vị khác

- Thế giới có **6 loài** hồng hạc, sống ở châu Phi, châu Mỹ, châu Á và châu Âu. Hồng hạc nhỏ ở châu Phi là loài đông đảo nhất, có những đàn lên tới **hàng triệu con**.
- Hồng hạc hay **đứng một chân** khi nghỉ. Các nhà khoa học cho rằng tư thế này giúp chúng **giữ ấm** và tốn ít sức hơn.
- Một nhóm hồng hạc trong tiếng Anh được gọi là **"flamboyance"** – nghĩa là sự rực rỡ, lòe loẹt.
- Chúng có thể sống ở những hồ kiềm khắc nghiệt như **hồ Natron** (Tanzania), nơi nước có độ pH rất cao mà ít loài động vật nào chịu nổi.
'''),
]

write(items, '2026-12-12', per_day=3)
