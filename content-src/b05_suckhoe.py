from mk import write, E

NOTE = '\n\n*Bài viết chỉ nhằm cung cấp kiến thức, không thay thế tư vấn của bác sĩ.*'

items = [
dict(c='suc-khoe', t='Vì sao chúng ta cần ngủ? Điều gì xảy ra khi thức trắng?', img='sleeping person bedroom',
d='Giấc ngủ giúp não củng cố trí nhớ, "dọn dẹp" chất thải và phục hồi cơ thể. Thiếu ngủ kéo dài ảnh hưởng tới tim mạch, miễn dịch và tâm trạng.',
tags=['giấc ngủ', 'não bộ', 'sức khỏe'], src=[E('Sleep'), ('CDC – Sleep', 'https://www.cdc.gov/sleep/')],
b='''
Chúng ta dành khoảng một phần ba cuộc đời để ngủ. Nhìn bề ngoài, ngủ giống như "tắt máy". Thực ra, khi ta ngủ, não và cơ thể vẫn làm việc rất bận rộn.

## Các giai đoạn của giấc ngủ

Một đêm ngủ gồm nhiều chu kỳ, mỗi chu kỳ khoảng 90 phút:
- **Ngủ nông**: nhịp tim và hơi thở chậm lại, cơ thể thả lỏng.
- **Ngủ sâu** (sóng chậm): giai đoạn phục hồi thể chất, cơ thể tiết hormone tăng trưởng, hệ miễn dịch được củng cố.
- **Ngủ REM** (chuyển động mắt nhanh): não hoạt động gần như lúc thức, phần lớn giấc mơ sống động xảy ra ở đây, trong khi cơ bắp gần như tê liệt tạm thời.

## Giấc ngủ làm gì cho não?

- **Củng cố trí nhớ**: những gì học được trong ngày được sắp xếp và lưu lại. Học sinh thức khuya học bài thường nhớ kém hơn người ngủ đủ.
- **Dọn dẹp**: các nghiên cứu trên chuột cho thấy khi ngủ, dịch não tủy chảy mạnh hơn, giúp rửa trôi chất thải chuyển hóa, trong đó có protein beta-amyloid liên quan đến bệnh Alzheimer.
- **Điều hòa cảm xúc**: thiếu ngủ khiến ta dễ cáu gắt, lo âu.

## Thiếu ngủ nguy hiểm thế nào?

Sau một đêm thức trắng, khả năng tập trung và phản xạ giảm rõ rệt. Các nghiên cứu cho thấy thức liên tục khoảng 24 giờ làm suy giảm khả năng lái xe tương đương người có nồng độ cồn trong máu vượt mức cho phép ở nhiều nước. Thiếu ngủ kéo dài làm tăng nguy cơ béo phì, tiểu đường type 2, tăng huyết áp và bệnh tim.

## Cần ngủ bao nhiêu?

Theo khuyến nghị phổ biến, người trưởng thành cần **7–9 giờ** mỗi đêm, thanh thiếu niên 8–10 giờ, trẻ nhỏ còn cần nhiều hơn.

## Mẹo ngủ ngon

- Đi ngủ và thức dậy vào giờ cố định, kể cả cuối tuần.
- Hạn chế màn hình điện thoại khoảng 1 giờ trước khi ngủ.
- Tránh cà phê, trà đặc vào buổi chiều tối.
- Giữ phòng ngủ tối, yên tĩnh và mát.
''' + NOTE),
dict(c='suc-khoe', t='Vắc-xin hoạt động như thế nào?', img='vaccine vial syringe',
d='Vắc-xin "dạy" hệ miễn dịch nhận diện mầm bệnh trước khi gặp mầm bệnh thật. Nhờ vắc-xin, bệnh đậu mùa đã bị xóa sổ hoàn toàn.',
tags=['vắc-xin', 'miễn dịch', 'y học'], src=[E('Vaccine'), ('WHO – How do vaccines work?', 'https://www.who.int/news-room/feature-stories/detail/how-do-vaccines-work')],
b='''
Vắc-xin là một trong những phát minh cứu được nhiều mạng người nhất lịch sử. Ý tưởng cốt lõi rất đơn giản: cho hệ miễn dịch "tập dượt" trước khi phải đối mặt với kẻ thù thật.

## Hệ miễn dịch có trí nhớ

Khi một mầm bệnh như virus, vi khuẩn xâm nhập lần đầu, hệ miễn dịch cần thời gian để nhận diện và sản xuất **kháng thể** đặc hiệu. Trong lúc đó, ta có thể bị bệnh nặng. Nhưng sau khi khỏi, cơ thể giữ lại các **tế bào trí nhớ**. Lần sau gặp lại cùng mầm bệnh, chúng phản ứng nhanh và mạnh, thường dập tắt bệnh trước khi ta kịp có triệu chứng.

## Vắc-xin tạo ra trí nhớ đó một cách an toàn

Vắc-xin đưa vào cơ thể một "chân dung" của mầm bệnh mà không gây bệnh thật. Có nhiều loại:
- **Vắc-xin bất hoạt**: chứa mầm bệnh đã bị giết.
- **Vắc-xin sống giảm độc lực**: mầm bệnh đã bị làm yếu, ví dụ vắc-xin sởi.
- **Vắc-xin tiểu đơn vị**: chỉ chứa một phần của mầm bệnh, ví dụ vắc-xin viêm gan B.
- **Vắc-xin mRNA**: cung cấp "bản hướng dẫn" để tế bào tự tạo ra một protein của virus, ví dụ một số vắc-xin COVID-19.

## Miễn dịch cộng đồng

Khi đủ nhiều người được tiêm, mầm bệnh khó lây lan, gián tiếp bảo vệ cả những người không thể tiêm như trẻ sơ sinh hay người suy giảm miễn dịch. Ngược lại, khi tỷ lệ tiêm chủng giảm, các bệnh như sởi có thể bùng phát trở lại.

## Thành tựu lịch sử

- Năm 1796, Edward Jenner dùng mủ đậu bò để phòng bệnh đậu mùa, mở đầu kỷ nguyên vắc-xin.
- Năm 1980, Tổ chức Y tế Thế giới (WHO) tuyên bố **bệnh đậu mùa đã bị xóa sổ** hoàn toàn.
- Bại liệt hoang dại hiện chỉ còn lưu hành ở rất ít quốc gia. Việt Nam được công nhận thanh toán bại liệt năm 2000.

Vắc-xin có thể gây phản ứng nhẹ như sốt, đau chỗ tiêm. Phản ứng nghiêm trọng rất hiếm và lợi ích phòng bệnh vượt xa rủi ro.
''' + NOTE),
dict(c='suc-khoe', t='Vì sao uống nước đủ lại quan trọng? Một ngày cần bao nhiêu nước?', img='glass of water',
d='Nước chiếm khoảng 60% cơ thể người trưởng thành. Nhu cầu nước mỗi người khác nhau, tùy cân nặng, thời tiết và mức vận động.',
tags=['nước', 'dinh dưỡng', 'sức khỏe'], src=[E('Drinking_water'), E('Dehydration')],
b='''
Nước chiếm khoảng **60%** trọng lượng cơ thể người trưởng thành, ở trẻ sơ sinh còn cao hơn. Ta có thể sống vài tuần không ăn, nhưng chỉ vài ngày nếu không uống nước.

## Nước làm gì trong cơ thể?

- **Điều hòa thân nhiệt**: khi nóng, ta đổ mồ hôi; mồ hôi bay hơi mang nhiệt đi.
- **Vận chuyển**: máu chủ yếu là nước, chở oxy, chất dinh dưỡng đến tế bào và mang chất thải đi.
- **Đào thải**: thận dùng nước để lọc và loại bỏ chất thải qua nước tiểu.
- **Bôi trơn**: nước có trong dịch khớp, nước bọt, nước mắt.

## Một ngày cần bao nhiêu?

Câu "uống 8 ly nước mỗi ngày" là lời khuyên dễ nhớ nhưng không chính xác cho mọi người. Một số cơ quan y tế khuyến nghị **tổng lượng nước** (từ cả đồ uống và thức ăn) khoảng 2 lít/ngày với nữ và 2,5 lít/ngày với nam trưởng thành ở điều kiện bình thường. Thức ăn như canh, rau, trái cây cung cấp một phần đáng kể. Bạn cần uống nhiều hơn khi trời nóng, vận động nhiều, sốt hay tiêu chảy.

## Dấu hiệu thiếu nước

- Khát, môi khô.
- Nước tiểu ít và có màu vàng sẫm. Nước tiểu màu vàng nhạt thường là dấu hiệu đủ nước.
- Mệt mỏi, đau đầu, chóng mặt.

Người cao tuổi thường kém cảm nhận cơn khát, nên cần chủ động uống nước. Ở vùng khí hậu nóng ẩm như Việt Nam, mùa hè, người lao động ngoài trời cần đặc biệt chú ý bù nước và muối khoáng.

## Uống quá nhiều có sao không?

Hiếm gặp, nhưng uống quá nhiều nước trong thời gian ngắn có thể làm loãng natri trong máu, gây **hạ natri máu**, nguy hiểm tính mạng. Người mắc bệnh tim, thận cần uống theo hướng dẫn của bác sĩ.
''' + NOTE),
dict(c='suc-khoe', t='Kháng sinh không diệt được virus – vì sao lại thế?', img='antibiotic resistance bacteria petri dish',
d='Kháng sinh tấn công cấu trúc chỉ vi khuẩn mới có. Dùng kháng sinh khi bị cảm cúm do virus không có tác dụng mà còn làm tăng tình trạng kháng thuốc.',
tags=['kháng sinh', 'kháng thuốc', 'vi khuẩn'], src=[E('Antibiotic'), ('WHO – Antimicrobial resistance', 'https://www.who.int/news-room/fact-sheets/detail/antimicrobial-resistance')],
b='''
Bị cảm, sổ mũi, nhiều người có thói quen ra hiệu thuốc mua kháng sinh uống cho "nhanh khỏi". Nhưng phần lớn cảm cúm do **virus** gây ra, và kháng sinh hoàn toàn không có tác dụng với virus.

## Vi khuẩn và virus khác nhau thế nào?

- **Vi khuẩn** là sinh vật đơn bào sống độc lập, có thành tế bào, có bộ máy riêng để sinh sôi.
- **Virus** nhỏ hơn rất nhiều, không có tế bào. Chúng chỉ là vật liệu di truyền bọc trong vỏ protein, phải xâm nhập tế bào của vật chủ để nhân lên.

## Kháng sinh tấn công vào đâu?

Kháng sinh nhắm vào những bộ phận chỉ vi khuẩn mới có. Ví dụ, **penicillin**, do Alexander Fleming phát hiện năm 1928, ngăn vi khuẩn xây thành tế bào. Một số kháng sinh khác chặn "nhà máy" sản xuất protein của vi khuẩn. Virus không có những cấu trúc này, nên kháng sinh không có gì để tấn công. Bệnh do virus cần thuốc kháng virus đặc hiệu, vắc-xin, hoặc để hệ miễn dịch tự xử lý.

## Kháng thuốc – mối đe dọa toàn cầu

Mỗi lần dùng kháng sinh, vi khuẩn nhạy cảm bị tiêu diệt, nhưng những con có đột biến chống chịu có thể sống sót và nhân lên. Dùng kháng sinh bừa bãi, không đúng liều, bỏ dở giữa chừng hay dùng trong chăn nuôi quá mức khiến **vi khuẩn kháng thuốc** ngày càng phổ biến. WHO xếp kháng kháng sinh vào nhóm những mối đe dọa lớn nhất đối với sức khỏe cộng đồng toàn cầu.

## Dùng kháng sinh đúng cách

- Chỉ dùng khi có chỉ định của bác sĩ.
- Uống đúng liều, đủ thời gian theo đơn, kể cả khi đã thấy đỡ.
- Không dùng lại đơn cũ hay chia sẻ kháng sinh cho người khác.
- Phòng bệnh bằng rửa tay, tiêm chủng để giảm nhu cầu dùng kháng sinh.
''' + NOTE),
dict(c='suc-khoe', t='Vì sao ta bị "nổi da gà"?', img='goosebumps skin',
d='Nổi da gà là phản xạ còn sót lại từ tổ tiên có nhiều lông. Nó xuất hiện khi lạnh, khi sợ, và cả khi nghe một bản nhạc xúc động.',
tags=['nổi da gà', 'phản xạ', 'cơ thể người'], src=[E('Goose_bumps'), E('Arrector_pili_muscle')],
b='''
Gió lạnh thổi qua, hay khi xem một cảnh phim cảm động, làn da bỗng lấm tấm những nốt nhỏ, lông tay dựng đứng. Hiện tượng này gọi là **nổi da gà**.

## Cơ chế

Ở chân mỗi sợi lông có một bó cơ rất nhỏ gọi là **cơ dựng lông**. Khi hệ thần kinh giao cảm được kích hoạt, các cơ này co lại, kéo sợi lông dựng lên và đẩy vùng da quanh chân lông nhô lên thành những nốt nhỏ. Đây là phản xạ tự động, ta không điều khiển được.

## Di sản từ tổ tiên

Với các loài thú nhiều lông, phản xạ này rất hữu ích:
- **Giữ ấm**: lông dựng lên tạo lớp không khí cách nhiệt dày hơn quanh cơ thể.
- **Dọa kẻ thù**: lông xù lên khiến con vật trông to lớn hơn. Hãy nhớ hình ảnh con mèo xù lông khi gặp chó.

Con người đã mất phần lớn lớp lông dày, nên nổi da gà không còn giúp ích nhiều. Các nhà khoa học coi đây là một **phản xạ còn sót lại** trong quá trình tiến hóa.

## Nổi da gà vì cảm xúc

Sợ hãi, hồi hộp, hay xúc động mạnh khi nghe nhạc đều kích hoạt hệ thần kinh giao cảm, nên có thể gây nổi da gà. Một số nghiên cứu cho thấy những người hay "rùng mình" khi nghe nhạc có thể có kết nối mạnh hơn giữa vùng não xử lý âm thanh và vùng xử lý cảm xúc.

## Một phát hiện thú vị

Năm 2020, các nhà khoa học tại Đại học Harvard phát hiện cơ dựng lông và dây thần kinh giao cảm còn giúp điều khiển **tế bào gốc nang lông**. Khi bị lạnh kéo dài, tín hiệu này có thể kích thích lông mọc. Vậy là phản xạ nhỏ bé này hóa ra còn liên quan đến việc mọc lông, tóc.
'''),
dict(c='suc-khoe', t='Đường có thật sự gây nghiện?', img='sugar cubes',
d='Đồ ngọt kích hoạt hệ thống khen thưởng của não, nhưng các nhà khoa học vẫn tranh luận có nên gọi đó là "nghiện". WHO khuyến nghị hạn chế đường tự do.',
tags=['đường', 'dinh dưỡng', 'não bộ'], src=[E('Sugar'), ('WHO – Sugars intake guideline', 'https://www.who.int/publications/i/item/9789241549028')],
b='''
Ăn một miếng bánh ngọt, ta muốn ăn thêm miếng nữa. Nhiều người nói đùa mình "nghiện đường". Liệu đó chỉ là cách nói, hay có cơ sở khoa học?

## Đường và hệ thống khen thưởng

Khi ăn đồ ngọt, não giải phóng **dopamine**, chất dẫn truyền thần kinh liên quan đến cảm giác thích thú và động lực. Cơ chế này giúp tổ tiên chúng ta ưu tiên thức ăn giàu năng lượng như trái cây chín trong thời kỳ khan hiếm. Một số thí nghiệm trên chuột cho thấy khi được ăn đường cách quãng, chúng có hành vi giống nghiện như ăn ngấu nghiến và có dấu hiệu "cai".

## Vậy có phải nghiện thật không?

Các nhà khoa học vẫn còn tranh luận. Ở người, bằng chứng về "nghiện đường" theo nghĩa y học như nghiện chất kích thích còn hạn chế. Nhiều chuyên gia cho rằng ta thèm **thực phẩm siêu chế biến** kết hợp đường, chất béo và muối hơn là thèm đường đơn thuần. Dù gọi tên thế nào, việc ăn quá nhiều đường là có thật và gây hại.

## Tác hại của dư thừa đường

- Tăng nguy cơ **thừa cân, béo phì**, tiểu đường type 2.
- **Sâu răng**: vi khuẩn trong miệng lên men đường, tạo axit ăn mòn men răng.
- Có liên quan đến gan nhiễm mỡ và bệnh tim mạch.

## Khuyến nghị của WHO

Tổ chức Y tế Thế giới khuyến nghị **đường tự do** chiếm dưới 10% tổng năng lượng mỗi ngày, tốt nhất dưới 5%, tức khoảng 25 g (6 thìa cà phê) với người trưởng thành. Đường tự do là đường được thêm vào thực phẩm, đồ uống, cùng với đường có sẵn trong mật ong, siro, nước ép trái cây. Đường tự nhiên trong trái cây nguyên quả và sữa không tính vào nhóm này.

> Một lon nước ngọt có ga thông thường có thể chứa khoảng 35 g đường, vượt mức khuyến nghị cả ngày.
''' + NOTE),
dict(c='suc-khoe', t='Vì sao vết thương lại ngứa khi đang lành?', img='wound healing skin',
d='Cảm giác ngứa ở vết thương đang lành là dấu hiệu của quá trình tái tạo da. Các tế bào và chất hóa học liên quan kích thích dây thần kinh cảm giác.',
tags=['vết thương', 'làn da', 'cơ thể người'], src=[E('Wound_healing'), E('Itch')],
b='''
Một vết xước vài ngày sau bắt đầu ngứa ngáy khó chịu. Nhiều người nói "ngứa là sắp lành". Câu nói dân gian này khá đúng.

## Bốn giai đoạn lành vết thương

1. **Cầm máu**: ngay khi bị thương, mạch máu co lại, tiểu cầu kết tụ và tạo cục máu đông để bịt vết thương.
2. **Viêm**: trong vài ngày đầu, bạch cầu đến dọn dẹp vi khuẩn và mô hỏng. Vùng da có thể hơi đỏ, sưng, ấm.
3. **Tăng sinh**: các tế bào tạo mô mới, sản xuất **collagen** và hình thành mạch máu mới. Tế bào da bò dần từ mép vào phủ kín vết thương.
4. **Tái cấu trúc**: kéo dài hàng tháng, collagen được sắp xếp lại, sẹo dần mờ đi.

## Ngứa đến từ đâu?

Trong quá trình lành, cơ thể giải phóng các chất như **histamine** từ tế bào miễn dịch. Histamine kích thích các đầu dây thần kinh, gây cảm giác ngứa. Thêm vào đó, khi mô mới hình thành và da co kéo, các sợi thần kinh nhỏ trong da cũng bị kích thích. Lớp vảy khô cứng ở trên cũng có thể làm da xung quanh căng và ngứa.

## Có nên gãi hay bóc vảy?

Không nên. Lớp vảy là "băng gạc tự nhiên" bảo vệ mô non bên dưới. Gãi hay bóc vảy có thể làm vết thương rách lại, nhiễm khuẩn và để lại sẹo xấu hơn.

## Mẹo giảm ngứa

- Giữ vết thương sạch và đủ ẩm theo hướng dẫn của nhân viên y tế.
- Chườm mát nhẹ quanh vùng ngứa.
- Mặc quần áo rộng, thoáng, tránh cọ xát.

Nếu vết thương sưng đỏ nhiều hơn, chảy mủ, đau tăng hoặc kèm sốt, hãy đi khám vì có thể bị nhiễm trùng.
''' + NOTE),
dict(c='suc-khoe', t='Ruột – "bộ não thứ hai" của cơ thể', img='human gut microbiome bacteria',
d='Ruột có hàng trăm triệu tế bào thần kinh và hàng nghìn tỷ vi khuẩn sinh sống. Hệ vi sinh đường ruột ảnh hưởng tới tiêu hóa, miễn dịch và có thể cả tâm trạng.',
tags=['hệ vi sinh', 'đường ruột', 'tiêu hóa'], src=[E('Gut_microbiota'), E('Enteric_nervous_system')],
b='''
"Đau bụng vì hồi hộp", "linh cảm từ ruột gan". Ông bà ta đã cảm nhận được mối liên hệ giữa bụng và cảm xúc từ lâu. Khoa học hiện đại đang dần làm sáng tỏ điều đó.

## Hệ thần kinh ruột

Thành ruột chứa khoảng **400–600 triệu tế bào thần kinh**, nhiều hơn tủy sống. Mạng lưới này gọi là **hệ thần kinh ruột**, có thể tự điều khiển việc co bóp, tiêu hóa mà không cần chỉ thị từ não. Vì thế nó được gọi vui là "bộ não thứ hai". Ruột và não liên lạc hai chiều với nhau, chủ yếu qua **dây thần kinh phế vị** và các hormone.

## Hàng nghìn tỷ vị khách

Trong ruột già có khoảng **38 nghìn tỷ vi khuẩn** theo ước tính năm 2016, ngang ngửa số tế bào của chính cơ thể. Cộng đồng vi sinh vật này gọi là **hệ vi sinh đường ruột**. Chúng:
- Phân giải chất xơ mà cơ thể không tự tiêu hóa được, tạo ra các axit béo chuỗi ngắn có lợi.
- Tổng hợp một số vitamin như vitamin K.
- "Huấn luyện" hệ miễn dịch và chiếm chỗ, ngăn vi khuẩn gây bệnh phát triển.

## Ruột và tâm trạng

Phần lớn **serotonin** của cơ thể, một chất liên quan tới tâm trạng, được sản xuất ở ruột, dù serotonin này chủ yếu điều hòa nhu động ruột chứ không đi thẳng lên não. Các nghiên cứu, chủ yếu trên động vật, cho thấy hệ vi sinh có thể ảnh hưởng tới hành vi và căng thẳng. Ở người, lĩnh vực này còn đang được nghiên cứu, chưa nên vội kết luận.

## Nuôi dưỡng hệ vi sinh khỏe mạnh

- Ăn đa dạng rau, đậu, ngũ cốc nguyên hạt giàu chất xơ.
- Thực phẩm lên men như sữa chua, dưa muối, kim chi có thể bổ sung vi khuẩn có lợi.
- Chỉ dùng kháng sinh khi cần, vì kháng sinh có thể làm xáo trộn hệ vi sinh.
''' + NOTE),
dict(c='suc-khoe', t='Vì sao nhìn màn hình lâu lại mỏi mắt?', img='eye strain computer screen',
d='Khi nhìn màn hình, ta chớp mắt ít hơn và mắt phải điều tiết liên tục. Quy tắc 20-20-20 là cách đơn giản để giảm mỏi mắt.',
tags=['mắt', 'màn hình', 'sức khỏe'], src=[E('Computer_vision_syndrome'), ('AAO – Computers, digital devices and eye strain', 'https://www.aao.org/eye-health/tips-prevention/computer-usage')],
b='''
Sau một ngày dài làm việc với máy tính hay lướt điện thoại, mắt cay, khô, nhìn mờ, đầu nặng. Tình trạng này phổ biến tới mức có tên gọi riêng: **hội chứng thị giác màn hình**, hay mỏi mắt kỹ thuật số.

## Nguyên nhân chính

- **Chớp mắt ít**: bình thường ta chớp mắt khoảng 15–20 lần mỗi phút. Khi tập trung nhìn màn hình, con số này có thể giảm còn khoảng một nửa. Màng nước mắt bay hơi, mắt bị khô và cay.
- **Điều tiết liên tục**: để nhìn rõ vật ở gần, các cơ trong mắt phải co liên tục. Giữ trạng thái này hàng giờ khiến cơ mỏi.
- **Ánh sáng và độ tương phản**: màn hình quá sáng hoặc quá tối so với môi trường, ánh đèn phản chiếu lên màn hình đều làm mắt làm việc vất vả hơn.
- **Tư thế**: màn hình đặt sai độ cao gây mỏi cổ vai gáy, kéo theo đau đầu.

## Còn ánh sáng xanh?

Ánh sáng xanh từ màn hình được nhắc đến nhiều. Theo Viện Nhãn khoa Hoa Kỳ (AAO), hiện chưa có bằng chứng ánh sáng xanh từ màn hình gây hại cho mắt. Tuy nhiên, ánh sáng xanh buổi tối có thể ảnh hưởng tới nhịp sinh học và giấc ngủ.

## Quy tắc 20-20-20

Cứ **20 phút**, hãy nhìn một vật cách xa khoảng **20 feet** (khoảng 6 m) trong **20 giây**. Việc này giúp cơ mắt thư giãn.

## Mẹo khác

- Đặt màn hình cách mắt khoảng một sải tay, mép trên ngang hoặc hơi thấp hơn tầm mắt.
- Điều chỉnh độ sáng màn hình tương đương ánh sáng phòng.
- Chủ động chớp mắt; có thể dùng nước mắt nhân tạo theo hướng dẫn.
- Trẻ em nên hạn chế thời gian dùng thiết bị và tăng thời gian chơi ngoài trời. Nhiều nghiên cứu cho thấy hoạt động ngoài trời giúp giảm nguy cơ cận thị ở trẻ.
''' + NOTE),
dict(c='suc-khoe', t='Nhóm máu là gì và vì sao truyền máu phải đúng nhóm?', img='blood donation bag',
d='Hệ nhóm máu ABO và Rh quyết định ai có thể nhận máu của ai. Nhóm O Rh- được gọi là "người cho máu toàn cầu".',
tags=['nhóm máu', 'truyền máu', 'hiến máu'], src=[E('Blood_type'), E('ABO_blood_group_system')],
b='''
Khi đi hiến máu hay nhập viện, bạn sẽ được xét nghiệm nhóm máu. Đây không phải thủ tục hình thức: truyền nhầm nhóm máu có thể gây nguy hiểm tính mạng.

## Hệ ABO

Năm 1901, bác sĩ người Áo **Karl Landsteiner** phát hiện ra hệ nhóm máu ABO và sau này nhận giải Nobel. Bề mặt hồng cầu có thể mang các "dấu hiệu nhận dạng" gọi là **kháng nguyên** A, B, cả hai, hoặc không có:
- Nhóm **A**: có kháng nguyên A, trong huyết tương có kháng thể chống B.
- Nhóm **B**: có kháng nguyên B, có kháng thể chống A.
- Nhóm **AB**: có cả A và B, không có kháng thể chống A hay B.
- Nhóm **O**: không có A và B, nhưng có kháng thể chống cả A và B.

Nếu truyền máu nhóm A cho người nhóm B, kháng thể của người nhận sẽ tấn công hồng cầu lạ, gây phản ứng tan máu nguy hiểm.

## Hệ Rh

Ngoài ABO, quan trọng nhất là hệ **Rh**. Người có kháng nguyên D trên hồng cầu là Rh dương (+), không có là Rh âm (−). Ở Việt Nam, tỷ lệ người Rh âm rất thấp, chỉ khoảng 0,04–0,07%, nên nhóm máu này được gọi là "máu hiếm".

## Ai cho, ai nhận?

- **O Rh−** có thể truyền hồng cầu cho hầu hết mọi người trong cấp cứu, được gọi là "người cho máu toàn cầu".
- **AB Rh+** có thể nhận hồng cầu từ mọi nhóm, gọi là "người nhận toàn cầu".
- Trên thực tế, bệnh viện luôn ưu tiên truyền **cùng nhóm** và làm xét nghiệm hòa hợp trước khi truyền.

## Hiến máu cứu người

Một đơn vị máu có thể tách thành nhiều chế phẩm, giúp nhiều bệnh nhân. Người khỏe mạnh từ 18–60 tuổi, cân nặng đủ theo quy định có thể hiến máu định kỳ. Hiến máu tình nguyện an toàn, dụng cụ dùng một lần.
''' + NOTE),
]

write(items, '2026-11-30')
