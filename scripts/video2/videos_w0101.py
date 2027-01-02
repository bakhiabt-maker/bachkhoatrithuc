import sys, re
sys.path.insert(0, "/tmp/work")
from art import load
I = "/home/user/repo/public"
END = ("END", "Theo dõi Bách Khoa Tri Thức để biết thêm điều thú vị mỗi ngày!")
INTRO0 = "Xin chào, đây là Bách Khoa Tri Thức. "
OUTRO = ("OUTRO", "Cảm ơn bạn đã xem. Hãy đăng ký kênh và ghé bachkhoatrithuc.com để đọc thêm mỗi ngày nhé!")
FIX = {"In source box": "Scientific Animations", "пресс": "Gazprom Neft", "derivative work: user:The Explaner": "The Explaner", "NASA's Scientific Visualization": "NASA SVS", "ESA/Herschel": "ESA/Herschel, NASA", "NASA/METI/AIST": "NASA/METI/ASTER", "ASTER: NASA": "NASA/METI/ASTER", "NASA/GSFC/METI": "NASA/METI/ASTER", "Oregon's Mt. Hood": "Oregon's Mt. Hood Territory", "[Tycho]": "Tycho", "Per source. Please credit": "Family photos (Wikimedia Commons)"}
def credit(a, lic):
    a = a.strip().strip('"').strip("'")
    if a.startswith("Original: "): a = a.split(";")[0].replace("Original: ", "")
    if a.startswith("Moon_phases"): a = "Orion 8"
    for k, v in FIX.items():
        if a.startswith(k): a = v
    if a.lower().startswith("unknown") or a == "Không rõ": a = "Không rõ tác giả"
    a = re.sub(r"\s*\(.*?\)\s*$", "", a).replace(" at English Wikipedia", "").replace(" at Vietnamese Wikipedia", "").replace(" at German Wikipedia", "")
    a = re.sub(r" from .*$", "", a).replace(" [1]", "").strip()
    if a.startswith("Минобороны"): a = "Bộ Quốc phòng Nga / RIA Novosti"
    return f"{a}, {lic.strip()}"
def imgs(slug, prefix, mode="contain"):
    d = load(slug); out = {}
    for i, (src, alt, au, lic) in enumerate(d["imgs"]):
        out[f"{prefix}{i+1}"] = (I + src, credit(au, lic), mode)
    return out, d
V = []
def short(id, date, time, slug, hook, items, ytitle):
    im, d = imgs(slug, "a")
    V.append(dict(id=id, kind="reel", date=date, time=time, slugs=[slug], hook=hook, images=im, cover="a1",
                  items=items + [END], ytitle=ytitle, art=[d]))
def long(id, date, time, slugs, title, intro, chapters, ytitle, ydesc, outro=OUTRO):
    im = {}; arts = []
    for p, s in zip("abc", slugs):
        x, d = imgs(s, p); im.update(x); arts.append(d)
    items = [("INTRO", INTRO0 + intro)]
    for ch, lines in chapters:
        items.append(("CH", ch)); items += lines
    items.append(outro)
    V.append(dict(id=id, kind="long", date=date, time=time, slugs=slugs, title=title, images=im, cover="a1",
                  items=items, ytitle=ytitle, ydesc=ydesc, art=arts))

