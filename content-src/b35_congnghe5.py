from mk import write, E, W

items = [
dict(c='cong-nghe', t='Bếp từ nấu nóng nồi mà mặt bếp không nóng đỏ – bí mật là gì?', img='induction cooktop',
d='Bếp từ không tự nóng lên để truyền nhiệt như bếp gas. Nó dùng từ trường biến đổi để làm chính đáy nồi tự sinh nhiệt.',
tags=['bếp từ', 'cảm ứng điện từ', 'đồ gia dụng'], src=[E('Induction_cooking'), E('Eddy_current')],
b='''
Đặt tay lên mặt bếp từ đang bật mà không có nồi, bạn hầu như không thấy nóng. Thế nhưng đặt nồi lên, nước sôi nhanh hơn cả bếp gas. Bếp từ hoạt động dựa trên một hiện tượng vật lý được **Michael Faraday** khám phá năm **1831**: **cảm ứng điện từ**.

## Bên dưới mặt kính

Dưới lớp mặt kính gốm của bếp từ là một **cuộn dây đồng**. Khi bật bếp, dòng điện xoay chiều tần số cao, khoảng **20.000–100.000 lần mỗi giây**, chạy qua cuộn dây, tạo ra một **từ trường biến đổi liên tục**.

## Đáy nồi tự nóng lên

Khi đặt nồi bằng vật liệu **nhiễm từ** (như gang, thép) lên bếp, từ trường biến đổi tạo ra những dòng điện xoáy nhỏ ngay trong đáy nồi, gọi là **dòng điện Foucault**. Kim loại có điện trở nên dòng điện này sinh ra **nhiệt**. Ngoài ra, các vùng từ tính trong thép liên tục đảo chiều cũng tạo thêm nhiệt.

Nói cách khác, **chính đáy nồi** là nguồn nhiệt. Mặt bếp chỉ ấm lên vì bị nồi nóng truyền ngược lại.

## Vì sao phải dùng nồi đúng loại?

- Nồi **nhôm, đồng, thủy tinh, sứ** không nhiễm từ nên bếp không nhận hoặc nóng rất kém.
- Cách kiểm tra đơn giản: **đưa nam châm lại gần đáy nồi**. Nếu nam châm hút chặt, nồi dùng được cho bếp từ.
- Nhiều nồi inox hiện nay có **đáy từ** nhiều lớp để dùng được trên mọi loại bếp.

## Ưu điểm của bếp từ

- **Hiệu suất cao:** khoảng **85–90%** năng lượng truyền vào nồi, so với chỉ khoảng 40% của bếp gas.
- **Nấu nhanh:** đun sôi nước nhanh hơn đáng kể.
- **An toàn:** không có lửa trần, không rò rỉ khí gas, tự ngắt khi nhấc nồi ra.
- **Dễ vệ sinh:** mặt kính phẳng, thức ăn tràn ra không bị cháy khét.
- **Mát bếp:** ít nhiệt thất thoát ra không khí, rất hợp với khí hậu nóng.

## Bếp từ và bếp hồng ngoại khác nhau thế nào?

**Bếp hồng ngoại** dùng mâm nhiệt phát sáng đỏ để làm nóng mặt kính rồi truyền sang nồi, nên dùng được mọi loại nồi nhưng mặt bếp **rất nóng** và hiệu suất thấp hơn.

## Có hại cho sức khỏe?

Từ trường của bếp từ giảm rất nhanh theo khoảng cách. Các tổ chức an toàn điện cho rằng bếp từ an toàn khi sử dụng đúng cách. Tuy nhiên, người đeo **máy tạo nhịp tim** nên hỏi ý kiến bác sĩ và giữ khoảng cách tối thiểu theo khuyến cáo của nhà sản xuất.
'''),

dict(c='cong-nghe', t='Thanh toán chạm bằng thẻ và điện thoại hoạt động ra sao? Có an toàn không?', img='contactless payment NFC',
d='Chỉ cần chạm thẻ hay điện thoại vào máy POS là thanh toán xong. Công nghệ NFC và mã thanh toán dùng một lần giúp giao dịch nhanh mà vẫn an toàn.',
tags=['NFC', 'thanh toán không tiếp xúc', 'ngân hàng'], src=[E('Near-field_communication'), E('Contactless_payment'), E('Tokenization_(data_security)')],
b='''
Ngày nay, ở siêu thị hay cửa hàng tiện lợi, nhiều người chỉ cần **chạm** thẻ ngân hàng hoặc điện thoại vào máy thanh toán. Một tiếng "bíp" là xong. Đằng sau đó là công nghệ **NFC** cùng nhiều lớp bảo mật.

## NFC là gì?

**NFC** (giao tiếp trường gần) là công nghệ truyền dữ liệu không dây ở khoảng cách **rất ngắn**, thường **dưới 4 cm**. Nó dựa trên nguyên lý **cảm ứng điện từ**.

Máy POS phát ra một từ trường nhỏ. Khi thẻ ngân hàng lại gần, ăng-ten cuộn dây giấu trong thẻ nhận năng lượng từ từ trường đó, đủ để **cấp điện cho con chip** trong thẻ hoạt động. Vì vậy, thẻ không cần pin.

Thẻ có biểu tượng **bốn vạch sóng cong** là thẻ hỗ trợ thanh toán không tiếp xúc.

## Mỗi lần chạm là một mã khác nhau

Khi bạn chạm thẻ, chip **không gửi đi** toàn bộ thông tin thẻ như dải từ ngày xưa. Thay vào đó, nó tạo ra một **mã xác thực dùng một lần** cho riêng giao dịch đó. Kẻ gian có lấy được mã này cũng **không dùng lại được**.

## Điện thoại còn an toàn hơn

Khi thêm thẻ vào **Apple Pay, Google Pay** hay **Samsung Pay**, số thẻ thật được thay bằng một **số thẻ đại diện (token)** chỉ dành cho thiết bị đó.

- Cửa hàng **không bao giờ thấy** số thẻ thật của bạn.
- Mỗi lần thanh toán đều cần xác thực bằng **vân tay, khuôn mặt** hoặc mã PIN.
- Nếu mất điện thoại, bạn có thể **xóa token từ xa** mà không cần khóa thẻ.

## Có bị "quẹt trộm" khi đi ngoài đường?

Về lý thuyết, kẻ gian có thể mang máy đọc lại gần ví bạn ở nơi đông người. Nhưng trên thực tế, rủi ro **rất thấp** vì:

- Khoảng cách đọc cực ngắn, phải gần như chạm vào.
- Kẻ gian phải có tài khoản cửa hàng được ngân hàng cấp phép, nên dễ bị truy vết.
- Giao dịch chạm thường có **hạn mức**. Ở Việt Nam, giao dịch vượt hạn mức sẽ yêu cầu nhập PIN.

## Lời khuyên an toàn

- **Bật thông báo biến động số dư** để phát hiện giao dịch lạ ngay lập tức.
- Đặt **hạn mức thanh toán** phù hợp trên ứng dụng ngân hàng.
- Khóa thẻ ngay trên ứng dụng nếu mất thẻ.
- Không đưa thẻ cho người khác cầm đi khuất tầm mắt.
- **Không bao giờ cung cấp mã OTP** cho bất kỳ ai, kể cả người xưng là nhân viên ngân hàng.

NFC còn được dùng để quẹt thẻ đi xe buýt, metro, mở khóa cửa khách sạn và ghép nối nhanh tai nghe với điện thoại.
'''),

dict(c='cong-nghe', t='Điều hòa inverter tiết kiệm điện bằng cách nào?', img='air conditioner outdoor unit',
d='Điều hòa thường bật tắt máy nén liên tục, còn điều hòa inverter điều chỉnh tốc độ máy nén một cách êm ái. Nhờ vậy nó tiết kiệm điện đáng kể khi chạy lâu.',
tags=['điều hòa', 'inverter', 'tiết kiệm điện'], src=[E('Air_conditioning'), E('Inverter_compressor')],
b='''
Khi mua điều hòa, người bán thường giới thiệu "máy inverter tiết kiệm điện 30–60%". Inverter là gì và có thật sự tiết kiệm như vậy không?

## Điều hòa làm lạnh thế nào?

Điều hòa không tạo ra "hơi lạnh", mà **chuyển nhiệt** từ trong phòng ra ngoài trời nhờ một chất gọi là **môi chất lạnh (gas)**.

1. Ở dàn lạnh trong phòng, môi chất bay hơi và **hút nhiệt** từ không khí.
2. **Máy nén** ở dàn nóng nén môi chất lại, làm nó nóng lên.
3. Dàn nóng ngoài trời **thải nhiệt** ra không khí bên ngoài.
4. Môi chất được hạ áp và quay lại dàn lạnh, lặp lại chu trình.

Máy nén là bộ phận **tốn điện nhất** của điều hòa.

## Điều hòa thường: bật – tắt

Điều hòa thường có máy nén chỉ chạy ở **một tốc độ**. Khi phòng đủ lạnh, máy nén **tắt hẳn**. Khi nhiệt độ tăng lên, nó lại **bật** chạy hết công suất.

Mỗi lần khởi động, máy nén tốn rất nhiều điện, kêu to hơn và nhiệt độ phòng dao động lên xuống.

## Điều hòa inverter: chạy chậm mà đều

Công nghệ **inverter** dùng mạch điện tử thay đổi **tần số dòng điện** cấp cho máy nén, từ đó điều chỉnh tốc độ quay của nó.

- Lúc mới bật, máy nén chạy **thật nhanh** để làm lạnh phòng nhanh chóng.
- Khi gần đạt nhiệt độ cài đặt, máy nén **giảm tốc** và chạy ở mức thấp để duy trì, thay vì tắt hẳn.

Giống như lái xe: giữ đều tốc độ trên đường cao tốc tốn ít xăng hơn so với liên tục đạp ga rồi phanh.

## Có thật sự tiết kiệm?

Mức tiết kiệm phụ thuộc vào cách dùng:

- Nếu dùng **nhiều giờ liên tục** mỗi ngày, như phòng ngủ ban đêm hay văn phòng, inverter tiết kiệm điện **rõ rệt**, thường khoảng **30–50%**.
- Nếu chỉ bật **ngắn**, khoảng 1–2 giờ, lợi ích không nhiều vì máy chủ yếu chạy ở công suất cao.

Điều hòa inverter cũng **êm hơn**, nhiệt độ ổn định hơn nhưng giá thành cao hơn và sửa chữa bo mạch tốn kém hơn.

## Mẹo dùng điều hòa tiết kiệm

- Đặt nhiệt độ **26–28°C**. Mỗi độ hạ thấp hơn có thể làm tăng điện tiêu thụ khoảng vài phần trăm.
- **Kết hợp quạt** để không khí lạnh lan tỏa đều.
- **Đóng kín cửa**, che rèm tránh nắng trực tiếp.
- **Vệ sinh lưới lọc** 2–4 tuần một lần và bảo dưỡng định kỳ.
- Đặt dàn nóng ở nơi **thoáng gió**, tránh nắng chiếu trực tiếp.
- Chọn máy có **nhãn năng lượng** nhiều sao.
'''),

dict(c='cong-nghe', t='Drone giữ thăng bằng và bay lơ lửng như thế nào?', img='quadcopter drone flying',
d='Một chiếc drone bốn cánh không có bánh lái hay cánh đuôi. Nó điều khiển mọi chuyển động chỉ bằng cách thay đổi tốc độ của từng cánh quạt, hàng trăm lần mỗi giây.',
tags=['drone', 'flycam', 'cảm biến'], src=[E('Quadcopter'), E('Unmanned_aerial_vehicle'), E('Inertial_measurement_unit')],
b='''
Drone, hay **flycam**, ngày nay được dùng để quay phim cưới, phun thuốc trừ sâu, giao hàng và trình diễn ánh sáng. Điều kỳ diệu là một chiếc drone bốn cánh có thể đứng yên giữa không trung dù gió thổi.

## Bốn cánh quạt, hai chiều quay

Drone phổ biến nhất là loại **bốn cánh** (quadcopter). Điểm quan trọng: hai cánh quay **theo chiều kim đồng hồ**, hai cánh còn lại quay **ngược chiều**, xếp chéo nhau.

Mỗi cánh quạt khi quay không chỉ tạo lực nâng mà còn tạo một lực xoắn làm thân máy có xu hướng quay ngược lại. Hai cặp cánh quay ngược chiều giúp các lực xoắn **triệt tiêu nhau**, giữ cho drone không xoay vòng.

## Điều khiển chỉ bằng tốc độ cánh

Drone không có bánh lái. Mọi chuyển động đều do **thay đổi tốc độ** của từng cánh:

- **Bay lên/hạ xuống:** cả bốn cánh cùng tăng hoặc giảm tốc.
- **Nghiêng tới trước:** hai cánh sau quay nhanh hơn hai cánh trước, thân máy chúi về trước và lực đẩy kéo drone đi tới.
- **Sang trái/phải:** tương tự, thay đổi tốc độ giữa hai bên.
- **Xoay tại chỗ:** tăng tốc cặp cánh quay cùng chiều và giảm tốc cặp còn lại, lực xoắn mất cân bằng làm drone xoay.

## Bộ não và các giác quan

Con người không thể tự điều chỉnh bốn động cơ nhanh đến mức giữ drone ổn định. Việc này do **bộ điều khiển bay** đảm nhận, với các cảm biến:

- **Con quay hồi chuyển và gia tốc kế:** đo độ nghiêng và chuyển động hàng trăm đến hàng nghìn lần mỗi giây.
- **Khí áp kế:** đo độ cao dựa vào áp suất không khí.
- **GPS và la bàn:** xác định vị trí, giúp drone **tự giữ vị trí** khi có gió và **tự bay về** điểm cất cánh khi mất sóng hoặc sắp hết pin.
- **Cảm biến tránh vật cản:** camera hoặc cảm biến hồng ngoại ở các mặt máy.

Bộ điều khiển liên tục so sánh trạng thái thực tế với trạng thái mong muốn và điều chỉnh tốc độ từng động cơ.

## Ứng dụng tại Việt Nam

- **Nông nghiệp:** drone phun thuốc, rải phân, gieo hạt trên đồng lúa miền Tây, nhanh hơn nhiều lần so với làm thủ công.
- **Trình diễn ánh sáng:** hàng nghìn drone xếp hình trên bầu trời trong các dịp lễ lớn.
- **Cứu hộ, khảo sát:** kiểm tra đường điện, cầu, theo dõi sạt lở, tìm người mất tích.

## Lưu ý pháp luật

Tại Việt Nam, bay flycam cần tuân thủ quy định về quản lý tàu bay không người lái, không bay gần **sân bay, khu quân sự** và khu vực cấm bay. Hãy tìm hiểu quy định và xin phép khi cần trước khi cất cánh.
'''),

dict(c='cong-nghe', t='Vì sao mạng xã hội "biết" bạn thích xem gì?', img='social media feed smartphone',
d='Mỗi lượt xem, thích, dừng lại vài giây đều được ghi nhận. Thuật toán gợi ý dùng những tín hiệu đó để chọn nội dung giữ bạn lại lâu nhất.',
tags=['mạng xã hội', 'thuật toán', 'trí tuệ nhân tạo'], src=[E('Recommender_system'), E('Filter_bubble')],
b='''
Bạn vừa xem vài video về nấu ăn, và ngay lập tức bảng tin tràn ngập món ngon. Bạn dừng lại lâu hơn một chút ở video chú mèo, và hôm sau toàn là mèo. Đó là thành quả của **hệ thống gợi ý**, trái tim của mọi mạng xã hội hiện đại.

## Mọi hành động đều là dữ liệu

Thuật toán ghi nhận rất nhiều **tín hiệu** từ bạn:

- Bạn **thích, bình luận, chia sẻ, lưu** bài nào.
- Bạn **xem bao lâu**, xem hết hay lướt qua ngay. Đây là tín hiệu rất mạnh.
- Bạn **xem lại** video nào nhiều lần.
- Bạn **theo dõi** ai, tìm kiếm gì.
- Thời điểm, thiết bị, vị trí.

## Thuật toán chọn nội dung thế nào?

**1. Lọc theo người giống bạn**
Nếu nhiều người có sở thích giống bạn cùng thích một video, khả năng cao bạn cũng thích nó. Đây gọi là **lọc cộng tác**.

**2. Lọc theo nội dung**
Hệ thống phân tích nội dung bạn hay xem (chủ đề, âm thanh, hình ảnh, từ khóa) để tìm những nội dung tương tự.

**3. Dự đoán và xếp hạng**
Các mô hình **học máy** dự đoán xác suất bạn sẽ xem hết, bấm thích hay chia sẻ mỗi nội dung. Những nội dung có điểm cao nhất được đưa lên đầu bảng tin.

Mục tiêu chính của nhiều nền tảng là **giữ bạn ở lại càng lâu càng tốt**, vì thời gian xem càng dài thì càng hiển thị được nhiều quảng cáo.

## Mặt trái

- **Bong bóng lọc:** bạn chỉ thấy những quan điểm giống mình, ít tiếp xúc với góc nhìn khác.
- **Nội dung gây sốc lan nhanh:** bài viết gây phẫn nộ, giật gân thường thu hút tương tác mạnh nên dễ được đẩy lên.
- **Khó dứt ra:** cuộn mãi không có điểm dừng khiến nhiều người mất hàng giờ mỗi ngày.

## Làm chủ bảng tin của bạn

- Dùng nút **"Không quan tâm"** hoặc ẩn những nội dung không muốn thấy.
- **Chủ động tìm kiếm** và theo dõi các trang chất lượng, đa dạng quan điểm.
- **Xóa lịch sử xem** nếu muốn "làm mới" gợi ý.
- Đặt **giới hạn thời gian** sử dụng trong cài đặt điện thoại.
- Tắt **tự động phát** video tiếp theo.

Thuật toán học từ chính hành vi của bạn. Thay đổi cách bạn tương tác, bảng tin của bạn cũng sẽ thay đổi theo.
'''),

dict(c='cong-nghe', t='Lừa đảo qua mạng: 7 dấu hiệu nhận biết tin nhắn, cuộc gọi giả mạo', img='phishing email warning',
d='Kẻ gian giả danh ngân hàng, công an, nhà mạng, người thân để chiếm đoạt tiền. Nhận ra những dấu hiệu chung giúp bạn tránh bẫy.',
tags=['lừa đảo trực tuyến', 'bảo mật', 'an toàn mạng'], src=[E('Phishing'), E('Social_engineering_(security)')],
b='''
Mỗi năm, người dùng Internet ở Việt Nam mất hàng nghìn tỷ đồng vì lừa đảo trực tuyến. Thủ đoạn liên tục thay đổi, nhưng hầu hết đều có những **dấu hiệu chung**. Kỹ thuật lừa người dùng tự tay cung cấp thông tin được gọi là **phishing**, hay "câu cá".

## 7 dấu hiệu cảnh báo

**1. Tạo cảm giác khẩn cấp**
"Tài khoản của bạn sẽ bị khóa trong 24 giờ", "Bạn có bưu phẩm vi phạm pháp luật". Kẻ gian muốn bạn hoảng loạn để không kịp suy nghĩ.

**2. Yêu cầu mã OTP, mật khẩu**
Ngân hàng, ví điện tử và cơ quan nhà nước **không bao giờ** yêu cầu bạn cung cấp mã OTP hay mật khẩu qua điện thoại, tin nhắn.

**3. Đường link lạ**
Tên miền nhái na ná trang thật, thêm bớt ký tự, đuôi lạ, hoặc là link rút gọn. Hãy kiểm tra kỹ địa chỉ trước khi bấm.

**4. Yêu cầu chuyển tiền gấp**
Giả làm người thân gặp nạn, sếp cần chuyển khoản gấp, hoặc tài khoản Facebook bạn bè bị hack nhắn mượn tiền.

**5. Mời gọi lợi nhuận "khủng"**
Việc nhẹ lương cao, làm nhiệm vụ like video nhận hoa hồng, đầu tư lãi suất vài phần trăm mỗi ngày.

**6. Giả danh cơ quan chức năng**
Gọi điện xưng là công an, viện kiểm sát, yêu cầu "chuyển tiền để xác minh" hoặc cài ứng dụng. Cơ quan chức năng **không làm việc qua điện thoại** theo kiểu này.

**7. Yêu cầu cài ứng dụng ngoài kho chính thức**
Đặc biệt là file đuôi **.apk** gửi qua tin nhắn. Những ứng dụng này có thể chiếm quyền điều khiển điện thoại và đọc trộm mã OTP.

## Chiêu mới: deepfake

Kẻ gian dùng trí tuệ nhân tạo **giả giọng nói, khuôn mặt** người quen trong cuộc gọi video ngắn, hình ảnh mờ, rồi viện cớ mạng yếu để cúp máy. Khi nhận yêu cầu chuyển tiền, hãy **gọi lại bằng số điện thoại quen thuộc** để xác minh.

## Nếu lỡ bị lừa

1. **Gọi ngay tổng đài ngân hàng** để khóa tài khoản, thẻ.
2. **Đổi mật khẩu** các tài khoản quan trọng, bật xác thực hai lớp.
3. Gỡ ứng dụng lạ, khôi phục cài đặt gốc điện thoại nếu cần.
4. **Trình báo cơ quan công an** gần nhất, kèm bằng chứng như tin nhắn, số tài khoản.
5. Cảnh báo người thân, bạn bè.

## Nguyên tắc vàng

**Dừng lại, kiểm tra, xác minh.** Không vội vàng, không bấm link lạ, không cung cấp OTP, không chuyển tiền khi chưa xác minh qua một kênh khác. Hãy chia sẻ kiến thức này với cha mẹ, ông bà, những người dễ trở thành mục tiêu của kẻ gian.
'''),

dict(c='cong-nghe', t='Máy chụp X-quang và CT nhìn xuyên cơ thể như thế nào?', img='CT scanner hospital',
d='Tia X đi xuyên qua mô mềm nhưng bị xương chặn lại, tạo nên tấm phim quen thuộc. Máy CT chụp hàng trăm góc rồi dùng máy tính dựng lại từng lát cắt cơ thể.',
tags=['X-quang', 'CT', 'y tế'], src=[E('X-ray'), E('CT_scan'), E('Wilhelm_Röntgen')],
b='''
Chỉ trong vài giây, bác sĩ có thể nhìn thấy xương gãy, phổi viêm hay khối u bên trong cơ thể mà không cần phẫu thuật. Đó là nhờ **tia X**, một trong những khám phá quan trọng nhất của y học hiện đại.

## Khám phá tình cờ

Tháng 11/**1895**, nhà vật lý Đức **Wilhelm Röntgen** thí nghiệm với ống phóng điện và nhận thấy một tấm màn huỳnh quang gần đó **phát sáng**, dù ống đã được bọc kín bằng giấy đen. Ông gọi loại tia bí ẩn này là **tia X**, vì "X" là ẩn số.

Bức ảnh X-quang đầu tiên nổi tiếng là **bàn tay vợ ông**, Anna Bertha, thấy rõ xương và chiếc nhẫn cưới. Röntgen nhận **giải Nobel Vật lý đầu tiên** năm 1901.

## Chụp X-quang hoạt động thế nào?

Tia X là sóng điện từ giống ánh sáng nhưng có **năng lượng cao hơn nhiều**, nên đi xuyên được qua cơ thể.

- **Mô mềm** như da, cơ, mỡ cho tia X đi qua dễ dàng.
- **Xương** chứa nhiều canxi, **hấp thụ** tia X mạnh.
- **Không khí** trong phổi gần như không cản tia X.

Phía sau cơ thể là tấm phim hoặc cảm biến kỹ thuật số. Chỗ tia X đi qua nhiều sẽ **tối**, chỗ bị cản sẽ **sáng**. Vì vậy xương hiện màu trắng, phổi màu đen.

## Máy CT: chụp lát cắt

X-quang thường cho ảnh **hai chiều**, các cơ quan chồng lên nhau. Năm **1971**, kỹ sư người Anh **Godfrey Hounsfield** chế tạo máy **chụp cắt lớp vi tính (CT)** đầu tiên. Ông đoạt giải Nobel Y học năm 1979 cùng nhà vật lý Allan Cormack.

Trong máy CT, bóng phát tia X và đầu thu **quay vòng quanh cơ thể**, chụp hàng trăm hình ảnh từ nhiều góc khác nhau. Máy tính tổng hợp lại thành các **lát cắt ngang** mỏng chỉ vài milimét, thậm chí dựng **hình ảnh 3D**.

CT giúp phát hiện xuất huyết não, khối u, tổn thương nội tạng sau tai nạn một cách nhanh chóng.

## Có nguy hiểm không?

Tia X là **bức xạ ion hóa**, có thể làm tổn hại DNA nếu tiếp xúc nhiều.

- Một lần chụp X-quang ngực có liều bức xạ rất thấp, tương đương khoảng **vài ngày** bức xạ tự nhiên ta vẫn nhận hằng ngày.
- Chụp CT có liều cao hơn nhiều, tương đương khoảng **vài tháng đến vài năm** bức xạ tự nhiên, tùy vùng chụp.

Lợi ích chẩn đoán thường lớn hơn rủi ro rất nhiều. Tuy nhiên, chỉ nên chụp khi có chỉ định của bác sĩ. **Phụ nữ mang thai** hoặc nghi ngờ có thai cần báo cho nhân viên y tế trước khi chụp.

**Chụp MRI** và **siêu âm** là những kỹ thuật khác không dùng tia X, được dùng khi cần tránh bức xạ.
'''),

dict(c='cong-nghe', t='Trợ lý ảo hiểu giọng nói của bạn bằng cách nào?', img='smart speaker voice assistant',
d='Từ "Hey Siri" đến "OK Google", trợ lý ảo phải biến âm thanh thành chữ, hiểu ý định rồi đáp lại bằng giọng nói. Tất cả diễn ra trong vài giây.',
tags=['trợ lý ảo', 'nhận dạng giọng nói', 'trí tuệ nhân tạo'], src=[E('Speech_recognition'), E('Virtual_assistant'), E('Speech_synthesis')],
b='''
"Hey Siri, mai trời có mưa không?" Chỉ vài giây sau, điện thoại đã trả lời. Để làm được điều tưởng chừng đơn giản này, trợ lý ảo phải vượt qua nhiều bước xử lý phức tạp.

## Bước 1: Luôn lắng nghe "từ đánh thức"

Điện thoại hay loa thông minh luôn có một con chip nhỏ, tiết kiệm năng lượng, liên tục nghe ngóng **từ đánh thức** như "Hey Siri" hay "OK Google". Việc nhận dạng này diễn ra **ngay trên thiết bị**.

Chỉ khi nhận ra từ đánh thức, thiết bị mới bắt đầu ghi âm và xử lý câu lệnh tiếp theo.

## Bước 2: Biến âm thanh thành chữ

Giọng nói được chuyển thành **tín hiệu số** và phân tích thành các đơn vị âm thanh nhỏ. Các mô hình **học sâu** được huấn luyện trên hàng triệu giờ ghi âm sẽ đoán xem bạn vừa nói từ gì.

Đây là bước khó vì mỗi người có **giọng, tốc độ, ngữ điệu** khác nhau, lại thêm tiếng ồn xung quanh. Với tiếng Việt, khó khăn còn nhân lên vì có **sáu thanh điệu** và nhiều phương ngữ Bắc, Trung, Nam. "Ma", "má", "mà", "mả", "mã", "mạ" khác nhau hoàn toàn về nghĩa.

## Bước 3: Hiểu ý định

Có được dòng chữ rồi, hệ thống **xử lý ngôn ngữ tự nhiên** phải hiểu bạn muốn gì:

- **Ý định:** hỏi thời tiết.
- **Thông tin chi tiết:** thời gian là "mai", địa điểm là vị trí hiện tại.

"Mai có mưa không?" và "Ngày mai có cần mang ô không?" khác câu chữ nhưng cùng một ý định.

## Bước 4: Tìm câu trả lời và nói lại

Trợ lý ảo gọi đến dịch vụ thời tiết, lấy dữ liệu, rồi soạn câu trả lời. Cuối cùng, công nghệ **tổng hợp giọng nói** chuyển văn bản thành âm thanh. Những giọng đọc hiện đại dùng AI nên nghe tự nhiên, có ngữ điệu, khác hẳn giọng "robot" ngày trước.

## Thế hệ mới: trợ lý dùng mô hình ngôn ngữ lớn

Những năm gần đây, các trợ lý ảo bắt đầu kết hợp **mô hình ngôn ngữ lớn**, giống công nghệ của các chatbot AI. Nhờ đó, chúng có thể trò chuyện tự nhiên hơn, hiểu câu hỏi phức tạp và nhớ ngữ cảnh cuộc hội thoại.

## Quyền riêng tư

- Kiểm tra và **xóa lịch sử ghi âm** trong phần cài đặt của tài khoản.
- **Tắt micro** của loa thông minh khi không cần dùng.
- Cân nhắc không dùng trợ lý ảo cho các thông tin nhạy cảm.
'''),

dict(c='cong-nghe', t='Máy ATM được phát minh thế nào và hoạt động ra sao?', img='ATM cash machine',
d='Chiếc máy rút tiền tự động đầu tiên ra đời ở London năm 1967 và dùng séc tẩm chất phóng xạ nhẹ. Ngày nay, ATM kết nối với hệ thống ngân hàng trong vài giây.',
tags=['ATM', 'ngân hàng', 'phát minh'], src=[E('Automated_teller_machine'), E('John_Shepherd-Barron')],
b='''
Rút tiền lúc nửa đêm từ một chiếc máy bên đường là điều quá quen thuộc. Nhưng chỉ cách đây hơn nửa thế kỷ, muốn rút tiền, bạn phải đến ngân hàng trong giờ hành chính và xếp hàng chờ giao dịch viên.

## Ý tưởng nảy ra trong bồn tắm

Kỹ sư người Anh **John Shepherd-Barron** kể rằng một ngày thứ Bảy, ông đến ngân hàng trễ một phút và cửa đã đóng. Trong lúc ngâm mình trong bồn tắm, ông nảy ra ý tưởng về một chiếc máy **nhả tiền** giống như máy bán sô-cô-la tự động.

Ngày **27/6/1967**, chiếc ATM đầu tiên của ông được ngân hàng **Barclays** lắp đặt tại một chi nhánh ở Enfield, phía bắc London.

## Chiếc ATM đầu tiên khác xa ngày nay

- Chưa có thẻ nhựa. Khách hàng dùng một loại **phiếu séc đặc biệt** tẩm chất **carbon-14** phóng xạ rất nhẹ để máy nhận dạng.
- Mỗi lần chỉ rút được tối đa **10 bảng Anh**.
- Mã PIN có **6 chữ số**. Nhưng vợ ông nói chỉ nhớ được 4 số, nên ông rút gọn lại. Từ đó, **mã PIN 4 số** trở thành tiêu chuẩn phổ biến.

## ATM hiện đại hoạt động thế nào?

1. Bạn đưa thẻ vào, máy **đọc chip** hoặc dải từ trên thẻ.
2. Bạn nhập **mã PIN**, được mã hóa ngay trên bàn phím.
3. ATM gửi yêu cầu qua mạng bảo mật tới **ngân hàng phát hành thẻ**. Nếu dùng thẻ khác ngân hàng, yêu cầu đi qua **hệ thống chuyển mạch** liên ngân hàng như **Napas** ở Việt Nam.
4. Ngân hàng kiểm tra số dư, mã PIN và trả lời trong vài giây.
5. Bộ phận đếm tiền dùng cảm biến để kiểm tra từng tờ, tránh nhả **dính hai tờ**, rồi nhả tiền ra.

## Rút tiền không cần thẻ

Nhiều ngân hàng hiện cho phép rút tiền bằng cách **quét mã QR** trên ứng dụng điện thoại, hoặc dùng mã rút tiền tạm thời. Một số ATM còn nhận diện khuôn mặt.

## Bảo vệ bản thân khi dùng ATM

- **Che bàn phím** khi nhập mã PIN.
- Kiểm tra khe đọc thẻ và bàn phím xem có thiết bị lạ gắn vào không. Kẻ gian có thể lắp **thiết bị đọc trộm thẻ** và camera nhỏ.
- Ưu tiên ATM ở nơi **sáng sủa, có camera an ninh**.
- Không nhờ người lạ giúp thao tác.
- Nếu máy **nuốt thẻ**, gọi ngay tổng đài ngân hàng từ điện thoại của bạn, không gọi số điện thoại được dán lên máy.

Năm 2005, John Shepherd-Barron được Nữ hoàng Anh trao huân chương vì những đóng góp cho ngành ngân hàng.
'''),
]

write(items, '2026-12-09')
