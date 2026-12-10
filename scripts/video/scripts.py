I = "/home/user/repo/public/images/"
IMG = {
    "map":    (I+"sao-hoa-tung-co-nuoc-nhung-bang-chung-tu-cac-tau-tu-hanh/1.jpg", "NASA/JPL-Caltech", "contain"),
    "jezero": (I+"sao-hoa-tung-co-nuoc-nhung-bang-chung-tu-cac-tau-tu-hanh/2.jpg", "NASA/JPL-Caltech", "cover"),
    "pano":   (I+"sao-hoa-tung-co-nuoc-nhung-bang-chung-tu-cac-tau-tu-hanh/3.jpg", "NASA/JPL-Caltech/ASU/MSSS", "pan"),
    "oly1":   (I+"olympus-mons-ngon-nui-lua-cao-gap-hai-lan-ruoi-everest-tren-sao-hoa/1.jpg", "NASA, chỉnh sửa: Seddon", "contain"),
    "oly2":   (I+"olympus-mons-ngon-nui-lua-cao-gap-hai-lan-ruoi-everest-tren-sao-hoa/2.jpg", "Lunar and Planetary Institute, CC BY 2.0", "contain"),
    "oly3":   (I+"olympus-mons-ngon-nui-lua-cao-gap-hai-lan-ruoi-everest-tren-sao-hoa/3.jpg", "Lunar and Planetary Institute, CC BY 2.0", "contain"),
    "phobos": (I+"phobos-va-deimos-hai-mat-trang-cu-khoai-tay-cua-sao-hoa/2.jpg", "NASA/JPL-Caltech/University of Arizona", "contain"),
    "moons":  (I+"phobos-va-deimos-hai-mat-trang-cu-khoai-tay-cua-sao-hoa/3.png", "Wikimedia Commons, Public domain", "contain"),
    "mars1":  (I+"vi-sao-sao-hoa-co-mau-do/1.jpg", "ESA & MPS for OSIRIS Team, CC BY-SA 3.0 IGO", "contain"),
    "mars2":  (I+"vi-sao-sao-hoa-co-mau-do/2.png", "Wikimedia Commons, Public domain", "contain"),
}

# words the voice should say differently from how they're written
SAY = [
    ("Olympus Mons", "Ô lim pút Mon"), ("Everest", "Ê vơ rét"), ("Hawaii", "Ha oai"),
    ("Tharsis", "Thác xít"), ("Arsia Mons, Pavonis Mons và Ascraeus Mons", "Ác xi a Mon, Pa vô nít Mon và Át cờ rê út Mon"),
    ("Mariner 9", "Ma ri nơ chín"), ("Schiaparelli", "Ski a pa re li"), ("Nix Olympica", "Níc Ô lim pi ca"),
    ("Perseverance", "Pơ xi vi rần"), ("Curiosity", "Kiu ri ô xi ti"), ("Opportunity", "Óp pơ tiu ni ti"),
    ("Jezero", "Dê dê rô"), ("Gale", "Ghên"), ("Phoenix", "Phi nít"), ("MAVEN", "Mây vần"), ("NASA", "Na xa"),
    ("Phobos", "Phô bốt"), ("Deimos", "Đây mốt"), ("Asaph Hall", "A sáp Hôn"), ("Angeline", "An giơ lin"),
    ("Ares", "A rét"), ("Jonathan Swift", "Giô na than Xuýp"), ("Gulliver", "Gu li vơ"), ("Stickney", "Xtích ni"),
    ("JAXA", "Giắc xa"), ("MMX", "em em ích"), ("Mars", "Mác"), ("3 km", "ba ki lô mét"), ("Phần 1\n", "Phần thứ nhất, "), ("Phần 2\n", "Phần thứ hai, "), ("Phần 3\n", "Phần thứ ba, "), ("Cơ quan vũ trụ Nhật Bản", "Cơ quan vũ trụ của Nhật Bản"), ("oxit", "ô xít"), ("\"", ""),
    ("22 km", "hai mươi hai ki lô mét"), ("600 km", "sáu trăm ki lô mét"), ("8 km", "tám ki lô mét"),
    ("27 km", "hai mươi bảy ki lô mét"), ("6.000 km", "sáu nghìn ki lô mét"), ("23.000 km", "hai mươi ba nghìn ki lô mét"),
    ("9 km", "chín ki lô mét"), ("15 km", "mười lăm ki lô mét"), ("1,8 m", "một phẩy tám mét"),
    ("7 giờ 39 phút", "bảy giờ ba mươi chín phút"), ("30 giờ", "ba mươi giờ"), ("30 đến 50 triệu", "ba mươi đến năm mươi triệu"),
    ("1%", "một phần trăm"), ("38%", "ba mươi tám phần trăm"), ("5%", "năm phần trăm"),
    ("1877", "một nghìn tám trăm bảy mươi bảy"), ("1726", "một nghìn bảy trăm hai mươi sáu"), ("1971", "một nghìn chín trăm bảy mươi mốt"),
    ("2021", "hai nghìn không trăm hai mươi mốt"), ("2012", "hai nghìn không trăm mười hai"), ("2008", "hai nghìn không trăm lẻ tám"),
    ("150", "một trăm năm mươi"), ("100", "một trăm"), ("4", "bốn"),
    ("bachkhoatrithuc.com", "bách khoa tri thức chấm com"), ("–", ","), (":", ","),
]

