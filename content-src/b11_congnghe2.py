from mk import write, E, W

items = [
dict(c='cong-nghe', t='Biểu tượng ổ khóa trên trình duyệt có ý nghĩa gì? Mã hóa HTTPS hoạt động ra sao', img='padlock browser HTTPS',
d='HTTPS mã hóa dữ liệu giữa bạn và trang web, để người ở giữa không đọc trộm được. Nhưng ổ khóa không có nghĩa trang web đó đáng tin.',
tags=['https', 'mã hóa', 'an toàn mạng'], src=[E('HTTPS'), E('Public-key_cryptography')],
b='''
Khi truy cập ngân hàng trực tuyến hay trang mua sắm, bạn thường thấy chữ **https://** và một biểu tượng ổ khóa (hoặc biểu tượng cài đặt) ở thanh địa chỉ. Điều đó có nghĩa là kết nối của bạn đang được mã hóa.

## Vấn đề: dữ liệu đi qua nhiều "tay"

Từ điện thoại tới máy chủ của trang web, dữ liệu đi qua bộ phát Wi-Fi, nhà mạng, nhiều bộ định tuyến trung gian. Nếu không được mã hóa, bất kỳ ai ở giữa, ví dụ kẻ xấu dùng chung mạng Wi-Fi quán cà phê, đều có thể đọc được mật khẩu hay số thẻ của bạn.

## Hai chiếc chìa khóa

HTTPS dựa trên **mã hóa khóa công khai**. Mỗi trang web có một cặp khóa:

- **Khóa công khai**: ai cũng có thể biết, dùng để "khóa" dữ liệu.
- **Khóa riêng tư**: chỉ máy chủ giữ, là thứ duy nhất "mở" được dữ liệu đã khóa.

Hãy tưởng tượng chiếc hộp có ổ khóa bấm: ai cũng có thể bấm khóa hộp lại, nhưng chỉ người có chìa mới mở được.

## Cái bắt tay bí mật

Khi bạn truy cập một trang HTTPS, trình duyệt và máy chủ thực hiện một "cái bắt tay" trong vài phần nghìn giây:

1. Máy chủ gửi **chứng chỉ số** chứa khóa công khai, được một tổ chức chứng thực uy tín ký xác nhận.
2. Trình duyệt kiểm tra chứng chỉ có hợp lệ và đúng tên miền không.
3. Hai bên cùng thỏa thuận một **khóa phiên** bí mật, sau đó dùng nó để mã hóa toàn bộ dữ liệu trao đổi với tốc độ cao.

## Ổ khóa không có nghĩa là trang web an toàn

Đây là hiểu lầm phổ biến. Ổ khóa chỉ cho biết **kết nối được mã hóa** và bạn đang nói chuyện với đúng tên miền hiển thị. Kẻ lừa đảo hoàn toàn có thể tạo trang giả mạo như "nganhang-xacminh-taikhoan.com" có HTTPS đầy đủ.

## Mẹo an toàn

- Luôn kiểm tra kỹ **tên miền** trước khi nhập mật khẩu, mã OTP.
- Không nhấn vào đường link lạ gửi qua tin nhắn, kể cả khi trang có ổ khóa.
- Cảnh giác nếu trình duyệt báo "Kết nối không an toàn" ở trang cần đăng nhập.

Ngày nay, phần lớn lưu lượng web trên thế giới đã được mã hóa bằng HTTPS, phần lớn nhờ các dịch vụ cấp chứng chỉ miễn phí như Let's Encrypt.
'''),
dict(c='cong-nghe', t='Con chip nhỏ bằng móng tay chứa hàng tỷ bóng bán dẫn như thế nào?', img='silicon wafer integrated circuit',
d='Bóng bán dẫn là "công tắc" nhỏ nhất của máy tính. Ngành bán dẫn đã thu nhỏ chúng đến mức chỉ rộng vài chục nguyên tử.',
tags=['chip', 'bán dẫn', 'transistor'], src=[E('Transistor'), E('Moore%27s_law'), E('Extreme_ultraviolet_lithography')],
b='''
Con chip trong một chiếc điện thoại thông minh hiện đại có thể chứa **hàng chục tỷ** bóng bán dẫn (transistor), trên một miếng silic nhỏ hơn móng tay. Đây là một trong những thành tựu sản xuất tinh vi nhất mà con người từng đạt được.

## Bóng bán dẫn là gì?

Bóng bán dẫn là một công tắc điện tử không có bộ phận chuyển động. Nó có thể bật (cho dòng điện qua, tương ứng số 1) hoặc tắt (chặn dòng điện, số 0). Kết hợp hàng tỷ công tắc như vậy, máy tính thực hiện được mọi phép tính, từ cộng hai số đến chạy trí tuệ nhân tạo.

Bóng bán dẫn đầu tiên được chế tạo năm 1947 tại Phòng thí nghiệm Bell (Mỹ) bởi John Bardeen, Walter Brattain và William Shockley. Nó to bằng lòng bàn tay. Ba nhà khoa học nhận giải Nobel Vật lý năm 1956.

## Vì sao là silic?

Silic là chất **bán dẫn**: không dẫn điện tốt như kim loại, cũng không cách điện như thủy tinh. Bằng cách pha thêm một lượng rất nhỏ nguyên tố khác (như bo, phốt pho), các kỹ sư điều khiển được khả năng dẫn điện của từng vùng silic. Silic còn có sẵn dồi dào trong cát.

## "In" mạch bằng ánh sáng

Chip được chế tạo bằng kỹ thuật **quang khắc**, tương tự in ảnh:

1. Tấm silic tinh khiết được phủ một lớp chất cảm quang.
2. Ánh sáng chiếu qua một tấm mặt nạ mang hình mẫu mạch, làm thay đổi những vùng được chiếu.
3. Hóa chất rửa trôi các vùng đó, để lộ hình mạch để khắc hoặc phủ vật liệu.
4. Lặp lại hàng chục, hàng trăm lớp.

Các chip tiên tiến nhất dùng **tia cực tím cực ngắn (EUV)** có bước sóng 13,5 nanomet, do một công ty duy nhất ở Hà Lan (ASML) sản xuất máy. Mỗi máy có giá hàng trăm triệu USD.

## Định luật Moore

Năm 1965, Gordon Moore, người sau này đồng sáng lập Intel, nhận xét rằng số bóng bán dẫn trên một con chip tăng gấp đôi đều đặn, về sau ông điều chỉnh thành khoảng mỗi hai năm. "Định luật" này đúng trong nhiều thập kỷ, giúp máy tính ngày càng mạnh và rẻ.

Ngày nay, việc thu nhỏ tiếp gặp nhiều giới hạn vật lý vì kích thước các chi tiết đã gần với kích thước nguyên tử. Các kỹ sư đang chuyển sang xếp chồng chip theo chiều dọc và thiết kế bóng bán dẫn kiểu mới.

## Phòng sạch hơn phòng mổ

Một hạt bụi nhỏ cũng có thể làm hỏng cả con chip. Vì vậy, nhà máy sản xuất chip có phòng sạch với không khí sạch hơn phòng mổ bệnh viện hàng nghìn lần, công nhân phải mặc đồ bảo hộ kín từ đầu tới chân.
'''),
dict(c='cong-nghe', t='Máy tính lượng tử là gì và có thay thế máy tính thường?', img='quantum computer IBM',
d='Máy tính lượng tử dùng qubit, có thể ở trạng thái chồng chập của 0 và 1. Chúng hứa hẹn giải những bài toán đặc biệt, chứ không thay thế máy tính thường.',
tags=['máy tính lượng tử', 'qubit', 'công nghệ tương lai'], src=[E('Quantum_computing'), E('Qubit'), E('Shor%27s_algorithm')],
b='''
Những hình ảnh về máy tính lượng tử thường trông như chiếc đèn chùm bằng vàng treo ngược, với hàng loạt ống dẫn và dây cáp. Bên trong là những con chip được làm lạnh tới gần độ không tuyệt đối. Vậy chúng khác gì máy tính ta đang dùng?

## Bit và qubit

Máy tính thông thường xử lý thông tin bằng **bit**, mỗi bit là 0 hoặc 1.

Máy tính lượng tử dùng **qubit** (bit lượng tử). Nhờ các quy luật của cơ học lượng tử, một qubit có thể ở trạng thái **chồng chập**, một tổ hợp của cả 0 và 1 cùng lúc, cho tới khi được đo. Nhiều qubit còn có thể **vướng víu** với nhau, khiến trạng thái của chúng liên kết chặt chẽ.

## Không phải "thử mọi đáp án cùng lúc"

Một cách giải thích phổ biến nhưng chưa chính xác là máy tính lượng tử "thử tất cả đáp án cùng lúc". Thực tế, khi đo, ta chỉ nhận được một kết quả. Sức mạnh của thuật toán lượng tử nằm ở chỗ khéo léo sắp xếp để các khả năng sai **triệt tiêu nhau** và khả năng đúng **cộng hưởng**, giống như sóng giao thoa. Chỉ một số bài toán có cấu trúc phù hợp mới tận dụng được điều này.

## Máy tính lượng tử giỏi gì?

- **Mô phỏng phân tử và vật liệu**: thế giới phân tử vốn tuân theo cơ học lượng tử, nên máy tính lượng tử có thể giúp thiết kế thuốc, pin, phân bón hiệu quả hơn.
- **Phân tích thừa số số nguyên lớn**: thuật toán Shor (1994) cho thấy máy tính lượng tử đủ mạnh có thể phá được nhiều hệ mã hóa đang bảo vệ Internet. Vì thế, các tổ chức đã bắt đầu chuẩn hóa **mật mã hậu lượng tử** để chuẩn bị trước.
- Một số bài toán tối ưu và tìm kiếm.

## Thách thức lớn: qubit rất "mong manh"

Qubit dễ bị nhiễu bởi nhiệt, rung động, sóng điện từ, khiến thông tin bị sai lệch. Vì vậy, nhiều loại máy tính lượng tử phải hoạt động ở nhiệt độ chỉ vài phần nghìn độ trên độ không tuyệt đối. Các nhà khoa học đang phát triển kỹ thuật **sửa lỗi lượng tử**, dùng nhiều qubit vật lý để tạo ra một qubit "logic" đáng tin cậy.

## Có thay thế máy tính thường không?

Không. Máy tính lượng tử sẽ là công cụ chuyên dụng cho các bài toán đặc biệt, có thể truy cập qua dịch vụ đám mây, giống như siêu máy tính hiện nay. Lướt web, xem phim, soạn văn bản vẫn sẽ do máy tính thông thường đảm nhiệm.
'''),
dict(c='cong-nghe', t='Sạc không dây hoạt động như thế nào?', img='wireless charging pad smartphone',
d='Sạc không dây truyền năng lượng qua từ trường giữa hai cuộn dây, một nguyên lý được Michael Faraday khám phá từ năm 1831.',
tags=['sạc không dây', 'cảm ứng điện từ', 'điện thoại'], src=[E('Wireless_power_transfer'), E('Qi_(standard)'), E('Electromagnetic_induction')],
b='''
Chỉ cần đặt điện thoại lên một tấm đế, pin bắt đầu được sạc mà không cần cắm dây. Công nghệ tưởng như hiện đại này thực ra dựa trên một hiện tượng vật lý được khám phá gần 200 năm trước.

## Cảm ứng điện từ

Năm 1831, nhà khoa học người Anh **Michael Faraday** phát hiện: khi từ trường xuyên qua một cuộn dây thay đổi, trong cuộn dây sẽ xuất hiện dòng điện. Đây là hiện tượng **cảm ứng điện từ**, nguyên lý hoạt động của máy phát điện và máy biến áp.

## Hai cuộn dây "nói chuyện" với nhau

Trong đế sạc không dây có một cuộn dây đồng (cuộn phát). Mặt sau điện thoại cũng có một cuộn dây (cuộn thu).

1. Dòng điện xoay chiều chạy qua cuộn phát tạo ra từ trường biến thiên liên tục.
2. Từ trường này xuyên qua cuộn thu trong điện thoại, sinh ra dòng điện.
3. Mạch điện trong điện thoại chuyển dòng điện này thành dòng một chiều để sạc pin.

Bàn chải đánh răng điện và bếp từ cũng dùng nguyên lý tương tự từ trước khi điện thoại có sạc không dây.

## Chuẩn Qi

Phần lớn điện thoại hiện nay dùng chuẩn **Qi** (đọc là "chi", từ tiếng Trung nghĩa là "khí", năng lượng), do Hiệp hội Sạc không dây (WPC) phát triển. Nhờ chuẩn chung, đế sạc của hãng này có thể sạc điện thoại hãng khác. Phiên bản Qi2 bổ sung nam châm giúp điện thoại tự căn đúng vị trí.

## Ưu và nhược điểm

**Ưu điểm:**
- Tiện lợi, giảm hao mòn cổng sạc.
- Có thể sạc cùng lúc nhiều thiết bị trên một tấm đế.

**Nhược điểm:**
- Hiệu suất thấp hơn sạc dây, một phần năng lượng mất đi dưới dạng nhiệt.
- Thường chậm hơn sạc dây công suất cao.
- Phải đặt đúng vị trí, khoảng cách chỉ vài milimet đến vài centimet. Ốp lưng quá dày hay có kim loại sẽ cản trở.

## Mẹo nhỏ

Nhiệt là "kẻ thù" của pin. Khi sạc không dây, nên tháo ốp quá dày, đặt đế ở nơi thoáng mát và không để vật kim loại như chìa khóa, thẻ ngân hàng giữa điện thoại và đế sạc.
'''),
dict(c='cong-nghe', t='Tủ lạnh làm lạnh bằng cách nào?', img='refrigerator compressor coils',
d='Tủ lạnh không "tạo ra" hơi lạnh, mà bơm nhiệt từ bên trong ra ngoài nhờ một chất làm lạnh liên tục bay hơi rồi ngưng tụ.',
tags=['tủ lạnh', 'nhiệt động lực học', 'đồ gia dụng'], src=[E('Refrigerator'), E('Vapor-compression_refrigeration')],
b='''
Nếu sờ vào mặt sau hoặc hai bên hông tủ lạnh, bạn sẽ thấy nó ấm. Đó là manh mối quan trọng: tủ lạnh không tạo ra hơi lạnh, mà **chuyển nhiệt** từ bên trong ra ngoài căn phòng.

## Nguyên lý: bay hơi thì lấy nhiệt

Khi bạn bôi cồn lên tay, tay thấy mát lạnh vì cồn bay hơi và lấy đi nhiệt từ da. Tủ lạnh dùng chính hiện tượng này, nhưng với một chất đặc biệt gọi là **chất làm lạnh** (môi chất lạnh), có điểm sôi rất thấp, và cho nó chạy vòng tuần hoàn khép kín.

## Bốn bước của một vòng tuần hoàn

1. **Máy nén** (cục chạy ù ù ở dưới đáy tủ) nén khí chất làm lạnh, khiến nó nóng lên và áp suất cao.
2. Khí nóng đi qua **dàn ngưng** (các ống ở mặt sau hoặc thành tủ), tỏa nhiệt ra không khí trong phòng và ngưng tụ thành chất lỏng.
3. Chất lỏng đi qua **van tiết lưu** (hoặc ống mao), áp suất giảm đột ngột, nhiệt độ hạ xuống rất thấp.
4. Chất lỏng lạnh chảy qua **dàn bay hơi** bên trong tủ, bay hơi và hấp thụ nhiệt từ thực phẩm, không khí trong tủ. Khí lại quay về máy nén.

Vòng tuần hoàn cứ thế lặp lại. Máy điều hòa không khí cũng hoạt động theo cùng nguyên lý, chỉ là dàn nóng đặt ngoài trời.

## Vì sao không nên để tủ sát tường?

Tủ lạnh cần thải nhiệt ra ngoài. Nếu mặt sau tủ quá sát tường hoặc bám đầy bụi, nhiệt khó thoát, máy nén phải chạy nhiều hơn, tốn điện và nhanh hỏng. Nên để tủ cách tường khoảng 10–15 cm.

## Mở cửa tủ lạnh có làm mát phòng được không?

Không, mà còn làm phòng nóng hơn. Vì nhiệt lấy từ trong tủ lại thải ra chính căn phòng, cộng thêm nhiệt do động cơ hoạt động, tổng nhiệt lượng trong phòng sẽ tăng.

## Câu chuyện về chất làm lạnh

Các tủ lạnh đời đầu dùng amoniac hay sulfur dioxide, những chất độc hại. Sau đó, chất CFC (freon) an toàn hơn được sử dụng rộng rãi, nhưng lại phá hủy tầng ozone. Nghị định thư Montreal (1987) đã loại bỏ dần CFC. Ngày nay, tủ lạnh dùng các chất ít hại hơn như R600a (isobutane).
'''),
dict(c='cong-nghe', t='Nhận diện khuôn mặt trên điện thoại hoạt động ra sao?', img='face recognition dots infrared',
d='Một số điện thoại chiếu hàng chục nghìn chấm hồng ngoại để dựng bản đồ 3D khuôn mặt, nên không bị đánh lừa bởi một tấm ảnh.',
tags=['nhận diện khuôn mặt', 'sinh trắc học', 'bảo mật'], src=[E('Facial_recognition_system'), E('Face_ID')],
b='''
Chỉ cần nhìn vào màn hình, điện thoại đã mở khóa. Công nghệ nhận diện khuôn mặt nay có mặt khắp nơi: từ điện thoại, cửa ra vào tòa nhà, sân bay đến thanh toán. Nhưng không phải hệ thống nào cũng giống nhau.

## Hai cách "nhìn" khuôn mặt

**1. Nhận diện 2D bằng camera thường.** Camera trước chụp ảnh khuôn mặt, phần mềm tìm vị trí mắt, mũi, miệng và so sánh với ảnh đã lưu. Cách này rẻ, nhưng ở một số máy đời cũ có thể bị đánh lừa bằng ảnh chụp hoặc video.

**2. Nhận diện 3D.** Một số điện thoại có cụm cảm biến chuyên dụng:

- Bộ chiếu **hàng chục nghìn chấm hồng ngoại** vô hình lên khuôn mặt.
- Camera hồng ngoại ghi lại cách các chấm biến dạng theo độ lồi lõm của khuôn mặt, từ đó dựng bản đồ độ sâu 3D.
- Đèn hồng ngoại giúp nhận diện cả trong bóng tối.

Vì đo được độ sâu, hệ thống 3D khó bị đánh lừa bằng ảnh phẳng hơn rất nhiều.

## Từ khuôn mặt thành con số

Dù dùng cách nào, hệ thống không lưu "ảnh chân dung" để so sánh. Một mạng nơ-ron (trí tuệ nhân tạo) chuyển khuôn mặt thành một **dãy số đặc trưng**, giống như "dấu vân tay toán học". Khi mở khóa, dãy số mới được so với dãy đã lưu; nếu đủ giống thì chấp nhận.

Trên điện thoại hiện đại, dữ liệu này thường được mã hóa và lưu trong vùng bảo mật riêng của chip, không gửi lên máy chủ.

## Có chính xác không?

Các hãng thường công bố tỷ lệ người lạ mở khóa được rất thấp, cỡ một phần triệu với hệ thống 3D. Tuy vậy, anh chị em sinh đôi cùng trứng hoặc trẻ em (khuôn mặt chưa phát triển hoàn chỉnh) có thể khiến hệ thống nhầm lẫn.

## Những lo ngại

Nhận diện khuôn mặt ở nơi công cộng đặt ra câu hỏi về **quyền riêng tư**: ai thu thập dữ liệu, lưu trữ bao lâu, dùng vào việc gì. Một số nghiên cứu cũng cho thấy các hệ thống cũ có độ chính xác khác nhau giữa các nhóm người. Nhiều quốc gia đang xây dựng luật để quản lý việc sử dụng công nghệ này.
'''),
dict(c='cong-nghe', t='Vì sao điện thoại chụp đêm đẹp hơn cả máy ảnh nhỏ ngày xưa?', img='smartphone night photography',
d='Camera điện thoại có cảm biến nhỏ, nhưng bù lại bằng "nhiếp ảnh điện toán": chụp hàng loạt khung hình rồi dùng thuật toán ghép thành một bức ảnh.',
tags=['camera điện thoại', 'nhiếp ảnh điện toán', 'chụp đêm'], src=[E('Computational_photography'), E('High-dynamic-range_imaging')],
b='''
Cảm biến ảnh trong điện thoại nhỏ hơn nhiều so với máy ảnh chuyên nghiệp, nên nhận được ít ánh sáng hơn. Thế nhưng ảnh chụp đêm từ điện thoại hiện nay lại sáng rõ đến bất ngờ. Bí quyết nằm ở phần mềm, chứ không chỉ ở ống kính.

## Nhiếp ảnh điện toán

Khi bạn bấm nút chụp, điện thoại thực ra không chụp một tấm. Nó thường chụp **liên tục nhiều khung hình**, có khi từ trước cả lúc bạn bấm, rồi dùng bộ xử lý mạnh mẽ để phân tích và ghép chúng lại. Kỹ thuật này gọi là **nhiếp ảnh điện toán**.

## Chế độ chụp đêm hoạt động ra sao?

1. Điện thoại chụp hàng loạt khung hình trong vài giây.
2. Thuật toán căn chỉnh các khung hình với nhau, bù lại rung tay.
3. Các khung hình được **cộng gộp**: chi tiết thật xuất hiện ở mọi khung nên được giữ lại và sáng lên, còn nhiễu hạt xuất hiện ngẫu nhiên nên bị trung bình hóa và giảm đi.
4. Trí tuệ nhân tạo nhận diện từng vùng (bầu trời, khuôn mặt, đèn đường) để điều chỉnh màu sắc, độ sáng phù hợp.

Đó là lý do khi chụp đêm, điện thoại yêu cầu bạn giữ yên máy trong vài giây.

## HDR: cân bằng sáng tối

Khi chụp ngược sáng, máy ảnh thường gặp khó: hoặc bầu trời trắng xóa, hoặc người bị tối đen. Kỹ thuật **HDR** ghép các khung hình phơi sáng khác nhau, lấy chi tiết vùng sáng từ khung tối và chi tiết vùng tối từ khung sáng.

## Chế độ chân dung xóa phông

Máy ảnh chuyên nghiệp tạo phông nền mờ nhờ ống kính lớn. Điện thoại "giả lập" hiệu ứng này: dùng hai camera, cảm biến độ sâu hoặc AI để ước tính khoảng cách của từng điểm, tách chủ thể ra rồi làm mờ nền bằng phần mềm. Đôi khi bạn sẽ thấy lỗi ở những chỗ khó như tóc rối hay kính mắt.

## Ảnh đẹp hơn hay "ảnh giả"?

Nhiếp ảnh điện toán đặt ra câu hỏi thú vị: bức ảnh bao nhiêu phần là thực tế, bao nhiêu phần do thuật toán "vẽ" thêm? Ví dụ, một số chế độ chụp Mặt Trăng từng bị phát hiện tăng chi tiết bằng AI vượt quá những gì cảm biến thực sự ghi được. Với nhiếp ảnh báo chí và khoa học, ranh giới này rất quan trọng.
'''),
dict(c='cong-nghe', t='Vì sao công nghệ Bluetooth lại mang tên một vị vua?', img='Harald Bluetooth runestone Jelling',
d='Bluetooth được đặt theo tên vua Harald "Răng Xanh" của Đan Mạch thế kỷ 10, người thống nhất các bộ tộc, như công nghệ này kết nối các thiết bị.',
tags=['bluetooth', 'kết nối không dây', 'lịch sử công nghệ'], src=[E('Bluetooth'), E('Harald_Bluetooth')],
b='''
Tai nghe không dây, đồng hồ thông minh, chuột máy tính, loa di động… đều kết nối với nhau qua Bluetooth. Nhưng ít ai biết cái tên này bắt nguồn từ một vị vua Viking.

## Vua Harald "Răng Xanh"

Harald Gormsson là vua Đan Mạch vào thế kỷ 10, nổi tiếng vì đã thống nhất các bộ tộc Đan Mạch và đưa Kitô giáo vào vương quốc. Ông có biệt danh **"Blåtand"**, tức "Răng Xanh" trong tiếng Anh là Bluetooth. Nguồn gốc biệt danh vẫn chưa rõ, có giả thuyết cho rằng ông có một chiếc răng chết bị đổi màu.

## Một cái tên tạm thời

Cuối những năm 1990, nhiều công ty công nghệ (trong đó có Ericsson, Intel, Nokia) hợp tác phát triển một chuẩn kết nối không dây tầm ngắn. Jim Kardach, kỹ sư của Intel, lúc đó đang đọc sách về lịch sử Viking và đề xuất tên mã "Bluetooth": giống như vua Harald thống nhất các bộ tộc, công nghệ này sẽ thống nhất các chuẩn kết nối khác nhau.

Cái tên ban đầu chỉ là tạm thời, nhưng vì những tên khác không được chọn hoặc vướng bản quyền, "Bluetooth" đã được giữ lại.

## Logo là chữ cổ

Biểu tượng Bluetooth là sự kết hợp hai chữ **rune** (chữ viết cổ của người Bắc Âu): ᚼ (Hagall, tương ứng chữ H) và ᛒ (Bjarkan, chữ B), là chữ cái đầu tên Harald Bluetooth.

## Bluetooth hoạt động thế nào?

- Dùng sóng vô tuyến ở dải tần **2,4 GHz**, cùng dải với Wi-Fi và lò vi sóng.
- Để tránh nhiễu, Bluetooth liên tục **"nhảy tần"**, đổi kênh nhiều lần mỗi giây.
- Tầm hoạt động thông thường khoảng 10 mét, các phiên bản mới có thể xa hơn.
- Phiên bản **Bluetooth Low Energy** tiêu thụ rất ít điện, cho phép các thiết bị như vòng đeo tay sức khỏe chạy hàng tuần chỉ với một lần sạc.

## Mẹo bảo mật

Nên tắt chế độ "có thể tìm thấy" khi không cần ghép đôi, và không chấp nhận yêu cầu kết nối từ thiết bị lạ ở nơi công cộng.
'''),
dict(c='cong-nghe', t='Blockchain là gì? Giải thích dễ hiểu cho người mới', img='blockchain concept',
d='Blockchain là một cuốn sổ cái được chép ra hàng nghìn bản và khóa bằng mật mã, khiến việc sửa đổi lịch sử gần như không thể.',
tags=['blockchain', 'tiền mã hóa', 'mật mã học'], src=[E('Blockchain'), E('Bitcoin'), ('Satoshi Nakamoto – Bitcoin whitepaper (2008)', 'https://bitcoin.org/bitcoin.pdf')],
b='''
Blockchain thường được nhắc tới cùng Bitcoin và tiền mã hóa. Nhưng bản thân công nghệ này là một ý tưởng khá đơn giản về cách ghi chép dữ liệu.

## Cuốn sổ cái chung

Hãy tưởng tượng một lớp học có quỹ lớp. Thay vì chỉ thủ quỹ giữ sổ ghi chép thu chi, **mọi học sinh** đều giữ một bản sao giống hệt nhau. Mỗi khi có khoản thu chi mới, cả lớp cùng kiểm tra rồi ghi vào sổ của mình. Nếu một người cố sửa sổ của riêng mình, bản đó sẽ khác với hàng chục bản còn lại và bị phát hiện ngay.

Blockchain chính là một cuốn sổ cái như vậy, được sao chép trên hàng nghìn máy tính khắp thế giới.

## "Khối" và "chuỗi"

- Dữ liệu (ví dụ các giao dịch) được gom thành từng **khối** (block).
- Mỗi khối chứa một **mã băm** (hash), một dạng "dấu vân tay số" của khối trước đó.
- Các khối nối với nhau thành **chuỗi** (chain).

Mã băm có đặc điểm: chỉ cần thay đổi một ký tự trong dữ liệu, mã băm sẽ thay đổi hoàn toàn. Vì vậy, nếu ai đó sửa một khối cũ, mọi khối phía sau đều bị "gãy", phải tính lại toàn bộ, điều gần như bất khả thi trên mạng lưới lớn.

## Ai được ghi khối mới?

Mỗi blockchain có quy tắc đồng thuận riêng. Bitcoin dùng **bằng chứng công việc**: các máy tính ("thợ đào") cạnh tranh giải một câu đố toán học cần nhiều sức tính toán; ai giải được trước được quyền thêm khối và nhận thưởng. Cách này rất an toàn nhưng tiêu thụ nhiều điện năng. Một số blockchain khác như Ethereum đã chuyển sang **bằng chứng cổ phần**, tiết kiệm năng lượng hơn nhiều.

## Bitcoin – ứng dụng đầu tiên

Năm 2008, một người (hoặc nhóm người) dưới bút danh **Satoshi Nakamoto** công bố bài viết mô tả Bitcoin, hệ thống tiền điện tử ngang hàng không cần ngân hàng trung gian. Danh tính thật của Satoshi đến nay vẫn là bí ẩn.

## Lưu ý quan trọng

Blockchain có thể được ứng dụng trong truy xuất nguồn gốc hàng hóa, chứng nhận văn bằng, thanh toán quốc tế. Nhưng giá tiền mã hóa biến động rất mạnh, và có vô số dự án lừa đảo mượn danh blockchain. Hãy hết sức thận trọng với những lời mời đầu tư "lợi nhuận cao, không rủi ro", và tìm hiểu quy định pháp luật hiện hành trước khi tham gia.
'''),
dict(c='cong-nghe', t='Deepfake là gì và làm sao để nhận biết?', img='deepfake face swap',
d='Deepfake dùng trí tuệ nhân tạo để tạo video, giọng nói giả như thật. Kẻ lừa đảo đã dùng chúng để giả danh người thân, lãnh đạo.',
tags=['deepfake', 'trí tuệ nhân tạo', 'lừa đảo trực tuyến'], src=[E('Deepfake'), E('Generative_adversarial_network')],
b='''
Một cuộc gọi video từ "người thân" khẩn khoản nhờ chuyển tiền gấp. Gương mặt và giọng nói đều quen thuộc, nhưng hình ảnh hơi mờ và cuộc gọi bị ngắt nhanh. Đó có thể là **deepfake**, một trong những chiêu lừa đảo công nghệ cao đáng lo ngại hiện nay.

## Deepfake là gì?

Deepfake (ghép từ "deep learning" – học sâu và "fake" – giả) là hình ảnh, video hoặc âm thanh được tạo hay chỉnh sửa bằng trí tuệ nhân tạo để trông như thật. Công nghệ có thể:

- Ghép khuôn mặt người này vào cơ thể người khác trong video.
- Làm cho một người "nói" những câu họ chưa từng nói, khớp cả khẩu hình.
- Nhân bản giọng nói chỉ từ vài giây ghi âm.

## AI tạo deepfake thế nào?

Các mô hình AI được huấn luyện trên rất nhiều ảnh, video của một người để học đặc điểm khuôn mặt, biểu cảm, giọng nói. Một kỹ thuật nổi tiếng là **mạng đối nghịch tạo sinh** (GAN), trong đó hai mạng nơ-ron "thi đấu": một mạng cố tạo ảnh giả, mạng kia cố phát hiện giả. Qua hàng triệu vòng, ảnh giả ngày càng khó phân biệt. Ngày nay, nhiều mô hình tạo sinh mới còn mạnh hơn.

## Dấu hiệu nhận biết

Deepfake ngày càng tinh vi, nhưng bạn vẫn có thể để ý:

- Chuyển động mắt, chớp mắt không tự nhiên; ánh sáng trên mặt không khớp với khung cảnh.
- Viền khuôn mặt, tóc, tai bị nhòe hoặc "nhấp nháy" khi người trong video quay đầu.
- Khẩu hình không khớp hoàn toàn với tiếng; giọng nói đều đều, thiếu cảm xúc.
- Cuộc gọi ngắn, chất lượng kém, viện cớ mạng yếu, rồi chuyển sang nhắn tin vay tiền.

## Cách tự bảo vệ

1. **Gọi lại** cho người thân qua số điện thoại quen thuộc để xác minh trước khi chuyển tiền.
2. Thỏa thuận với gia đình một **câu hỏi bí mật** chỉ người nhà biết.
3. Hạn chế đăng công khai nhiều video, ghi âm giọng nói rõ nét lên mạng xã hội.
4. Cảnh giác với mọi yêu cầu chuyển tiền gấp, dù đến từ ai.

## Không chỉ có mặt tối

Công nghệ tương tự cũng được dùng tích cực: lồng tiếng phim sang nhiều ngôn ngữ, phục dựng giọng nói cho người bệnh mất tiếng, làm hiệu ứng điện ảnh. Vấn đề nằm ở cách con người sử dụng nó.
'''),
]

write(items, '2026-11-30')
