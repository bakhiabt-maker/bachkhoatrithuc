from mk import write, E, W

items = [
dict(c='cong-nghe', t='Cảm biến vân tay trên điện thoại "đọc" ngón tay bạn ra sao?', img='fingerprint sensor smartphone',
d='Có ba công nghệ đọc vân tay phổ biến: điện dung, quang học và siêu âm. Mỗi loại "nhìn" các đường vân theo một cách khác nhau.',
tags=['vân tay', 'bảo mật', 'điện thoại'], src=[E('Fingerprint_scanner'), E('Fingerprint')],
b='''
Chỉ cần chạm nhẹ ngón tay, điện thoại đã mở khóa trong chưa đầy một giây. Đằng sau thao tác đơn giản đó là một cảm biến chụp lại hàng trăm chi tiết nhỏ trên đầu ngón tay bạn.

## Vân tay là "mật khẩu" tự nhiên

Đầu ngón tay có những **đường vân nổi** và **rãnh lõm** xen kẽ. Các điểm đặc biệt như chỗ đường vân rẽ nhánh, đứt đoạn hay kết thúc được gọi là **điểm đặc trưng**. Sự sắp xếp của chúng gần như không trùng lặp giữa hai người, kể cả anh em sinh đôi cùng trứng.

## Ba cách đọc vân tay

**1. Cảm biến điện dung.** Đây là loại phổ biến trên nút Home của iPhone đời cũ hay nút nguồn của nhiều điện thoại Android. Bề mặt cảm biến có hàng nghìn tụ điện cực nhỏ. Chỗ đường vân chạm sát và chỗ rãnh cách xa tạo ra điện dung khác nhau, từ đó cảm biến dựng lại bản đồ vân tay.

**2. Cảm biến quang học dưới màn hình.** Màn hình chiếu sáng ngón tay, một camera nhỏ bên dưới chụp lại hình ảnh. Loại này rẻ nhưng có thể bị đánh lừa bởi ảnh vân tay chất lượng cao hơn.

**3. Cảm biến siêu âm.** Cảm biến phát sóng siêu âm lên ngón tay và đo sóng dội lại để dựng hình **ba chiều**. Nó hoạt động được cả khi tay hơi ướt hoặc bẩn và khó bị làm giả hơn.

## Điện thoại có lưu ảnh vân tay của bạn?

Thường là **không**. Khi đăng ký, điện thoại trích xuất các điểm đặc trưng rồi chuyển thành một **chuỗi dữ liệu toán học**. Dữ liệu này được mã hóa và cất trong một vùng chip riêng biệt, tách khỏi hệ điều hành. Các ứng dụng chỉ nhận câu trả lời "đúng" hoặc "sai", không bao giờ thấy dữ liệu vân tay.

## Vì sao đôi khi không nhận?

- Tay **quá khô, ướt** hoặc dính kem.
- Vết **xước, chai** làm thay đổi đường vân.
- Miếng dán màn hình quá dày che cảm biến dưới màn hình.

Mẹo nhỏ: hãy đăng ký cùng một ngón tay **hai lần** ở các góc khác nhau để điện thoại nhận nhanh hơn.
'''),

dict(c='cong-nghe', t='Xe tự lái "nhìn" đường bằng những giác quan nào?', img='Waymo self-driving car',
d='Một chiếc xe tự lái kết hợp camera, radar, lidar và bản đồ số để hiểu thế giới xung quanh. Bộ não AI phải ra quyết định nhiều lần mỗi giây.',
tags=['xe tự lái', 'trí tuệ nhân tạo', 'ô tô'], src=[E('Self-driving_car'), E('Lidar')],
b='''
Người lái xe dùng mắt, tai và kinh nghiệm. Xe tự lái thì dùng một bộ "giác quan" điện tử, mỗi loại có điểm mạnh và điểm yếu riêng.

## Camera: đôi mắt nhìn màu sắc

Camera giúp xe đọc **biển báo, đèn giao thông, vạch kẻ đường** và nhận ra người đi bộ. Nhược điểm là camera kém hiệu quả khi trời tối, mưa to, sương mù hoặc bị lóa nắng.

## Radar: nhìn xuyên mưa

Radar phát **sóng vô tuyến** và đo sóng dội lại để biết khoảng cách và tốc độ của xe phía trước. Radar hoạt động tốt trong thời tiết xấu và đã có mặt trên nhiều ô tô thường với tính năng **ga tự động thích ứng**.

## Lidar: quét laser 3D

Lidar bắn ra hàng trăm nghìn **xung laser** mỗi giây và đo thời gian ánh sáng quay lại. Từ đó, nó dựng một "đám mây điểm" ba chiều chi tiết về mọi vật xung quanh. Những khối quay tròn trên nóc xe tự lái thường chính là lidar. Có hãng, như Tesla, chọn không dùng lidar mà chỉ dựa vào camera.

## Bản đồ và định vị

Ngoài GPS, nhiều xe tự lái dùng **bản đồ độ nét cao** được quét trước, chính xác tới từng centimet. Xe so sánh những gì cảm biến thấy với bản đồ để biết chính xác mình đang ở làn nào.

## Bộ não AI

Máy tính trên xe kết hợp dữ liệu từ mọi cảm biến, gọi là **hợp nhất cảm biến**. Nó phải trả lời liên tục:

1. Xung quanh có gì? (xe, người, xe đạp, chướng ngại)
2. Các đối tượng đó sắp làm gì?
3. Mình nên đi thế nào cho an toàn?

## Đã đến đâu rồi?

Hiệp hội kỹ sư ô tô SAE chia tự lái thành **6 cấp độ, từ 0 đến 5**. Đa số xe bán ra hiện chỉ ở cấp 2, nghĩa là người lái vẫn phải luôn chú ý. Một số dịch vụ **taxi không người lái** như Waymo ở Mỹ hay Baidu Apollo Go ở Trung Quốc đã chở khách thật trong những khu vực giới hạn.

Thách thức lớn nhất vẫn là những tình huống hiếm gặp: công nhân điều tiết giao thông bằng tay, đường ngập nước hay một con vật bất ngờ lao ra.
'''),

dict(c='cong-nghe', t='Phát minh nào giúp thang máy an toàn và tạo ra các tòa nhà chọc trời?', img='Elisha Otis elevator demonstration',
d='Trước năm 1853, ít ai dám đi thang máy vì sợ đứt cáp. Chiếc phanh an toàn của Elisha Otis đã thay đổi điều đó và mở đường cho các tòa nhà cao tầng.',
tags=['thang máy', 'phát minh', 'kiến trúc'], src=[E('Elevator'), E('Elisha_Otis')],
b='''
Thử tưởng tượng phải leo bộ lên tầng 50 mỗi ngày. Không có thang máy an toàn, những tòa nhà chọc trời gần như không thể tồn tại.

## Nỗi sợ đứt cáp

Thiết bị nâng hàng bằng dây đã có từ thời La Mã. Nhưng đến giữa thế kỷ 19, thang nâng vẫn rất nguy hiểm: nếu **dây cáp đứt**, buồng thang rơi tự do xuống đáy. Người ta chỉ dám dùng nó để chở hàng.

## Màn trình diễn táo bạo năm 1854

Kỹ sư người Mỹ **Elisha Otis** phát minh ra **phanh an toàn** năm 1853. Năm 1854, tại một hội chợ ở New York, ông đứng trên một bệ nâng cao rồi ra lệnh **cắt đứt dây cáp** trước đám đông. Bệ thang chỉ tụt một chút rồi dừng hẳn. Otis tuyên bố: "Tất cả đều an toàn, thưa quý vị!"

Năm 1857, chiếc thang máy chở khách an toàn đầu tiên được lắp tại một cửa hàng ở New York.

## Phanh an toàn hoạt động ra sao?

Hai bên giếng thang có **thanh ray răng cưa**. Khi cáp còn căng, một lò xo bị nén lại. Khi cáp đứt, lò xo bật ra, đẩy các chốt kim loại móc vào răng cưa, giữ buồng thang lại.

Thang máy hiện đại dùng nguyên lý tương tự nhưng tinh vi hơn: một **bộ khống chế vượt tốc** sẽ kích hoạt phanh kẹp vào ray nếu buồng thang chạy quá nhanh.

## Thang máy ngày nay an toàn cỡ nào?

- Buồng thang thường được treo bằng **nhiều sợi cáp thép**, mỗi sợi đủ sức giữ cả buồng thang khi đầy tải.
- Có **đối trọng** ở phía bên kia, giúp động cơ tốn ít điện hơn.
- Dưới đáy giếng có **giảm chấn** để đỡ buồng thang nếu mọi thứ khác đều hỏng.

Nhờ vậy, thang máy được coi là một trong những phương tiện an toàn nhất. Thang máy nhanh nhất hiện nay, ở Tháp Thượng Hải, chạy tới khoảng **20 m/giây**, lên hơn 100 tầng trong chưa đầy một phút.

Nếu bị kẹt thang máy: giữ bình tĩnh, bấm nút chuông khẩn cấp và chờ cứu hộ. Đừng cố cạy cửa trèo ra.
'''),

dict(c='cong-nghe', t='Mã hóa đầu cuối là gì? Vì sao ngay cả nhà mạng cũng không đọc được tin nhắn?', img='end-to-end encryption padlock',
d='Với mã hóa đầu cuối, chỉ người gửi và người nhận giữ chìa khóa giải mã. Máy chủ trung gian chỉ chuyển đi những dãy ký tự vô nghĩa.',
tags=['mã hóa', 'bảo mật', 'tin nhắn'], src=[E('End-to-end_encryption'), E('Public-key_cryptography')],
b='''
Nhiều ứng dụng nhắn tin hiện ghi dòng chữ "Tin nhắn được mã hóa đầu cuối". Điều đó có nghĩa là gì, và nó bảo vệ bạn đến đâu?

## Hai kiểu mã hóa

**Mã hóa trên đường truyền:** tin nhắn được khóa khi đi từ điện thoại tới máy chủ, nhưng máy chủ **mở khóa** ra để xử lý rồi mới khóa lại gửi đi. Công ty vận hành dịch vụ có thể đọc được nội dung.

**Mã hóa đầu cuối (E2EE):** tin nhắn được khóa ngay trên máy người gửi và chỉ được mở trên máy người nhận. Máy chủ ở giữa chỉ thấy **chuỗi ký tự vô nghĩa**.

## Bí quyết: cặp chìa khóa công khai và riêng tư

E2EE dựa trên **mật mã khóa công khai**. Mỗi thiết bị tạo ra một cặp khóa:

- **Khóa công khai** có thể đưa cho bất kỳ ai. Nó giống chiếc ổ khóa đang mở.
- **Khóa riêng tư** chỉ nằm trên máy bạn. Nó là chiếc chìa duy nhất mở được ổ khóa đó.

Khi bạn nhắn tin cho bạn bè, ứng dụng dùng khóa công khai của họ để khóa tin nhắn. Chỉ khóa riêng tư trên điện thoại của họ mới mở được. Vì khóa riêng tư không bao giờ rời thiết bị, công ty cung cấp dịch vụ cũng không có chìa.

Nhiều ứng dụng như WhatsApp và Signal dùng **giao thức Signal**, còn liên tục thay khóa mới cho từng tin nhắn. Nếu một khóa bị lộ, các tin nhắn cũ vẫn an toàn.

## E2EE không bảo vệ được gì?

- **Điện thoại bị mở khóa** hoặc nhiễm mã độc: kẻ xấu đọc tin nhắn ngay trên màn hình.
- **Bản sao lưu** lên đám mây có thể không được mã hóa đầu cuối nếu bạn chưa bật tùy chọn này.
- **Siêu dữ liệu** như ai nhắn cho ai, lúc nào vẫn có thể bị thu thập.
- Người nhận vẫn có thể **chụp màn hình** và chia sẻ.

## Lời khuyên

Hãy đặt mã khóa màn hình mạnh, bật mã hóa cho bản sao lưu nếu ứng dụng hỗ trợ, và kiểm tra **mã an toàn** với người quan trọng khi cần trao đổi thông tin nhạy cảm.
'''),

dict(c='cong-nghe', t='Cookie trên trang web là gì? Có nên bấm "Chấp nhận tất cả"?', img='HTTP cookie browser',
d='Cookie là những tệp nhỏ giúp trang web nhớ bạn. Có cookie cần thiết cho đăng nhập, nhưng cũng có cookie theo dõi bạn khắp Internet để hiện quảng cáo.',
tags=['cookie', 'quyền riêng tư', 'Internet'], src=[E('HTTP_cookie'), E('General_Data_Protection_Regulation')],
b='''
Gần như mỗi khi mở một trang web mới, bạn lại thấy hộp thoại hỏi về "cookie". Đa số chúng ta bấm "Chấp nhận" cho nhanh. Vậy cookie là gì?

## Cookie là "tấm vé ghi nhớ"

Cookie là một **tệp dữ liệu nhỏ** mà trang web lưu vào trình duyệt của bạn. Lần sau bạn quay lại, trình duyệt gửi cookie đó về cho trang web, giúp nó "nhớ" bạn.

Cookie được kỹ sư **Lou Montulli** của Netscape tạo ra năm **1994**, ban đầu để làm **giỏ hàng** cho các trang mua sắm trực tuyến.

## Cookie dùng để làm gì?

- **Giữ đăng nhập:** bạn không phải nhập mật khẩu mỗi khi chuyển trang.
- **Giỏ hàng:** món hàng vẫn còn đó khi bạn quay lại sau.
- **Cài đặt:** ngôn ngữ, chế độ tối, khu vực.
- **Thống kê:** trang web biết có bao nhiêu người truy cập, xem trang nào nhiều.
- **Quảng cáo:** ghi lại sở thích để hiển thị quảng cáo phù hợp.

## Cookie bên thứ nhất và bên thứ ba

**Cookie bên thứ nhất** do chính trang bạn đang xem tạo ra, phần lớn là hữu ích.

**Cookie bên thứ ba** đến từ các công ty khác, như mạng quảng cáo nhúng trên nhiều trang web. Chúng có thể theo dõi bạn từ trang báo sang trang mua sắm, rồi sang trang du lịch, ghép thành một **hồ sơ sở thích**. Đó là lý do bạn vừa tìm mua giày thì đi đâu cũng thấy quảng cáo giày.

## Vì sao trang nào cũng hỏi?

Từ năm 2018, luật bảo vệ dữ liệu **GDPR** của châu Âu yêu cầu trang web phải xin phép trước khi đặt cookie không thiết yếu. Nhiều trang toàn cầu áp dụng hộp thoại này cho mọi người dùng.

## Nên chọn gì?

- Nếu có nút **"Chỉ cookie cần thiết"** hoặc "Từ chối", hãy chọn nó. Trang web vẫn hoạt động bình thường.
- Định kỳ **xóa cookie** trong cài đặt trình duyệt.
- Dùng chế độ **ẩn danh** khi dùng máy tính chung, vì cookie sẽ bị xóa khi đóng cửa sổ.

Cookie không phải virus và không tự đọc được tệp trên máy bạn. Vấn đề chính là **quyền riêng tư**, không phải an ninh máy tính.
'''),

dict(c='cong-nghe', t='Nhà máy điện hạt nhân tạo ra điện như thế nào?', img='nuclear power plant cooling towers',
d='Về bản chất, nhà máy điện hạt nhân là một "ấm đun nước" khổng lồ. Thay vì đốt than, nó dùng phản ứng phân hạch uranium để tạo nhiệt.',
tags=['điện hạt nhân', 'năng lượng', 'uranium'], src=[E('Nuclear_power_plant'), E('Nuclear_fission')],
b='''
Nghe đến điện hạt nhân, nhiều người nghĩ tới công nghệ phức tạp và đáng sợ. Thực ra, nguyên lý tạo điện của nó khá giống nhà máy nhiệt điện than: **đun nước thành hơi để quay tua-bin**. Điểm khác là nguồn nhiệt.

## Phân hạch: chia đôi nguyên tử

Nhiên liệu là **uranium-235**. Khi một hạt **neutron** bắn trúng hạt nhân uranium-235, hạt nhân này vỡ làm đôi, giải phóng nhiệt lượng lớn và thêm 2–3 neutron mới. Các neutron này lại bắn vỡ những hạt nhân khác, tạo thành **phản ứng dây chuyền**.

Năng lượng tỏa ra rất lớn: **1 kg uranium-235** phân hạch hoàn toàn cho năng lượng tương đương khoảng **2.700 tấn than**.

## Bên trong một nhà máy

1. **Lò phản ứng** chứa các thanh nhiên liệu uranium, ngâm trong nước.
2. **Thanh điều khiển** làm từ vật liệu hấp thụ neutron như boron hoặc cadmium. Hạ thanh xuống thì phản ứng chậm lại, rút lên thì nhanh hơn. Khi khẩn cấp, tất cả các thanh được thả xuống để dừng lò.
3. Nhiệt từ lò đun nóng nước, tạo **hơi nước áp suất cao**.
4. Hơi nước quay **tua-bin** nối với **máy phát điện**.
5. Hơi nước được làm mát và ngưng tụ lại thành nước để tuần hoàn.

Những tháp hình nón khổng lồ thường thấy là **tháp làm mát**. Thứ bốc ra từ đó chỉ là **hơi nước**, không phải khói phóng xạ.

## Ưu và nhược điểm

**Ưu điểm:**
- Gần như **không phát thải CO2** khi vận hành.
- Hoạt động ổn định 24/7, không phụ thuộc thời tiết.
- Tốn rất ít diện tích so với lượng điện tạo ra.

**Nhược điểm:**
- **Chất thải phóng xạ** cần được lưu giữ an toàn hàng nghìn năm.
- Chi phí xây dựng cao và thời gian xây dài.
- Sự cố như **Chernobyl (1986)** hay **Fukushima (2011)** để lại hậu quả nặng nề.

Hiện điện hạt nhân cung cấp khoảng **9%** điện năng thế giới. Pháp là quốc gia phụ thuộc nhiều nhất, với khoảng 65–70% điện đến từ hạt nhân.
'''),

dict(c='cong-nghe', t='Robot hút bụi tìm đường trong nhà bằng cách nào?', img='robotic vacuum cleaner',
d='Từ những chiếc robot va đâu quay đó đến loại vẽ được bản đồ cả căn nhà, robot hút bụi đã thông minh hơn nhiều nhờ cảm biến và thuật toán SLAM.',
tags=['robot hút bụi', 'robot', 'nhà thông minh'], src=[E('Robotic_vacuum_cleaner'), E('Simultaneous_localization_and_mapping')],
b='''
Robot hút bụi lặng lẽ đi khắp nhà, vòng qua chân bàn, tránh cầu thang rồi tự về đế sạc. Nó làm điều đó thế nào khi không có mắt như con người?

## Thế hệ đầu: va đâu quay đó

Những robot hút bụi phổ biến đầu tiên, như **Roomba** ra mắt năm **2002**, khá "ngây thơ". Chúng đi thẳng cho tới khi **cản va** phía trước chạm vật cản, rồi quay một góc ngẫu nhiên và đi tiếp. Sau đủ lâu, chúng sẽ phủ gần hết sàn nhà, nhưng có chỗ đi nhiều lần, có chỗ bị bỏ sót.

## Bộ cảm biến của robot

- **Cảm biến chống rơi:** những mắt hồng ngoại dưới đáy liên tục đo khoảng cách tới sàn. Gặp mép cầu thang, robot lập tức lùi lại.
- **Cảm biến va chạm:** báo khi robot đụng vật cản.
- **Cảm biến bám tường:** giúp robot chạy dọc chân tường để hút sạch góc.
- **Cảm biến bánh xe:** đếm vòng quay để ước tính quãng đường đã đi.

## Thế hệ mới: vẽ bản đồ

Các robot hiện đại dùng **lidar**, một tháp nhỏ trên nóc xoay tròn và bắn tia laser quét quanh phòng. Một số loại khác dùng **camera** chụp trần nhà và đồ vật.

Dữ liệu này được xử lý bằng thuật toán **SLAM**, viết tắt tiếng Anh của "định vị và lập bản đồ đồng thời". Robot vừa vẽ bản đồ ngôi nhà, vừa xác định mình đang ở đâu trên bản đồ đó. Nhờ vậy, nó lau theo **từng đường song song** gọn gàng, nhớ phòng nào đã sạch và có thể quay lại đúng chỗ đang làm dở sau khi sạc pin.

## Né dây điện và tất bẩn

Những robot cao cấp có thêm camera kết hợp **trí tuệ nhân tạo** để nhận diện dây điện, giày dép, tất hay chất thải thú cưng, rồi đi vòng qua thay vì cuốn vào.

## Mẹo dùng hiệu quả

- Dọn dây điện và đồ nhỏ trên sàn trước khi chạy.
- Vệ sinh chổi quét và lọc bụi thường xuyên.
- Thiết lập **vùng cấm** trên ứng dụng cho khu vực bát nước của thú cưng.
'''),

dict(c='cong-nghe', t='Camera ảnh nhiệt nhìn thấy gì trong bóng tối?', img='thermal imaging camera infrared',
d='Mọi vật có nhiệt độ đều phát ra tia hồng ngoại. Camera ảnh nhiệt bắt lấy bức xạ này và biến nhiệt độ thành hình ảnh, ngay cả trong đêm tối hoàn toàn.',
tags=['ảnh nhiệt', 'hồng ngoại', 'camera'], src=[E('Thermography'), E('Infrared'), E('William_Herschel')],
b='''
Trong phim hành động, những người lính đeo kính nhìn thấy kẻ địch như những bóng người màu cam rực trong đêm. Đó là **camera ảnh nhiệt**, một công nghệ ngày nay đã phổ biến cả trong đời sống thường ngày.

## Mọi vật đều "phát sáng"

Năm **1800**, nhà thiên văn **William Herschel** dùng lăng kính tách ánh sáng Mặt Trời và đặt nhiệt kế ở từng màu. Ông ngạc nhiên thấy nhiệt kế nóng nhất khi đặt **ngoài vùng màu đỏ**, nơi mắt không thấy gì. Ông đã phát hiện ra **tia hồng ngoại**.

Mọi vật có nhiệt độ trên độ không tuyệt đối đều phát ra tia hồng ngoại. Vật càng nóng thì phát càng mạnh. Cơ thể người ở khoảng 37°C phát ra rất nhiều tia hồng ngoại, dù mắt ta không nhìn thấy.

## Camera ảnh nhiệt hoạt động thế nào?

Thay vì cảm biến ánh sáng như camera thường, camera ảnh nhiệt có một tấm cảm biến gồm hàng nghìn **điểm đo nhiệt cực nhỏ**. Ống kính của nó thường làm bằng **germani** vì thủy tinh thường chặn tia hồng ngoại.

Máy đo mức bức xạ ở từng điểm, đổi thành nhiệt độ rồi tô màu: vùng nóng thường hiện màu **vàng, đỏ, trắng**, vùng lạnh hiện màu **xanh, tím, đen**.

Vì không cần ánh sáng, camera ảnh nhiệt nhìn được **trong bóng tối hoàn toàn**, xuyên qua khói mỏng. Tuy nhiên, nó **không nhìn xuyên tường** hay cửa kính như phim ảnh đôi khi miêu tả.

## Ứng dụng thực tế

- **Cứu hỏa và cứu nạn:** tìm người mắc kẹt trong khói hoặc nạn nhân động đất, lạc trong rừng.
- **Điện lực:** phát hiện mối nối, cầu dao quá nóng trước khi gây cháy.
- **Xây dựng:** tìm chỗ thấm dột, rò rỉ nhiệt ở tường và mái.
- **Y tế:** đo thân nhiệt từ xa tại sân bay, nhất là trong mùa dịch COVID-19.
- **Bảo tồn:** đếm động vật hoang dã vào ban đêm bằng thiết bị bay không người lái.

Ngày nay đã có những camera ảnh nhiệt nhỏ gọn cắm vào điện thoại, giá chỉ vài triệu đồng.
'''),

dict(c='cong-nghe', t='Tua-bin gió biến gió thành điện như thế nào?', img='offshore wind turbines',
d='Những cánh quạt khổng lồ dài hơn cánh máy bay quay chậm rãi nhưng tạo ra lượng điện đủ cho hàng nghìn hộ gia đình. Việt Nam cũng đang phát triển mạnh điện gió.',
tags=['điện gió', 'năng lượng tái tạo', 'tua-bin'], src=[E('Wind_turbine'), E('Wind_power')],
b='''
Dọc bờ biển Bạc Liêu, Sóc Trăng hay trên đồi núi Ninh Thuận, Quảng Trị, những hàng tua-bin gió trắng muốt đã trở thành cảnh quen thuộc. Chúng biến sức gió thành điện năng theo một nguyên lý khá đơn giản.

## Cánh quạt như cánh máy bay

Cánh tua-bin không phải tấm phẳng mà có tiết diện giống **cánh máy bay**. Khi gió thổi qua, chênh lệch áp suất giữa hai mặt cánh tạo ra **lực nâng**, đẩy cánh quay. Vì vậy tua-bin quay được ngay cả khi gió không quá mạnh.

## Từ chuyển động thành điện

1. Ba cánh quạt quay **trục chính** khá chậm, chỉ khoảng 10–20 vòng mỗi phút.
2. Trong **vỏ máy** trên đỉnh tháp, hộp số tăng tốc độ quay lên hàng nghìn vòng mỗi phút. Một số tua-bin hiện đại dùng máy phát nam châm vĩnh cửu nên không cần hộp số.
3. **Máy phát điện** biến chuyển động quay thành dòng điện.
4. Điện được đưa xuống chân tháp, qua máy biến áp rồi hòa vào lưới điện.

## Tua-bin "biết" xoay theo gió

Trên vỏ máy có **cảm biến đo hướng và tốc độ gió**. Hệ thống điều khiển xoay cả đầu tua-bin để cánh luôn đón gió trực diện. Khi bão đến, tua-bin xoay cánh để giảm lực gió và **dừng quay** để tránh hư hỏng.

## Ngày càng khổng lồ

Tua-bin lớn càng đón được nhiều gió và gió trên cao mạnh, ổn định hơn. Những tua-bin ngoài khơi hiện đại có cánh dài hơn **100 mét**, đường kính quét lớn hơn cả sân bóng đá. Một tua-bin như vậy có công suất trên **15 MW**.

## Ưu và nhược điểm

**Ưu điểm:** nguồn năng lượng sạch, không tốn nhiên liệu, không phát thải khi vận hành.

**Nhược điểm:** phụ thuộc vào gió nên sản lượng lên xuống thất thường, có thể gây tiếng ồn và ảnh hưởng tới chim, dơi nếu đặt không hợp lý.

Việt Nam có bờ biển dài hơn 3.200 km với tiềm năng **điện gió ngoài khơi** rất lớn, nhất là vùng biển Nam Trung Bộ.
'''),
]

write(items, '2026-12-09')
