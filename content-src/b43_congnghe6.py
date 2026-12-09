from mk import write, E, W

items = [
dict(c='cong-nghe', t='Màn hình OLED khác LCD ở điểm nào?', img='OLED display pixels',
d='LCD cần đèn nền chiếu sáng từ phía sau, còn mỗi điểm ảnh OLED tự phát sáng. Nhờ vậy OLED có màu đen tuyệt đối, mỏng hơn và có thể uốn cong.',
tags=['OLED', 'LCD', 'màn hình'], src=[E('OLED'), E('Liquid-crystal_display')],
b='''
Khi mua điện thoại hay TV, bạn thường gặp hai cái tên: **LCD** và **OLED** (hay AMOLED). Chúng tạo ra hình ảnh theo những cách rất khác nhau.

## LCD: cửa chớp trước ngọn đèn

**LCD** (màn hình tinh thể lỏng) gồm nhiều lớp:

1. **Đèn nền** phía sau, ngày nay thường là đèn LED, chiếu ánh sáng trắng liên tục.
2. Các lớp **kính lọc phân cực** và **tinh thể lỏng**. Khi có điện áp, các phân tử tinh thể lỏng xoay đi, cho phép nhiều hay ít ánh sáng đi qua, giống như những chiếc **cửa chớp** siêu nhỏ.
3. **Bộ lọc màu** đỏ, lục, lam tạo màu cho từng điểm ảnh.

Vì đèn nền luôn bật, khi hiển thị màu **đen**, tinh thể lỏng chỉ chặn được phần lớn chứ không hoàn toàn. Ánh sáng vẫn lọt qua một chút, nên màu đen trên LCD thường hơi **xám**, nhất là khi xem trong phòng tối.

## OLED: mỗi điểm ảnh là một bóng đèn

**OLED** (điốt phát quang hữu cơ) dùng những lớp **hợp chất hữu cơ** tự phát sáng khi có dòng điện chạy qua.

Mỗi điểm ảnh trên màn hình OLED là một **nguồn sáng riêng biệt**, có thể bật, tắt và điều chỉnh độ sáng độc lập. Không cần đèn nền.

## Ưu điểm của OLED

- **Màu đen tuyệt đối:** điểm ảnh tắt hoàn toàn, nên độ tương phản gần như vô hạn.
- **Màu sắc rực rỡ**, góc nhìn rộng.
- **Mỏng và nhẹ** hơn vì không có lớp đèn nền.
- **Uốn cong, gập được:** điện thoại màn hình gập, TV cuộn được đều dùng OLED.
- **Tiết kiệm pin** khi hiển thị nhiều màu tối. Đó là lý do **chế độ tối** giúp tiết kiệm pin trên điện thoại OLED.
- **Phản hồi nhanh**, ít nhòe hình khi chơi game.

## Nhược điểm của OLED

- **Hiện tượng "bóng ma"** (burn-in): nếu một hình ảnh cố định như thanh trạng thái, logo kênh truyền hình hiển thị quá lâu, các điểm ảnh ở đó lão hóa nhanh hơn và để lại vết mờ.
- **Giá thành cao** hơn.
- Độ sáng tối đa của một số OLED thấp hơn LCD cao cấp.
- Một số màn hình OLED điều chỉnh độ sáng bằng cách **nhấp nháy** nhanh (PWM), có thể gây mỏi mắt ở người nhạy cảm.

## Ưu điểm của LCD

- **Giá rẻ**, bền, không lo burn-in.
- Có thể đạt **độ sáng rất cao**.
- Công nghệ **Mini LED** chia đèn nền thành hàng nghìn vùng nhỏ, giúp màu đen sâu hơn, thu hẹp khoảng cách với OLED.

## Nên chọn loại nào?

- Xem phim, chụp ảnh, muốn màu sắc đẹp: **OLED**.
- Dùng làm màn hình máy tính hiển thị nội dung tĩnh lâu, ngân sách hạn chế: **LCD** là lựa chọn hợp lý.

Mẹo giảm burn-in cho OLED: bật chế độ tối, tự động ẩn thanh điều hướng, không để độ sáng tối đa liên tục và dùng hình nền thay đổi.
'''),

dict(c='cong-nghe', t='Máy lọc nước RO hoạt động thế nào? Có loại bỏ hết khoáng chất?', img='reverse osmosis water filter',
d='Màng RO có lỗ lọc cực nhỏ, chỉ cho phân tử nước đi qua, loại bỏ hầu hết vi khuẩn, kim loại nặng và muối hòa tan. Nhưng nó cũng lọc mất phần lớn khoáng chất.',
tags=['máy lọc nước', 'thẩm thấu ngược', 'nước sạch'], src=[E('Reverse_osmosis'), E('Osmosis')],
b='''
Máy lọc nước **RO** đã trở thành thiết bị quen thuộc trong nhiều gia đình Việt. Chữ **RO** là viết tắt của **Reverse Osmosis**, nghĩa là **thẩm thấu ngược**.

## Thẩm thấu là gì?

Hãy tưởng tượng một chiếc bể được ngăn đôi bằng một **màng bán thấm**, màng chỉ cho phân tử nước đi qua, không cho muối đi qua. Một bên là nước ngọt, một bên là nước muối.

Theo tự nhiên, **nước sẽ di chuyển** từ bên nước ngọt sang bên nước muối để làm loãng nó. Hiện tượng này gọi là **thẩm thấu**. Rễ cây hút nước từ đất cũng nhờ thẩm thấu.

## Thẩm thấu ngược: ép nước đi "ngược chiều"

Nếu ta tác động một **áp lực đủ lớn** vào bên nước muối, nước sẽ bị ép đi theo chiều **ngược lại**: từ bên nước muối sang bên nước ngọt, để lại muối và tạp chất phía sau.

Trong máy lọc RO, một chiếc **bơm** tạo áp lực đẩy nước qua **màng RO**. Màng này có lỗ lọc cực nhỏ, khoảng **0,0001 micromet**, nhỏ hơn sợi tóc hàng trăm nghìn lần.

## Một máy RO gia đình gồm gì?

1. **Lõi lọc thô (PP):** giữ lại cặn bẩn, cát, rỉ sét.
2. **Lõi than hoạt tính:** hấp thụ **clo dư**, mùi, màu và một số hóa chất hữu cơ. Clo cần được loại bỏ trước vì nó làm hỏng màng RO.
3. **Màng RO:** trái tim của máy, loại bỏ phần lớn **vi khuẩn, virus, kim loại nặng** (asen, chì, thủy ngân), muối hòa tan.
4. **Các lõi chức năng** sau màng: bổ sung khoáng, tạo vị, có thể có đèn **UV** diệt khuẩn.

## Nước thải

Máy RO tạo ra **nước thải** chứa tạp chất bị loại bỏ. Với máy gia đình, tỷ lệ thường là khoảng **1 lít nước sạch cho 1–3 lít nước thải**. Nước thải này có thể tận dụng để **lau nhà, tưới cây** (nếu không quá mặn) hay **rửa xe**.

## Nước RO có mất hết khoáng chất?

Đúng là màng RO loại bỏ phần lớn **khoáng chất hòa tan** như canxi, magie. Nước sau màng RO gần như là **nước tinh khiết**.

Tuy nhiên, theo các chuyên gia dinh dưỡng, cơ thể lấy khoáng chất **chủ yếu từ thức ăn**, không phải từ nước uống. Với người có chế độ ăn cân đối, uống nước RO không gây thiếu khoáng.

Nhiều máy hiện nay có **lõi bổ sung khoáng** sau màng RO để cải thiện vị nước.

## Khi nào cần máy RO?

- Nguồn nước có **nhiễm mặn, nhiễm phèn, nhiễm asen** hoặc kim loại nặng, như nước giếng khoan ở một số vùng.
- Nước máy có mùi clo, đường ống cũ.

## Bảo dưỡng định kỳ

Lõi lọc bẩn có thể trở thành **nơi vi khuẩn sinh sôi**. Hãy thay lõi theo khuyến cáo của nhà sản xuất: lõi thô khoảng **3–6 tháng**, than hoạt tính khoảng **6–9 tháng**, màng RO khoảng **2–3 năm** tùy chất lượng nước.
'''),

dict(c='cong-nghe', t='Ô tô hybrid kết hợp động cơ xăng và điện như thế nào?', img='hybrid car engine electric motor',
d='Xe hybrid tận dụng thế mạnh của cả hai loại động cơ: điện chạy êm ở tốc độ thấp, xăng mạnh ở đường dài. Năng lượng khi phanh còn được thu hồi để sạc pin.',
tags=['xe hybrid', 'ô tô', 'tiết kiệm nhiên liệu'], src=[E('Hybrid_electric_vehicle'), E('Regenerative_braking'), E('Toyota_Prius')],
b='''
Xe **hybrid** (xe lai) sử dụng hai nguồn động lực: **động cơ xăng** truyền thống và **động cơ điện** chạy bằng pin. Năm **1997**, Toyota ra mắt **Prius**, mẫu xe hybrid sản xuất hàng loạt đầu tiên trên thế giới. Từ đó, xe hybrid ngày càng phổ biến.

## Vì sao cần kết hợp hai động cơ?

Mỗi loại động cơ có điểm mạnh riêng:

- **Động cơ điện:** tạo lực kéo mạnh ngay khi khởi động, êm ái, rất hiệu quả ở **tốc độ thấp** và khi dừng – đi liên tục trong phố.
- **Động cơ xăng:** hiệu quả nhất khi chạy ở **tốc độ ổn định**, thích hợp cho đường dài; nhưng tốn xăng và kém hiệu quả khi chạy chậm, kẹt xe.

Xe hybrid dùng máy tính để **phối hợp** hai động cơ một cách thông minh.

## Xe hybrid hoạt động ra sao?

**Khởi động và chạy chậm:** xe chủ yếu chạy bằng **động cơ điện**, gần như không tốn xăng, không ồn.

**Tăng tốc mạnh, leo dốc:** cả **hai động cơ cùng hoạt động** để có sức kéo tối đa.

**Chạy ổn định trên đường trường:** **động cơ xăng** đảm nhận chính, đồng thời có thể sạc thêm cho pin.

**Dừng đèn đỏ:** động cơ xăng **tự tắt** để tiết kiệm nhiên liệu.

## Phanh tái sinh: biến phanh thành điện

Ở xe thông thường, khi phanh, động năng của xe biến thành **nhiệt** ở má phanh và bị lãng phí.

Ở xe hybrid, khi bạn nhả ga hoặc đạp phanh, **động cơ điện đảo ngược** vai trò, hoạt động như một **máy phát điện**. Bánh xe quay làm máy phát tạo ra điện để **sạc lại pin**, đồng thời giúp xe giảm tốc. Đây gọi là **phanh tái sinh**.

Nhờ vậy, xe hybrid đặc biệt tiết kiệm khi đi trong **thành phố đông đúc**.

## Các loại hybrid

- **Hybrid nhẹ (MHEV):** động cơ điện nhỏ chỉ hỗ trợ, không tự chạy xe được.
- **Hybrid toàn phần (HEV):** có thể chạy bằng điện một quãng ngắn ở tốc độ thấp. Pin được sạc bằng động cơ xăng và phanh tái sinh, **không cần cắm sạc**.
- **Hybrid sạc ngoài (PHEV):** pin lớn hơn, có thể **cắm sạc** điện lưới, chạy thuần điện vài chục km, sau đó mới dùng xăng.

## Ưu và nhược điểm

**Ưu điểm:**
- **Tiết kiệm nhiên liệu** đáng kể, nhất là khi đi trong phố.
- Giảm khí thải.
- Không lo hết pin giữa đường như xe điện thuần túy.

**Nhược điểm:**
- **Giá cao hơn** xe xăng cùng phân khúc.
- Cấu tạo phức tạp hơn, có thêm pin và hệ thống điện.
- Tiết kiệm ít hơn khi chạy chủ yếu trên đường cao tốc.

Xe hybrid được xem là bước chuyển tiếp hợp lý trên con đường từ xe xăng sang **xe điện hoàn toàn**.
'''),

dict(c='cong-nghe', t='USB-C là gì và vì sao cả thế giới chuyển sang dùng nó?', img='USB-C cable connector',
d='USB-C là đầu cắm đối xứng cắm chiều nào cũng được, sạc nhanh, truyền dữ liệu và xuất hình ảnh. Từ cuối năm 2024, Liên minh châu Âu bắt buộc nhiều thiết bị phải dùng cổng này.',
tags=['USB-C', 'cáp sạc', 'chuẩn kết nối'], src=[E('USB-C'), E('USB'), E('Common_charger')],
b='''
Từng có thời mỗi chiếc điện thoại cần một loại sạc riêng, ngăn kéo nhà ai cũng lủng củng một mớ dây. Ngày nay, **USB-C** đang dần trở thành chiếc cáp "dùng chung cho tất cả".

## USB là gì?

**USB** (Universal Serial Bus, nghĩa là "cổng nối tiếp đa năng") ra mắt năm **1996** với mục tiêu thay thế hàng loạt cổng kết nối khác nhau trên máy tính: cổng chuột, bàn phím, máy in...

Qua nhiều năm, USB có nhiều kiểu đầu cắm: **USB-A** hình chữ nhật quen thuộc, **Mini-USB**, **Micro-USB** từng phổ biến trên điện thoại Android. Điểm chung khó chịu là bạn thường phải **xoay lại** vì cắm ngược.

## USB-C có gì đặc biệt?

USB-C được công bố năm **2014**:

- **Đối xứng:** cắm **chiều nào cũng vừa**, không còn cảnh lật đi lật lại.
- **Nhỏ gọn**, phù hợp với điện thoại mỏng.
- **Đa năng:** một cổng có thể vừa **sạc**, vừa **truyền dữ liệu**, vừa **xuất hình ảnh** ra màn hình, kết nối âm thanh.
- **Sạc nhanh** nhờ chuẩn **USB Power Delivery**, công suất có thể lên tới **240W**, đủ để sạc cả laptop chơi game.
- **Truyền dữ liệu tốc độ cao**, với chuẩn USB4 có thể lên tới **40–80 Gb/giây**.

## Lưu ý: không phải cáp USB-C nào cũng giống nhau

**USB-C** chỉ là **hình dạng đầu cắm**. Khả năng thật sự của cáp phụ thuộc vào **chuẩn** mà nó hỗ trợ:

- Có cáp chỉ sạc được, truyền dữ liệu **chậm** như USB 2.0.
- Có cáp hỗ trợ **sạc 100W** hoặc **240W**.
- Có cáp hỗ trợ **xuất hình 4K**, 8K.

Hãy xem kỹ thông số khi mua cáp, nhất là khi cần sạc laptop hoặc truyền dữ liệu lớn. Nên chọn cáp của thương hiệu uy tín, có chứng nhận, vì cáp kém chất lượng có thể gây nóng hoặc hỏng thiết bị.

## Liên minh châu Âu "ép" dùng chung

Năm **2022**, **Liên minh châu Âu (EU)** thông qua luật yêu cầu từ cuối năm **2024**, các thiết bị điện tử mới bán ở EU như **điện thoại, máy tính bảng, máy ảnh, tai nghe, loa di động, máy chơi game cầm tay** phải dùng **cổng sạc USB-C**. Laptop phải tuân thủ từ năm **2026**.

Mục tiêu của luật là:
- **Giảm rác thải điện tử** từ hàng triệu cục sạc bị vứt bỏ mỗi năm.
- **Tiện lợi** cho người dùng.
- Tiết kiệm chi phí.

Năm **2023**, Apple chuyển dòng **iPhone 15** từ cổng **Lightning** độc quyền sang **USB-C**, đánh dấu bước ngoặt lớn cho chuẩn kết nối này.

## Mẹo dùng USB-C

- Một bộ sạc **USB-C PD** công suất lớn có thể dùng chung cho điện thoại, máy tính bảng và laptop.
- Giữ cổng sạc sạch, tránh bụi vải tích tụ khiến sạc chập chờn.
- Không dùng vật kim loại chọc vào cổng.
'''),

dict(c='cong-nghe', t='Camera phạt nguội nhận diện biển số xe như thế nào?', img='traffic camera license plate recognition',
d='Hệ thống camera giao thông dùng trí tuệ nhân tạo để phát hiện vi phạm, đọc biển số và đối chiếu dữ liệu chỉ trong tích tắc, kể cả ban đêm.',
tags=['camera giao thông', 'nhận diện biển số', 'trí tuệ nhân tạo'], src=[E('Automatic_number-plate_recognition'), E('Traffic_enforcement_camera')],
b='''
Ngày càng nhiều tài xế nhận được thông báo **"phạt nguội"** vì vượt đèn đỏ, đi sai làn hay chạy quá tốc độ. Những vi phạm đó được phát hiện bởi hệ thống camera giao thông thông minh. Vậy chúng hoạt động ra sao?

## Bước 1: Phát hiện phương tiện và vi phạm

Camera giám sát liên tục một khu vực như **ngã tư, làn đường, đoạn cao tốc**. Phần mềm phân tích video dùng **trí tuệ nhân tạo** để:

- Nhận ra **phương tiện** (ô tô, xe máy, xe tải) và theo dõi chuyển động của chúng.
- Đối chiếu với các **quy tắc** đã được lập trình sẵn:
  - **Vượt đèn đỏ:** hệ thống kết nối với tín hiệu đèn. Nếu xe vượt qua vạch dừng khi đèn đỏ đang bật, đó là vi phạm.
  - **Đi sai làn**, lấn làn, đè vạch liền.
  - **Dừng đỗ** ở nơi cấm.
  - **Chạy quá tốc độ:** đo bằng **radar** hoặc tính toán thời gian xe đi giữa hai điểm.

## Bước 2: Chụp và đọc biển số

Khi phát hiện vi phạm, hệ thống chụp **hình ảnh, video** rõ nét làm bằng chứng. Sau đó, công nghệ **nhận dạng biển số tự động** hoạt động:

1. **Tìm vị trí biển số** trong ảnh dựa trên hình dạng chữ nhật, màu nền và ký tự.
2. **Chỉnh lại góc nghiêng**, độ sáng, độ tương phản.
3. **Tách từng ký tự** chữ và số.
4. Dùng **nhận dạng ký tự quang học (OCR)** hoặc mạng nơ-ron để đọc từng ký tự.

## Nhìn rõ cả ban đêm

Nhiều camera giao thông có **đèn hồng ngoại** chiếu sáng mà mắt người không thấy. Biển số xe được làm bằng vật liệu **phản quang**, phản chiếu ánh sáng hồng ngoại rất mạnh, nên vẫn đọc rõ trong đêm tối, kể cả khi đèn pha xe ngược chiều gây lóa.

## Bước 3: Đối chiếu và xử lý

Biển số được đối chiếu với **cơ sở dữ liệu đăng ký xe** để tìm chủ phương tiện. Cán bộ chức năng xem xét lại hình ảnh để xác nhận vi phạm, sau đó gửi thông báo đến chủ xe. Thông tin vi phạm cũng thường được cập nhật trên **cổng thông tin** của cơ quan quản lý để người dân tra cứu.

## Không chỉ để phạt

Hệ thống camera và nhận dạng biển số còn được dùng để:

- **Thu phí không dừng** trên đường cao tốc, kết hợp với thẻ dán định danh.
- Quản lý **bãi đỗ xe** tự động.
- **Truy tìm xe bị mất cắp**, xe liên quan đến vụ việc.
- **Đếm lưu lượng**, điều khiển đèn giao thông thích ứng theo mật độ xe.

## Lời khuyên

Hãy tuân thủ luật giao thông ngay cả khi đường vắng. Ngoài ra, nên **thường xuyên tra cứu** thông tin phạt nguội của xe mình trên kênh chính thức, và cảnh giác với những tin nhắn, cuộc gọi giả danh cơ quan chức năng yêu cầu bấm vào đường link lạ để "nộp phạt".
'''),

dict(c='cong-nghe', t='Nồi chiên không dầu thực chất hoạt động ra sao?', img='air fryer',
d='Nồi chiên không dầu thực ra là một chiếc lò nướng đối lưu nhỏ gọn. Luồng khí nóng thổi mạnh quanh thức ăn tạo lớp vỏ giòn mà chỉ cần rất ít dầu.',
tags=['nồi chiên không dầu', 'đồ gia dụng', 'nấu ăn'], src=[E('Air_fryer'), E('Convection_oven'), E('Maillard_reaction')],
b='''
**Nồi chiên không dầu** đã trở thành "người bạn" của nhiều căn bếp. Khoai tây giòn, cánh gà vàng ruộm mà gần như không cần dầu. Nhưng đây có thực sự là "chiên"?

## Thực ra là lò nướng đối lưu thu nhỏ

Bên trong nồi chiên không dầu có:

1. Một **thanh nhiệt** ở phía trên, nóng lên tới khoảng **200°C**.
2. Một **quạt mạnh** ngay phía trên thanh nhiệt.
3. Một **giỏ chiên** có lỗ hoặc lưới, đặt trong khoang kín.

Quạt thổi **luồng khí nóng** lưu thông với tốc độ cao quanh thức ăn từ mọi phía. Cách nấu này gọi là **đối lưu cưỡng bức**, giống như lò nướng đối lưu nhưng trong không gian nhỏ hơn nhiều, nên khí nóng tập trung và chuyển động mạnh hơn.

## Làm sao có lớp vỏ giòn?

Khi chiên ngập dầu, dầu nóng làm nước trên bề mặt thực phẩm **bay hơi** rất nhanh, tạo lớp vỏ khô và giòn.

Trong nồi chiên không dầu, luồng khí nóng chuyển động nhanh cũng **thổi bay hơi nước** ở bề mặt thức ăn. Bề mặt khô ráo, nóng lên và xảy ra **phản ứng Maillard**: các axit amin và đường phản ứng với nhau tạo ra màu **vàng nâu** và **hương thơm** hấp dẫn. Đây cũng là phản ứng làm thơm bánh mì nướng hay thịt nướng.

Một lớp dầu mỏng phết lên bề mặt giúp nhiệt truyền đều hơn và vỏ giòn hơn.

## Có lành mạnh hơn chiên ngập dầu?

**Có, ở một số mặt:**

- Lượng dầu giảm đáng kể, nên **ít chất béo và calo** hơn.
- Không phải xử lý dầu ăn đã qua sử dụng.
- Một số nghiên cứu cho thấy nồi chiên không dầu tạo ra ít **acrylamide** (chất có thể gây ung thư hình thành khi chiên khoai ở nhiệt độ cao) hơn so với chiên ngập dầu.

**Nhưng lưu ý:**

- Không có nghĩa là mọi món làm bằng nồi chiên không dầu đều "healthy". Xúc xích, đồ chế biến sẵn vẫn là đồ chế biến sẵn.
- Không nướng thức ăn **cháy đen**, vì phần cháy có thể chứa chất có hại.

## Mẹo dùng hiệu quả

- **Không xếp chồng** thức ăn quá dày; khí nóng cần lưu thông. Nên chia làm nhiều mẻ.
- **Lắc giỏ** hoặc lật thức ăn giữa chừng để chín đều.
- **Làm nóng sơ** nồi vài phút trước khi cho thức ăn vào.
- **Lau khô** thực phẩm trước khi nướng để vỏ giòn hơn.
- Dùng **giấy nến có lỗ** chịu nhiệt để dễ vệ sinh, nhưng đừng để giấy trống không bay lên chạm thanh nhiệt.
- Vệ sinh giỏ sau mỗi lần dùng để tránh dầu mỡ tích tụ bốc khói.
'''),

dict(c='cong-nghe', t='Thực tế ảo (VR) và thực tế tăng cường (AR) khác nhau thế nào?', img='virtual reality headset',
d='VR đưa bạn vào một thế giới hoàn toàn ảo, còn AR đặt các vật thể ảo lên thế giới thật. Cả hai đều phải đánh lừa bộ não bằng cách theo dõi chuyển động cực nhanh.',
tags=['thực tế ảo', 'VR', 'AR'], src=[E('Virtual_reality'), E('Augmented_reality'), E('Head-mounted_display')],
b='''
Đeo một chiếc kính lên mắt, bạn bỗng đứng trên đỉnh núi, lặn giữa đại dương hay ngồi trong buồng lái máy bay. Đó là **thực tế ảo (VR)**. Còn khi giơ điện thoại lên và thấy một chú khủng long đứng ngay giữa phòng khách, đó là **thực tế tăng cường (AR)**.

## Thực tế ảo (VR): bước vào thế giới khác

**VR** che kín tầm nhìn của bạn và thay thế hoàn toàn bằng **thế giới do máy tính tạo ra**.

Một chiếc kính VR gồm:

- **Hai màn hình** nhỏ (hoặc một màn hình chia đôi), mỗi mắt nhìn một hình ảnh hơi khác nhau. Não bộ ghép lại thành hình **ba chiều**, giống như cách hai mắt ta nhìn thế giới thật.
- **Thấu kính** đặt giữa mắt và màn hình giúp mở rộng góc nhìn.
- **Cảm biến chuyển động:** con quay hồi chuyển, gia tốc kế và camera theo dõi từng cử động đầu, tay của bạn.

## Đánh lừa bộ não

Khi bạn quay đầu, hình ảnh phải thay đổi **gần như ngay lập tức**. Nếu độ trễ lớn hơn khoảng **20 mili giây**, não sẽ nhận ra sự "lệch pha" giữa những gì mắt thấy và cảm giác thăng bằng từ tai trong, dẫn tới **chóng mặt, buồn nôn**, gọi là **say VR**, cơ chế tương tự như say xe.

Vì vậy, kính VR cần màn hình có **tần số quét cao** (90–120 Hz trở lên) và bộ xử lý mạnh.

## Thực tế tăng cường (AR): thêm ảo vào thật

**AR** giữ nguyên thế giới thật mà bạn đang thấy và **chồng thêm** các hình ảnh, thông tin ảo lên đó.

- **Qua điện thoại:** camera ghi lại khung cảnh, phần mềm nhận diện mặt sàn, mặt bàn, rồi đặt vật thể ảo lên đúng vị trí. Trò chơi **Pokémon GO** (2016) là ví dụ nổi tiếng.
- **Qua kính AR:** thấu kính trong suốt cho phép bạn nhìn thế giới thật, đồng thời chiếu hình ảnh lên tròng kính.

Ứng dụng AR quen thuộc: **thử đồ nội thất** ảo trong nhà trước khi mua, **thử kính, son môi** online, **bộ lọc khuôn mặt** trên mạng xã hội, chỉ đường bằng mũi tên trực tiếp trên khung cảnh camera.

## Thực tế hỗn hợp (MR)

Ranh giới giữa VR và AR ngày càng mờ đi. Các thiết bị như **Apple Vision Pro** hay **Meta Quest 3** có camera ghi lại thế giới xung quanh và hiển thị bên trong kính, cho phép **chuyển đổi linh hoạt** giữa thế giới ảo hoàn toàn và thế giới thật có thêm vật thể ảo. Người ta gọi đó là **thực tế hỗn hợp**.

## Không chỉ để chơi game

- **Y khoa:** sinh viên tập phẫu thuật ảo; bác sĩ xem mô hình 3D cơ quan của bệnh nhân.
- **Giáo dục:** "tham quan" kim tự tháp Ai Cập, hệ Mặt Trời ngay trong lớp học.
- **Huấn luyện:** phi công, lính cứu hỏa, công nhân vận hành máy móc nguy hiểm.
- **Điều trị tâm lý:** giúp người bệnh đối mặt dần với nỗi sợ độ cao, sợ đám đông trong môi trường an toàn.

## Lưu ý khi dùng

- Nghỉ ngơi **10–15 phút** sau mỗi 30 phút sử dụng.
- Dọn trống khu vực xung quanh để tránh va vấp.
- Nhiều nhà sản xuất khuyến cáo trẻ dưới **12–13 tuổi** không nên dùng kính VR.
'''),

dict(c='cong-nghe', t='Phanh ABS giúp xe không bị trượt khi phanh gấp như thế nào?', img='ABS brake system wheel',
d='Khi phanh gấp, bánh xe dễ bị khóa cứng và trượt đi không lái được. Hệ thống ABS nhả – bóp phanh hàng chục lần mỗi giây để bánh xe vẫn quay và giữ được lái.',
tags=['phanh ABS', 'an toàn giao thông', 'ô tô xe máy'], src=[E('Anti-lock_braking_system'), E('Skid_(automobile)')],
b='''
Bạn đang lái xe, bỗng một chú chó lao ra đường. Bạn **phanh gấp**. Nếu xe có **ABS**, bạn sẽ cảm thấy bàn đạp phanh rung lên lạch cạch, nhưng xe vẫn đánh lái được để né. Đó là hệ thống **chống bó cứng phanh** đang làm việc.

## Vì sao bánh xe bị khóa lại nguy hiểm?

Khi phanh quá mạnh, nhất là trên **đường trơn**, bánh xe có thể ngừng quay hoàn toàn trong khi xe vẫn lao về phía trước. Bánh xe bị **bó cứng** và **trượt** trên mặt đường.

Điều này nguy hiểm vì:

- **Mất khả năng lái:** bánh xe trượt thì đánh lái không có tác dụng, xe cứ thế lao thẳng.
- **Xe dễ bị xoay**, văng đuôi.
- **Xe máy dễ bị ngã**, nhất là khi bó cứng bánh trước.
- Trên nhiều mặt đường, quãng đường phanh khi bánh bị khóa còn **dài hơn** khi bánh vẫn lăn ở ngưỡng bám tối ưu.

Lý do là **ma sát nghỉ** (khi lốp vẫn lăn, bám vào mặt đường) thường lớn hơn **ma sát trượt** (khi lốp trượt đi).

## ABS hoạt động ra sao?

Hệ thống **ABS** (Anti-lock Braking System) gồm:

1. **Cảm biến tốc độ** ở mỗi bánh xe, liên tục đo tốc độ quay.
2. **Bộ điều khiển điện tử** phân tích dữ liệu.
3. **Bộ điều áp thủy lực** có thể tăng, giữ hoặc giảm áp suất dầu phanh tới từng bánh.

Khi bạn phanh gấp:

- Bộ điều khiển phát hiện một bánh xe **giảm tốc quá nhanh**, sắp bị khóa.
- Nó lập tức **giảm áp lực phanh** ở bánh đó để bánh quay trở lại.
- Ngay sau đó, nó **tăng áp lực** trở lại.
- Chu trình này lặp lại khoảng **15–20 lần mỗi giây**, nhanh hơn nhiều so với khả năng của con người.

Kết quả: bánh xe luôn ở ngưỡng **sắp trượt**, nơi lực bám mặt đường tối đa, mà vẫn **quay được** và giữ khả năng đánh lái.

## Cảm giác "rung" là bình thường

Khi ABS hoạt động, bạn sẽ cảm thấy **bàn đạp phanh rung**, nghe tiếng **lạch cạch**. Đừng hoảng hốt nhả phanh. Hãy:

- **Giữ chặt phanh**, không nhấp nhả như kỹ thuật cũ dành cho xe không có ABS.
- **Đánh lái** để né chướng ngại vật.

## ABS trên xe máy

Từ năm **2025**, theo quy định của Việt Nam, xe mô tô có dung tích xi lanh từ **trên 125 cm³** sản xuất, lắp ráp, nhập khẩu mới phải trang bị **ABS** hoặc hệ thống phanh kết hợp (CBS) theo lộ trình. ABS đặc biệt quan trọng với xe máy, vì bó cứng bánh trước thường dẫn đến **té ngã** ngay lập tức.

## ABS không phải phép màu

- Trên **cát, sỏi, tuyết dày**, quãng đường phanh với ABS có thể **dài hơn** một chút.
- ABS không giúp bạn phanh kịp nếu đi **quá nhanh** hoặc **bám đuôi** quá gần.

Lái xe an toàn vẫn là cách phòng tránh tai nạn hiệu quả nhất.
'''),

dict(c='cong-nghe', t='Nhà máy thủy điện biến sức nước thành điện như thế nào?', img='Hoa Binh hydroelectric dam',
d='Nước từ hồ chứa trên cao lao xuống qua đường ống, quay tua-bin và máy phát điện. Thủy điện Hòa Bình, Sơn La từng là những công trình lớn nhất Đông Nam Á.',
tags=['thủy điện', 'năng lượng tái tạo', 'Việt Nam'], src=[E('Hydroelectricity'), E('Hòa_Bình_Dam'), E('Sơn_La_Dam')],
b='''
Thủy điện là một trong những nguồn điện quan trọng nhất của Việt Nam. Những đập thủy điện khổng lồ như **Hòa Bình, Sơn La, Lai Châu** trên sông Đà đã cung cấp một lượng lớn điện năng cho cả nước.

## Từ thế năng đến điện năng

Nguyên lý của thủy điện khá đơn giản:

1. **Đập** chắn ngang dòng sông, tạo thành một **hồ chứa** nước ở trên cao. Nước trong hồ có **thế năng** lớn, giống như quả bóng được nâng lên cao.
2. Khi mở van, nước lao xuống qua **đường ống áp lực**, thế năng chuyển thành **động năng** với tốc độ rất cao.
3. Dòng nước đập vào cánh **tua-bin**, làm tua-bin quay.
4. Tua-bin nối trục với **máy phát điện**. Bên trong máy phát, nam châm quay giữa các cuộn dây tạo ra dòng điện theo nguyên lý **cảm ứng điện từ**.
5. Điện được đưa qua **máy biến áp** tăng áp rồi truyền lên lưới điện quốc gia.
6. Nước sau khi qua tua-bin được xả trở lại dòng sông ở hạ lưu.

Lượng điện tạo ra phụ thuộc vào **độ cao cột nước** và **lưu lượng nước** chảy qua tua-bin.

## Thủy điện Hòa Bình

- Được xây dựng từ năm **1979** với sự giúp đỡ của **Liên Xô**, hoàn thành năm **1994**.
- Công suất ban đầu **1.920 MW**, từng là nhà máy thủy điện lớn nhất Đông Nam Á.
- Ngoài phát điện, hồ Hòa Bình còn có nhiệm vụ quan trọng là **cắt lũ** cho đồng bằng sông Hồng và Hà Nội.

## Thủy điện Sơn La

- Khánh thành năm **2012**, công suất **2.400 MW**, là nhà máy thủy điện **lớn nhất Đông Nam Á**.
- Hồ chứa trải dài qua nhiều tỉnh Tây Bắc.

## Thủy điện tích năng: "cục pin" khổng lồ

Một loại thủy điện đặc biệt là **thủy điện tích năng**. Nó có **hai hồ** ở độ cao khác nhau:

- Khi **thừa điện** (ban đêm, giờ thấp điểm, hoặc khi điện mặt trời, điện gió dư thừa), dùng điện **bơm nước** từ hồ dưới lên hồ trên.
- Khi **thiếu điện** (giờ cao điểm), xả nước từ hồ trên xuống để phát điện.

Việt Nam đang xây dựng **Thủy điện tích năng Bác Ái** ở Ninh Thuận.

## Ưu và nhược điểm

**Ưu điểm:**
- **Năng lượng tái tạo**, không đốt nhiên liệu, ít phát thải khi vận hành.
- Có thể **khởi động nhanh** trong vài phút để đáp ứng nhu cầu điện tăng đột ngột.
- Hồ chứa giúp **cắt lũ, chống hạn**, cung cấp nước tưới, giao thông thủy, nuôi trồng thủy sản và du lịch.

**Nhược điểm:**
- **Ngập đất**, buộc nhiều người dân phải tái định cư.
- Ngăn chặn đường **di cư của cá**, giữ lại **phù sa** khiến hạ lưu thiếu phù sa, lòng sông bị hạ thấp.
- **Phụ thuộc lượng mưa:** năm khô hạn, hồ thiếu nước, sản lượng điện giảm mạnh, như đợt thiếu điện ở miền Bắc mùa hè năm 2023.
- Rủi ro an toàn nếu đập gặp sự cố, xả lũ không hợp lý.

Hiện nay, Việt Nam đã khai thác gần hết tiềm năng thủy điện lớn, nên hướng tới phát triển các nguồn năng lượng tái tạo khác như **điện gió, điện mặt trời**.
'''),
]

write(items, '2026-12-09')