# ===================== SHORTS 1–7/1/2027 =====================
short("s0101a", "2027-01-01", "07:00", "vi-sao-thang-hai-chi-co-28-ngay-va-cu-4-nam-lai-co-ngay-29", "Vì sao tháng Hai\nchỉ có 28 ngày?", [
 ("a1", "Năm mới, lịch mới. Nhưng vì sao tháng Hai lại ngắn nhất, chỉ có 28 ngày?"),
 ("a1", "Theo truyền thuyết, lịch La Mã đầu tiên chỉ có 10 tháng, bắt đầu từ tháng Ba. Mùa đông không được tính vào tháng nào."),
 ("a2", "Khoảng năm 713 trước Công nguyên, vua Nu ma thêm hai tháng mới: tháng Một và tháng Hai."),
 ("a2", "Người La Mã tin số chẵn là xui xẻo, nên các tháng có 29 hoặc 31 ngày. Để tổng số ngày khớp, đành để một tháng có 28 ngày: đó là tháng Hai."),
 ("a1", "Năm 46 trước Công nguyên, Giu li út Xê da đặt ra quy tắc cứ 4 năm thêm một ngày vào tháng Hai. Năm nhuận ra đời từ đó."),
 ("a2", "Dấu vết lịch cũ vẫn còn: tên tháng Xép tem bơ trong tiếng Anh có gốc từ số 7, vì nó từng là tháng thứ bảy."),
], "Vì sao tháng Hai chỉ có 28 ngày? 📅 #shorts")
short("s0101b", "2027-01-01", "11:30", "phao-hoa-lay-mau-sac-tu-dau", "Pháo hoa lấy\nmàu từ đâu?", [
 ("a2", "Đêm giao thừa, bầu trời rực rỡ pháo hoa đủ màu. Những màu sắc ấy đến từ đâu?"),
 ("a1", "Bí mật là kim loại. Khi bị nung nóng, các e léc trôn trong nguyên tử nhảy lên mức năng lượng cao, rồi rơi xuống và phát ra ánh sáng."),
 ("a1", "Mỗi nguyên tố cho một màu riêng, như dấu vân tay ánh sáng."),
 ("a2", "Màu đỏ đến từ hợp chất stron ti, màu vàng từ na tri, màu xanh lục từ ba ri, màu xanh lam từ đồng."),
 ("a2", "Xanh lam là màu khó tạo nhất, vì hợp chất đồng dễ bị phân hủy nếu ngọn lửa quá nóng."),
 ("a1", "Còn những tia trắng bạc lấp lánh là bột nhôm, ma giê hoặc ti tan cháy rất nóng và sáng."),
], "Pháo hoa lấy màu sắc từ đâu? 🎆 #shorts")
short("s0102a", "2027-01-02", "07:00", "vi-sao-nuoc-da-lai-noi-tren-mat-nuoc", "Vì sao nước đá\nlại nổi?", [
 ("a1", "Với hầu hết các chất, dạng rắn đặc hơn dạng lỏng nên sẽ chìm. Nhưng nước đá lại nổi."),
 ("a2", "Khi đóng băng, các phân tử nước xếp thành mạng tinh thể hình lục giác, có rất nhiều khoảng trống."),
 ("a2", "Vì thế, nước đá chiếm thể tích lớn hơn nước lỏng khoảng 9%, nên nhẹ hơn và nổi lên."),
 ("a1", "Điều này cứu sống cả sinh vật dưới nước. Mùa đông ở xứ lạnh, mặt hồ đóng băng thành một lớp vỏ như tấm chăn, giữ cho nước bên dưới không đông cứng."),
 ("a2", "Nếu nước đá chìm, hồ sẽ đóng băng từ đáy lên, và cá khó sống sót qua mùa đông."),
 ("a1", "Đó cũng là lý do chai nước để quên trong ngăn đá có thể bị nứt vỡ."),
], "Vì sao nước đá lại nổi trên mặt nước? 🧊 #shorts")
short("s0102b", "2027-01-02", "11:30", "te-te-loai-thu-duy-nhat-phu-vay-va-bi-buon-lau-nhieu-nhat-the-gioi", "Loài thú duy nhất\ncó vảy", [
 ("a2", "Trông như một quả thông biết đi, tê tê là loài thú có vú duy nhất có lớp vảy cứng phủ gần kín cơ thể."),
 ("a2", "Vảy tê tê làm từ ke ra tin, chính là chất tạo nên tóc và móng tay của con người."),
 ("a1", "Khi gặp nguy hiểm, tê tê cuộn tròn lại. Ngay cả sư tử cũng khó cắn thủng quả bóng giáp này."),
 ("a3", "Tê tê không có răng. Chúng dùng chiếc lưỡi dài và dính để vét kiến, mối trong tổ."),
 ("a3", "Việt Nam có hai loài tê tê, cả hai đều ở mức cực kỳ nguy cấp."),
 ("a1", "Đáng buồn, tê tê được xem là loài thú bị buôn bán trái phép nhiều nhất thế giới. Hãy nói không với sản phẩm từ tê tê."),
], "Tê tê: loài thú duy nhất có vảy 🦔 #shorts")
short("s0103a", "2027-01-03", "07:00", "vi-sao-ga-trong-gay-vao-buoi-sang", "Vì sao gà trống\ngáy buổi sáng?", [
 ("a1", "Ở làng quê Việt Nam, tiếng gà gáy từ lâu là chiếc đồng hồ báo thức tự nhiên. Nhưng gà biết giờ bằng cách nào?"),
 ("a1", "Nhiều người nghĩ gà gáy vì nhìn thấy ánh bình minh. Năm 2013, các nhà khoa học Nhật Bản đã thử nuôi gà trong phòng ánh sáng mờ suốt 24 giờ."),
 ("a2", "Kết quả: gà vẫn gáy đúng vào khoảng giờ bình minh, ngày nào cũng vậy."),
 ("a1", "Điều đó cho thấy gà trống có một đồng hồ sinh học bên trong, giúp nó biết trời sắp sáng mà không cần nhìn Mặt Trời."),
 ("a2", "Tiếng gáy là cách gà trống tuyên bố lãnh thổ: đây là địa bàn của tôi!"),
 ("a2", "Đồng hồ sinh học cũng có thể bị đánh thức sớm: gà trống vẫn gáy giữa đêm nếu bất chợt thấy đèn pha ô tô hay nghe tiếng động lớn."),
], "Vì sao gà trống gáy vào buổi sáng? 🐓 #shorts")
short("s0103b", "2027-01-03", "11:30", "banh-mi-phet-bo-roi-xuong-co-that-luon-up-mat-bo", "Bánh mì rơi\nluôn úp mặt bơ?", [
 ("a1", "Lát bánh mì phết bơ rơi khỏi bàn hình như luôn úp mặt bơ xuống sàn. Xui xẻo, hay có lý do khoa học?"),
 ("a2", "Không phải vì bơ nặng hơn. Lớp bơ rất mỏng, gần như không làm thay đổi trọng lượng."),
 ("a1", "Khi trượt khỏi mép bàn, một nửa lát bánh bị kéo xuống trước, nên nó bắt đầu xoay."),
 ("a1", "Bàn ăn chỉ cao khoảng 75 cm, đủ thời gian để lát bánh quay được khoảng nửa vòng. Mặt bơ đang ngửa sẽ thành úp."),
 ("a2", "Một thí nghiệm ở Anh với gần 10.000 lát bánh cho thấy khoảng 62% lần rơi úp mặt bơ xuống."),
 ("a2", "Nghiên cứu vui này từng đoạt giải Ích Nô ben, giải thưởng dành cho những nghiên cứu khiến người ta cười rồi suy nghĩ."),
], "Bánh mì phết bơ rơi có luôn úp mặt bơ? 🍞 #shorts")
short("s0104a", "2027-01-04", "07:00", "luon-dien-phong-dien-manh-toi-muc-nao", "Lươn điện\nmạnh cỡ nào?", [
 ("a1", "Ở các dòng sông vùng A ma dôn, có một sinh vật phóng điện đủ mạnh để làm choáng cả một con ngựa: lươn điện."),
 ("a1", "Dù tên là lươn, nó thực ra là một loài cá dao, dài tới khoảng 2 mét."),
 ("a2", "Khoảng 80% cơ thể lươn điện là cơ quan phát điện, gồm hàng nghìn tế bào xếp chồng như những viên pin nối tiếp."),
 ("a2", "Năm 2019, các nhà khoa học ghi nhận một loài lươn điện phóng điện tới khoảng 860 vôn, cao nhất trong các loài động vật."),
 ("a1", "Để so sánh, điện lưới trong nhà ở Việt Nam chỉ là 220 vôn."),
 ("a2", "Lươn điện còn dùng những xung điện yếu như một chiếc ra đa để nhìn trong làn nước đục."),
], "Lươn điện phóng điện mạnh tới mức nào? ⚡ #shorts")
short("s0104b", "2027-01-04", "11:30", "vi-sao-ta-bi-nac-cut-va-lam-sao-de-het", "Vì sao ta\nbị nấc cụt?", [
 ("a1", "Hức! Ai cũng từng bị nấc cụt, thường sau khi ăn quá no hay uống nước có ga."),
 ("a1", "Bên dưới phổi có một tấm cơ hình vòm gọi là cơ hoành. Khi nấc, cơ hoành co thắt đột ngột ngoài ý muốn, hút mạnh không khí vào."),
 ("a2", "Ngay sau đó, nắp thanh môn ở cổ họng đóng sập lại, chặn luồng khí và tạo ra tiếng hức quen thuộc."),
 ("a2", "Thai nhi trong bụng mẹ cũng nấc rất thường xuyên. Có thể đó là cách luyện tập cơ hô hấp."),
 ("a1", "Nín thở hay uống một cốc nước liền một hơi có thể giúp hết nấc, vì chúng làm tăng khí các bô níc trong máu hoặc kích thích dây thần kinh."),
 ("a2", "Nếu nấc kéo dài hơn hai ngày, bạn nên đi khám bác sĩ."),
], "Vì sao ta bị nấc cụt và làm sao để hết? 😮 #shorts")
short("s0105a", "2027-01-05", "07:00", "vi-sao-guong-dao-trai-phai-ma-khong-dao-tren-duoi", "Gương có đảo\ntrái phải?", [
 ("a1", "Vì sao gương đảo trái phải mà không đảo trên dưới? Câu trả lời bất ngờ: gương không đảo cả hai."),
 ("a2", "Đứng trước gương và giơ tay phải lên. Tay của hình ảnh cũng ở đúng phía bên phải đó. Đầu vẫn ở trên."),
 ("a2", "Thứ duy nhất bị đảo là trước và sau. Bạn nhìn vào gương, còn hình ảnh nhìn ngược ra phía bạn."),
 ("a1", "Cảm giác trái phải bị đảo là do não. Ta vô thức tưởng tượng hình trong gương là một người thật đã xoay người lại để đối diện ta."),
 ("a1", "Nếu xoay thật, tay phải của người ấy sẽ nằm bên tay trái của ta, nên ta thấy như bị đảo."),
 ("a2", "Nhà vật lý Fây man từng rất thích giải thích câu đố này trên truyền hình."),
], "Gương có thật sự đảo trái phải? 🪞 #shorts")
short("s0105b", "2027-01-05", "11:30", "thu-mo-vit-loai-vat-ky-la-den-muc-tung-bi-nghi-la-hang-gia", "Con vật bị nghi\nlà hàng giả", [
 ("a2", "Năm 1799, khi mẫu thú mỏ vịt đầu tiên được gửi về nước Anh, các nhà khoa học còn nghi ai đó khâu mỏ vịt vào thân một con thú."),
 ("a1", "Nhưng thú mỏ vịt có thật: mỏ như vịt, đuôi như hải ly, chân có màng như rái cá."),
 ("a1", "Nó là một trong số rất ít loài thú đẻ trứng. Con mẹ đẻ trứng, rồi nuôi con bằng sữa."),
 ("a2", "Thú mỏ vịt không có núm vú. Sữa rỉ ra từ da bụng để con non liếm."),
 ("a1", "Khi lặn, nó nhắm mắt, đóng tai, và tìm mồi nhờ khoảng 40.000 thụ thể cảm nhận điện trên mỏ."),
 ("a2", "Con đực còn có cựa chứa nọc độc ở chân sau, đủ gây đau dữ dội cho người."),
], "Thú mỏ vịt: con vật từng bị nghi là hàng giả 🦆 #shorts")
short("s0106a", "2027-01-06", "07:00", "vi-sao-hat-trong-phong-tam-lai-nghe-hay-hon-binh-thuong", "Vì sao hát trong\nphòng tắm hay hơn?", [
 ("a1", "Nhiều người chỉ thành ca sĩ dưới vòi sen. Giọng hát trong phòng tắm nghe vang hơn, dày hơn. Đó không phải tưởng tượng."),
 ("a1", "Tường phòng tắm ốp gạch men, đá, kính, là những bề mặt cứng gần như không hút âm."),
 ("a2", "Âm thanh dội qua dội lại nhiều lần trước khi tắt dần. Hiện tượng này gọi là âm vang."),
 ("a2", "Âm vang kéo dài nốt nhạc và làm mờ những chỗ hát lệch tông, giống hiệu ứng trong phòng thu."),
 ("a1", "Căn phòng nhỏ còn cộng hưởng một số âm trầm, khiến giọng nghe ấm và to hơn."),
 ("a2", "Thêm nữa, ở một mình ta thả lỏng, không sợ ai chê, nên hát tự nhiên hơn."),
], "Vì sao hát trong phòng tắm nghe hay hơn? 🚿 #shorts")
short("s0106b", "2027-01-06", "11:30", "ky-lan-bien-chiec-sung-dai-3-met-thuc-ra-la-mot-chiec-rang", "Chiếc sừng\nlà một cái răng", [
 ("a1", "Ở vùng biển băng giá Bắc Cực có một loài cá voi mang trên đầu chiếc sừng xoắn dài tới 3 mét: kỳ lân biển."),
 ("a3", "Chiếc sừng ấy thực ra là một chiếc răng nanh, mọc xuyên qua môi trên và dài ra phía trước."),
 ("a3", "Nó xoắn theo hình xoắn ốc và có thể nặng tới khoảng 10 kg. Hầu như chỉ con đực mới có."),
 ("a2", "Khoảng 1 trong 500 con đực còn mọc tới hai chiếc ngà."),
 ("a1", "Bề mặt ngà có khoảng 10 triệu ống nhỏ li ti dẫn tới dây thần kinh, nên có thể cảm nhận nhiệt độ và độ mặn của nước biển."),
 ("a2", "Kỳ lân biển không có vây lưng, giúp chúng dễ bơi dưới lớp băng dày."),
], "Kỳ lân biển: chiếc sừng 3 mét là một cái răng 🦄 #shorts")
short("s0107a", "2027-01-07", "07:00", "suc-cang-be-mat-vi-sao-con-gong-vo-di-duoc-tren-mat-nuoc", "Đi trên mặt nước\nbằng cách nào?", [
 ("a1", "Trên mặt ao, con gọng vó chạy thoăn thoắt mà không chìm. Bí mật là sức căng bề mặt."),
 ("a3", "Các phân tử nước hút nhau rất mạnh. Ở bề mặt, chúng chỉ bị kéo xuống dưới và sang hai bên, nên co lại như một tấm màng căng."),
 ("a3", "Chân gọng vó chỉ làm mặt nước lõm xuống mà không xuyên thủng tấm màng ấy."),
 ("a2", "Chân của nó dài, phủ hàng nghìn sợi lông siêu nhỏ có lớp sáp không thấm nước."),
 ("a1", "Sức căng bề mặt cũng khiến giọt nước tròn, và giúp chiếc kim khâu đặt nhẹ có thể nổi trên cốc nước."),
 ("a2", "Nhỏ một giọt xà phòng vào, sức căng bề mặt giảm mạnh, và chiếc kim sẽ chìm ngay."),
], "Vì sao con gọng vó đi được trên mặt nước? 💧 #shorts")
short("s0107b", "2027-01-07", "11:30", "vi-sao-tac-ke-hoa-doi-mau", "Tắc kè hoa\nđổi màu để làm gì?", [
 ("a1", "Nhiều người tin tắc kè hoa đổi màu để hòa vào nền xung quanh. Thực ra, lý do chính lại khác."),
 ("a1", "Năm 2015, các nhà khoa học phát hiện trong da chúng có những tinh thể cực nhỏ xếp thành mạng lưới."),
 ("a2", "Khi da căng hay giãn, khoảng cách giữa các tinh thể thay đổi, làm ánh sáng phản xạ chuyển từ xanh sang vàng, cam, đỏ."),
 ("a2", "Tắc kè hoa đổi màu chủ yếu để giao tiếp: con đực khoe màu rực rỡ để thu hút bạn tình hoặc đe dọa đối thủ."),
 ("a1", "Chúng còn đổi màu để điều hòa nhiệt độ: sáng lạnh thì sẫm màu để hút nhiệt, trời nóng thì nhạt màu."),
 ("a1", "Đôi mắt tắc kè hoa xoay độc lập, có thể nhìn hai hướng cùng lúc."),
], "Tắc kè hoa đổi màu để làm gì? 🦎 #shorts")