def tts_text(s):
    for a, b in SAY:
        s = s.replace(a, b)
    return s

# ---------- REEL (9:16) ----------
REEL_TITLE = "Ngọn núi cao nhất\nHệ Mặt Trời"
REEL = [
    ("oly1", "Ngọn núi cao nhất Hệ Mặt Trời không nằm trên Trái Đất."),
    ("oly1", "Nó ở trên Sao Hỏa, và có tên là Olympus Mons."),
    ("oly2", "Ngọn núi lửa này cao khoảng 22 km, gấp hai lần rưỡi đỉnh Everest."),
    ("oly3", "Chân núi rộng khoảng 600 km, diện tích gần bằng cả lãnh thổ Việt Nam."),
    ("oly2", "Đứng trên đỉnh, bạn sẽ không nhìn thấy chân núi, vì sườn núi khuất sau đường chân trời."),
    ("mars1", "Vì sao nó to đến vậy? Sao Hỏa không có các mảng kiến tạo trôi dạt, nên dung nham cứ phun lên đúng một chỗ suốt hàng trăm triệu năm."),
    ("mars1", "Trọng lực ở đó lại chỉ bằng 38% Trái Đất, giúp ngọn núi khổng lồ đứng vững."),
    ("END", "Theo dõi Bách Khoa Tri Thức để biết thêm điều thú vị mỗi ngày!"),
]

