from mk import write, E

items = [
dict(c='cong-nghe', t='Trí tuệ nhân tạo học như thế nào?', img='artificial neural network diagram',
d='Các hệ thống AI hiện đại không được lập trình từng quy tắc mà "học" từ dữ liệu, bằng cách điều chỉnh hàng triệu đến hàng tỷ tham số.',
tags=['trí tuệ nhân tạo', 'học máy', 'mạng nơ-ron'], src=[E('Machine_learning'), E('Artificial_neural_network')],
b='''
Làm sao dạy máy tính nhận ra con mèo trong ảnh? Cách cũ là viết quy tắc: có tai nhọn, có ria, có đuôi… Nhưng mèo có muôn hình vạn trạng, quy tắc nào cũng có ngoại lệ. Trí tuệ nhân tạo (AI) hiện đại đi theo hướng khác: cho máy **xem thật nhiều ví dụ** và để nó tự tìm ra quy luật.

## Học máy: học từ dữ liệu

**Học máy** (machine learning) là cách xây dựng chương trình bằng dữ liệu thay vì quy tắc viết tay. Ta đưa vào hàng nghìn, hàng triệu ảnh đã gắn nhãn "mèo" hoặc "không phải mèo". Chương trình đoán, so với đáp án đúng, rồi tự điều chỉnh để lần sau đoán chính xác hơn. Lặp lại rất nhiều lần, nó dần giỏi lên.

## Mạng nơ-ron nhân tạo

Phần lớn AI ngày nay dùng **mạng nơ-ron nhân tạo**, lấy cảm hứng rất lỏng lẻo từ não người. Mạng gồm nhiều lớp "nơ-ron" là các phép tính đơn giản, nối với nhau bằng các **trọng số**. Lớp đầu có thể nhận ra nét, cạnh. Lớp sau ghép thành hình dạng như mắt, tai. Lớp cuối kết luận "đây là mèo". Khi mạng có nhiều lớp, ta gọi là **học sâu** (deep learning).

Quá trình huấn luyện là tìm bộ trọng số tốt nhất. Thuật toán **lan truyền ngược** tính xem mỗi trọng số góp phần vào sai số bao nhiêu, rồi chỉnh từng chút một.

## Mô hình ngôn ngữ lớn

Các trợ lý trò chuyện như ChatGPT hay Claude dựa trên **mô hình ngôn ngữ lớn**. Chúng được huấn luyện trên lượng văn bản khổng lồ với nhiệm vụ cơ bản là dự đoán từ tiếp theo. Từ nhiệm vụ đơn giản đó, kết hợp với các bước huấn luyện thêm, mô hình học được ngữ pháp, kiến thức và cách lập luận ở mức nhất định.

## Giới hạn cần biết

AI có thể sai một cách rất tự tin, đôi khi "bịa" ra thông tin nghe hợp lý. Nó cũng có thể học theo thiên kiến có sẵn trong dữ liệu. Vì vậy, với thông tin quan trọng, người dùng nên kiểm tra lại từ nguồn đáng tin cậy.
'''),
dict(c='cong-nghe', t='GPS biết vị trí của bạn bằng cách nào?', img='GPS satellite',
d='Điện thoại nhận tín hiệu thời gian từ ít nhất bốn vệ tinh rồi tính khoảng cách để xác định vị trí. Thuyết tương đối của Einstein cũng góp mặt trong đó.',
tags=['gps', 'vệ tinh', 'định vị'], src=[E('Global_Positioning_System'), ('GPS.gov', 'https://www.gps.gov/systems/gps/')],
b='''
Mở bản đồ trên điện thoại, chấm xanh hiện ngay đúng chỗ bạn đứng. Điện thoại không gửi gì lên vệ tinh cả. Nó chỉ **lắng nghe**.

## Chòm vệ tinh trên đầu

Hệ thống GPS của Mỹ gồm khoảng 30 vệ tinh hoạt động, bay ở độ cao khoảng 20.200 km. Chúng được bố trí để ở bất kỳ đâu trên Trái Đất, lúc nào cũng có ít nhất 4 vệ tinh "nhìn thấy" bạn. Mỗi vệ tinh mang đồng hồ nguyên tử cực chính xác và liên tục phát tín hiệu: "Tôi là vệ tinh số X, bây giờ là thời điểm Y".

## Đo khoảng cách bằng thời gian

Tín hiệu đi với tốc độ ánh sáng. Điện thoại so thời điểm tín hiệu được phát với lúc nhận, suy ra tín hiệu đã đi bao lâu, từ đó tính **khoảng cách** tới vệ tinh. Biết khoảng cách tới một vệ tinh, bạn nằm đâu đó trên một mặt cầu. Với ba vệ tinh, các mặt cầu giao nhau tại một điểm. Vệ tinh thứ tư giúp hiệu chỉnh sai số đồng hồ của điện thoại. Phương pháp này gọi là **định vị đa điểm**.

## Einstein trong túi quần bạn

Vì ánh sáng đi khoảng 300.000 km mỗi giây, sai một phần triệu giây là sai khoảng 300 mét. Thuyết tương đối cho thấy đồng hồ trên vệ tinh chạy khác dưới mặt đất: chậm đi do bay nhanh, nhanh lên do lực hấp dẫn yếu hơn. Tổng cộng, đồng hồ vệ tinh nhanh hơn khoảng **38 micro giây mỗi ngày**. Nếu không hiệu chỉnh, sai số định vị sẽ tích lũy khoảng 10 km mỗi ngày.

## Không chỉ có GPS

Ngoài GPS của Mỹ còn có GLONASS (Nga), Galileo (châu Âu) và BeiDou (Trung Quốc). Điện thoại hiện đại thường dùng nhiều hệ cùng lúc, kết hợp sóng Wi-Fi và trạm điện thoại để định vị nhanh và chính xác hơn, đặc biệt trong đô thị nhiều nhà cao tầng.
'''),
dict(c='cong-nghe', t='Internet đi qua đáy biển như thế nào?', img='submarine communications cable',
d='Hơn 95% lưu lượng internet quốc tế đi qua cáp quang dưới đáy biển. Việt Nam kết nối với thế giới qua một số tuyến cáp chính.',
tags=['internet', 'cáp quang biển', 'viễn thông'], src=[E('Submarine_communications_cable'), E('Optical_fiber')],
b='''
Khi bạn xem một video đặt máy chủ ở Mỹ, dữ liệu không bay qua vệ tinh như nhiều người nghĩ. Phần lớn nó đi qua những sợi **cáp quang nằm dưới đáy biển**, dài hàng nghìn kilômét.

## Mạng lưới khổng lồ dưới đại dương

Hiện có khoảng 500–600 tuyến cáp quang biển đang hoạt động, tổng chiều dài hơn 1 triệu km. Chúng mang **hơn 95%** lưu lượng dữ liệu quốc tế. Vệ tinh vẫn quan trọng cho vùng xa xôi, nhưng cáp quang nhanh hơn, dung lượng lớn hơn và rẻ hơn nhiều.

## Sợi cáp to cỡ nào?

Ở vùng biển sâu, cáp chỉ to cỡ vòi tưới cây, đường kính vài centimet. Bên trong là các sợi quang mảnh như sợi tóc, được bọc bởi nhiều lớp đồng, thép, nhựa để chống nước và áp suất. Gần bờ, nơi dễ bị neo tàu hay lưới cá kéo, cáp được bọc giáp dày hơn và chôn dưới đáy biển.

## Ánh sáng chở dữ liệu

Trong sợi quang, dữ liệu được mã hóa thành các xung ánh sáng laser. Ánh sáng phản xạ toàn phần bên trong lõi thủy tinh và đi rất xa. Cứ khoảng 50–100 km lại có bộ khuếch đại để tín hiệu không yếu đi. Mỗi tuyến cáp hiện đại có thể truyền hàng chục đến hàng trăm terabit mỗi giây.

## Việt Nam và những lần "đứt cáp"

Việt Nam kết nối quốc tế qua một số tuyến cáp biển như AAG, APG, IA, AAE-1, SMW3, ADC. Khi có sự cố đứt cáp, thường do neo tàu, động đất hay cá mập cắn trong vài trường hợp hiếm, người dùng sẽ thấy truy cập các trang nước ngoài chậm hẳn. Việc sửa chữa cần tàu chuyên dụng kéo cáp lên, có thể mất vài tuần.
'''),
dict(c='cong-nghe', t='Pin lithium-ion hoạt động ra sao và vì sao chai dần theo thời gian?', img='lithium-ion battery cells',
d='Pin trong điện thoại, xe điện vận hành bằng cách cho ion lithium đi qua lại giữa hai điện cực. Sau hàng trăm lần sạc, dung lượng giảm dần.',
tags=['pin', 'lithium-ion', 'năng lượng'], src=[E('Lithium-ion_battery'), ('Nobel Prize – Chemistry 2019', 'https://www.nobelprize.org/prizes/chemistry/2019/summary/')],
b='''
Điện thoại, laptop, xe máy điện đều dùng **pin lithium-ion**. Phát minh này quan trọng đến mức ba nhà khoa học John Goodenough, Stanley Whittingham và Akira Yoshino nhận giải Nobel Hóa học năm 2019.

## Ion lithium "đi lại" giữa hai cực

Pin có hai điện cực: cực âm thường làm từ than chì (graphit), cực dương làm từ oxit kim loại chứa lithium. Ở giữa là chất điện phân và một lớp màng ngăn.

- **Khi sạc**: dòng điện đẩy các ion lithium từ cực dương sang cực âm, nằm xen giữa các lớp than chì.
- **Khi dùng**: ion lithium quay về cực dương, đồng thời electron chạy qua mạch ngoài, cung cấp điện cho thiết bị.

Lithium là kim loại nhẹ nhất, nên pin lithium-ion chứa được nhiều năng lượng trên mỗi kilôgam, phù hợp cho thiết bị di động.

## Vì sao pin chai?

Mỗi lần sạc xả, một phần nhỏ lithium bị "mắc kẹt" trong các phản ứng phụ, tạo lớp màng trên bề mặt điện cực. Vật liệu điện cực cũng co giãn và dần nứt vỡ. Sau vài trăm đến hơn một nghìn chu kỳ, dung lượng có thể còn khoảng 80% ban đầu.

## Mẹo giữ pin bền hơn

- Tránh để máy nóng: nhiệt độ cao làm pin lão hóa nhanh. Không để điện thoại trong ô tô dưới nắng.
- Hạn chế thường xuyên để pin cạn kiệt về 0% hoặc giữ ở 100% quá lâu. Nhiều điện thoại có chế độ sạc tối ưu, dừng ở khoảng 80%.
- Dùng sạc chính hãng hoặc đạt chuẩn.

## Cẩn thận với pin phồng

Pin bị va đập, sạc sai cách hoặc lỗi sản xuất có thể quá nhiệt và cháy. Nếu thấy pin phồng, nóng bất thường hay có mùi lạ, hãy ngừng sử dụng và mang đi kiểm tra. Không sạc xe điện qua đêm trong lối đi chung hay gần chỗ ngủ.
'''),
dict(c='cong-nghe', t='Mã QR chứa thông tin như thế nào?', img='QR code',
d='Mã QR được một kỹ sư Nhật Bản tạo ra năm 1994 để theo dõi linh kiện ô tô. Các ô vuông đen trắng mã hóa dữ liệu kèm cơ chế tự sửa lỗi.',
tags=['mã qr', 'mã hóa', 'thanh toán'], src=[E('QR_code'), E('Reed%E2%80%93Solomon_error_correction')],
b='''
Từ thanh toán ở quán cà phê đến quét thông tin sản phẩm, mã QR đã trở nên quen thuộc với người Việt. Ít ai biết nó ra đời từ nhà máy ô tô.

## Ra đời để theo dõi linh kiện

Năm 1994, kỹ sư **Masahiro Hara** của công ty Denso Wave (thuộc tập đoàn Toyota) tạo ra mã QR, viết tắt của "Quick Response" – phản hồi nhanh. Mã vạch truyền thống chỉ chứa khoảng 20 ký tự và phải quét theo một chiều. Mã QR là mã hai chiều, chứa được tới vài nghìn ký tự và quét được từ mọi góc. Denso Wave không thu phí bản quyền, nhờ đó mã QR lan rộng khắp thế giới.

## Giải phẫu một mã QR

- **Ba ô vuông lớn ở góc**: giúp máy quét nhận ra vị trí và hướng của mã.
- **Ô vuông nhỏ căn chỉnh**: giúp đọc đúng khi mã bị cong hoặc chụp xiên.
- **Đường định thời**: dải ô đen trắng xen kẽ giúp xác định kích thước lưới.
- **Vùng dữ liệu**: các ô đen trắng còn lại mã hóa nội dung dưới dạng số nhị phân.

## Rách, bẩn vẫn quét được

Mã QR dùng thuật toán sửa lỗi **Reed–Solomon**, có thể khôi phục dữ liệu ngay cả khi một phần mã bị che hoặc hỏng, tối đa khoảng 30% tùy mức cài đặt. Đó là lý do nhiều mã QR có logo ở giữa mà vẫn quét được.

## Cảnh giác với mã QR lừa đảo

Vì không đọc được bằng mắt, mã QR có thể dẫn tới trang web giả mạo. Kẻ gian đôi khi dán mã QR giả đè lên mã thanh toán thật. Trước khi chuyển tiền, hãy kiểm tra kỹ **tên người nhận** hiển thị trên ứng dụng ngân hàng. Không quét mã lạ yêu cầu đăng nhập hoặc cung cấp mã OTP.
'''),
dict(c='cong-nghe', t='Màn hình cảm ứng nhận biết ngón tay bạn bằng cách nào?', img='capacitive touchscreen smartphone',
d='Màn hình điện dung trên điện thoại cảm nhận sự thay đổi điện tích khi ngón tay chạm vào. Đó là lý do đeo găng tay thường thì không bấm được.',
tags=['màn hình cảm ứng', 'điện dung', 'điện thoại'], src=[E('Touchscreen'), E('Capacitive_sensing')],
b='''
Bạn chạm nhẹ, vuốt, phóng to bằng hai ngón tay, điện thoại đều hiểu. Nhưng thử dùng bút bi hay đeo găng tay len, màn hình lại "làm ngơ". Vì sao?

## Màn hình điện dung

Hầu hết điện thoại thông minh dùng **màn hình cảm ứng điện dung**. Dưới lớp kính là một lưới điện cực trong suốt, thường làm từ oxit thiếc indium (ITO), tạo ra một điện trường đều trên bề mặt.

Cơ thể người dẫn điện. Khi ngón tay chạm vào, nó "hút" một phần điện tích, làm thay đổi **điện dung** tại điểm đó. Bộ điều khiển quét lưới điện cực hàng trăm lần mỗi giây, tìm ra chỗ thay đổi và xác định tọa độ ngón tay. Vì đo được nhiều điểm cùng lúc, màn hình hỗ trợ **đa điểm**, cho phép thao tác hai ngón tay.

## Vì sao găng tay, bút bi không dùng được?

Len, vải hay nhựa là vật cách điện, không làm thay đổi điện dung. Găng tay cảm ứng có sợi dẫn điện ở đầu ngón. Bút cảm ứng cho điện thoại cũng có đầu bằng cao su dẫn điện.

## Màn hình điện trở – thế hệ cũ

Trước đây, máy ATM, máy PDA hay điện thoại đời cũ thường dùng **màn hình điện trở**: hai lớp màng dẫn điện cách nhau một khe nhỏ. Khi ấn mạnh, hai lớp chạm nhau và máy tính tọa độ. Loại này bấm được bằng bất cứ vật gì nhưng cần lực ấn, kém nhạy và không đa điểm.

## Vì sao màn hình "loạn" khi ướt?

Nước cũng dẫn điện. Giọt nước trên màn hình có thể bị hiểu nhầm là ngón tay, khiến màn hình tự bấm lung tung. Nhiều điện thoại có thuật toán lọc nhiễu, nhưng tốt nhất vẫn nên lau khô trước khi dùng.
'''),
dict(c='cong-nghe', t='Máy in 3D tạo ra đồ vật như thế nào?', img='3D printer printing',
d='Máy in 3D đắp vật liệu từng lớp mỏng theo bản thiết kế số. Công nghệ này đang được dùng từ làm đồ chơi đến in bộ phận cấy ghép y tế.',
tags=['in 3d', 'sản xuất', 'công nghệ'], src=[E('3D_printing'), E('Fused_filament_fabrication')],
b='''
Thay vì đẽo gọt một khối vật liệu, máy in 3D làm ngược lại: **đắp** vật liệu từng lớp mỏng cho đến khi thành hình. Vì thế công nghệ này còn được gọi là **sản xuất bồi đắp**.

## Từ bản vẽ đến vật thể

Đầu tiên, người dùng thiết kế mô hình 3D trên máy tính hoặc tải mẫu có sẵn. Phần mềm "cắt lát" chia mô hình thành hàng trăm, hàng nghìn lớp mỏng, thường dày 0,1–0,3 mm, và tạo lệnh cho máy in. Máy in lần lượt tạo từng lớp, lớp sau chồng lên lớp trước.

## Các công nghệ phổ biến

- **In đùn sợi nhựa (FDM/FFF)**: phổ biến nhất ở gia đình và trường học. Sợi nhựa như PLA được nung chảy ở khoảng 200°C và đùn qua đầu phun nhỏ, giống như dùng súng bắn keo vẽ từng lớp.
- **In nhựa lỏng (SLA/DLP)**: chiếu tia UV làm đông cứng nhựa lỏng từng lớp, cho chi tiết rất mịn, hay dùng làm trang sức, nha khoa.
- **Thiêu kết bột (SLS) và in kim loại**: dùng laser nung chảy bột nhựa hoặc bột kim loại, tạo chi tiết bền cho công nghiệp, hàng không.

## Ứng dụng đa dạng

- **Y tế**: in mô hình nội tạng giúp bác sĩ lên kế hoạch phẫu thuật, in máng niềng răng trong suốt, chân tay giả giá rẻ, khớp nhân tạo bằng titan.
- **Công nghiệp**: làm mẫu thử nhanh, chi tiết động cơ máy bay nhẹ và phức tạp mà phương pháp truyền thống khó làm.
- **Xây dựng**: một số nơi đã thử in nhà bằng bê tông.
- **Giáo dục và sở thích**: học sinh tự thiết kế và in đồ dùng, đồ chơi.

## Giới hạn

In 3D thường chậm hơn sản xuất hàng loạt bằng khuôn, nên phù hợp với sản phẩm số lượng ít, tùy chỉnh. Vật in bằng nhựa có thể kém bền theo chiều ghép giữa các lớp.
'''),
dict(c='cong-nghe', t='Wi-Fi truyền dữ liệu qua không khí bằng cách nào?', img='Wi-Fi router antennas',
d='Wi-Fi dùng sóng vô tuyến ở tần số 2,4 GHz, 5 GHz và 6 GHz để truyền dữ liệu. Tường dày, lò vi sóng và khoảng cách đều ảnh hưởng tới tốc độ.',
tags=['wi-fi', 'sóng vô tuyến', 'mạng'], src=[E('Wi-Fi'), E('IEEE_802.11')],
b='''
Wi-Fi giúp điện thoại, laptop kết nối internet mà không cần dây. Bản chất của nó là **sóng vô tuyến**, cùng họ với sóng radio FM, nhưng ở tần số cao hơn nhiều.

## Các dải tần

Wi-Fi hoạt động chủ yếu ở ba dải tần:
- **2,4 GHz**: đi xa, xuyên tường tốt hơn, nhưng chậm hơn và dễ bị nhiễu vì nhiều thiết bị khác cũng dùng, như lò vi sóng, tai nghe Bluetooth.
- **5 GHz**: nhanh hơn, ít nhiễu hơn, nhưng tầm phủ ngắn hơn và yếu khi qua tường.
- **6 GHz**: có trong Wi-Fi 6E và Wi-Fi 7, rất nhanh và thoáng, nhưng tầm xa còn hạn chế hơn.

## Dữ liệu được "gửi" lên sóng ra sao?

Bộ phát Wi-Fi (router) thay đổi sóng theo các cách tinh vi, gọi là **điều chế**, để mã hóa các bit 0 và 1. Các chuẩn hiện đại chia kênh thành nhiều sóng mang nhỏ và dùng nhiều ăng-ten để gửi nhiều luồng dữ liệu cùng lúc, kỹ thuật gọi là **MIMO**. Nhờ đó tốc độ tăng gấp nhiều lần.

## Tên gọi các thế hệ

Tổ chức Wi-Fi Alliance đặt tên đơn giản cho các chuẩn kỹ thuật IEEE 802.11: Wi-Fi 4 (802.11n), Wi-Fi 5 (802.11ac), Wi-Fi 6 (802.11ax), và Wi-Fi 7 (802.11be).

## Mẹo cho Wi-Fi mạnh hơn

- Đặt router ở vị trí cao, trung tâm ngôi nhà, tránh góc khuất, tủ kim loại hay gần bể cá.
- Nhà nhiều tầng nên dùng hệ thống **mesh** gồm nhiều điểm phát.
- Đổi kênh Wi-Fi nếu khu vực có quá nhiều mạng của hàng xóm.
- Đặt mật khẩu mạnh và dùng chuẩn bảo mật WPA2 hoặc WPA3.

> Tên "Wi-Fi" là một tên thương hiệu dễ nhớ, không phải viết tắt của "Wireless Fidelity" như nhiều người vẫn nghĩ.
'''),
dict(c='cong-nghe', t='Xe điện có thực sự sạch hơn xe xăng?', img='electric car charging station',
d='Xe điện không thải khí khi chạy, nhưng việc sản xuất pin và nguồn điện để sạc cũng tạo phát thải. Các phân tích vòng đời cho thấy bức tranh tổng thể.',
tags=['xe điện', 'môi trường', 'năng lượng'], src=[E('Electric_vehicle'), ('IEA – Global EV Outlook', 'https://www.iea.org/reports/global-ev-outlook-2024')],
b='''
Xe điện đang xuất hiện ngày càng nhiều trên đường phố Việt Nam. Một câu hỏi hay được đặt ra: nếu điện vẫn phát từ than đá, xe điện có thật sự "xanh"?

## Phải tính cả vòng đời

Để so sánh công bằng, các nhà khoa học dùng **phân tích vòng đời**: tính toàn bộ phát thải từ khai thác nguyên liệu, sản xuất xe, sản xuất pin, nhiên liệu hoặc điện năng tiêu thụ trong nhiều năm sử dụng, đến tái chế.

- **Lúc sản xuất**: xe điện thường phát thải nhiều hơn xe xăng, chủ yếu do sản xuất pin cần khai thác lithium, niken, coban và tiêu tốn nhiều năng lượng.
- **Lúc vận hành**: xe điện không có ống xả. Phát thải phụ thuộc vào nguồn điện. Động cơ điện cũng hiệu quả hơn nhiều: chuyển khoảng 85–90% năng lượng thành chuyển động, trong khi động cơ xăng chỉ khoảng 20–30%.

## Kết quả tổng thể

Phần lớn nghiên cứu, bao gồm báo cáo của Cơ quan Năng lượng Quốc tế (IEA), cho thấy trên toàn vòng đời, xe điện phát thải khí nhà kính **thấp hơn** xe xăng cùng cỡ ở hầu hết các quốc gia. Mức chênh lệch lớn nhất ở nơi có nhiều điện tái tạo, và nhỏ hơn ở nơi phụ thuộc nhiều vào điện than. "Món nợ" phát thải lúc sản xuất pin thường được bù lại sau một đến vài năm sử dụng.

## Lợi ích cho không khí đô thị

Ngay cả khi điện đến từ nhà máy nhiệt điện, khói bụi được thải ra ở nhà máy xa khu dân cư thay vì ngay trên đường phố. Xe điện giúp giảm khí thải và tiếng ồn trong thành phố, điều đặc biệt có ý nghĩa ở Hà Nội và TP.HCM.

## Thách thức còn lại

- Khai thác khoáng sản cho pin có tác động môi trường và xã hội cần được quản lý.
- Tái chế pin cũ cần hệ thống thu gom bài bản.
- Bụi từ lốp xe và phanh vẫn còn, vì xe điện thường nặng hơn.
'''),
dict(c='cong-nghe', t='Điện toán đám mây là gì? "Đám mây" thật ra nằm ở đâu?', img='data center server racks',
d='Ảnh, email, tài liệu "trên mây" thực chất được lưu trong các trung tâm dữ liệu khổng lồ với hàng chục nghìn máy chủ.',
tags=['điện toán đám mây', 'trung tâm dữ liệu', 'internet'], src=[E('Cloud_computing'), E('Data_center')],
b='''
Bạn chụp ảnh và ảnh tự sao lưu "lên đám mây". Email, tài liệu, phim ảnh đều "ở trên mây". Nhưng đám mây không lơ lửng trên trời. Nó nằm trong những tòa nhà rất thật gọi là **trung tâm dữ liệu**.

## Trung tâm dữ liệu

Đó là những nhà kho khổng lồ chứa hàng chục nghìn **máy chủ** xếp trên giá, nối với nhau bằng mạng tốc độ cao. Chúng chạy 24/7, có nguồn điện dự phòng, hệ thống làm mát cực lớn vì máy chủ tỏa rất nhiều nhiệt. Các công ty như Amazon, Microsoft, Google có hàng trăm trung tâm dữ liệu khắp thế giới.

## "Thuê" thay vì "mua"

**Điện toán đám mây** là việc sử dụng tài nguyên máy tính như lưu trữ, sức tính toán, phần mềm qua internet, trả tiền theo mức dùng, thay vì tự mua và vận hành máy móc. Giống như dùng điện lưới thay vì tự xây máy phát.

Có ba mô hình chính:
- **IaaS** (hạ tầng như dịch vụ): thuê máy chủ ảo, ổ lưu trữ.
- **PaaS** (nền tảng như dịch vụ): thuê môi trường để chạy ứng dụng mà không phải lo phần cứng.
- **SaaS** (phần mềm như dịch vụ): dùng phần mềm qua trình duyệt, như Gmail, Google Docs, Microsoft 365.

## Vì sao doanh nghiệp thích dùng?

- Không phải bỏ vốn lớn mua máy chủ.
- Dễ mở rộng: khi lượng khách tăng đột biến, có thể thuê thêm máy trong vài phút.
- Dữ liệu được sao lưu ở nhiều nơi, an toàn hơn khi có sự cố.

## Mặt trái

Trung tâm dữ liệu tiêu thụ lượng điện và nước làm mát rất lớn, nhu cầu càng tăng mạnh cùng với AI. Ngoài ra, dữ liệu của bạn nằm trên máy của người khác, nên cần chọn nhà cung cấp uy tín, bật xác thực hai lớp và cân nhắc kỹ với thông tin nhạy cảm.
'''),
]

write(items, '2026-11-30')