# ===================== LONG 1–7/1/2027 =====================
long("l0101", "2027-01-01", "17:00", ["big-bang-la-gi-vu-tru-bat-dau-nhu-the-nao", "ngoi-sao-song-va-chet-nhu-the-nao", "lo-den-la-gi-va-vi-sao-anh-sang-cung-khong-thoat-ra-duoc"],
 "Vũ trụ\nTừ khởi đầu đến lỗ đen",
 "Năm mới, chúng ta cùng quay về khởi đầu của mọi thứ: vũ trụ ra đời thế nào, các ngôi sao sống và chết ra sao, và lỗ đen là gì.", [
 ("Phần 1\nBig Bang là gì?", [
  ("a1", "Cái tên Vụ Nổ Lớn dễ khiến ta tưởng tượng một quả bom nổ giữa khoảng không. Thực ra, lý thuyết này nói rằng chính không gian đang giãn nở."),
  ("a1", "Những năm 1920, các nhà thiên văn nhận thấy hầu hết các thiên hà đang lùi xa chúng ta. Tua ngược thời gian, mọi thứ phải từng ở rất gần nhau."),
  ("a2", "Năm 1965, hai kỹ sư Mỹ bắt được một tín hiệu vi sóng mờ nhạt đến từ mọi hướng. Lúc đầu, họ còn tưởng đó là nhiễu do phân chim trong ăng ten."),
  ("a2", "Hóa ra đó là ánh sáng còn sót lại từ khi vũ trụ mới khoảng 380.000 năm tuổi, đúng như lý thuyết dự đoán."),
  ("a1", "Ngày nay, các nhà khoa học ước tính vũ trụ bắt đầu giãn nở từ khoảng 13,8 tỷ năm trước.")]),
 ("Phần 2\nNgôi sao sống và chết", [
  ("b1", "Các ngôi sao ra đời trong những đám mây khí và bụi gọi là tinh vân. Lực hấp dẫn kéo vật chất co lại và nóng dần lên."),
  ("b2", "Khi lõi đạt khoảng 10 triệu độ, hy đờ rô bắt đầu tổng hợp thành hê li, và ngôi sao bật sáng."),
  ("b1", "Sao càng nặng càng đốt nhiên liệu nhanh, nên sống càng ngắn. Mặt Trời khoảng 4,6 tỷ tuổi, và còn khoảng 5 tỷ năm nữa."),
  ("b2", "Ngôi sao nặng hơn khoảng 8 lần Mặt Trời sẽ kết thúc bằng một vụ nổ siêu tân tinh, có thể sáng hơn cả một thiên hà."),
  ("b1", "Sắt trong máu và can xi trong xương của chúng ta được tạo ra trong lòng các ngôi sao. Theo nghĩa đen, con người được làm từ bụi sao.")]),
 ("Phần 3\nLỗ đen", [
  ("c1", "Lỗ đen là vật thể nặng và đặc đến mức muốn thoát khỏi nó phải đi nhanh hơn cả ánh sáng. Vì vậy, ngay cả ánh sáng cũng không thoát ra được."),
  ("c2", "Ranh giới không lối về quanh lỗ đen gọi là chân trời sự kiện. Thứ gì đã vượt qua thì không thể quay lại."),
  ("c1", "Ở trung tâm Dải Ngân Hà có một lỗ đen siêu khối lượng, nặng khoảng 4 triệu lần Mặt Trời."),
  ("c2", "Năm 2019, các nhà khoa học công bố bức ảnh đầu tiên về bóng của một lỗ đen, nhờ một mạng kính thiên văn trải khắp Trái Đất."),
  ("c1", "Lỗ đen không hút mọi thứ như máy hút bụi. Nếu Mặt Trời bị thay bằng một lỗ đen cùng khối lượng, Trái Đất vẫn quay như cũ, chỉ là trời sẽ tối và lạnh.")]),
 ], "Big Bang, vòng đời ngôi sao và lỗ đen | Bách Khoa Tri Thức",
 "Vũ trụ ra đời thế nào? Ngôi sao sinh ra, già đi và chết ra sao? Lỗ đen là gì mà ánh sáng cũng không thoát ra được? Cùng khám phá câu chuyện của vũ trụ.")

