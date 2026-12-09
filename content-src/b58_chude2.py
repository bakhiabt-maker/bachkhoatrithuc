from mk import write, E, W

items = [
dict(c='cong-nghe', t='AI tạo ảnh từ câu chữ như thế nào?', img='diffusion model generated image',
d='Chỉ cần gõ "một chú mèo phi hành gia trên Sao Hỏa", vài giây sau AI đã vẽ xong bức tranh. Bí mật nằm ở mô hình khuếch tán: học cách biến nhiễu hỗn loạn thành hình ảnh có nghĩa.',
tags=['trí tuệ nhân tạo', 'AI tạo ảnh', 'học máy', 'công nghệ'], src=[E('Text-to-image_model'), E('Diffusion_model'), E('Contrastive_Language-Image_Pre-training')],
b='''
Từ năm **2022**, các công cụ như **DALL·E, Midjourney, Stable Diffusion** khiến nhiều người kinh ngạc: gõ một câu mô tả, AI trả về bức ảnh như thật hoặc như tranh vẽ. Chúng hoạt động thế nào?

## Bước 1: Học mối liên hệ giữa chữ và hình

AI được cho xem **hàng trăm triệu đến hàng tỷ cặp ảnh – chú thích** lấy từ Internet. Một mô hình (ví dụ **CLIP**) học cách đặt chữ và hình vào cùng một "không gian ý nghĩa": câu "con chó đang chạy trên bãi biển" sẽ nằm gần những bức ảnh có nội dung đó.

Nhờ vậy, AI "hiểu" được rằng **"hoàng hôn"** thường gắn với màu cam, đỏ; **"tranh sơn dầu"** có nét cọ dày; **"phi hành gia"** mặc bộ đồ trắng có mũ kính.

## Bước 2: Học cách "khử nhiễu"

Phần cốt lõi của đa số công cụ hiện nay là **mô hình khuếch tán** (diffusion model). Quá trình huấn luyện như sau:

1. Lấy một bức ảnh thật.
2. Thêm **nhiễu** (các chấm ngẫu nhiên như màn hình tivi mất sóng) từng chút một, cho đến khi ảnh chỉ còn là nhiễu.
3. Dạy mạng nơ-ron làm **ngược lại**: nhìn ảnh bị nhiễu và đoán xem nên bớt đi phần nhiễu nào để ảnh rõ hơn một chút.

Sau hàng tỷ lần luyện tập, mô hình trở nên rất giỏi việc "lọc" nhiễu.

## Bước 3: Vẽ từ con số không

Khi bạn gõ câu lệnh:

- AI bắt đầu từ một khung ảnh **hoàn toàn là nhiễu ngẫu nhiên**.
- Qua khoảng **vài chục bước**, nó lần lượt khử nhiễu, mỗi bước đều được **câu chữ của bạn "dẫn đường"** để hình ảnh dần hiện ra đúng nội dung mô tả.

Vì nhiễu ban đầu ngẫu nhiên, mỗi lần tạo với cùng một câu lệnh lại ra **một bức khác nhau**. Để chạy nhanh, nhiều mô hình làm việc trong một "không gian nén" nhỏ hơn ảnh thật rồi mới phóng to ra ở bước cuối.

## Vì sao AI hay vẽ sai bàn tay, chữ viết?

AI không "biết" bàn tay có 5 ngón; nó chỉ học các **mẫu hình thống kê**. Bàn tay xuất hiện trong ảnh ở vô số tư thế, ngón che khuất lẫn nhau nên khó học. Chữ viết cũng vậy. Các thế hệ mô hình mới đã cải thiện đáng kể những lỗi này.

## Những vấn đề cần lưu ý

- **Bản quyền**: nhiều nghệ sĩ phản đối việc tranh của họ được dùng để huấn luyện mà không xin phép.
- **Ảnh giả**: ảnh AI có thể bị dùng để lừa đảo, tung tin sai. Nhiều công ty đã gắn **thủy vân ẩn** hoặc thông tin nguồn gốc vào ảnh do AI tạo.
- Khi xem một bức ảnh "quá hoàn hảo" trên mạng, hãy kiểm tra **nguồn** trước khi tin và chia sẻ.
'''),

dict(c='cong-nghe', t='AlphaGo đánh bại nhà vô địch cờ vây: vì sao đó là cột mốc của AI?', img='Go board game stones',
d='Năm 2016, chương trình AlphaGo thắng kỳ thủ Lee Sedol 4–1 ở môn cờ vây – trò chơi có số thế cờ nhiều hơn số nguyên tử trong vũ trụ. Đó là lúc thế giới nhận ra sức mạnh của học sâu.',
tags=['trí tuệ nhân tạo', 'cờ vây', 'học sâu', 'kỷ lục'], src=[E('AlphaGo'), E('AlphaGo_versus_Lee_Sedol'), E('Deep_Blue_(chess_computer)')],
b='''
Tháng **3 năm 2016**, tại Seoul (Hàn Quốc), chương trình **AlphaGo** của công ty **DeepMind** (thuộc Google) thi đấu 5 ván cờ vây với **Lee Sedol** – một trong những kỳ thủ xuất sắc nhất thế giới. Kết quả: **AlphaGo thắng 4–1**. Hơn 200 triệu người đã theo dõi trận đấu.

## Vì sao cờ vây khó hơn cờ vua?

Năm **1997**, máy tính **Deep Blue** của IBM đã thắng nhà vô địch cờ vua **Garry Kasparov**. Nhưng cờ vây khó hơn rất nhiều:

- Bàn cờ vây có **19 × 19 = 361 điểm**, mỗi lượt có trung bình khoảng **250 nước đi** hợp lệ (cờ vua khoảng 35).
- Số thế cờ hợp lệ khoảng **10¹⁷⁰** – lớn hơn rất nhiều so với số nguyên tử trong vũ trụ quan sát được (khoảng 10⁸⁰).
- Rất khó viết công thức đánh giá thế cờ "đang tốt hay xấu"; các kỳ thủ thường dựa vào **trực giác**.

Deep Blue thắng chủ yếu nhờ **tính toán vét cạn** hàng trăm triệu nước mỗi giây. Cách đó không dùng được cho cờ vây. Trước AlphaGo, nhiều chuyên gia nghĩ máy phải mất thêm **khoảng 10 năm** nữa mới thắng được người giỏi nhất.

## AlphaGo "học" như thế nào?

AlphaGo kết hợp hai **mạng nơ-ron sâu**:

- **Mạng chính sách**: gợi ý những nước đi đáng thử.
- **Mạng giá trị**: đánh giá thế cờ hiện tại có lợi cho bên nào.

Ban đầu, nó học từ khoảng **30 triệu nước đi** trong các ván của kỳ thủ chuyên nghiệp. Sau đó, nó **tự chơi với chính mình** hàng triệu ván để tiến bộ – phương pháp gọi là **học tăng cường**. Kết hợp với thuật toán tìm kiếm cây Monte Carlo, AlphaGo chỉ cần xét những nước "đáng giá" thay vì mọi khả năng.

## "Nước đi 37" và "nước đi 78"

Ở ván 2, AlphaGo chơi **nước đi thứ 37** mà các bình luận viên ban đầu tưởng là sai lầm. Theo tính toán của chính AlphaGo, xác suất một kỳ thủ người chơi nước này chỉ khoảng **1/10.000**. Về sau, nó được xem là nước đi sáng tạo, góp phần quyết định chiến thắng.

Còn ở ván 4, Lee Sedol đáp trả bằng **nước đi 78** xuất sắc khiến AlphaGo rối loạn – đó là ván duy nhất con người thắng.

## Sau AlphaGo

Năm **2017**, **AlphaGo Zero** ra đời: không học từ ván cờ của người, chỉ tự chơi từ con số không, và sau **3 ngày** đã thắng phiên bản cũ 100–0. Các kỹ thuật này sau đó được dùng cho những bài toán khoa học, nổi bật là **AlphaFold** – dự đoán cấu trúc protein, công trình đã giúp các tác giả nhận **giải Nobel Hóa học 2024**.

Năm 2019, Lee Sedol tuyên bố giải nghệ, một phần vì cho rằng AI là đối thủ "**không thể bị đánh bại**".
'''),

dict(c='sinh-hoc', t='Ve sầu kêu bằng cách nào và vì sao chỉ rộ lên vào mùa hè?', img='cicada on tree',
d='Tiếng ve râm ran là "bài hát tỏ tình" của ve đực, phát ra từ một cặp màng rung đặc biệt ở bụng. Có loài ve sống dưới đất tới 17 năm rồi mới chui lên kêu vài tuần.',
tags=['côn trùng', 've sầu', 'mùa hè', 'âm thanh'], src=[E('Cicada'), E('Periodical_cicadas'), E('Tymbal')],
b='''
Với người Việt, **tiếng ve** gắn liền với mùa hè, mùa hoa phượng và mùa chia tay học trò. Nhưng tiếng kêu ấy được tạo ra như thế nào?

## Không phải bằng miệng hay cánh

Chỉ **ve đực** mới kêu. Ở hai bên phần bụng sát ngực, ve đực có một cặp màng đặc biệt gọi là **màng rung** (tymbal) – giống như nắp lon bị ấn lõm.

- Các cơ co lại kéo màng rung **lõm vào**, phát ra tiếng "tách".
- Cơ thả ra, màng **bật trở lại**, lại kêu "tách".
- Quá trình này lặp lại **hàng trăm lần mỗi giây**, tạo thành tiếng rền liên tục.

Bụng ve gần như **rỗng**, hoạt động như một **hộp cộng hưởng** khuếch đại âm thanh. Một số loài ve kêu to tới khoảng **100 decibel** ở khoảng cách gần – ngang tiếng máy khoan. Để không tự làm điếc mình, ve có thể "**gập**" màng nhĩ lại khi kêu.

## Kêu để làm gì?

Tiếng kêu là **lời gọi bạn tình**. Mỗi loài ve có "bài hát" riêng về nhịp và cao độ để con cái cùng loài nhận ra. Ve đực thường kêu thành **dàn đồng ca**, khiến kẻ săn mồi như chim khó xác định vị trí từng con.

## Vì sao ve kêu vào mùa hè?

- Ve là động vật **biến nhiệt**: cơ của chúng chỉ hoạt động mạnh khi trời **nóng**. Ở nhiều loài, càng nắng nóng ve kêu càng to.
- Mùa hè là mùa **sinh sản** của ve: ấu trùng chui lên khỏi mặt đất, lột xác thành ve trưởng thành, giao phối, đẻ trứng rồi chết sau vài tuần.

## Cuộc đời dài dưới lòng đất

Điều ít người biết: phần lớn đời ve sống **dưới đất**.

- Ve cái đẻ trứng vào cành cây. Trứng nở, ấu trùng rơi xuống đất, đào hang và **hút nhựa rễ cây** để sống.
- Ấu trùng sống dưới đất từ **2–5 năm** ở nhiều loài.
- Ở Bắc Mỹ có các loài **ve chu kỳ** (Magicicada) sống dưới đất đúng **13 hoặc 17 năm**, rồi hàng tỷ con cùng chui lên một lúc.

Các nhà khoa học cho rằng chu kỳ là **số nguyên tố** (13, 17) giúp ve tránh trùng nhịp với chu kỳ của kẻ săn mồi.

Những chiếc **xác ve** bám trên thân cây mà trẻ con hay nhặt chính là lớp vỏ ấu trùng bỏ lại sau lần lột xác cuối cùng. Trong Đông y, xác ve còn được gọi là **thuyền thoái**.
'''),

dict(c='sinh-hoc', t='Bọ hung lăn phân và định hướng bằng Dải Ngân Hà', img='dung beetle rolling ball',
d='Loài bọ hung châu Phi có thể lăn viên phân theo đường thẳng giữa đêm tối nhờ nhìn dải sáng của Dải Ngân Hà – loài vật đầu tiên được chứng minh dùng thiên hà để định hướng.',
tags=['côn trùng', 'bọ hung', 'định hướng', 'kỷ lục'], src=[E('Dung_beetle'), E('Scarabaeus_satyrus'), E('Animal_navigation')],
b='''
Bọ hung (còn gọi là bọ phân) có vẻ là loài côn trùng "kém sang", nhưng chúng là những **kỹ sư** và **nhà định hướng** tài ba của tự nhiên.

## Những "người dọn vệ sinh" của Trái Đất

Có khoảng **8.000 loài** bọ hung sống ở mọi châu lục trừ Nam Cực. Chúng ăn và sử dụng **phân động vật**, chia thành ba nhóm:

- **Nhóm lăn**: nặn phân thành viên tròn rồi lăn đi chỗ khác.
- **Nhóm đào hang**: đào hang ngay dưới đống phân và kéo phân xuống.
- **Nhóm ở luôn** trong đống phân.

Nhờ bọ hung, phân được chôn xuống đất, giúp **bón phân** cho đất, giảm ruồi và ký sinh trùng cho gia súc. Khi đưa bò vào nuôi ở Úc, người ta phải **nhập khẩu bọ hung** vì bọ bản địa không quen phân bò, khiến đồng cỏ ngập phân.

## Lực sĩ tí hon

Một viên phân có thể nặng **gấp 10 lần** con bọ lăn nó. Loài **Onthophagus taurus** còn được ghi nhận kéo được vật nặng gấp **hơn 1.000 lần** trọng lượng cơ thể – một trong những loài côn trùng khỏe nhất thế giới so với kích thước.

## Lăn thẳng để tránh "kẻ cướp"

Khi nặn xong viên phân, bọ hung phải **lăn đi càng nhanh càng tốt** theo **đường thẳng**, vì ở gần đống phân có rất nhiều con khác sẵn sàng cướp. Lăn đường thẳng là cách nhanh nhất để rời xa đám đông.

Trước khi xuất phát, bọ hung thường **trèo lên viên phân và xoay một vòng**, như đang "chụp ảnh" bầu trời để ghi nhớ hướng.

## Định hướng bằng Dải Ngân Hà

Ban ngày, bọ hung dùng **Mặt Trời**. Ban đêm, chúng dùng **Mặt Trăng** và ánh sáng phân cực của trăng. Nhưng năm **2013**, nhóm nhà khoa học Thụy Điển và Nam Phi phát hiện điều đáng kinh ngạc với loài **Scarabaeus satyrus**:

- Trong đêm **không trăng**, bọ hung vẫn lăn thẳng nếu trời quang.
- Khi đưa chúng vào **cung thiên văn** và chỉ chiếu **dải sáng mờ của Dải Ngân Hà**, chúng vẫn định hướng được.
- Khi đội cho chúng một chiếc **"mũ" nhỏ** che mắt, chúng đi lòng vòng.

Đây là bằng chứng đầu tiên cho thấy một loài động vật dùng **Dải Ngân Hà** để định hướng. Nghiên cứu này được trao giải **Ig Nobel** năm 2013 – giải thưởng dành cho những nghiên cứu "khiến người ta cười rồi suy nghĩ".

## Bọ hung linh thiêng của Ai Cập

Người **Ai Cập cổ đại** tôn thờ bọ hung **scarab**. Họ liên tưởng hình ảnh bọ lăn viên phân với thần **Khepri** lăn Mặt Trời qua bầu trời mỗi ngày. Bùa hộ mệnh hình bọ hung được tìm thấy rất nhiều trong lăng mộ các pharaoh.
'''),

dict(c='trai-dat', t='Núi lửa Krakatoa 1883: tiếng nổ to nhất trong lịch sử ghi nhận', img='Krakatoa eruption 1883 lithograph',
d='Vụ phun trào Krakatoa ở Indonesia tạo ra tiếng nổ nghe thấy cách gần 5.000 km, sóng thần cao hơn 30 m và khiến bầu trời khắp thế giới đỏ rực suốt nhiều tháng.',
tags=['núi lửa', 'Indonesia', 'sóng thần', 'kỷ lục'], src=[E('1883_eruption_of_Krakatoa'), E('Krakatoa'), E('Anak_Krakatau')],
b='''
Sáng ngày **27 tháng 8 năm 1883**, đảo núi lửa **Krakatoa** nằm ở eo biển Sunda, giữa hai đảo Java và Sumatra (Indonesia), phát nổ. Đây được xem là **âm thanh to nhất** từng được ghi nhận trong lịch sử loài người.

## Tiếng nổ vang nửa vòng Trái Đất

- Người dân trên đảo **Rodrigues** ở Ấn Độ Dương, cách gần **4.800 km**, nghe thấy tiếng nổ và tưởng là tiếng **súng đại bác** từ một con tàu.
- Một thuyền trưởng cách khoảng 64 km ghi lại rằng màng nhĩ của **hơn một nửa thủy thủ** bị thủng.
- Sóng áp suất của vụ nổ được các **khí áp kế** khắp thế giới ghi nhận, đi vòng quanh Trái Đất **nhiều lần** trong 5 ngày.

## Sóng thần cướp đi hàng chục nghìn sinh mạng

Phần lớn hòn đảo **sụp xuống** biển, tạo ra những đợt **sóng thần** cao tới **30–40 m**, tràn vào bờ biển Java và Sumatra, cuốn trôi khoảng **165 làng mạc**. Số người thiệt mạng chính thức là hơn **36.000 người**, phần lớn do sóng thần.

Khoảng **2/3 diện tích đảo** biến mất, để lại một hõm lớn dưới biển gọi là **hõm chảo** (caldera).

## Bầu trời đỏ rực khắp thế giới

Vụ phun trào bắn khoảng **20 km³** đất đá lên trời. Tro và khí lưu huỳnh lên tới tầng bình lưu, lan ra khắp hành tinh:

- Trong nhiều tháng, **hoàng hôn đỏ rực** bất thường xuất hiện ở châu Âu, Bắc Mỹ. Ở New York, người ta còn gọi cứu hỏa vì tưởng có **đám cháy lớn** ở chân trời.
- Nhiệt độ trung bình toàn cầu giảm khoảng **0,4°C** trong năm sau đó, do các hạt sol khí phản xạ bớt ánh nắng.

Một số nhà nghiên cứu cho rằng bầu trời đỏ thời ấy có thể đã ảnh hưởng tới bức tranh nổi tiếng **"Tiếng thét"** của họa sĩ Edvard Munch, dù đây vẫn chỉ là giả thuyết.

## Tin tức nhanh nhất thế giới thời ấy

Nhờ **điện báo** và cáp ngầm dưới biển vừa được lắp đặt, tin về Krakatoa lan đến châu Âu chỉ trong **vài giờ**. Đây là một trong những thảm họa thiên nhiên đầu tiên được cả thế giới biết đến gần như ngay lập tức.

## "Đứa con của Krakatoa"

Năm **1927**, một ngọn núi lửa mới nhô lên từ hõm chảo, được đặt tên là **Anak Krakatau** ("con của Krakatoa"). Nó vẫn hoạt động mạnh: năm **2018**, một phần sườn núi sụp xuống biển gây sóng thần làm hơn **400 người** thiệt mạng ở Indonesia.
'''),

dict(c='trai-dat', t='Siêu núi lửa Yellowstone có sắp phun trào không?', img='Yellowstone Grand Prismatic Spring',
d='Dưới công viên quốc gia nổi tiếng nhất nước Mỹ là một siêu núi lửa từng phun trào với sức mạnh gấp hàng nghìn lần núi lửa thông thường. Nhưng các nhà khoa học cho biết chưa có dấu hiệu nào đáng lo.',
tags=['núi lửa', 'Mỹ', 'siêu núi lửa', 'địa chất'], src=[E('Yellowstone_Caldera'), E('Yellowstone_hotspot'), E('Supervolcano')],
b='''
**Công viên quốc gia Yellowstone** (Mỹ) nổi tiếng với các **suối nước nóng** nhiều màu sắc, mạch phun **Old Faithful** phun nước nóng đều đặn, đàn bò rừng bison… Nhưng tất cả những cảnh đẹp đó đều tồn tại nhờ một thứ nằm bên dưới: một **siêu núi lửa**.

## Siêu núi lửa là gì?

**Siêu núi lửa** là núi lửa có ít nhất một lần phun trào đạt cấp **8** – mức cao nhất trên thang chỉ số núi lửa (VEI), tức phun ra hơn **1.000 km³** vật chất. Con số này gấp khoảng **1.000 lần** vụ phun trào núi St. Helens năm 1980.

Siêu núi lửa không có hình nón như núi Phú Sĩ. Sau khi phun, mặt đất sụp xuống tạo thành một **hõm chảo** (caldera) khổng lồ. Hõm chảo Yellowstone rộng khoảng **45 × 85 km**.

## Ba lần "thức giấc" khổng lồ

Yellowstone nằm trên một **điểm nóng** – nơi dòng vật chất nóng từ sâu trong lòng Trái Đất trồi lên. Nó đã có ba lần phun trào lớn:

- Khoảng **2,1 triệu năm** trước – lớn nhất, phun khoảng **2.450 km³**.
- Khoảng **1,3 triệu năm** trước.
- Khoảng **640.000 năm** trước – tạo ra hõm chảo hiện nay.

Ngoài ra còn nhiều đợt phun dung nham nhỏ hơn, gần nhất khoảng **70.000 năm** trước.

## Có sắp phun trào không?

Trên mạng thường có tin "Yellowstone **đã quá hạn** phun trào". Các nhà khoa học của **Cục Địa chất Mỹ (USGS)** khẳng định điều này là sai:

- Núi lửa **không phun theo lịch**. Ba lần phun cách nhau không đều, nên không có khái niệm "quá hạn".
- Theo các nghiên cứu, phần lớn lò magma dưới Yellowstone đang ở dạng **rắn hoặc nửa rắn**; chỉ khoảng **5–15%** là đá nóng chảy – chưa đủ để có một vụ siêu phun trào.
- Xác suất một vụ siêu phun trào trong năm nào đó được ước tính khoảng **1 trên 730.000**.

Yellowstone được theo dõi liên tục bằng **máy đo địa chấn, GPS, vệ tinh**. Mỗi năm ở đây có khoảng **1.500–2.500 trận động đất nhỏ** và mặt đất có lúc nhô lên, lún xuống vài cm – đó là "nhịp thở" bình thường của núi lửa.

## Nguy hiểm thực sự hơn

Mối nguy dễ xảy ra hơn ở Yellowstone là các vụ **nổ hơi nước** (thủy nhiệt) nhỏ, động đất, và du khách bị **bỏng** do bước ra khỏi lối đi. Nước trong các suối nóng có thể gần **100°C** và có tính axit. Vì vậy, hãy luôn đi đúng đường dành cho khách khi tham quan!
'''),

dict(c='trai-dat', t='Đất đỏ bazan Tây Nguyên – "món quà" của những ngọn núi lửa cổ', img='red basalt soil coffee plantation',
d='Những vùng đất đỏ màu mỡ trồng cà phê, hồ tiêu ở Tây Nguyên được hình thành từ dung nham núi lửa phun trào hàng triệu năm trước. Vì sao đất núi lửa lại tốt đến vậy?',
tags=['núi lửa', 'Tây Nguyên', 'đất', 'Việt Nam'], src=[E('Volcanic_soil'), E('Basalt'), W('Tây_Nguyên')],
b='''
Ai từng đến **Đắk Lắk, Gia Lai, Lâm Đồng** hay **Đắk Nông** đều ấn tượng với màu **đỏ au** của đất và những đồi cà phê, hồ tiêu, cao su bạt ngàn. Đó là **đất đỏ bazan** – loại đất được hình thành từ **dung nham núi lửa**.

## Tây Nguyên từng là "xứ sở núi lửa"

Trong khoảng **vài triệu năm** trở lại đây, Tây Nguyên và Đông Nam Bộ có rất nhiều đợt phun trào. Dung nham **bazan** – loại đá núi lửa màu đen, giàu sắt và magie – phủ thành những **cao nguyên** rộng lớn như Pleiku, Buôn Ma Thuột, Đắk Nông, Di Linh.

Ngày nay vẫn còn nhiều dấu tích: **núi lửa Chư Đăng Ya** (Gia Lai), cụm **hang động núi lửa Krông Nô** (Đắk Nông) – một trong những hệ thống hang dung nham dài nhất Đông Nam Á, nằm trong **Công viên địa chất toàn cầu UNESCO Đắk Nông**.

## Từ đá đen thành đất đỏ

Đá bazan rất cứng, vậy sao lại thành đất?

- Khí hậu **nhiệt đới nóng ẩm**, mưa nhiều khiến đá bị **phong hóa** mạnh qua hàng triệu năm: nứt vỡ, hòa tan, biến đổi thành sét.
- **Sắt** trong đá bị oxy hóa thành các **oxit sắt** – giống như sắt bị gỉ – nhuộm đất thành màu **đỏ, nâu đỏ**.

Lớp đất bazan ở Tây Nguyên có nơi dày tới **vài chục mét**.

## Vì sao đất núi lửa màu mỡ?

- Đá bazan chứa nhiều **khoáng chất** cây cần: sắt, magie, canxi, kali, phốt pho.
- Đất có **cấu trúc tơi xốp**, nhiều lỗ rỗng giúp giữ nước và thoát nước tốt, rễ cây dễ phát triển.
- Tầng đất **dày**, rễ cây lâu năm như cà phê, cao su, chè có thể ăn sâu.

Nhờ vậy, Việt Nam trở thành **nước xuất khẩu cà phê lớn thứ hai thế giới** (chủ yếu là cà phê Robusta) và từng nhiều năm đứng đầu thế giới về **hồ tiêu** – phần lớn trồng trên đất đỏ bazan.

## Vì sao người ta vẫn sống gần núi lửa?

Trên thế giới cũng vậy: đất quanh núi lửa **Vesuvius** (Ý), đảo **Java** (Indonesia) hay **Hawaii** (Mỹ) đều rất màu mỡ. Đó là lý do hàng trăm triệu người chấp nhận sống gần núi lửa đang hoạt động.

## Cần giữ gìn

Đất bazan dễ bị **xói mòn** khi rừng bị chặt phá trên sườn dốc, mưa lớn rửa trôi lớp đất mặt. Trồng cây che phủ, làm bậc thang và giữ rừng đầu nguồn giúp bảo vệ "món quà" hàng triệu năm này.
'''),

dict(c='suc-khoe', t='Bị ong đốt cần làm gì? Khi nào phải đi viện ngay?', img='honeybee sting',
d='Đa số vết ong đốt chỉ gây sưng đau, nhưng ong vò vẽ, ong bắp cày đốt nhiều nốt hoặc người bị dị ứng có thể nguy hiểm tính mạng. Đây là cách xử trí đúng.',
tags=['sơ cứu', 'ong', 'dị ứng', 'sức khỏe'], src=[E('Bee_sting'), E('Anaphylaxis'), E('Hornet')],
b='''
Mùa hè, mùa thu là thời điểm ong làm tổ nhiều, các vụ **ong đốt** cũng tăng. Ở Việt Nam, mỗi năm đều có những ca tử vong do **ong vò vẽ, ong bắp cày** đốt. Biết cách xử trí đúng có thể cứu một mạng người.

## Ong mật và ong vò vẽ khác nhau thế nào?

- **Ong mật** chỉ đốt được **một lần**: ngòi có ngạnh nên bị giữ lại trong da, kéo theo cả túi nọc, và con ong chết sau đó.
- **Ong vò vẽ, ong bắp cày, ong đất**: ngòi trơn, có thể đốt **nhiều lần**, nọc độc mạnh hơn, và thường **tấn công theo đàn** khi tổ bị động.

## Sơ cứu vết ong đốt thông thường

1. **Rời khỏi khu vực** có ong càng nhanh càng tốt, che đầu mặt. Đừng nhảy xuống nước – ong thường chờ trên mặt nước.
2. Nếu thấy **ngòi** còn trong da (ong mật): **gạt** ngòi ra bằng mép thẻ cứng hoặc móng tay, làm càng sớm càng tốt. Tránh bóp bằng nhíp vì có thể ép thêm nọc vào.
3. **Rửa** vết đốt bằng xà phòng và nước sạch.
4. **Chườm lạnh** (đá bọc trong khăn) 10–15 phút để giảm sưng đau.
5. Có thể dùng thuốc giảm đau, thuốc chống dị ứng theo hướng dẫn của dược sĩ.

**Không nên**: đắp lá, đắp vôi, bôi dầu nóng, nặn vết đốt, hay chích rạch – dễ gây nhiễm trùng.

## Khi nào phải đến bệnh viện ngay?

Gọi **115** hoặc đưa đến cơ sở y tế gần nhất nếu:

- Bị **ong vò vẽ, ong bắp cày** đốt, hoặc bị đốt **nhiều nốt** (từ khoảng 5–10 nốt trở lên ở trẻ em, nhiều hơn ở người lớn). Nọc độc có thể gây **tan máu, tổn thương gan, suy thận** sau vài giờ đến vài ngày, dù lúc đầu trông có vẻ ổn.
- Bị đốt ở **vùng đầu, mặt, cổ** hoặc trong **miệng, họng** – sưng có thể làm tắc đường thở.
- Có dấu hiệu **sốc phản vệ**: khó thở, thở rít, sưng môi lưỡi, nổi mề đay toàn thân, chóng mặt, tụt huyết áp, buồn nôn. Phản ứng này có thể xảy ra chỉ trong vài phút.
- **Nước tiểu** chuyển màu sẫm, đỏ hoặc nâu như nước trà, tiểu ít – dấu hiệu tổn thương thận.

Người từng bị **dị ứng nặng** với ong đốt nên hỏi bác sĩ về bút tiêm **adrenaline** mang theo bên người.

## Phòng tránh

- **Không chọc phá tổ ong**. Khi phát hiện tổ gần nhà, nhờ người có chuyên môn xử lý vào ban đêm.
- Khi đi rừng, làm vườn: mặc quần áo dài, màu sáng, tránh xịt nước hoa.
- Nếu ong bay quanh, **bình tĩnh đi chỗ khác**, đừng xua đuổi mạnh tay.
'''),

dict(c='suc-khoe', t='Bong gân cổ chân: sơ cứu thế nào cho đúng?', img='ankle sprain ice pack',
d='Lật cổ chân khi chơi thể thao hay đi đường là chấn thương rất thường gặp. Xử trí đúng trong 48 giờ đầu giúp mau lành và tránh bong gân tái đi tái lại.',
tags=['sơ cứu', 'bong gân', 'thể thao', 'chấn thương'], src=[E('Sprained_ankle'), E('Sprain'), E('RICE_(medicine)')],
b='''
Bước hụt bậc thang, đá bóng tiếp đất sai tư thế, đi giày cao gót bị lật… là những tình huống dễ gây **bong gân cổ chân**. Đây là chấn thương thể thao **phổ biến nhất**.

## Bong gân là gì?

Các xương ở khớp được nối với nhau bằng **dây chằng** – những dải mô dai, chắc. **Bong gân** là khi dây chằng bị **giãn quá mức hoặc rách** do khớp bị vặn đột ngột. Thường gặp nhất là khi bàn chân **lật vào trong**, làm tổn thương dây chằng phía ngoài cổ chân.

Mức độ:

- **Nhẹ**: dây chằng bị giãn, đau và sưng ít, vẫn đi lại được.
- **Vừa**: rách một phần, sưng bầm rõ, đi lại đau.
- **Nặng**: đứt hoàn toàn, sưng nhiều, khớp lỏng lẻo, không đứng được.

## Sơ cứu trong 48 giờ đầu

Nguyên tắc truyền thống được nhớ bằng chữ **RICE**:

1. **Nghỉ ngơi** (Rest): ngừng chơi ngay, tránh dồn trọng lượng lên chân đau.
2. **Chườm lạnh** (Ice): chườm đá bọc trong khăn **15–20 phút** mỗi lần, cách nhau 2–3 giờ. **Không** đặt đá trực tiếp lên da.
3. **Băng ép** (Compression): quấn băng thun vừa chặt để hạn chế sưng; nới ra nếu thấy tê, lạnh, tím đầu ngón.
4. **Kê cao** (Elevation): kê chân cao hơn tim khi nằm.

Các hướng dẫn gần đây còn nhấn mạnh: khi đau đã giảm, nên **cử động nhẹ nhàng sớm** và tập lại dần, thay vì để chân bất động quá lâu.

## Những điều không nên làm

- **Không xoa bóp mạnh, không đắp nóng, không bôi rượu thuốc** nóng trong 2–3 ngày đầu: làm giãn mạch, chảy máu và sưng nhiều hơn.
- **Không bẻ nắn** cổ chân.
- Không cố chơi tiếp khi đang đau.

## Khi nào cần đi khám?

Đến cơ sở y tế nếu:

- **Không đứng được** hoặc không đi nổi 4 bước.
- Đau nhói khi ấn vào **mắt cá** (phần xương nhô ra hai bên cổ chân) hay giữa mu bàn chân – có thể bị **gãy xương**.
- Bàn chân **biến dạng**, tê bì, lạnh.
- Sau **3–5 ngày** sưng đau không giảm.

## Phòng tái phát

Bong gân không được phục hồi tốt dễ dẫn tới **lỏng khớp cổ chân**, bị lật đi lật lại. Sau khi hết đau, hãy tập:

- Đứng **một chân** giữ thăng bằng, tăng dần thời gian.
- Tập sức mạnh cơ cẳng chân, nhón gót.
- **Khởi động kỹ** trước khi chơi thể thao và đi giày vừa chân, có độ bám tốt.
'''),

dict(c='suc-khoe', t='Hồi sức tim phổi (CPR): ai cũng nên biết để cứu người', img='CPR training manikin',
d='Khi tim ngừng đập, mỗi phút trôi qua không được ép tim, cơ hội sống giảm khoảng 7–10%. Ép tim đúng cách trong lúc chờ cấp cứu có thể tăng gấp đôi khả năng sống sót.',
tags=['sơ cứu', 'ngừng tim', 'CPR', 'cấp cứu'], src=[E('Cardiopulmonary_resuscitation'), E('Cardiac_arrest'), E('Automated_external_defibrillator')],
b='''
**Ngừng tim** có thể xảy ra với bất kỳ ai, ở bất cứ đâu: trên sân bóng, ở nhà, nơi làm việc. Khi tim ngừng bơm máu, não chỉ chịu được vài phút thiếu oxy. Trong khi xe cấp cứu thường phải mất nhiều phút mới tới, **người đứng gần nhất** chính là người có thể cứu nạn nhân.

## Nhận biết ngừng tim

Nạn nhân:

- **Đột ngột ngã gục**, gọi to và lay vai **không phản ứng**.
- **Không thở**, hoặc chỉ **thở ngáp** từng hơi bất thường (không phải thở bình thường).

Khi đó, đừng mất thời gian bắt mạch – hãy bắt đầu ngay.

## Các bước hồi sức tim phổi

1. **Đảm bảo an toàn** cho mình và nạn nhân (tránh xe cộ, điện…).
2. **Gọi 115** (hoặc nhờ người khác gọi), và nhờ người tìm **máy khử rung tim tự động (AED)** nếu có.
3. Đặt nạn nhân **nằm ngửa** trên mặt phẳng cứng.
4. **Ép tim**:
   - Đặt gốc một bàn tay lên **giữa ngực** (nửa dưới xương ức), bàn tay kia đặt chồng lên, các ngón đan vào nhau.
   - **Giữ thẳng tay**, vai ở ngay trên ngực nạn nhân, dùng sức nặng cơ thể ấn xuống.
   - Ấn sâu khoảng **5–6 cm** ở người lớn.
   - Tốc độ **100–120 lần/phút** – bằng nhịp bài hát "Stayin' Alive".
   - Để ngực **nảy lên hết** sau mỗi lần ấn.
5. Nếu đã được huấn luyện: cứ **30 lần ép** thì **thổi 2 hơi**. Nếu chưa được học hoặc ngại, chỉ cần **ép tim liên tục** – vẫn rất có ích.
6. **Không dừng lại** cho tới khi nhân viên y tế đến, có AED, hoặc nạn nhân tỉnh lại. Nếu có người khác, hãy **đổi người** mỗi 2 phút vì ép tim rất mệt.

## Máy khử rung tim (AED)

AED là thiết bị cầm tay ngày càng phổ biến ở **sân bay, trung tâm thương mại, nhà ga**. Máy có **hướng dẫn bằng giọng nói**, tự phân tích nhịp tim và chỉ phát sốc điện khi cần. Người không chuyên cũng dùng được: mở máy và làm theo hướng dẫn.

## Đừng sợ làm sai

Nhiều người ngại vì sợ làm gãy xương sườn. Thực tế, ép tim đúng cách đôi khi có thể làm **rạn xương sườn**, nhưng điều đó không đáng kể so với việc nạn nhân **tử vong** nếu không ai làm gì. Theo các tổ chức tim mạch, CPR do người chứng kiến thực hiện sớm có thể **tăng gấp đôi hoặc gấp ba** cơ hội sống của nạn nhân.

Hãy tham gia một lớp **sơ cứu** do Hội Chữ thập đỏ hoặc bệnh viện tổ chức để được thực hành trên mô hình – chỉ vài giờ học có thể giúp bạn cứu một mạng người.
'''),
]

write(items, '2026-12-06', per_day=3)