# ---------- LONG VIDEO (16:9) ----------
LONG_TITLE = "Sao Hỏa\nBa bí ẩn của hành tinh đỏ"
# ("CH", title) = chapter card; (img, sentence)
LONG = [
    ("INTRO", "Xin chào, đây là Bách Khoa Tri Thức. Hôm nay, chúng ta cùng du hành tới Sao Hỏa, hành tinh đỏ, để khám phá ba bí ẩn lớn của nó."),
    ("mars1", "Ngay cả bằng mắt thường, Sao Hỏa đã hiện lên như một chấm màu cam đỏ trên bầu trời đêm."),
    ("mars1", "Người La Mã đặt tên nó theo thần chiến tranh Mars, còn người phương Đông gọi là Hỏa tinh, ngôi sao lửa."),
    ("mars2", "Màu đỏ ấy đến từ lớp bụi chứa nhiều oxit sắt, giống như vết gỉ sét trên một thanh sắt cũ."),
    ("CH", "Phần 1\nSao Hỏa từng có nước?"),
    ("pano", "Ngày nay, Sao Hỏa là một hoang mạc lạnh giá. Áp suất khí quyển chưa bằng 1% Trái Đất."),
    ("pano", "Nước lỏng gần như không thể tồn tại lâu trên bề mặt. Nhưng hàng tỷ năm trước, bức tranh có thể rất khác."),
    ("map", "Ảnh chụp từ quỹ đạo cho thấy những thung lũng uốn khúc, những châu thổ hình quạt và những lòng hồ đã khô cạn."),
    ("jezero", "Miệng hố Jezero, nơi tàu Perseverance của NASA hạ cánh năm 2021, được cho là từng là một hồ nước có sông đổ vào."),
    ("jezero", "Từ năm 2012, tàu Curiosity cũng tìm thấy đá trầm tích nhiều lớp ở miệng hố Gale, loại đá thường hình thành dưới đáy hồ."),
    ("map", "Các tàu tự hành còn phát hiện khoáng sét và muối, những chất thường hình thành khi có nước."),
    ("map", "Tàu Opportunity từng tìm thấy những viên khoáng nhỏ hình cầu, được đặt biệt danh là quả việt quất."),
    ("mars2", "Vậy nước hôm nay ở đâu? Một lượng lớn vẫn còn, nhưng ở dạng băng, trong các chỏm cực và dưới lớp đất."),
    ("mars2", "Năm 2008, tàu Phoenix đã đào đất và nhìn thấy băng nước ngay dưới bề mặt."),
    ("mars1", "Sao Hỏa mất nước vì nó nhỏ, lõi nguội nhanh và mất từ trường từ sớm. Không có tấm khiên này, gió Mặt Trời dần thổi bay khí quyển."),
    ("mars1", "Câu hỏi lớn nhất vẫn còn bỏ ngỏ: khi Sao Hỏa còn ẩm ướt, đã từng có sự sống ở đó hay chưa?"),
    ("CH", "Phần 2\nNgọn núi cao nhất Hệ Mặt Trời"),
    ("oly1", "Nếu có một cuộc thi tìm ngọn núi cao nhất Hệ Mặt Trời, nhà vô địch gần như chắc chắn là Olympus Mons trên Sao Hỏa."),
    ("oly1", "Ngọn núi lửa này cao khoảng 22 km, tức là gấp khoảng hai lần rưỡi đỉnh Everest."),
    ("oly3", "Chân núi rộng khoảng 600 km, diện tích gần bằng cả lãnh thổ Việt Nam."),
    ("oly3", "Sườn núi rất thoải, nên người đi bộ lên đỉnh sẽ thấy như đang đi trên một con dốc dài vô tận."),
    ("oly2", "Trên đỉnh là một miệng núi lửa khổng lồ, gồm sáu miệng sụt chồng lên nhau, sâu hơn 3 km."),
    ("oly2", "Vì núi quá rộng, người đứng trên đỉnh sẽ không nhìn thấy chân núi. Sườn núi kéo dài khuất sau đường chân trời."),
    ("oly1", "Vì sao Sao Hỏa có núi lửa khổng lồ như vậy? Thứ nhất, vỏ Sao Hỏa không trôi dạt như Trái Đất."),
    ("oly1", "Vì thế dung nham cứ phun lên đúng một chỗ suốt hàng trăm triệu năm, chồng lớp này lên lớp khác."),
    ("oly3", "Thứ hai, trọng lực trên Sao Hỏa chỉ bằng 38% Trái Đất, giúp ngọn núi đứng vững ở độ cao khó tin."),
    ("oly2", "Mãi tới năm 1971, khi tàu Mariner 9 chờ một cơn bão bụi lắng xuống, các nhà khoa học mới thấy rõ đỉnh núi nhô lên và nhận ra đây là một núi lửa."),
    ("CH", "Phần 3\nHai mặt trăng \"củ khoai tây\""),
    ("phobos", "Trái Đất có một Mặt Trăng lớn tròn trịa. Còn Sao Hỏa có hai mặt trăng nhỏ xíu, méo mó, tên là Phobos và Deimos."),
    ("moons", "Năm 1877, nhà thiên văn Mỹ Asaph Hall suýt bỏ cuộc khi tìm kiếm chúng. Vợ ông, bà Angeline, đã khuyến khích ông tiếp tục."),
    ("moons", "Chỉ vài đêm sau, ông phát hiện cả hai mặt trăng. Tên của chúng có nghĩa là Sợ hãi và Kinh hoàng, hai người con của thần chiến tranh Ares."),
    ("phobos", "Phobos chỉ dài khoảng 27 km và bay rất gần Sao Hỏa, cách bề mặt khoảng 6.000 km."),
    ("phobos", "Nó quay hết một vòng chỉ trong 7 giờ 39 phút, nên nhìn từ Sao Hỏa, Phobos mọc ở phía tây và lặn ở phía đông."),
    ("phobos", "Phobos đang tiến dần về phía Sao Hỏa. Trong 30 đến 50 triệu năm nữa, nó có thể bị xé nát thành một vành đai, hoặc lao xuống bề mặt."),
    ("moons", "Deimos còn nhỏ hơn, chỉ khoảng 15 km, và ở xa hơn nhiều. Từ Sao Hỏa, nó trông giống một ngôi sao sáng."),
    ("moons", "Nguồn gốc của hai mặt trăng vẫn là bí ẩn. Có thể chúng là tiểu hành tinh bị bắt giữ, hoặc là mảnh vỡ sau một vụ va chạm lớn."),
    ("phobos", "Cơ quan vũ trụ Nhật Bản đang chuẩn bị sứ mệnh MMX để lấy mẫu đất đá trên Phobos và mang về Trái Đất."),
    ("OUTRO", "Cảm ơn bạn đã xem. Hãy đăng ký kênh và ghé bachkhoatrithuc.com để đọc thêm mỗi ngày nhé!"),
]