long("l0102", "2027-01-02", "17:00", ["chieu-doi-do-nam-1010-vi-sao-ly-thai-to-chon-thang-long", "hoang-thanh-thang-long-13-the-ky-lich-su-duoi-long-dat-ha-noi", "ha-noi-36-pho-phuong-vi-sao-pho-nao-cung-mang-ten-hang"],
 "Thăng Long\nNghìn năm văn hiến",
 "Hôm nay, chúng ta cùng ngược dòng lịch sử, tìm hiểu vì sao Thăng Long được chọn làm kinh đô, và những bí mật của Hà Nội xưa.", [
 ("Phần 1\nChiếu dời đô năm 1010", [
  ("a1", "Mùa thu năm 1010, vua Lý Thái Tổ cùng triều đình rời kinh đô Hoa Lư, về thành Đại La."),
  ("a1", "Tương truyền khi thuyền vua cập bến, có rồng vàng bay lên, nên vua đổi tên thành Thăng Long, nghĩa là rồng bay lên."),
  ("a2", "Hoa Lư có núi đá vôi hiểm trở, rất hợp để phòng thủ. Nhưng khi đất nước đã ổn định, nơi đây lại chật hẹp, khó phát triển."),
  ("a2", "Trong Chiếu dời đô, nhà vua ca ngợi Đại La ở nơi trung tâm trời đất, địa thế rộng mà bằng, đất đai cao mà thoáng."),
  ("a1", "Quyết định ấy đã mở ra một kinh đô tồn tại suốt hơn một nghìn năm.")]),
 ("Phần 2\nHoàng thành dưới lòng đất", [
  ("b1", "Năm 2002, khi chuẩn bị xây Nhà Quốc hội mới ở Ba Đình, các nhà khảo cổ đã tiến hành khai quật."),
  ("b2", "Dưới lòng đất là cả một bảo tàng, với dấu tích kiến trúc và hàng triệu hiện vật."),
  ("b2", "Các lớp di tích chồng lên nhau từ thời Đại La, Đinh, Tiền Lê, Lý, Trần, Lê cho đến nhà Nguyễn."),
  ("b3", "Nổi bật là những viên gạch in chữ Đại Việt quốc quân thành chuyên, cùng đầu rồng, đầu phượng bằng đất nung."),
  ("b1", "Năm 2010, đúng dịp kỷ niệm 1.000 năm Thăng Long, Hoàng thành được công nhận là Di sản Văn hóa Thế giới.")]),
 ("Phần 3\nBa mươi sáu phố phường", [
  ("c2", "Đi giữa phố cổ Hà Nội, ta gặp rất nhiều tên phố bắt đầu bằng chữ Hàng: Hàng Bạc, Hàng Đào, Hàng Mã."),
  ("c1", "Xưa kia, thợ thủ công từ các làng nghề kéo về kinh đô. Người cùng nghề ở tập trung một chỗ, và phố được gọi theo mặt hàng được bán."),
  ("c3", "Hàng Bạc là phố của thợ bạc, Hàng Đào bán vải lụa màu đào, Hàng Buồm từng bán buồm cho thuyền bè."),
  ("c2", "Con số 36 có lẽ chỉ mang tính ước lệ. Thực tế khu phố cổ có hơn 70 tuyến phố."),
  ("c3", "Nhà ống ở phố cổ có mặt tiền hẹp nhưng sâu tới hàng chục mét, được cho là vì thuế xưa tính theo chiều rộng mặt tiền.")]),
 ], "Chiếu dời đô, Hoàng thành Thăng Long và 36 phố phường | Bách Khoa Tri Thức",
 "Vì sao Lý Thái Tổ chọn Thăng Long? Dưới lòng đất Hà Nội có gì? Vì sao phố cổ nào cũng mang tên Hàng? Cùng khám phá Thăng Long nghìn năm văn hiến.")

