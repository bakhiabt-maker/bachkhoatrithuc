from mk import write, E, W

C = 'kham-pha'
items = [
dict(c=C, t='Vì sao tháng Hai chỉ có 28 ngày và cứ 4 năm lại có ngày 29?', img='calendar February',
d='Tháng Hai "thiệt thòi" nhất trong năm là do lịch sử lịch La Mã cổ, còn ngày 29/2 xuất hiện vì Trái Đất quay quanh Mặt Trời mất khoảng 365,2422 ngày chứ không tròn 365.',
tags=['lịch', 'năm nhuận', 'tháng Hai', 'La Mã cổ đại'], src=[E('February'), E('Leap_year'), E('Gregorian_calendar')],
b='''
Trong 12 tháng dương lịch, tháng Hai là tháng ngắn nhất: chỉ **28 ngày**, thỉnh thoảng mới được **29 ngày**. Vì sao lại như vậy?

## Lịch La Mã ban đầu chỉ có 10 tháng

Theo truyền thuyết, lịch La Mã đầu tiên (được gán cho vua **Romulus**) chỉ có **10 tháng**, bắt đầu từ tháng Ba (Martius) và kết thúc ở tháng Mười Hai (December), tổng cộng **304 ngày**. Khoảng thời gian mùa đông sau đó **không được tính vào tháng nào** vì không có hoạt động nông nghiệp.

Dấu vết còn lại đến ngày nay: tên **September, October, November, December** có gốc từ các số **7, 8, 9, 10** trong tiếng Latin – vì chúng từng là tháng thứ 7–10.

## Vua Numa thêm hai tháng

Khoảng năm **713 TCN**, vua **Numa Pompilius** cải cách lịch, thêm hai tháng **Januarius** (tháng Một) và **Februarius** (tháng Hai) để lịch khớp với **năm âm lịch** khoảng 355 ngày.

Người La Mã tin rằng **số chẵn là không may mắn**, nên các tháng được cho số ngày lẻ (29 hoặc 31). Nhưng để tổng số ngày khớp, phải có **một tháng có số ngày chẵn**: đó là tháng Hai với **28 ngày**. Tháng Hai cũng là tháng dành cho các nghi lễ **tẩy uế** và tưởng nhớ người chết, nên việc nó trở thành tháng "xui xẻo", ngắn nhất được xem là hợp lý.

## Julius Caesar và năm nhuận

Lịch La Mã vẫn lệch khỏi mùa màng. Năm **46 TCN**, **Julius Caesar** ban hành **lịch Julius**:

- Một năm có **365 ngày**, các tháng có 30 hoặc 31 ngày, riêng tháng Hai giữ 28 ngày.
- Cứ **4 năm** thêm một ngày vào tháng Hai – ra đời **năm nhuận**.

Có một câu chuyện phổ biến rằng hoàng đế **Augustus** đã "lấy" một ngày của tháng Hai để tháng Tám (mang tên ông) dài bằng tháng Bảy (mang tên Julius). Tuy nhiên, các nhà sử học cho rằng đây chỉ là **giai thoại** thời Trung cổ, không có bằng chứng.

## Vì sao cần năm nhuận?

Trái Đất quay quanh Mặt Trời mất khoảng **365,2422 ngày**. Nếu lịch chỉ có 365 ngày, mỗi năm sẽ lệch khoảng 6 giờ; sau 100 năm, lịch lệch gần **25 ngày** so với các mùa.

Thêm một ngày mỗi 4 năm giúp bù gần đúng. Nhưng 365,25 vẫn **dài hơn** thực tế khoảng 11 phút. Năm **1582**, Giáo hoàng **Gregory XIII** cải cách thành **lịch Gregory** (dương lịch ngày nay) với quy tắc:

- Năm chia hết cho **4** là năm nhuận…
- …trừ năm chia hết cho **100** thì không nhuận…
- …trừ khi chia hết cho **400** thì vẫn nhuận.

Vì vậy, năm **2000** là năm nhuận, nhưng **1900** và **2100** thì không.

## Sinh ngày 29/2

Người sinh ngày 29/2 chỉ có "đúng ngày sinh nhật" mỗi 4 năm một lần. Xác suất một người sinh vào ngày này là khoảng **1/1.461**. Họ thường tổ chức sinh nhật vào ngày 28/2 hoặc 1/3 trong những năm không nhuận.
'''),

dict(c=C, t='Trứng gà vỏ nâu và vỏ trắng, loại nào bổ hơn?', img='brown and white chicken eggs',
d='Nhiều người tin trứng vỏ nâu bổ hơn trứng vỏ trắng. Thực tế, màu vỏ chỉ phụ thuộc vào giống gà, còn dinh dưỡng gần như không khác biệt.',
tags=['trứng gà', 'dinh dưỡng', 'quan niệm sai lầm', 'vỏ trứng'], src=[E('Eggshell'), E('Chicken_egg'), E('Protoporphyrin_IX')],
b='''
Ở chợ, trứng gà vỏ **nâu** thường được nhiều người chuộng hơn trứng vỏ **trắng**, vì tin rằng "trứng nâu là trứng gà ta, bổ hơn". Sự thật có đúng vậy?

## Màu vỏ do đâu mà có?

Tất cả trứng gà ban đầu đều có vỏ **màu trắng**, vì thành phần chính là **canxi cacbonat**. Màu nâu được "sơn" thêm ở giai đoạn cuối khi trứng đi qua **ống dẫn trứng** của gà mái:

- Sắc tố **protoporphyrin IX** – sản phẩm liên quan đến quá trình tạo **hemoglobin** trong máu – được phủ lên bề mặt vỏ, tạo ra màu **nâu**.
- Gà đẻ trứng **trắng** đơn giản là **không phủ** sắc tố này.
- Một số giống gà như **Araucana** còn đẻ trứng **màu xanh lam, xanh lục** nhờ sắc tố **biliverdin** – loại sắc tố này thấm vào cả bên trong vỏ.

Vì vậy, nếu bóc lớp ngoài, vỏ trứng nâu vẫn có màu trắng ở bên trong.

## Giống gà quyết định màu trứng

Màu vỏ **chủ yếu do giống gà** (di truyền) quyết định:

- Gà **Leghorn** trắng đẻ trứng **trắng**.
- Gà **Rhode Island Red**, **gà ri**, nhiều giống gà công nghiệp lông màu đẻ trứng **nâu**.

Một mẹo dân gian: gà có **dái tai** màu trắng thường đẻ trứng trắng, gà có dái tai màu đỏ thường đẻ trứng nâu. Quy tắc này **đúng với nhiều giống**, nhưng không phải tuyệt đối.

Độ đậm nhạt của màu nâu còn phụ thuộc vào **tuổi gà**, sức khỏe và căng thẳng: gà già hoặc bị stress thường đẻ trứng nhạt màu hơn.

## Dinh dưỡng có khác nhau không?

Các nghiên cứu cho thấy **không có khác biệt đáng kể** về dinh dưỡng giữa trứng vỏ nâu và vỏ trắng. Một quả trứng gà cỡ vừa (khoảng 50 g) đều chứa khoảng:

- **6–7 g protein** chất lượng cao.
- Chất béo, vitamin (A, D, B12…), khoáng chất, choline, lutein.

Điều thực sự ảnh hưởng tới dinh dưỡng là **thức ăn và điều kiện nuôi** của gà. Ví dụ, gà được bổ sung omega-3 trong thức ăn sẽ đẻ trứng giàu omega-3 hơn; gà được thả vườn, ăn nhiều thực vật xanh có thể có lòng đỏ **đậm màu** hơn.

## Vì sao trứng nâu thường đắt hơn?

Giống gà đẻ trứng nâu thường **to con hơn**, ăn nhiều thức ăn hơn, nên chi phí sản xuất cao hơn. Ở Việt Nam, trứng "**gà ta**" nuôi thả thường có vỏ nâu nhạt và quả nhỏ – người ta chuộng vì hương vị, nhưng màu vỏ không phải là thước đo chất lượng.

## Chọn trứng thế nào?

- Chọn trứng **vỏ sạch, không nứt**, có nguồn gốc rõ ràng.
- Bảo quản trong **tủ lạnh**, đặt đầu nhọn xuống dưới.
- **Nấu chín kỹ**, đặc biệt với trẻ nhỏ, người già, phụ nữ mang thai, để phòng vi khuẩn *Salmonella*.
'''),

dict(c=C, t='Vì sao sợi mì ăn liền lại xoăn tít?', img='instant noodles block',
d='Vắt mì gói xoăn không phải để trông đẹp mắt. Hình dạng ấy giúp mì chiên nhanh, khô đều, đóng gói gọn và nấu chín chỉ trong vài phút.',
tags=['mì ăn liền', 'Momofuku Ando', 'công nghệ thực phẩm', 'sự thật thú vị'], src=[E('Instant_noodle'), E('Momofuku_Ando')],
b='''
Việt Nam là một trong những nước tiêu thụ **mì ăn liền** nhiều nhất thế giới, với hàng tỷ gói mỗi năm. Nhưng bạn có bao giờ thắc mắc vì sao sợi mì trong gói lại **xoăn tít** thay vì thẳng như mì sợi thông thường?

## Người phát minh mì ăn liền

Mì ăn liền được ông **Momofuku Ando**, một doanh nhân người Nhật gốc Đài Loan, phát minh năm **1958**. Sau Chiến tranh Thế giới thứ hai, Nhật Bản thiếu lương thực, Ando chứng kiến những hàng người dài xếp hàng mua mì ramen giữa trời lạnh và muốn tạo ra một loại mì **rẻ, để lâu, nấu nhanh**.

Sau nhiều thử nghiệm trong một xưởng nhỏ sau nhà, ông tìm ra phương pháp **chiên sợi mì trong dầu nóng** – lấy cảm hứng khi thấy vợ mình chiên **tempura**. Sản phẩm đầu tiên là **Chicken Ramen**. Năm **1971**, ông tiếp tục ra mắt **mì ly** (Cup Noodles).

## Vì sao sợi mì xoăn?

Hình dạng xoăn có nhiều lợi ích trong sản xuất:

**1. Chiên nhanh và đều.** Khi chiên, nước trong sợi mì bốc hơi tạo ra **vô số lỗ rỗng nhỏ**. Sợi xoăn tạo **khe hở** giữa các sợi, giúp dầu nóng luồn qua đều, mì chín và khô nhanh, không bị dính bết thành khối đặc.

**2. Nấu nhanh hơn.** Khi chế nước sôi, nước len vào các khe hở và các lỗ rỗng do chiên, giúp mì **mềm chỉ trong 2–3 phút**.

**3. Đóng gói gọn và chắc.** Sợi xoăn đan vào nhau tạo thành **vắt mì chắc chắn**, ít gãy vụn khi vận chuyển, và chứa được nhiều mì hơn trong một thể tích nhỏ.

**4. Sợi mì dài hơn.** Uốn xoăn giúp "nhét" được những sợi mì dài vào một gói nhỏ.

**5. Ăn ngon hơn.** Sợi xoăn **giữ nước súp** tốt hơn, tạo cảm giác dai, vui miệng khi ăn.

## Làm sao tạo ra sợi xoăn?

Trong nhà máy, bột mì được cán mỏng và cắt thành sợi. Khi các sợi mì đi ra từ máy cắt, chúng được đưa lên **băng chuyền chạy chậm hơn** tốc độ sợi mì đi ra. Sợi mì bị "dồn" lại và **gấp khúc, uốn sóng** tự nhiên. Sau đó, mì được hấp chín, cắt thành từng vắt, cho vào khuôn rồi chiên hoặc sấy khô.

## Ăn mì gói sao cho hợp lý?

Mì ăn liền tiện lợi nhưng thường **nhiều muối** (chủ yếu trong gói gia vị), nhiều chất béo và ít chất xơ, vitamin. Để bữa ăn cân đối hơn:

- **Không nên ăn thay bữa chính thường xuyên**.
- Cho bớt gói gia vị để giảm muối.
- Thêm **rau xanh, trứng, thịt** để bổ sung dinh dưỡng.
- Có thể chần sơ mì qua nước sôi, đổ nước đầu đi rồi nấu lại để giảm bớt dầu.
'''),

dict(c=C, t='Chế độ máy bay trên điện thoại để làm gì? Không bật có nguy hiểm không?', img='airplane mode smartphone',
d='Tiếp viên luôn nhắc hành khách bật chế độ máy bay. Điện thoại khó có thể làm rơi máy bay, nhưng sóng điện thoại có thể gây tiếng ồn khó chịu cho phi công.',
tags=['chế độ máy bay', 'điện thoại', 'an toàn hàng không', 'sóng vô tuyến'], src=[E('Airplane_mode'), E('Mobile_phones_on_aircraft')],
b='''
"Quý khách vui lòng tắt nguồn hoặc chuyển điện thoại sang **chế độ máy bay**." Câu nhắc nhở quen thuộc này vang lên trên mọi chuyến bay. Nhưng nếu quên không bật thì sao? Máy bay có gặp nguy hiểm không?

## Chế độ máy bay làm gì?

Khi bật chế độ máy bay, điện thoại **tắt các bộ phận phát sóng vô tuyến**:

- Sóng di động (gọi điện, nhắn tin, dữ liệu 4G/5G).
- Wi-Fi và Bluetooth (có thể bật lại riêng nếu được hãng bay cho phép).

Bạn vẫn có thể nghe nhạc, xem phim đã tải về, chụp ảnh, chơi game offline.

## Vì sao hàng không lo ngại?

**1. Nhiễu thiết bị của phi công.** Khi điện thoại tìm sóng, nó phát tín hiệu khá mạnh. Phi công từng báo cáo nghe thấy tiếng **"rè rè, tạch tạch"** trong tai nghe – giống tiếng loa kêu khi đặt điện thoại gần đó lúc có cuộc gọi đến. Tiếng nhiễu này không làm hỏng máy bay, nhưng có thể gây **khó chịu và mất tập trung** trong những giai đoạn quan trọng như cất cánh, hạ cánh, khi phi công cần nghe rõ chỉ thị từ đài kiểm soát.

**2. Nguyên tắc thận trọng.** Máy bay hiện đại được thiết kế để **chống nhiễu** tốt. Chưa có tai nạn máy bay nào được chứng minh là do điện thoại gây ra. Tuy nhiên, trên một chiếc máy bay có hàng trăm điện thoại cùng phát sóng, các cơ quan hàng không chọn cách **an toàn tối đa**.

**3. Ảnh hưởng mạng mặt đất.** Ở độ cao lớn và tốc độ cao, điện thoại có thể kết nối với **rất nhiều trạm phát sóng** cùng lúc, gây xáo trộn cho mạng di động dưới mặt đất. Đây từng là một lý do quan trọng để các cơ quan quản lý viễn thông hạn chế dùng điện thoại trên máy bay.

## Wi-Fi trên máy bay thì sao?

Nhiều hãng hàng không hiện cung cấp **Wi-Fi trên không** thông qua vệ tinh hoặc trạm mặt đất. Ở một số khu vực như **Liên minh châu Âu**, hành khách còn được dùng dịch vụ di động trên máy bay thông qua một **trạm phát nhỏ đặt trong máy bay**, giúp điện thoại phát sóng ở mức rất thấp. Dù vậy, việc sử dụng luôn phải tuân theo **quy định của hãng bay và cơ quan hàng không** từng nước.

## Lợi ích bất ngờ của chế độ máy bay

Ngay cả khi không đi máy bay, chế độ này cũng hữu ích:

- **Tiết kiệm pin** khi ở vùng sóng yếu (điện thoại liên tục tìm sóng rất tốn pin).
- **Sạc pin nhanh hơn** một chút.
- **Không bị làm phiền** khi cần tập trung hoặc ngủ.

## Kết luận

Quên bật chế độ máy bay **khó có thể làm rơi máy bay**, nhưng có thể gây phiền toái cho phi công và vi phạm quy định. Hãy làm theo hướng dẫn của tổ bay – đó là phép lịch sự và cũng là trách nhiệm của mỗi hành khách.
'''),

dict(c=C, t='Vì sao nghe tiếng mưa rơi lại dễ ngủ đến vậy?', img='rain on window night',
d='Tiếng mưa rì rào, tiếng quạt, tiếng sóng biển giúp nhiều người dễ ngủ hơn. Đó là sức mạnh của những âm thanh đều đặn có tên "tiếng ồn hồng".',
tags=['giấc ngủ', 'tiếng mưa', 'tiếng ồn trắng', 'âm thanh'], src=[E('Pink_noise'), E('White_noise'), E('Sleep')],
b='''
Nhiều người có chung một trải nghiệm: những đêm mưa rả rích, giấc ngủ đến nhanh và sâu hơn. Trên các ứng dụng nghe nhạc, những video "**tiếng mưa để ngủ**" dài hàng giờ có hàng triệu lượt nghe. Vì sao âm thanh của mưa lại dễ chịu đến vậy?

## Tiếng mưa là một loại "tiếng ồn có màu"

Các nhà âm học phân loại tiếng ồn đều đặn theo "màu", dựa trên cách năng lượng âm phân bố ở các tần số:

- **Tiếng ồn trắng**: năng lượng **bằng nhau** ở mọi tần số – nghe như tiếng "xè xè" của tivi mất sóng. Khá chói với nhiều người.
- **Tiếng ồn hồng**: năng lượng **giảm dần** ở tần số cao, nên nghe **trầm và êm hơn**. Tiếng **mưa đều, thác nước, gió thổi qua lá cây, sóng biển** gần với tiếng ồn hồng.
- **Tiếng ồn nâu**: trầm hơn nữa, như tiếng sấm xa, tiếng thác lớn.

## Vì sao giúp dễ ngủ?

**1. Che lấp tiếng động đột ngột.** Bộ não vẫn "lắng nghe" khi ta ngủ. Điều đánh thức ta thường không phải độ ồn, mà là **sự thay đổi đột ngột**: tiếng còi xe, tiếng chó sủa, tiếng đóng cửa. Tiếng mưa tạo ra một **"tấm màn" âm thanh nền** đều đặn, khiến những tiếng động đột ngột ít nổi bật hơn.

**2. Âm thanh "an toàn".** Tiếng mưa đều đặn, dễ đoán, không mang thông tin cần chú ý. Một số nhà nghiên cứu cho rằng não ta diễn giải đây là **tín hiệu an toàn** – "không có gì đáng lo" – giúp cơ thể thư giãn.

**3. Liên tưởng tích cực.** Với nhiều người, tiếng mưa gợi cảm giác **ấm cúng**, được ở trong nhà, an toàn khỏi thời tiết bên ngoài.

Một số nghiên cứu nhỏ còn gợi ý rằng tiếng ồn hồng có thể giúp tăng giấc **ngủ sâu** và cải thiện trí nhớ ở người lớn tuổi, nhưng kết quả chưa thống nhất và cần thêm nghiên cứu.

## Không phải tiếng mưa nào cũng dễ chịu

Mưa **đều, nhẹ** thì êm tai, nhưng **mưa giông có sấm sét** hay mưa đập mạnh lên mái tôn thì lại có thể khiến ta giật mình tỉnh giấc. Âm thanh dễ ngủ cần **đều đặn, không có điểm nhấn đột ngột**.

## Dùng âm thanh nền khi ngủ thế nào cho đúng?

- Để **âm lượng nhỏ**, vừa đủ nghe – các khuyến nghị thường đề xuất không quá khoảng **50 decibel**, tương đương tiếng mưa nhẹ hay tiếng trò chuyện nhỏ.
- Đặt loa **cách xa giường**, không để sát tai.
- Với **trẻ sơ sinh**, máy tạo tiếng ồn phải đặt xa nôi và để âm lượng thấp để bảo vệ thính giác của trẻ.
- Nên hẹn giờ tắt nếu không cần phát cả đêm.

Nếu bạn thường xuyên mất ngủ kéo dài, âm thanh nền chỉ là giải pháp hỗ trợ; hãy xem lại thói quen ngủ và tham khảo ý kiến bác sĩ khi cần.
'''),

dict(c=C, t='Vì sao lốp xe lại có màu đen?', img='car tire tread',
d='Cao su tự nhiên có màu trắng đục, nhưng lốp xe nào cũng đen. Bí mật nằm ở muội than – chất giúp lốp bền gấp nhiều lần và chống được tia nắng mặt trời.',
tags=['lốp xe', 'cao su', 'muội than', 'vật liệu'], src=[E('Tire'), E('Carbon_black'), E('Vulcanization')],
b='''
Ô tô, xe máy, xe đạp có đủ màu sắc, nhưng **lốp xe** thì gần như luôn màu **đen**. Trong khi đó, nhựa cây cao su vừa chảy ra có màu **trắng sữa**, và cao su tự nhiên sau khi chế biến có màu vàng nhạt, ngà ngà. Vậy màu đen từ đâu ra?

## Lốp xe thời đầu có màu trắng

Những chiếc lốp xe đầu thế kỷ 20 thường có màu **trắng, xám hoặc kem** – màu của cao su tự nhiên trộn với **oxit kẽm** (chất giúp tăng độ bền). Chúng khá nhanh mòn, chỉ đi được vài nghìn km.

## Muội than – "thần dược" cho lốp xe

Đầu thế kỷ 20, các nhà sản xuất phát hiện việc trộn **muội than** (carbon black) – bột carbon cực mịn tạo ra khi đốt cháy không hoàn toàn dầu hoặc khí – vào cao su mang lại hiệu quả đáng kinh ngạc. Từ khoảng những năm **1910–1920**, lốp xe dần chuyển sang màu đen.

Muội than có nhiều tác dụng:

- **Tăng độ bền**: các hạt carbon siêu nhỏ liên kết với chuỗi cao su, làm lốp **cứng, chống mài mòn** tốt hơn nhiều lần. Lốp hiện đại có thể đi được hàng chục nghìn km.
- **Chống tia cực tím (UV)**: ánh nắng phá hủy cao su, làm lốp nứt nẻ, giòn. Muội than **hấp thụ tia UV**, bảo vệ lốp.
- **Tản nhiệt**: khi xe chạy, lốp nóng lên do ma sát và biến dạng. Muội than giúp **dẫn nhiệt** ra khỏi những vùng nóng, giảm nguy cơ hỏng lốp.
- **Chống ozone**: ozone trong không khí cũng làm cao su lão hóa.

Một chiếc lốp có thể chứa khoảng **25–30% muội than** theo khối lượng.

## Còn lưu hóa thì sao?

Bên cạnh muội than, một phát minh quan trọng khác là **lưu hóa cao su** do **Charles Goodyear** (Mỹ) tìm ra năm **1839**: đun nóng cao su với **lưu huỳnh**, tạo liên kết giữa các chuỗi phân tử. Cao su lưu hóa không còn dính nhớp khi nóng hay giòn gãy khi lạnh – đây là nền tảng cho ngành lốp xe.

## Lốp màu có tồn tại không?

Có, nhưng hiếm. Một số lốp xe đạp, lốp xe trưng bày, lốp đua đặc biệt có màu sắc nhờ dùng **silica** thay một phần muội than. Tuy nhiên, chúng thường đắt hơn và có thể kém bền hơn dưới nắng. Những chiếc lốp có viền trắng trên xe cổ thực chất chỉ là một **lớp cao su trắng trang trí** ở thành lốp.

## Mẹo chăm sóc lốp xe

- Kiểm tra **áp suất lốp** định kỳ theo khuyến nghị của nhà sản xuất.
- Quan sát **vạch chỉ thị mòn** trên rãnh lốp; thay lốp khi gai mòn tới vạch này.
- Lốp có **vết nứt, phồng** ở thành bên cần được kiểm tra và thay ngay.
- Lốp cũng **lão hóa theo thời gian**, kể cả khi ít đi; nên kiểm tra kỹ lốp đã dùng nhiều năm.
'''),

dict(c=C, t='Ký hiệu @ (a còng) có từ bao giờ và vì sao có trong địa chỉ email?', img='at sign keyboard',
d='Ký hiệu @ đã xuất hiện trong các văn bản buôn bán từ hàng trăm năm trước. Năm 1971, một kỹ sư chọn nó cho email vì… nó gần như không ai dùng.',
tags=['ký hiệu @', 'email', 'Ray Tomlinson', 'lịch sử Internet'], src=[E('At_sign'), E('Ray_Tomlinson'), E('Email')],
b='''
Mỗi ngày, hàng tỷ người gõ ký hiệu **@** khi viết địa chỉ email hay nhắc tên ai đó trên mạng xã hội. Người Việt gọi nó là "**a còng**", người Ý gọi là "chiocciola" (con ốc sên), người Hà Lan gọi là "apestaart" (đuôi khỉ). Ký hiệu nhỏ bé này có một lịch sử dài bất ngờ.

## Ký hiệu của các thương nhân

Nguồn gốc chính xác của @ vẫn còn tranh luận, nhưng có một số bằng chứng thú vị:

- Năm **1536**, một thương nhân người Ý là Francesco Lapi dùng ký hiệu @ trong một lá thư để chỉ **"amphora"** – một đơn vị đo dung tích (bình chứa rượu, dầu).
- Ở Tây Ban Nha và Bồ Đào Nha, @ được dùng để chỉ **"arroba"** – một đơn vị đo khối lượng (khoảng 11–12 kg).
- Một số nhà nghiên cứu còn tìm thấy ký hiệu tương tự trong các bản chép tay thời Trung cổ.

Về sau, trong tiếng Anh thương mại, @ mang nghĩa **"at"** (với giá): ví dụ "**5 apples @ 10 cents**" nghĩa là 5 quả táo, mỗi quả giá 10 xu. Vì vậy, @ có mặt trên **bàn phím máy đánh chữ** cuối thế kỷ 19, rồi được đưa vào bảng mã máy tính.

## Năm 1971: @ bước vào thế giới email

Năm **1971**, kỹ sư người Mỹ **Ray Tomlinson** làm việc cho công ty BBN đã gửi thư điện tử đầu tiên giữa **hai máy tính khác nhau** trên mạng **ARPANET** – tiền thân của Internet.

Ông cần một ký hiệu để tách **tên người dùng** và **tên máy tính**. Tomlinson nhìn bàn phím và chọn **@** vì:

- Nó **hầu như không xuất hiện** trong tên người hay tên máy, nên không gây nhầm lẫn.
- Nó mang nghĩa "**at**" (tại) – rất hợp lý: *người dùng* **tại** *máy chủ*.

Đến nay, cấu trúc **tên@tênmiền** vẫn là chuẩn mực của mọi địa chỉ email trên thế giới. Tomlinson kể lại rằng nội dung bức thư thử nghiệm đầu tiên chỉ là một chuỗi ký tự vô nghĩa, có thể là "QWERTYUIOP", và ông cũng không nhớ chính xác.

## Từ email đến mạng xã hội

Ngày nay, @ còn được dùng để:

- **Nhắc tên (mention)** một người trên mạng xã hội và ứng dụng nhắn tin.
- Đặt **tên tài khoản** (username).
- Trong một số ngôn ngữ lập trình, @ có ý nghĩa đặc biệt.

Năm **2010**, **Bảo tàng Nghệ thuật Hiện đại New York (MoMA)** đã đưa ký hiệu @ vào bộ sưu tập thiết kế của mình, coi đây là một ví dụ xuất sắc về thiết kế vượt thời gian.

## Mẹo nhỏ

Khi đọc địa chỉ email qua điện thoại, nên đọc rõ "**a còng**" và đánh vần tên miền để tránh nhầm lẫn. Và hãy luôn kiểm tra kỹ phần sau @ trong email lạ – kẻ lừa đảo thường dùng tên miền **gần giống** tên miền thật để đánh lừa người nhận.
'''),
]
write(items, '2026-12-09')
