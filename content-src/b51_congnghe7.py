from mk import write, E, W

C = 'cong-nghe'
items = [
dict(c=C, t='Đồng hồ thông minh đo nhịp tim bằng cách nào? Có chính xác không?', img='smartwatch heart rate sensor green light',
d='Đèn xanh lục nhấp nháy dưới mặt đồng hồ thông minh chính là "bí mật" đo nhịp tim. Công nghệ này khá chính xác khi nghỉ ngơi, nhưng không thể thay máy y tế.',
tags=['đồng hồ thông minh', 'nhịp tim', 'PPG', 'thiết bị đeo'], src=[E('Photoplethysmogram'), E('Smartwatch'), E('Pulse_oximetry')],
b='''
Lật mặt sau chiếc đồng hồ thông minh hay vòng đeo tay thể thao, bạn sẽ thấy vài **đèn LED xanh lục** nhấp nháy liên tục cùng những ô cảm biến nhỏ. Đó là bộ phận đo nhịp tim dựa trên công nghệ **PPG** (photoplethysmography – quang thể tích ký).

## Ánh sáng "đếm" nhịp đập của máu

Nguyên lý khá đơn giản:

1. Đèn LED chiếu ánh sáng vào da cổ tay.
2. Một phần ánh sáng bị **máu hấp thụ**, phần còn lại phản xạ về cảm biến.
3. Mỗi lần tim đập, lượng máu trong các mạch máu nhỏ dưới da **tăng lên** một chút, hấp thụ nhiều ánh sáng hơn; giữa hai nhịp, lượng máu giảm.
4. Cảm biến ghi lại sự thay đổi lên xuống đều đặn ấy, phần mềm tính ra **số nhịp mỗi phút**.

Vì sao dùng **ánh sáng xanh lục**? Vì máu (màu đỏ) hấp thụ ánh sáng xanh lục rất tốt, giúp tín hiệu rõ ràng. Một số thiết bị dùng thêm ánh sáng **đỏ và hồng ngoại** để ước tính **nồng độ oxy trong máu (SpO₂)**, giống máy kẹp ngón tay ở bệnh viện.

## Điện tâm đồ (ECG) trên đồng hồ

Một số mẫu đồng hồ cao cấp có thêm tính năng **ECG một chuyến đạo**: bạn chạm ngón tay vào núm hoặc viền kim loại để tạo thành mạch điện qua cơ thể, đồng hồ đo tín hiệu điện của tim trong khoảng 30 giây. Tính năng này có thể giúp phát hiện dấu hiệu **rung nhĩ** – một dạng rối loạn nhịp tim.

## Chính xác đến đâu?

- Khi **ngồi yên, nghỉ ngơi**, nhịp tim từ đồng hồ thường khá sát với máy đo y tế.
- Khi **vận động mạnh** (chạy nước rút, nâng tạ, đánh cầu), đồng hồ có thể sai lệch do cổ tay chuyển động, đồng hồ bị lỏng, mồ hôi.
- Các yếu tố khác: **hình xăm** ở cổ tay, da quá lạnh, đeo quá lỏng hoặc quá chặt.

Mẹo: đeo đồng hồ **cách xương cổ tay khoảng một ngón tay**, vừa khít nhưng không thắt chặt. Khi tập luyện cường độ cao cần độ chính xác, có thể dùng **dây đeo ngực** đo nhịp tim.

## Không thay thế được bác sĩ

Đồng hồ thông minh rất hữu ích để theo dõi thói quen vận động, giấc ngủ và phát hiện sớm bất thường. Nhưng:

- Phần lớn chỉ số trên đồng hồ là **ước tính**, không dùng để chẩn đoán bệnh.
- Nếu đồng hồ **cảnh báo nhịp tim bất thường** nhiều lần, hãy đi khám để làm điện tâm đồ chuẩn.
- Ngược lại, **không có cảnh báo không có nghĩa là tim khỏe hoàn toàn**. Nếu bị đau ngực, khó thở, ngất xỉu, hãy đến cơ sở y tế ngay, đừng chờ "kiểm tra đồng hồ".
'''),

dict(c=C, t='Máy rửa bát rửa sạch chén đĩa bằng cách nào? Có tốn nước không?', img='dishwasher open loaded',
d='Nhiều người nghĩ máy rửa bát tốn nước và điện. Thực tế, một chu trình chỉ dùng khoảng 10–15 lít nước, ít hơn rửa tay. Bí mật nằm ở nước nóng, áp lực và hóa chất.',
tags=['máy rửa bát', 'đồ gia dụng', 'tiết kiệm nước', 'nhà bếp'], src=[E('Dishwasher'), E('Josephine_Cochrane')],
b='''
Máy rửa bát (máy rửa chén) ngày càng phổ biến trong các gia đình Việt. Nhưng bên trong cái hộp kín ấy, điều gì đã làm chén đĩa sạch bong?

## Người phát minh là một bà nội trợ

Chiếc máy rửa bát thương mại đầu tiên được **Josephine Cochrane**, một phụ nữ Mỹ, cấp bằng sáng chế năm **1886**. Bà thường tổ chức tiệc và bực mình vì người giúp việc làm sứt mẻ bộ chén đĩa quý. Máy của bà dùng các **giá đỡ** giữ từng chiếc đĩa và một bánh xe quay để phun nước xà phòng nóng lên chúng – nguyên lý cơ bản đến nay vẫn được dùng.

## Một chu trình rửa diễn ra thế nào?

1. **Cấp nước**: máy chỉ lấy một lượng nước nhỏ vào đáy, rồi dùng **máy bơm** tuần hoàn nước đó nhiều lần.
2. **Đun nóng**: nước được đun lên khoảng **50–70°C** – nóng hơn nhiều so với tay người chịu được.
3. **Phun áp lực**: các **cánh tay phun** quay tròn nhờ chính áp lực nước, phun tia nước nóng từ nhiều hướng vào chén đĩa.
4. **Chất tẩy rửa**: viên rửa bát chứa **enzyme** phân hủy tinh bột và protein (cơm khô, trứng), cùng chất tẩy dầu mỡ.
5. **Xả và tráng**: nước bẩn đi qua bộ lọc rồi thoát ra; máy tráng bằng nước sạch, thường có thêm **nước làm bóng** giúp nước trôi đi, không để lại vết.
6. **Sấy khô**: bằng nhiệt hoặc tận dụng hơi nóng của chén đĩa.

## Có tốn nước không?

Máy rửa bát hiện đại chỉ dùng khoảng **10–15 lít nước** cho một chu trình đầy tải (khoảng 10–14 bộ chén đĩa). Rửa tay cùng lượng bát đĩa dưới vòi chảy liên tục có thể tốn **nhiều gấp vài lần**. Về điện, phần lớn năng lượng dùng để đun nóng nước và sấy.

## Dùng máy rửa bát hiệu quả

- **Gạt bỏ thức ăn thừa** nhưng không cần tráng sơ – enzyme cần một chút "chất bẩn" để hoạt động.
- Xếp mặt bẩn **hướng vào cánh tay phun**, không xếp chồng che nhau.
- Chạy máy khi **đầy tải** để tiết kiệm.
- **Vệ sinh bộ lọc** định kỳ để tránh mùi hôi.
- Ở vùng nước cứng, dùng **muối làm mềm nước** chuyên dụng để tránh cặn vôi.

## Những thứ không nên cho vào máy

- Đồ **gỗ**, tre (đũa gỗ, thớt): dễ nứt, cong vênh.
- **Dao sắc** chất lượng cao, đồ gang: dễ cùn hoặc gỉ.
- Đồ **nhựa không chịu nhiệt**, đồ có lớp mạ vàng, bạc, pha lê mỏng.
- Một số chảo chống dính (xem hướng dẫn của nhà sản xuất).
'''),

dict(c=C, t='Ảnh JPEG nén dung lượng thế nào mà vẫn nhìn rõ?', img='JPEG compression artifacts comparison',
d='Một bức ảnh chụp có thể giảm từ vài chục MB xuống còn vài MB mà mắt thường khó nhận ra khác biệt. JPEG làm được điều đó bằng cách "vứt bỏ" những chi tiết mắt người ít để ý.',
tags=['JPEG', 'nén ảnh', 'định dạng ảnh', 'nhiếp ảnh số'], src=[E('JPEG'), E('Discrete_cosine_transform'), E('Lossy_compression')],
b='''
Một bức ảnh 12 megapixel chưa nén có thể nặng khoảng **36 MB**. Thế nhưng file ảnh trên điện thoại thường chỉ vài MB. Phần lớn công lao thuộc về **JPEG** – định dạng ảnh được chuẩn hóa từ năm **1992** và đến nay vẫn phổ biến bậc nhất thế giới.

## Nén có mất dữ liệu

JPEG là kiểu **nén có mất dữ liệu** (lossy): nó chủ động **bỏ đi** một phần thông tin mà mắt người khó nhận ra. Ý tưởng chính dựa trên đặc điểm thị giác:

- Mắt người nhạy với **độ sáng** hơn nhiều so với **màu sắc**.
- Mắt khó thấy những **chi tiết rất nhỏ, thay đổi nhanh** (như vân li ti) so với các mảng lớn.

## Các bước chính

**1. Tách sáng và màu.** Ảnh được chuyển từ RGB (đỏ – lục – lam) sang dạng gồm một kênh **độ sáng** và hai kênh **màu**.

**2. Giảm độ phân giải màu.** Vì mắt kém nhạy với màu, hai kênh màu thường được giảm còn một nửa hoặc một phần tư độ phân giải. Mắt gần như không nhận ra.

**3. Chia thành ô 8×8.** Ảnh được chia thành những ô vuông 8×8 điểm ảnh.

**4. Biến đổi DCT.** Mỗi ô được biến đổi toán học (biến đổi cosin rời rạc) thành các thành phần từ **"mảng lớn, thay đổi chậm"** đến **"chi tiết nhỏ, thay đổi nhanh"** – giống như tách một bản nhạc thành nốt trầm và nốt cao.

**5. Lượng tử hóa.** Đây là bước "vứt bỏ": các thành phần chi tiết nhỏ được làm tròn mạnh, nhiều cái trở thành **0**. Mức độ làm tròn chính là thông số **chất lượng** khi bạn lưu ảnh.

**6. Nén không mất dữ liệu.** Cuối cùng, chuỗi số (với rất nhiều số 0) được nén gọn bằng các thuật toán mã hóa thông thường.

## Vì sao ảnh bị "vỡ" khi lưu nhiều lần?

Mỗi lần mở và lưu lại một ảnh JPEG, thông tin lại bị làm tròn thêm. Ảnh bị chia sẻ qua nhiều ứng dụng sẽ dần xuất hiện **các ô vuông, viền nhòe quanh chữ** – gọi là **nhiễu nén (artifact)**.

Mẹo: nếu cần chỉnh sửa nhiều lần, hãy lưu bản gốc và làm việc trên định dạng **không mất dữ liệu** như **PNG** hoặc TIFF, chỉ xuất JPEG ở bước cuối.

## Những "người kế nhiệm"

Các định dạng mới như **HEIC/HEIF** (mặc định trên iPhone), **WebP**, **AVIF** cho chất lượng tương đương với dung lượng nhỏ hơn đáng kể. Tuy vậy, nhờ tính tương thích gần như tuyệt đối, JPEG vẫn chưa thể bị thay thế hoàn toàn.

- **JPEG**: ảnh chụp, chia sẻ phổ biến.
- **PNG**: ảnh chụp màn hình, logo, hình có chữ, cần nền trong suốt.
- **WebP/AVIF**: ảnh trên website, cần nhẹ để tải nhanh.
'''),

dict(c=C, t='VPN là gì? Có thật sự giúp bạn ẩn danh hoàn toàn trên mạng?', img='VPN network diagram',
d='VPN tạo một "đường hầm" mã hóa giữa thiết bị của bạn và máy chủ VPN. Nó hữu ích khi dùng Wi-Fi công cộng, nhưng không phải tấm áo tàng hình như quảng cáo.',
tags=['VPN', 'bảo mật', 'quyền riêng tư', 'Wi-Fi công cộng'], src=[E('Virtual_private_network'), W('Mạng_riêng_ảo')],
b='''
Quảng cáo ứng dụng **VPN** xuất hiện khắp nơi, hứa hẹn "bảo mật tuyệt đối", "ẩn danh 100%". Vậy VPN thực sự là gì, làm được gì và không làm được gì?

## VPN – mạng riêng ảo

**VPN** (Virtual Private Network – mạng riêng ảo) ban đầu được tạo ra để nhân viên làm việc từ xa có thể **kết nối an toàn vào mạng nội bộ** của công ty qua Internet.

Khi bật VPN:

1. Thiết bị của bạn tạo một **đường hầm mã hóa** tới máy chủ VPN.
2. Mọi dữ liệu đi qua đường hầm này đều được **mã hóa**.
3. Máy chủ VPN thay mặt bạn truy cập trang web, rồi gửi kết quả về qua đường hầm.

Trang web bạn truy cập chỉ thấy **địa chỉ IP của máy chủ VPN**, không thấy IP thật của bạn.

## VPN có ích khi nào?

- **Dùng Wi-Fi công cộng** ở quán cà phê, sân bay, khách sạn: VPN giúp người dùng chung mạng hoặc kẻ giả mạo điểm phát Wi-Fi khó nghe lén dữ liệu.
- **Làm việc từ xa**: truy cập hệ thống nội bộ của công ty an toàn.
- **Che IP** với trang web bạn truy cập.

## VPN **không** làm được gì?

- **Không ẩn danh hoàn toàn**: nhà cung cấp VPN có thể thấy toàn bộ lưu lượng của bạn. Bạn chỉ đang chuyển niềm tin từ nhà mạng sang công ty VPN.
- **Không chống được lừa đảo**: nếu bạn tự nhập mật khẩu vào trang web giả mạo, VPN không cứu được.
- **Không chống virus, mã độc**.
- **Không xóa dấu vết khi đăng nhập**: khi bạn đăng nhập Facebook, Google, họ vẫn biết đó là bạn.

Ngày nay, phần lớn trang web đã dùng **HTTPS** (biểu tượng ổ khóa), nên nội dung bạn gửi đã được mã hóa ngay cả khi không có VPN. VPN bổ sung thêm một lớp bảo vệ, chủ yếu che giấu **bạn đang truy cập trang nào** khỏi người dùng chung mạng.

## Cẩn thận với VPN miễn phí

Vận hành máy chủ VPN tốn tiền. Một số ứng dụng VPN **miễn phí** kiếm lời bằng cách:

- Thu thập và **bán dữ liệu duyệt web** của người dùng.
- Chèn **quảng cáo**, thậm chí cài kèm phần mềm độc hại.

Nhiều nghiên cứu bảo mật đã phát hiện các ứng dụng VPN miễn phí có lỗ hổng nghiêm trọng hoặc rò rỉ dữ liệu.

## Lời khuyên

- Nếu cần VPN, hãy chọn nhà cung cấp **uy tín**, có chính sách **không lưu nhật ký** rõ ràng và đã được kiểm toán độc lập.
- Doanh nghiệp nên dùng VPN do bộ phận IT cấu hình.
- Tuân thủ **quy định pháp luật** và điều khoản dịch vụ khi sử dụng.
- Quan trọng hơn VPN: **cập nhật phần mềm**, dùng **mật khẩu mạnh**, bật **xác thực hai lớp** và cảnh giác với đường link lạ.
'''),

dict(c=C, t='Đèn giao thông ra đời thế nào và vì sao lại là đỏ, vàng, xanh?', img='traffic light',
d='Chiếc đèn giao thông đầu tiên trên thế giới chạy bằng khí đốt và từng phát nổ. Từ đó đến nay, hệ thống ba màu đã thay đổi thế nào để điều khiển hàng triệu ngã tư?',
tags=['đèn giao thông', 'lịch sử phát minh', 'an toàn giao thông'], src=[E('Traffic_light'), W('Đèn_giao_thông'), E('Garrett_Morgan')],
b='''
Ngày nay, đèn giao thông có mặt ở hầu hết các ngã tư thành phố. Nhưng ít ai biết rằng chiếc đèn đầu tiên trên thế giới từng **phát nổ** chỉ sau vài tuần hoạt động.

## Chiếc đèn khí đốt ở London (1868)

Ngày **10/12/1868**, một chiếc đèn tín hiệu được lắp trước tòa nhà Quốc hội Anh ở London. Nó do kỹ sư đường sắt **John Peake Knight** thiết kế, mượn ý tưởng từ tín hiệu đường sắt:

- Ban ngày, cảnh sát điều khiển hai **cánh tay semaphore** giơ lên hoặc hạ xuống.
- Ban đêm, dùng **đèn khí đốt** màu đỏ và xanh lục.

Chỉ khoảng một tháng sau, đèn bị **rò khí và phát nổ**, làm bị thương viên cảnh sát điều khiển. Dự án bị dừng lại.

## Đèn điện và đèn ba màu

- Năm **1912**, ở thành phố Salt Lake (Mỹ), cảnh sát Lester Wire làm một chiếc đèn điện đỏ – xanh đơn giản.
- Năm **1914**, đèn giao thông điện được lắp ở Cleveland (Mỹ).
- Năm **1920**, cảnh sát **William Potts** ở Detroit tạo ra đèn **ba màu** có thêm **màu vàng** để báo hiệu "chuẩn bị dừng".
- Năm **1923**, nhà phát minh **Garrett Morgan** được cấp bằng sáng chế cho một thiết bị tín hiệu có vị trí "dừng tất cả các hướng" – ý tưởng giúp giảm va chạm ở ngã tư.

## Vì sao chọn đỏ, vàng, xanh?

- **Đỏ** có bước sóng dài, ít bị tán xạ, **nhìn thấy từ xa** và trong sương mù. Đỏ cũng đã gắn với nguy hiểm, "dừng lại" từ lâu, đặc biệt trong tín hiệu đường sắt.
- **Xanh lục** dễ phân biệt rõ với đỏ.
- **Vàng** nằm giữa, dễ nhận ra và mang ý nghĩa cảnh báo.

Thứ tự đèn cũng được quy chuẩn: đèn đỏ thường ở **trên cùng** (khi treo dọc), để người **mù màu** vẫn nhận biết được dựa vào vị trí.

## Đèn giao thông ngày nay thông minh hơn

- Dùng bóng **LED** sáng, bền, tiết kiệm điện.
- Có **đồng hồ đếm ngược** giúp người lái chủ động.
- Nhiều nơi dùng **cảm biến, camera** đếm phương tiện, tự điều chỉnh thời gian đèn theo lưu lượng thực tế.
- Hệ thống **"làn sóng xanh"** đồng bộ các đèn liên tiếp, giúp xe đi đều tốc độ gặp nhiều đèn xanh.

## Ghi nhớ khi tham gia giao thông

Theo quy định tại Việt Nam: **đèn xanh** được đi; **đèn vàng** phải dừng lại trước vạch dừng, trừ trường hợp đã đi quá vạch thì được đi tiếp; **đèn đỏ** cấm đi. Đèn vàng nhấp nháy nghĩa là được đi nhưng phải giảm tốc độ, chú ý quan sát và nhường đường. Vượt đèn đỏ không chỉ bị phạt nặng mà còn là nguyên nhân của nhiều tai nạn nghiêm trọng.
'''),

dict(c=C, t='Súng bắn tốc độ của cảnh sát giao thông đo vận tốc xe thế nào?', img='police speed radar gun',
d='Chỉ trong tích tắc, máy bắn tốc độ có thể biết xe bạn đang chạy bao nhiêu km/h từ khoảng cách hàng trăm mét. Thiết bị dùng radar Doppler hoặc tia laser.',
tags=['bắn tốc độ', 'radar', 'hiệu ứng Doppler', 'lidar', 'giao thông'], src=[E('Radar_speed_gun'), E('Doppler_effect'), E('Lidar_traffic_enforcement')],
b='''
Trên các tuyến quốc lộ, cao tốc, cảnh sát giao thông thường dùng **máy bắn tốc độ** để phát hiện xe chạy quá tốc độ cho phép. Thiết bị này hoạt động dựa trên hai công nghệ chính: **radar** và **laser (lidar)**.

## Radar và hiệu ứng Doppler

Bạn có để ý khi xe cứu thương chạy về phía mình, tiếng còi nghe **cao hơn**, khi chạy ra xa lại nghe **trầm hơn**? Đó là **hiệu ứng Doppler**: khi nguồn phát sóng chuyển động, tần số sóng mà ta nhận được bị thay đổi.

Súng radar áp dụng đúng nguyên lý này với **sóng vô tuyến**:

1. Máy phát ra sóng radar có **tần số xác định** về phía xe.
2. Sóng dội vào xe và phản xạ trở lại.
3. Nếu xe chạy **lại gần**, sóng phản xạ có tần số **cao hơn**; nếu chạy **ra xa**, tần số **thấp hơn**.
4. Máy đo độ chênh lệch tần số và tính ra **tốc độ của xe**.

Toàn bộ quá trình chỉ mất một phần nhỏ của giây. Nhược điểm: chùm radar khá **rộng**, nên khi nhiều xe đi gần nhau, cần kỹ năng để xác định xe nào bị đo.

## Súng laser (lidar) – chính xác từng xe

Súng laser phát ra những **xung ánh sáng hồng ngoại** rất ngắn và đo thời gian xung đi tới xe rồi dội về:

- Biết thời gian và tốc độ ánh sáng, máy tính ra **khoảng cách** tới xe.
- Bắn **hàng chục đến hàng trăm xung** trong chưa tới một giây, máy thấy khoảng cách thay đổi bao nhiêu và tính ra **tốc độ**.

Chùm laser rất **hẹp** (chỉ vài chục cm ở khoảng cách vài trăm mét), nên có thể nhắm chính xác vào **một xe cụ thể**, thậm chí vào biển số. Nhiều máy hiện đại còn **chụp ảnh, quay video** kèm thông tin tốc độ, thời gian, vị trí để làm bằng chứng.

## Camera đo tốc độ trung bình

Ngoài súng cầm tay, nhiều tuyến cao tốc trên thế giới và tại Việt Nam đã dùng hệ thống **camera đo tốc độ trung bình**: camera tại hai điểm cách nhau một đoạn đường ghi lại biển số và thời điểm xe đi qua. Lấy quãng đường chia cho thời gian, hệ thống biết tốc độ trung bình của xe – dù tài xế có giảm tốc khi thấy camera thì cũng không "lách" được.

## Máy đo phải được kiểm định

Để kết quả có giá trị pháp lý, thiết bị đo tốc độ phải được **kiểm định định kỳ** bởi cơ quan có thẩm quyền về đo lường. Người vi phạm có quyền đề nghị xem kết quả đo.

**Lời khuyên** tốt nhất vẫn là chạy đúng tốc độ quy định: tốc độ càng cao, quãng đường phanh càng dài và hậu quả va chạm càng nghiêm trọng.
'''),

dict(c=C, t='CAPTCHA là gì? Vì sao trang web bắt bạn chọn ảnh có đèn giao thông?', img='reCAPTCHA checkbox',
d='"Tôi không phải người máy" – ô vuông quen thuộc ấy là một bài kiểm tra Turing thu nhỏ giúp phân biệt người thật với phần mềm tự động.',
tags=['CAPTCHA', 'bảo mật web', 'bot', 'trí tuệ nhân tạo'], src=[E('CAPTCHA'), E('ReCAPTCHA'), E('Turing_test')],
b='''
Khi đăng ký tài khoản hay đăng nhập nhiều lần, bạn có thể bị yêu cầu gõ lại những chữ cái méo mó, hoặc **chọn tất cả ô có đèn giao thông, xe buýt, vạch qua đường**. Đó là **CAPTCHA**.

## CAPTCHA nghĩa là gì?

CAPTCHA là viết tắt của "**C**ompletely **A**utomated **P**ublic **T**uring test to tell **C**omputers and **H**umans **A**part" – tạm dịch: **bài kiểm tra Turing tự động công khai để phân biệt máy tính và con người**. Thuật ngữ được nhóm nghiên cứu tại Đại học Carnegie Mellon (Mỹ), trong đó có **Luis von Ahn**, đặt ra vào khoảng năm **2000–2003**.

Tên gọi dựa trên **phép thử Turing** do nhà toán học Alan Turing đề xuất năm 1950: một cách đánh giá máy có thể "suy nghĩ" giống người hay không.

## Vì sao cần CAPTCHA?

Các **bot** (phần mềm tự động) có thể:

- Tạo hàng nghìn **tài khoản giả** để spam, lừa đảo.
- **Dò mật khẩu** bằng cách thử liên tục.
- **Mua vé, săn hàng** khuyến mãi tự động, khiến người thật không mua được.
- **Gửi bình luận rác**, quảng cáo tràn lan.

CAPTCHA đặt ra một nhiệm vụ **dễ với người nhưng khó với máy** để chặn bot.

## Từ chữ méo đến "ô vuông thần kỳ"

- **Chữ méo mó**: máy đọc chữ (OCR) thời ấy rất khó nhận diện chữ bị bóp méo, có nhiễu.
- **reCAPTCHA** (2007): người dùng gõ những từ mà máy không đọc được khi **số hóa sách và báo cũ**. Mỗi lần bạn vượt qua, bạn vô tình giúp số hóa sách. Google mua lại reCAPTCHA năm 2009.
- **Chọn hình ảnh**: chọn ô có xe, đèn giao thông… Câu trả lời của người dùng cũng có thể giúp cải thiện dữ liệu cho các hệ thống nhận diện hình ảnh.
- **Ô "Tôi không phải người máy"**: hệ thống phân tích **cách bạn di chuột**, lịch sử duyệt web, thời gian thao tác… để đoán bạn là người hay máy. Nếu "nghi ngờ", mới hiện bài kiểm tra hình ảnh.
- **CAPTCHA vô hình**: nhiều trang hiện nay chấm điểm rủi ro ngầm phía sau, người dùng gần như không thấy gì.

## Cuộc đua với AI

Trí tuệ nhân tạo ngày càng giỏi đọc chữ, nhận diện ảnh, nên nhiều kiểu CAPTCHA cũ đã **bị AI vượt qua** dễ dàng – thậm chí nhanh và chính xác hơn người. Vì vậy, các hệ thống mới dựa nhiều hơn vào **phân tích hành vi** và tín hiệu từ thiết bị, thay vì chỉ một câu đố.

## Lưu ý về khả năng tiếp cận

CAPTCHA hình ảnh có thể gây khó khăn cho **người khiếm thị** hoặc người lớn tuổi. Các trang web tốt nên cung cấp **lựa chọn âm thanh** hoặc phương thức xác minh khác để không bỏ rơi ai.
'''),
]
write(items, '2026-12-09')