long("l0103", "2027-01-03", "17:00", ["nui-lua-phun-trao-dieu-gi-dien-ra-duoi-long-dat", "song-than-hinh-thanh-nhu-the-nao", "do-lon-dong-dat-duoc-do-nhu-the-nao-thang-richter-co-con-dung"],
 "Trái Đất cuồng nộ\nNúi lửa, sóng thần, động đất",
 "Hôm nay, chúng ta cùng tìm hiểu ba hiện tượng cho thấy Trái Đất bên dưới chân ta vẫn đang chuyển động không ngừng.", [
 ("Phần 1\nNúi lửa phun trào", [
  ("a1", "Trên Trái Đất có khoảng 1.350 núi lửa có khả năng hoạt động, chưa kể rất nhiều núi lửa ẩn dưới đáy đại dương."),
  ("a2", "Ở một số nơi, đá nóng bên dưới vỏ Trái Đất bị nóng chảy thành mắc ma. Mắc ma nhẹ hơn đá xung quanh nên từ từ nổi lên."),
  ("a2", "Mắc ma chứa nhiều khí hòa tan, giống khí ga trong chai nước ngọt. Khi lên gần mặt đất, khí thoát ra thành bọt."),
  ("a1", "Nếu mắc ma loãng, dung nham chảy tràn khá êm như ở Ha oai. Nếu mắc ma đặc quánh, khí bị kẹt lại và núi lửa nổ tung dữ dội."),
  ("a2", "Núi lửa nguy hiểm, nhưng đất núi lửa lại rất màu mỡ, nên nhiều vùng trồng trọt trù phú nằm ngay cạnh chúng.")]),
 ("Phần 2\nSóng thần", [
  ("b1", "Ngày 26 tháng 12 năm 2004, một trận động đất ngoài khơi In đô nê xi a tạo ra sóng thần, cướp đi khoảng 230.000 sinh mạng."),
  ("b2", "Sóng thần khác sóng gió bình thường. Nó làm dịch chuyển cả cột nước từ đáy biển lên tới mặt biển."),
  ("b1", "Ngoài khơi, sóng thần lao đi nhanh như máy bay, tới 700 đến 800 km/h, nhưng chỉ cao vài chục cen ti mét."),
  ("b2", "Khi vào vùng nước nông, sóng chậm lại và dựng đứng lên, có thể cao hơn chục mét."),
  ("b1", "Nếu thấy nước biển rút ra xa bất thường, hãy chạy ngay lên chỗ cao. Sóng thần thường đến thành nhiều đợt, đợt sau có thể lớn hơn.")]),
 ("Phần 3\nĐo động đất", [
  ("c3", "Năm 1935, nhà địa chấn học Mỹ Rích tơ xây dựng thang đo để so sánh các trận động đất."),
  ("c1", "Đây là thang lô ga rít. Mỗi bậc tăng 1 độ, năng lượng giải phóng tăng khoảng 32 lần."),
  ("c2", "Như vậy, một trận động đất 7 độ mạnh gấp khoảng 1.000 lần trận 5 độ."),
  ("c3", "Thang Rích tơ gốc không phân biệt tốt những trận rất lớn, nên ngày nay các nhà khoa học dùng thang độ lớn mô men chính xác hơn."),
  ("c1", "Tuy vậy, báo chí vẫn quen gọi là độ Rích tơ, vì hai thang cho kết quả khá gần nhau ở mức trung bình.")]),
 ], "Núi lửa, sóng thần và động đất | Bách Khoa Tri Thức",
 "Điều gì xảy ra dưới lòng đất khi núi lửa phun trào? Sóng thần hình thành ra sao? Độ Richter nghĩa là gì? Cùng tìm hiểu ba hiện tượng dữ dội nhất của Trái Đất.")

long("l0104", "2027-01-04", "17:00", ["tri-tue-nhan-tao-hoc-nhu-the-nao", "chatbot-ai-hieu-va-tra-loi-cau-hoi-nhu-the-nao", "deepfake-la-gi-va-lam-sao-de-nhan-biet"],
 "Trí tuệ nhân tạo\nHọc, trò chuyện và giả mạo",
 "Hôm nay, chúng ta cùng tìm hiểu trí tuệ nhân tạo học như thế nào, chatbot trả lời ra sao, và cách nhận biết video giả do máy tạo ra.", [
 ("Phần 1\nMáy học như thế nào?", [
  ("a1", "Làm sao dạy máy tính nhận ra con mèo? Viết quy tắc tai nhọn, có ria thì luôn có ngoại lệ."),
  ("a1", "Trí tuệ nhân tạo hiện đại làm khác: cho máy xem hàng triệu ví dụ, để nó tự tìm ra quy luật. Cách này gọi là học máy."),
  ("a2", "Phần lớn hệ thống ngày nay dùng mạng nơ ron nhân tạo, gồm nhiều lớp phép tính đơn giản nối với nhau."),
  ("a3", "Lớp đầu nhận ra nét và cạnh, lớp sau ghép thành mắt, tai, lớp cuối kết luận đây là con mèo."),
  ("a2", "Mỗi lần đoán sai, máy tự điều chỉnh một chút. Lặp lại hàng triệu lần, nó giỏi dần lên.")]),
 ("Phần 2\nChatbot trả lời ra sao?", [
  ("b1", "Các trợ lý trò chuyện dựa trên mô hình ngôn ngữ lớn, được huấn luyện để làm một việc nghe rất đơn giản: đoán từ tiếp theo."),
  ("b1", "Ví dụ, sau cụm từ thủ đô của Việt Nam là, mô hình học được rằng Hà Nội là khả năng cao nhất."),
  ("b2", "Để đoán giỏi trên hàng nghìn tỷ từ, mô hình buộc phải nắm được ngữ pháp, kiến thức và cách lập luận ẩn trong ngôn ngữ."),
  ("b2", "Năm 2017, kiến trúc Trans phó mơ ra đời, giúp mô hình xem xét mối liên hệ giữa mọi từ trong câu để hiểu ngữ cảnh."),
  ("b1", "Chatbot vẫn có thể trả lời sai một cách rất tự tin, nên với thông tin quan trọng, hãy luôn kiểm tra lại.")]),
 ("Phần 3\nNhận biết deepfake", [
  ("c1", "Đíp phếch là hình ảnh, video hay giọng nói được trí tuệ nhân tạo tạo ra hoặc chỉnh sửa để trông như thật."),
  ("c2", "Công nghệ này có thể ghép mặt người này sang người khác, hoặc nhân bản giọng nói chỉ từ vài giây ghi âm."),
  ("c1", "Kẻ gian dùng nó để giả làm người thân gọi video nhờ chuyển tiền gấp."),
  ("c2", "Hãy để ý khuôn mặt mờ, viền mặt lệch, khẩu hình không khớp, hay cuộc gọi bị ngắt nhanh."),
  ("c1", "Cách an toàn nhất: khi có ai nhờ chuyển tiền, hãy gọi lại bằng số điện thoại quen thuộc để xác minh.")]),
 ], "Trí tuệ nhân tạo học thế nào, chatbot và deepfake | Bách Khoa Tri Thức",
 "Máy tính học như thế nào? Chatbot hiểu và trả lời câu hỏi ra sao? Làm sao nhận biết video deepfake? Cùng tìm hiểu trí tuệ nhân tạo quanh ta.")

long("l0105", "2027-01-05", "17:00", ["cam-lanh-va-cum-khac-nhau-the-nao", "khang-sinh-khong-diet-duoc-virus-vi-sao-lai-the", "vac-xin-hoat-dong-nhu-the-nao"],
 "Mùa cảm cúm\nHiểu đúng để phòng đúng",
 "Mùa đông là mùa cảm cúm. Hôm nay, chúng ta cùng tìm hiểu cảm lạnh khác cúm thế nào, vì sao kháng sinh không trị được vi rút, và vắc xin bảo vệ ta ra sao.", [
 ("Phần 1\nCảm lạnh hay cúm?", [
  ("a1", "Nhiều người gọi chung là cảm cúm, nhưng cảm lạnh và cúm là hai bệnh khác nhau, do các loại vi rút khác nhau gây ra."),
  ("a1", "Cảm lạnh đến từ từ: hắt hơi, sổ mũi, đau họng nhẹ, thường không sốt và tự khỏi sau khoảng một tuần."),
  ("a2", "Cúm thì khởi phát đột ngột: sốt cao, ớn lạnh, đau nhức toàn thân, mệt lả, có khi phải nằm bẹp vài ngày."),
  ("a2", "Cúm có thể gây biến chứng như viêm phổi, đặc biệt ở người cao tuổi, trẻ nhỏ, phụ nữ mang thai và người có bệnh mạn tính."),
  ("a1", "Nếu sốt cao kéo dài, khó thở hay đau ngực, cần đi khám ngay.")]),
 ("Phần 2\nKháng sinh và vi rút", [
  ("b1", "Bị cảm, nhiều người ra hiệu thuốc mua kháng sinh. Nhưng phần lớn cảm cúm do vi rút, và kháng sinh không có tác dụng."),
  ("b2", "Vi khuẩn là sinh vật đơn bào có thành tế bào. Vi rút nhỏ hơn rất nhiều, phải chui vào tế bào của ta mới nhân lên được."),
  ("b1", "Kháng sinh tấn công những bộ phận chỉ vi khuẩn mới có, ví dụ thành tế bào. Vi rút không có những thứ đó, nên kháng sinh không có gì để đánh."),
  ("b2", "Dùng kháng sinh bừa bãi còn giúp những vi khuẩn kháng thuốc sống sót và nhân lên."),
  ("b1", "Vì vậy, chỉ dùng kháng sinh khi bác sĩ kê đơn, và dùng đủ liều.")]),
 ("Phần 3\nVắc xin hoạt động ra sao?", [
  ("c1", "Vắc xin giúp hệ miễn dịch tập dượt trước khi gặp kẻ thù thật."),
  ("c2", "Sau khi gặp một mầm bệnh, cơ thể giữ lại các tế bào trí nhớ. Lần sau, chúng phản ứng nhanh và mạnh hơn nhiều."),
  ("c3", "Vắc xin đưa vào cơ thể một chân dung của mầm bệnh mà không gây bệnh thật, có thể là mầm bệnh đã chết, đã làm yếu, hoặc chỉ một phần của nó."),
  ("c2", "Khi đủ nhiều người được tiêm, mầm bệnh khó lây lan, gián tiếp bảo vệ cả người chưa tiêm được."),
  ("c1", "Vi rút cúm thay đổi liên tục, nên vắc xin cúm cần được tiêm nhắc lại mỗi năm.")]),
 ], "Cảm lạnh, cúm, kháng sinh và vắc xin | Bách Khoa Tri Thức",
 "Cảm lạnh và cúm khác nhau thế nào? Vì sao kháng sinh không diệt được virus? Vắc-xin bảo vệ cơ thể ra sao? Hiểu đúng để phòng bệnh đúng mùa đông này.")

long("l0106", "2027-01-06", "17:00", ["cay-an-thit-bat-moi-nhu-the-nao", "nam-khong-phai-la-thuc-vat-vay-chung-la-gi", "cay-coi-co-noi-chuyen-voi-nhau-qua-mang-luoi-nam-duoi-long-dat"],
 "Thế giới xanh kỳ lạ\nCây ăn thịt và nấm",
 "Hôm nay, chúng ta cùng khám phá thế giới xanh kỳ lạ: cây biết ăn thịt, nấm không phải thực vật, và mạng lưới bí mật dưới lòng đất.", [
 ("Phần 1\nCây ăn thịt", [
  ("a1", "Có hơn 800 loài cây đã đảo ngược luật chơi: chúng bẫy và tiêu hóa côn trùng, thậm chí cả ếch nhái nhỏ."),
  ("a3", "Cây ăn thịt vẫn quang hợp, nhưng thường sống ở đầm lầy nghèo dinh dưỡng. Côn trùng bổ sung ni tơ và phốt pho quý giá."),
  ("a1", "Cây bẫy ruồi có những chiếc lá như hàm răng, mặt trong có vài sợi lông cảm ứng."),
  ("a2", "Bẫy chỉ sập khi lông bị chạm hai lần trong khoảng 20 đến 30 giây, và đóng lại chỉ trong khoảng 0,1 giây."),
  ("a3", "Nhờ biết đếm như vậy, cây không lãng phí năng lượng vì một hạt mưa hay chiếc lá rơi vào.")]),
 ("Phần 2\nNấm là gì?", [
  ("b1", "Nấm từng được xếp chung với thực vật. Nhưng nấm không có diệp lục và không tự quang hợp được."),
  ("b2", "Phân tích di truyền cho thấy nấm có họ hàng gần với động vật hơn là thực vật."),
  ("b3", "Cây nấm ta hái ăn chỉ là phần quả. Phần chính là mạng sợi nấm mảnh như tơ, lan rộng dưới đất."),
  ("b3", "Một cá thể nấm ở Mỹ trải rộng gần 10 ki lô mét vuông, là một trong những sinh vật lớn nhất thế giới."),
  ("b1", "Nấm cùng vi khuẩn phân hủy lá rụng, gỗ mục. Không có chúng, rừng sẽ ngập trong xác lá.")]),
 ("Phần 3\nMạng lưới dưới lòng đất", [
  ("c1", "Dưới mặt đất rừng, rễ cây có thể được nối với nhau bằng mạng sợi nấm siêu nhỏ. Người ta gọi vui là mạng In tơ nét của rừng."),
  ("c2", "Khoảng 90% loài thực vật trên cạn sống cộng sinh với nấm ở rễ."),
  ("c1", "Nấm hút nước và khoáng chất cho cây. Đổi lại, cây cho nấm đường từ quang hợp."),
  ("c2", "Nghiên cứu cho thấy các bon có thể di chuyển giữa những cây khác loài qua mạng nấm này."),
  ("c1", "Nhiều nhà khoa học vẫn đang tranh luận cây chia sẻ với nhau tới mức nào, nhưng rõ ràng rừng là một cộng đồng gắn kết hơn ta tưởng.")]),
 ], "Cây ăn thịt, nấm và mạng lưới bí mật của rừng | Bách Khoa Tri Thức",
 "Cây ăn thịt bắt mồi thế nào? Nấm không phải thực vật vậy là gì? Cây cối có nói chuyện với nhau qua mạng nấm dưới lòng đất? Cùng khám phá thế giới xanh kỳ lạ.")

long("l0107", "2027-01-07", "17:00", ["kim-tu-thap-khong-phai-do-no-le-xay-bang-chung-tu-lang-cong-nhan-giza", "stonehenge-duoc-dung-len-de-lam-gi", "vuon-treo-babylon-ky-quan-co-dai-duy-nhat-chua-tim-thay-dau-vet"],
 "Kỳ quan cổ đại\nBa bí ẩn bằng đá",
 "Hôm nay, chúng ta cùng giải mã ba công trình cổ đại nổi tiếng: ai xây kim tự tháp, Stonehenge để làm gì, và vườn treo Babylon có thật không.", [
 ("Phần 1\nAi xây kim tự tháp?", [
  ("a1", "Phim ảnh thường vẽ cảnh hàng nghìn nô lệ bị roi vọt kéo đá. Nhưng khảo cổ học kể một câu chuyện khác."),
  ("a2", "Gần kim tự tháp Gi da, các nhà khảo cổ tìm thấy cả một làng công nhân, với lò nướng bánh mì và dấu vết ăn rất nhiều thịt."),
  ("a1", "Những người thợ được chôn cất cẩn thận gần kim tự tháp. Có bộ xương còn cho thấy dấu hiệu từng được chữa gãy xương."),
  ("a2", "Các đội thợ còn đặt cho mình biệt danh như Những người bạn của vua Khu phu."),
  ("a1", "Lực lượng xây dựng có lẽ là thợ lành nghề cùng nông dân làm luân phiên, nhất là vào mùa lũ khi ruộng đồng ngập nước.")]),
 ("Phần 2\nBí ẩn Stonehenge", [
  ("b1", "Ở miền nam nước Anh, một vòng tròn đá khổng lồ đã đứng đó khoảng 5.000 năm."),
  ("b2", "Những khối đá lớn cao tới khoảng 7 mét, nặng tới khoảng 25 tấn. Một số đá nhỏ hơn được mang từ xứ Uên, cách khoảng 240 km."),
  ("b1", "Người thời đồ đá không có bánh xe hay kim loại. Họ có lẽ dùng xe trượt gỗ, dây thừng và sức người để kéo đá."),
  ("b2", "Trục chính của công trình hướng thẳng về phía Mặt Trời mọc ngày hạ chí, nên có thể từng là một cuốn lịch thiên văn."),
  ("b1", "Nơi đây còn là chỗ an táng và tụ họp lễ hội. Có lẽ Stonehenge mang nhiều ý nghĩa cùng lúc.")]),
 ("Phần 3\nVườn treo Babylon", [
  ("c1", "Vườn treo Ba by lon là kỳ quan cổ đại duy nhất chưa tìm thấy dấu vết chắc chắn."),
  ("c3", "Theo truyền thuyết, nhà vua xây vườn tặng hoàng hậu, vì bà nhớ quê hương núi non xanh tươi."),
  ("c1", "Các tác giả cổ mô tả vườn trồng trên những tầng sân thượng cao dần, từ xa trông như treo lơ lửng trên không."),
  ("c2", "Điều lạ là người Ba by lon để lại rất nhiều bia ký, nhưng không văn bản nào nhắc tới khu vườn."),
  ("c3", "Có giả thuyết cho rằng vườn treo thật ra nằm ở một thành phố khác, cách đó khoảng 500 km về phía bắc.")]),
 ], "Kim tự tháp, Stonehenge và Vườn treo Babylon | Bách Khoa Tri Thức",
 "Ai thực sự xây kim tự tháp? Stonehenge được dựng lên để làm gì? Vườn treo Babylon có thật không? Cùng giải mã ba bí ẩn của thế giới cổ đại.")

BY_ID = {v["id"]: v for v in V}
SAY = [
 ("bachkhoatrithuc.com", "bách khoa tri thức chấm com"), ("Momofuku Ando", "Mô mô phu cu An đô"), ("oxy", "ô xi"),
 ("Kevlar", "Ke vờ la"), ("đĩa CD", "đĩa xi đi"), ("QWERTY", "quơ ti"), ("Christopher Sholes", "Cri xtô phơ Sôn"),
 ("Telex", "Tê lếch"), ("VNI", "vê en i"), ("Gene", "Gien"), ("ion", "i ôn"), ("Cuba", "Cu ba"),
 ("Apollo", "A pô lô"), ("Theia", "Thê a"), ("Rosetta", "Rô-dê-ta"), ("Demotic", "Đê mô tích"), ("Champollion", "Săng pô li ông"),
 ("Lascaux", "Lát cô"), ("UNESCO", "U nét xcô"), ("Fansipan", "Phan Xi Păng"), ("Himalaya", "Hi ma lay a"), ("granit", "gra nít"),
 ("Ramsar", "Ram xa"), ("Pé ", "Pé, "), ("photon", "phô tôn"), ("electron", "e léc trôn"), ("silic", "xi lích"),
 ("Alaska", "A lát xca"), ("Canada", "Ca na đa"), ("Florida", "Phlo ri đa"), ("radar", "ra đa"),
 ("Sputnik", "Xpút ních"), ("NASA", "Na xa"), ("Yuri Gagarin", "I u ri Ga ga rin"), ("Gagarin", "Ga ga rin"), ("Vostok", "Vô xtốc"),
 ("Saturn V", "Xa tơn năm"), ("Neil Armstrong", "Niu Ác xtrông"), ("Armstrong", "Ác xtrông"), ("Buzz Aldrin", "Bơ Ôn đrin"),
 ("mùng 1", "mùng một"), ("tuần thứ 11", "tuần thứ mười một"), ("thứ 48", "thứ bốn mươi tám"), ("Sputnik 1", "Xpút ních một"),
]
SAY += [("Big Bang", "Bích Beng"), ("Chatbot", "Chát bót"), ("chatbot", "chát bót"), ("deepfake", "đíp phếch"), ("Stonehenge", "Xtôn hen"), ("Babylon", "Ba by lon"), ("video", "vi đê ô")]
SAY.sort(key=lambda x: -len(x[0]))
