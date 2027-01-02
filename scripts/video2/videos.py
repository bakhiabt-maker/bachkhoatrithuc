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


# ===================== SHORTS 8–14/1/2027 =====================
short("s0108a", "2027-01-08", "07:00", "vi-sao-an-kem-nhanh-lai-bi-buot-oc", "Ăn kem nhanh\nsao lại buốt óc?", [
 ("a1", "Đang ăn kem ngon lành, bỗng một cơn đau nhói xuyên lên trán. Đó là buốt óc. Vì sao lại như vậy?"),
 ("a2", "Khi đồ rất lạnh chạm vào vòm miệng, các mạch máu ở đó co lại thật nhanh, rồi đột ngột giãn ra để đưa máu ấm tới."),
 ("a1", "Sự thay đổi đột ngột ấy kích thích các thụ thể đau quanh mạch máu."),
 ("a2", "Tín hiệu đau đi theo dây thần kinh sinh ba, dây thần kinh phụ trách cả vùng trán. Não hiểu nhầm, tưởng cơn đau ở trán."),
 ("a1", "Tin vui là buốt óc chỉ kéo dài vài giây và hoàn toàn vô hại."),
 ("a2", "Muốn hết nhanh, hãy áp lưỡi lên vòm miệng để sưởi ấm, hoặc uống một ngụm nước ấm. Và lần sau, ăn chậm lại nhé."),
], "Vì sao ăn kem nhanh lại bị buốt óc? 🍦 #shorts")
short("s0108b", "2027-01-08", "11:30", "vi-sao-ran-phai-lot-da", "Vì sao rắn\nphải lột da?", [
 ("a2", "Bạn từng thấy một chiếc áo rắn trong suốt, còn nguyên cả hình vảy? Đó là lớp da rắn vừa lột bỏ."),
 ("a1", "Lớp da ngoài của rắn làm từ ke ra tin, chất giống móng tay người. Nó cứng và bền, nhưng không lớn lên theo cơ thể."),
 ("a1", "Khi rắn lớn, lớp da cũ trở nên chật, lại bị trầy xước và có thể mang ký sinh trùng. Thế là phải thay áo mới."),
 ("a2", "Trước khi lột, mắt rắn chuyển màu đục xanh. Lúc này nó nhìn kém, cáu kỉnh và tìm chỗ trốn."),
 ("a1", "Rồi rắn cọ mõm vào đá cho rách da quanh miệng, và trườn ra, lộn ngược lớp da cũ như ta lột chiếc tất."),
 ("a2", "Rắn non có thể lột da vài tuần một lần. Còn con người cũng thay da, mỗi ngày rụng hàng chục nghìn tế bào da chết."),
], "Vì sao rắn phải lột da? 🐍 #shorts")
short("s0109a", "2027-01-09", "07:00", "vi-sao-giong-noi-cua-minh-khi-ghi-am-nghe-rat-la", "Giọng mình\nkhi ghi âm lạ vậy?", [
 ("a1", "Nghe lại giọng mình trong đoạn ghi âm, bạn có giật mình: Giọng mình đâu có như thế?"),
 ("a2", "Khi bạn nói, âm thanh đến tai bạn theo hai đường: qua không khí, và qua xương sọ."),
 ("a1", "Âm thanh truyền qua xương làm nổi bật các âm trầm, nên giọng trong đầu bạn nghe trầm và ấm hơn thực tế."),
 ("a2", "Micro chỉ thu được phần âm thanh qua không khí. Mất phần trầm từ xương, giọng nghe cao và mỏng hơn."),
 ("a1", "Sự thật là: giọng trong bản ghi âm mới chính là giọng mà mọi người vẫn nghe bạn nói hằng ngày."),
 ("a2", "Thử bịt hai tai rồi nói, bạn sẽ nghe giọng mình trầm hẳn đi, vì lúc này âm truyền qua xương chiếm ưu thế."),
], "Vì sao giọng mình khi ghi âm nghe rất lạ? 🎙️ #shorts")
short("s0109b", "2027-01-09", "11:30", "chuon-chuon-tho-san-gioi-nhat-the-gioi-dong-vat-ti-le-bat-moi-toi-95", "Thợ săn giỏi nhất\nlà chuồn chuồn?", [
 ("a1", "Sư tử săn thành công khoảng một phần tư số lần. Còn chuồn chuồn bắt trúng mồi tới 95%."),
 ("a1", "Bí quyết đầu tiên là đôi mắt kép khổng lồ, mỗi mắt có tới khoảng 30 nghìn mắt con, nhìn được gần như khắp bốn phía."),
 ("a2", "Mỗi cánh của chuồn chuồn có cơ riêng, nên nó bay lượn đứng yên, bay lùi, bay ngang và đổi hướng cực gấp."),
 ("a1", "Chuồn chuồn không đuổi theo con mồi, mà tính trước nơi con mồi sắp tới rồi bay tới chặn đầu."),
 ("a2", "Đôi chân có gai khép lại như chiếc giỏ, tóm gọn muỗi ngay giữa không trung."),
 ("a1", "Một con chuồn chuồn có thể ăn hàng chục đến hàng trăm con muỗi mỗi ngày. Đúng là đồng minh của con người."),
], "Thợ săn giỏi nhất thế giới là... chuồn chuồn? 🎯 #shorts")
short("s0110a", "2027-01-10", "07:00", "vi-sao-lop-xe-lai-co-mau-den", "Vì sao lốp xe\nluôn màu đen?", [
 ("a1", "Xe cộ có đủ màu sắc, nhưng lốp xe thì gần như luôn màu đen. Trong khi cao su tự nhiên lại có màu vàng ngà."),
 ("a2", "Thực ra, những chiếc lốp đầu thế kỷ 20 có màu trắng hoặc kem. Chúng rất nhanh mòn, chỉ đi được vài nghìn cây số."),
 ("a1", "Rồi người ta phát hiện: trộn muội than, một loại bột các bon cực mịn, vào cao su mang lại hiệu quả kinh ngạc."),
 ("a2", "Muội than làm lốp bền hơn nhiều lần, chống tia cực tím, và giúp tản nhiệt khi xe chạy."),
 ("a1", "Một chiếc lốp có thể chứa khoảng 25 đến 30% muội than. Vì thế lốp xe mới đen như vậy."),
 ("a2", "Lốp màu vẫn có, nhưng hiếm, đắt hơn và thường kém bền hơn lốp đen."),
], "Vì sao lốp xe luôn có màu đen? 🛞 #shorts")
short("s0110b", "2027-01-10", "11:30", "vi-sao-huou-cao-co-co-cai-co-dai", "Cổ hươu cao cổ\ndài để làm gì?", [
 ("a1", "Hươu cao cổ là động vật cao nhất trên cạn, riêng cái cổ đã dài khoảng 2 mét."),
 ("a2", "Cổ dài giúp chúng với tới lá keo trên cao, nơi các loài ăn cỏ khác không với tới, nhất là mùa khô."),
 ("a1", "Cổ còn là vũ khí. Hươu đực vung cổ như cây búa, quật đầu vào đối thủ để giành bạn tình."),
 ("a2", "Bất ngờ là cổ hươu cao cổ cũng chỉ có 7 đốt sống, bằng con người. Chỉ là mỗi đốt dài tới khoảng 25 phân."),
 ("a1", "Để bơm máu lên não cao gần 2 mét, tim hươu cao cổ tạo ra huyết áp gấp khoảng đôi người."),
 ("a2", "Da chân chúng căng chặt như tất y khoa, giữ cho máu không ứ đọng ở chân."),
], "Cổ hươu cao cổ dài để làm gì? 🦒 #shorts")
short("s0111a", "2027-01-11", "07:00", "vi-sao-bung-keu-oc-oc-khi-doi", "Vì sao bụng\nkêu ọc ọc?", [
 ("a1", "Phòng họp đang yên lặng, bụng bạn bỗng kêu ọc ọc thật to. Âm thanh ấy từ đâu ra?"),
 ("a2", "Ống tiêu hóa luôn co bóp nhịp nhàng để đẩy thức ăn, dịch và khí đi tới. Khí và nước bị ép qua ruột tạo ra tiếng ùng ục."),
 ("a1", "Thật ra bụng ta kêu gần như suốt ngày. Chỉ là khi no, thức ăn làm giảm âm nên ta không để ý."),
 ("a2", "Khi bụng rỗng khoảng một, hai giờ sau bữa ăn, ruột bắt đầu những đợt co bóp mạnh để quét dọn thức ăn thừa."),
 ("a1", "Lúc này trong ruột chủ yếu là khí, nên tiếng kêu vang to như gõ vào thùng rỗng."),
 ("a2", "Dạ dày còn tiết ra hóc môn gờ re lin báo đói. Vì vậy cảm giác đói và tiếng sôi bụng thường đi cùng nhau."),
], "Vì sao bụng kêu ọc ọc khi đói? 😳 #shorts")
short("s0111b", "2027-01-11", "11:30", "gau-trang-bac-cuc-khong-he-trang-long-trong-suot-da-den-va-bo-ao-chong-bam-bang", "Gấu trắng\nkhông hề trắng!", [
 ("a1", "Gấu Bắc Cực trông trắng muốt. Nhưng sự thật là lông của chúng không hề trắng."),
 ("a2", "Mỗi sợi lông dài, rỗng ruột và trong suốt, không có chút sắc tố nào. Còn lớp da bên dưới lại màu đen."),
 ("a1", "Ánh sáng chiếu vào bị tán xạ qua lại trong sợi lông, mọi màu trộn lẫn, và mắt ta thấy màu trắng. Tuyết cũng trắng theo cách ấy."),
 ("a2", "Vì vậy lông gấu đổi màu theo ánh sáng: trắng tinh giữa trưa, ánh vàng cam lúc hoàng hôn."),
 ("a3", "Có lần ở vườn thú, gấu trắng còn chuyển sang màu xanh lá, vì tảo chui vào sống trong lõi lông rỗng."),
 ("a1", "Thứ thật sự giữ ấm cho gấu là lớp mỡ dày tới khoảng 10 phân dưới da."),
], "Gấu Bắc Cực không hề trắng! 🐻‍❄️ #shorts")
short("s0112a", "2027-01-12", "07:00", "vi-sao-nghe-tieng-mua-roi-lai-de-ngu-den-vay", "Vì sao tiếng mưa\ndễ ngủ đến vậy?", [
 ("a1", "Những đêm mưa rả rích, giấc ngủ đến nhanh và sâu hơn. Vì sao vậy?"),
 ("a2", "Tiếng mưa đều gần giống tiếng ồn hồng: âm trầm, êm, năng lượng giảm dần ở các tần số cao."),
 ("a1", "Điều đánh thức ta thường không phải độ ồn, mà là tiếng động đột ngột như còi xe, chó sủa."),
 ("a2", "Tiếng mưa tạo ra một tấm màn âm thanh đều đặn, khiến những tiếng động bất chợt khó lọt vào hơn."),
 ("a1", "Âm thanh đều, dễ đoán, không mang thông tin gì, nên não hiểu đó là tín hiệu an toàn và thả lỏng."),
 ("a2", "Nhưng mưa giông sấm sét thì khác. Chỉ mưa nhẹ, đều mới là liều thuốc ngủ tự nhiên."),
], "Vì sao nghe tiếng mưa lại dễ ngủ đến vậy? 🌧️ #shorts")
short("s0112b", "2027-01-12", "11:30", "chuot-chui-trui-long-loai-vat-gan-nhu-khong-biet-gia", "Con vật xấu nhất\nmà gần như không già!", [
 ("a2", "Da hồng nhăn nheo, gần như không lông, răng cửa chìa ra. Đây là chuột chũi trụi lông."),
 ("a1", "Chuột nhà chỉ sống hai, ba năm. Nhưng chuột chũi trụi lông cùng cỡ lại sống được hơn 30 năm."),
 ("a2", "Lạ hơn nữa, nguy cơ chết của chúng gần như không tăng theo tuổi. Con 25 tuổi cũng khỏe gần như con 2 tuổi."),
 ("a1", "Các nhà khoa học hiếm khi thấy chúng bị ung thư."),
 ("a2", "Chúng còn sống sót được tới 18 phút không có ô xi, và không biết đau khi bị ớt hay axit chạm vào."),
 ("a1", "Vì vậy, loài vật xấu xí này là siêu sao trong nghiên cứu về lão hóa."),
], "Con vật xấu xí gần như không biết già 🐭 #shorts")
short("s0113a", "2027-01-13", "07:00", "vi-sao-dap-ruoi-kho-den-vay", "Vì sao đập ruồi\nkhó thế?", [
 ("a1", "Bạn rón rén, vung tay thật nhanh, nhưng con ruồi đã bay mất. Không phải bạn chậm, mà ruồi quá siêu."),
 ("a2", "Mắt người xử lý khoảng 60 hình mỗi giây. Ruồi nhà xử lý khoảng 250 hình mỗi giây."),
 ("a1", "Với ruồi, bàn tay bạn lao tới như đang chiếu chậm trong phim."),
 ("a2", "Đôi mắt kép gồm hàng nghìn mắt nhỏ giúp ruồi nhìn gần như 360 độ, thấy cả phía sau lưng."),
 ("a1", "Chỉ trong khoảng một phần mười giây, ruồi đã tính được hướng nguy hiểm và nhảy bật theo hướng ngược lại."),
 ("a2", "Mẹo của nhà khoa học: đừng đập vào chỗ ruồi đang đậu, mà hãy nhắm vào phía trước nó một chút, nơi nó sắp bật nhảy tới."),
], "Vì sao đập ruồi lại khó đến vậy? 🪰 #shorts")
short("s0113b", "2027-01-13", "11:30", "ha-ma-do-mo-hoi-mau-kem-chong-nang-tu-nhien-cua-ga-khong-lo-khong-biet-boi", "Hà mã đổ\nmồ hôi máu?", [
 ("a1", "Dưới nắng, da hà mã phủ một lớp chất lỏng đỏ như máu. Nhưng đó không phải máu."),
 ("a2", "Chất lỏng ấy lúc mới tiết ra trong suốt, vài phút sau chuyển đỏ, rồi thành nâu khi khô."),
 ("a1", "Nó chứa hai sắc tố đỏ và cam vừa hấp thụ tia cực tím như kem chống nắng, vừa kìm hãm vi khuẩn."),
 ("a3", "Lạ hơn, hà mã sống dưới nước nhưng không biết bơi. Chúng đi và nhún nhảy trên đáy sông."),
 ("a3", "Mắt, tai và mũi nằm trên đỉnh đầu, nên chúng ngâm gần hết người mà vẫn quan sát được."),
 ("a2", "Trên cạn, gã nặng hơn một tấn rưỡi này chạy được khoảng 30 km một giờ, nhanh hơn phần lớn chúng ta."),
], "Hà mã đổ mồ hôi máu? 🦛 #shorts")
short("s0114a", "2027-01-14", "07:00", "vi-sao-con-tau-bang-thep-nang-hang-nghin-tan-van-noi", "Tàu thép\nnghìn tấn sao vẫn nổi?", [
 ("a1", "Thả chiếc đinh sắt xuống nước, nó chìm ngay. Vậy sao con tàu thép nặng hàng nghìn tấn vẫn nổi?"),
 ("a2", "Câu trả lời là nguyên lý Ác si mét: vật trong nước được đẩy lên bằng trọng lượng phần nước nó chiếm chỗ."),
 ("a1", "Chiếc đinh đặc và nhỏ, chỉ chiếm chỗ rất ít nước, nên nó chìm."),
 ("a2", "Thân tàu là một chiếc vỏ rỗng khổng lồ chứa đầy không khí, chiếm chỗ một lượng nước cực lớn."),
 ("a1", "Tính trung bình cả thép lẫn không khí, con tàu nhẹ hơn nước. Thử vo tròn lá nhôm thì chìm, gấp thành thuyền lại nổi."),
 ("a2", "Nếu thân tàu thủng, nước tràn vào thế chỗ không khí và tàu chìm. Vì thế tàu được chia thành nhiều khoang kín."),
], "Tàu thép nặng hàng nghìn tấn sao vẫn nổi? 🚢 #shorts")
short("s0114b", "2027-01-14", "11:30", "axolotl-loai-ky-giong-mai-khong-lon-co-the-moc-lai-chan-tim-va-ca-mot-phan-nao", "Con vật mọc lại\nđược cả tim!", [
 ("a1", "Khuôn mặt như đang cười, bộ mang hồng xòe như vương miện. Đây là ắc xô lốt, một loài kỳ giông ở Mê hi cô."),
 ("a2", "Nó giữ hình dạng ấu trùng suốt đời: vẫn có mang, vẫn sống dưới nước, như một đứa trẻ mãi không lớn."),
 ("a1", "Nhưng siêu năng lực thật sự là tái sinh. Mất một chân, vài tuần sau chân mới mọc lại đủ xương, cơ và dây thần kinh."),
 ("a2", "Nó còn mọc lại được đuôi, tủy sống, một phần tim, một phần mắt, thậm chí một phần não, mà không để lại sẹo."),
 ("a3", "Bí quyết là các tế bào ở vết thương quay ngược về trạng thái giống tế bào phôi, rồi xây lại đúng phần đã mất."),
 ("a1", "Đáng buồn là ngoài tự nhiên, loài vật kỳ diệu này đang cực kỳ nguy cấp."),
], "Con vật mọc lại được cả tim và não! 🦎 #shorts")

# ===================== LONG 8–14/1/2027 =====================
long("l0108", "2027-01-08", "17:00", ["vet-do-lon-tren-sao-moc-con-bao-to-hon-trai-dat-da-thoi-hang-tram-nam", "vanh-dai-cua-sao-tho-lam-tu-gi", "vi-sao-sao-diem-vuong-khong-con-la-hanh-tinh"],
 "Hệ Mặt Trời\nBa bí ẩn khổng lồ",
 "Hôm nay, chúng ta bay ra vùng xa của Hệ Mặt Trời: một cơn bão to hơn Trái Đất, chiếc vành đai làm bằng băng, và hành tinh bị gạch tên.", [
 ("Phần 1\nCơn bão to hơn Trái Đất", [
  ("a1", "Trên những dải mây vàng nâu của Sao Mộc có một đốm đỏ cam hình bầu dục. Đó là Vết Đỏ Lớn, cơn bão lớn nhất Hệ Mặt Trời."),
  ("a3", "Cơn bão này đã được quan sát liên tục từ năm 1830, tức gần 200 năm."),
  ("a1", "Bão trên Trái Đất yếu đi khi vào đất liền. Nhưng Sao Mộc không có mặt đất, nên cơn bão cứ thế trôi giữa biển khí."),
  ("a2", "Năm 2017, tàu Giu nô đo được nó rộng khoảng 16 nghìn cây số, vẫn lớn hơn cả Trái Đất. Gió ở rìa bão vượt 400 km một giờ."),
  ("a3", "Điều lạ là cơn bão đang co nhỏ lại dần. Cuối thế kỷ 19, nó từng đủ chứa ba Trái Đất xếp hàng.")]),
 ("Phần 2\nVành đai băng của Sao Thổ", [
  ("b1", "Vành đai Sao Thổ trải rộng khoảng 280 nghìn cây số. Vậy mà nhiều chỗ chỉ dày khoảng 10 mét."),
  ("b2", "Vành đai không phải tấm đặc, mà là vô số mảnh băng và đá bay quanh hành tinh, từ hạt bụi tới tảng to như ngôi nhà."),
  ("b3", "Hơn 90% là băng nước. Băng phản chiếu ánh Mặt Trời rất tốt, nên vành đai sáng lấp lánh."),
  ("b1", "Tàu Ca xi ni phát hiện vật chất vành đai đang mưa dần xuống Sao Thổ."),
  ("b2", "Nếu cứ thế, vành đai có thể biến mất sau vài trăm triệu năm. Chúng ta thật may mắn được ngắm nó lúc này.")]),
 ("Phần 3\nHành tinh bị gạch tên", [
  ("c1", "Nhiều thế hệ học sinh từng học thuộc chín hành tinh. Nhưng từ năm 2006, con số chỉ còn tám."),
  ("c2", "Người ta tìm thấy ngày càng nhiều thiên thể băng giá ngoài Sao Hải Vương, có cái còn nặng hơn Sao Diêm Vương."),
  ("c1", "Theo định nghĩa mới, hành tinh phải quay quanh Mặt Trời, đủ lớn để có dạng cầu, và phải dọn sạch quỹ đạo của mình."),
  ("c3", "Sao Diêm Vương trượt tiêu chí thứ ba, vì chia sẻ quỹ đạo với vô số thiên thể khác. Nó thành hành tinh lùn."),
  ("c2", "Năm 2015, tàu Niu Hô ri dần chụp được trên Sao Diêm Vương một đồng bằng băng khổng lồ hình trái tim.")]),
 ], "Vết Đỏ Lớn, vành đai Sao Thổ và Sao Diêm Vương | Bách Khoa Tri Thức",
 "Cơn bão nào to hơn cả Trái Đất? Vành đai Sao Thổ làm từ gì? Vì sao Sao Diêm Vương bị gạch khỏi danh sách hành tinh? Cùng khám phá ba bí ẩn khổng lồ của Hệ Mặt Trời.")

long("l0109", "2027-01-09", "17:00", ["bi-ong-dot-can-lam-gi-khi-nao-phai-di-vien-ngay", "bi-ran-can-so-cuu-dung-cach-va-nhung-sai-lam-chet-nguoi", "dam-dinh-bi-thuong-co-can-tiem-phong-uon-van"],
 "Sơ cứu đúng cách\nOng, rắn và đinh",
 "Hôm nay, chúng ta học ba bài sơ cứu có thể cứu mạng người: khi bị ong đốt, khi bị rắn cắn, và khi dẫm phải đinh.", [
 ("Phần 1\nKhi bị ong đốt", [
  ("a1", "Ở Việt Nam, mỗi năm đều có những ca tử vong do ong vò vẽ, ong bắp cày đốt."),
  ("a2", "Ong mật chỉ đốt được một lần, ngòi ở lại trong da. Hãy gạt ngòi ra bằng mép thẻ cứng, đừng bóp bằng nhíp."),
  ("a1", "Rửa vết đốt bằng xà phòng và nước sạch, rồi chườm lạnh khoảng 10 đến 15 phút. Không đắp lá, đắp vôi hay bôi dầu nóng."),
  ("a3", "Phải tới viện ngay nếu bị ong vò vẽ đốt, bị đốt nhiều nốt, hoặc bị đốt ở đầu, mặt, cổ."),
  ("a2", "Khó thở, sưng môi, nổi mề đay toàn thân là dấu hiệu sốc phản vệ, có thể xảy ra chỉ trong vài phút. Gọi ngay 115.")]),
 ("Phần 2\nKhi bị rắn cắn", [
  ("b1", "Theo Tổ chức Y tế Thế giới, mỗi năm có khoảng 5 triệu người bị rắn cắn trên toàn cầu."),
  ("b3", "Việc đầu tiên: giữ bình tĩnh, đưa người bị cắn ra xa con rắn, và để họ nằm yên. Cử động nhiều làm nọc lan nhanh hơn."),
  ("b2", "Tháo nhẫn, vòng, đồng hồ, rồi bất động chi bị cắn như khi gãy xương. Với rắn hổ, có thể băng ép vừa chặt bằng băng thun."),
  ("b1", "Tuyệt đối không rạch vết cắn, không hút nọc bằng miệng, và không ga rô thật chặt."),
  ("b3", "Đưa ngay tới nơi có huyết thanh kháng nọc rắn. Cạp nia cắn thường ít đau, nhưng vài giờ sau có thể gây liệt.")]),
 ("Phần 3\nDẫm phải đinh", [
  ("c1", "Nhiều người nghĩ uốn ván là do đinh gỉ. Thật ra thủ phạm là vi khuẩn sống trong đất, bụi và phân động vật."),
  ("c2", "Vi khuẩn phát triển mạnh trong vết thương sâu, hẹp, thiếu ô xi, như khi bị đinh hay gai đâm."),
  ("c3", "Dấu hiệu sớm là cứng hàm, khó há miệng. Sau đó là co cứng cơ và co giật rất đau."),
  ("c1", "Khi bị thương, hãy rửa vết thương dưới vòi nước với xà phòng vài phút, sát trùng và băng sạch."),
  ("c2", "Rồi tới cơ sở y tế. Nếu mũi uốn ván gần nhất đã quá 5 năm với vết thương bẩn, bạn cần tiêm nhắc lại.")]),
 ], "Sơ cứu khi bị ong đốt, rắn cắn, dẫm đinh | Bách Khoa Tri Thức",
 "Bị ong đốt khi nào phải đi viện ngay? Sơ cứu rắn cắn thế nào cho đúng? Dẫm phải đinh có cần tiêm uốn ván? Ba bài sơ cứu có thể cứu mạng người. Thông tin chỉ mang tính tham khảo, khi nguy hiểm hãy gọi 115.")

long("l0110", "2027-01-10", "17:00", ["thu-vien-alexandria-thuc-su-bi-pha-huy-nhu-the-nao", "de-che-la-ma-da-sup-do-nhu-the-nao", "nam-1453-constantinople-that-thu-va-su-ket-thuc-cua-de-quoc-byzantine"],
 "Lịch sử\nKhi đế chế sụp đổ",
 "Hôm nay, chúng ta trở về thế giới cổ đại để xem những biểu tượng vĩ đại nhất đã mất đi như thế nào: một thư viện, một đế chế, và một thành phố bất khả xâm phạm.", [
 ("Phần 1\nThư viện Alexandria", [
  ("a3", "Thư viện A lếch xan đri a ở Ai Cập là biểu tượng tri thức của thế giới cổ đại."),
  ("a1", "Các vua Ai Cập muốn gom mọi cuốn sách trên đời. Tương truyền, sách trên mọi con tàu cập cảng đều bị mang đi chép lại."),
  ("a2", "Nhiều học giả lừng danh từng làm việc ở đây, như Ơ ra tô xten, người tính ra chu vi Trái Đất."),
  ("a1", "Người ta hay kể thư viện bị thiêu rụi trong một ngày. Nhưng sự thật là nó lụi tàn dần qua nhiều thế kỷ."),
  ("a3", "Chiến tranh, mất sự bảo trợ và những cuộn giấy cói mục nát dần đã giết chết thư viện, chứ không phải một ngọn lửa duy nhất.")]),
 ("Phần 2\nĐế chế La Mã sụp đổ", [
  ("b1", "Ở thời cực thịnh, đế chế La Mã trải dài từ nước Anh tới Ai Cập, với khoảng 50 đến 70 triệu dân."),
  ("b2", "Trong khoảng 50 năm của thế kỷ 3, La Mã có hơn 20 hoàng đế, phần lớn bị ám sát hoặc chết trong nội chiến."),
  ("b3", "Thuế nặng, tiền mất giá vì bị giảm lượng bạc, thương mại suy yếu. Đế chế quá rộng để cai quản."),
  ("b1", "Năm 395, đế chế chia làm hai: Tây La Mã và Đông La Mã. Các tộc người Giéc manh liên tục tràn vào từ phía bắc."),
  ("b2", "Năm 476, vị hoàng đế cuối cùng của Tây La Mã, khi ấy mới khoảng 16 tuổi, bị phế truất.")]),
 ("Phần 3\nConstantinople thất thủ", [
  ("c2", "Nửa phía đông của La Mã còn sống thêm gần một nghìn năm nữa, với kinh đô Công xtăng ti nốp, nay là I xtan bun."),
  ("c3", "Thành được bảo vệ bởi hệ thống tường kép và hào nước, từng đẩy lùi rất nhiều cuộc vây hãm."),
  ("c1", "Năm 1453, vua Ốt tô man Mê mét Đệ nhị, mới khoảng 21 tuổi, đem quân đông gấp mười lần tới vây thành."),
  ("c2", "Ông cho đúc những khẩu đại bác khổng lồ, và còn kéo cả chiến thuyền vượt đồi trên những thanh gỗ bôi mỡ."),
  ("c3", "Sau khoảng 53 ngày vây hãm, thành thất thủ. Đế quốc Bi dăng tin chấm dứt sau hơn một nghìn năm.")]),
 ], "Thư viện Alexandria, La Mã và Constantinople: khi đế chế sụp đổ | Bách Khoa Tri Thức",
 "Thư viện Alexandria thực sự bị phá hủy thế nào? Vì sao đế chế La Mã hùng mạnh lại sụp đổ? Constantinople thất thủ năm 1453 ra sao? Cùng nhìn lại những biểu tượng vĩ đại đã mất.")

long("l0111", "2027-01-11", "17:00", ["thac-niagara-dong-thac-di-lui-va-tung-bi-tat-nuoc", "ho-baikal-ho-nuoc-ngot-sau-nhat-va-co-nhat-the-gioi", "salar-de-uyuni-canh-dong-muoi-lon-nhat-the-gioi-bien-thanh-tam-guong-soi-troi"],
 "Kỳ quan nước\nThác, hồ và tấm gương trời",
 "Hôm nay, chúng ta đi thăm ba kỳ quan của nước: một ngọn thác biết đi lùi, hồ nước ngọt sâu nhất thế giới, và cánh đồng muối biến thành tấm gương soi trời.", [
 ("Phần 1\nNgọn thác đi lùi", [
  ("a2", "Thác Nia ga ra nằm trên biên giới Mỹ và Ca na đa, gồm ba ngọn thác, lớn nhất là thác Móng ngựa cao khoảng 57 mét."),
  ("a3", "Mùa du lịch, khoảng 2.800 mét khối nước đổ qua thác mỗi giây."),
  ("a1", "Lớp đá cứng ở trên, đá mềm ở dưới. Nước khoét đá mềm thành hốc, lớp đá cứng mất chỗ dựa và sụp xuống."),
  ("a2", "Vì vậy mép thác lùi dần về thượng nguồn. Từ khi hình thành, thác đã lùi khoảng 11 cây số."),
  ("a3", "Năm 1969, các kỹ sư Mỹ còn đắp đập tạm, tắt hẳn thác American khoảng 5 tháng để khảo sát vách đá.")]),
 ("Phần 2\nHồ Baikal", [
  ("b2", "Ở Xi bia của Nga có hồ Bai can, dài khoảng 636 cây số, nước trong tới mức nhìn thấy đáy ở độ sâu hàng chục mét."),
  ("b1", "Đây là hồ sâu nhất thế giới, khoảng 1.642 mét, và chứa khoảng 20% lượng nước ngọt dạng lỏng trên bề mặt Trái Đất."),
  ("b3", "Hồ đã khoảng 25 đến 30 triệu năm tuổi, cổ nhất thế giới."),
  ("b1", "Bai can nằm trên một vết nứt lục địa đang tách rộng dần, nên có người gọi nó là một đại dương non trẻ."),
  ("b2", "Mùa đông, băng trên hồ dày khoảng một mét, trong như thủy tinh, có cả bọt khí đóng băng thành từng tầng.")]),
 ("Phần 3\nTấm gương soi trời", [
  ("c1", "Ở Bô li vi a, trên độ cao khoảng 3.650 mét, là Xa la đê U du ni, cánh đồng muối lớn nhất thế giới."),
  ("c3", "Nó rộng khoảng 10.500 ki lô mét vuông, chứa khoảng 10 tỉ tấn muối, và độ chênh cao chưa tới một mét."),
  ("c1", "Nơi đây từng là những hồ nước mặn khổng lồ. Khi khí hậu khô dần, nước bốc hơi, để lại lớp muối dày."),
  ("c2", "Vào mùa mưa, một lớp nước mỏng phủ lên mặt muối phẳng lặng, biến cả vùng thành tấm gương khổng lồ."),
  ("c2", "Đứng giữa đó, mây trời in dưới chân, bạn như đang bước đi giữa bầu trời.")]),
 ], "Thác Niagara, hồ Baikal và cánh đồng muối Uyuni | Bách Khoa Tri Thức",
 "Vì sao thác Niagara đi lùi? Hồ Baikal sâu và cổ đến mức nào? Cánh đồng muối Uyuni biến thành tấm gương soi trời ra sao? Cùng khám phá ba kỳ quan của nước.")

long("l0112", "2027-01-12", "17:00", ["bep-tu-nau-nong-noi-ma-mat-bep-khong-nong-do-bi-mat-la-gi", "noi-chien-khong-dau-thuc-chat-hoat-dong-ra-sao", "lo-vi-song-lam-nong-thuc-an-nhu-the-nao"],
 "Bí mật căn bếp\nBếp từ, nồi chiên, vi sóng",
 "Hôm nay, chúng ta mở nắp ba thiết bị quen thuộc trong căn bếp: bếp từ, nồi chiên không dầu và lò vi sóng.", [
 ("Phần 1\nBếp từ", [
  ("a2", "Đặt tay lên bếp từ đang bật mà không có nồi, bạn hầu như không thấy nóng. Vậy mà đặt nồi lên, nước sôi nhanh hơn bếp ga."),
  ("a1", "Dưới mặt kính là cuộn dây đồng. Dòng điện đổi chiều hàng chục nghìn lần mỗi giây tạo ra từ trường biến đổi liên tục."),
  ("a3", "Từ trường ấy sinh ra những dòng điện xoáy ngay trong đáy nồi. Chính đáy nồi tự nóng lên, chứ không phải mặt bếp."),
  ("a2", "Vì thế nồi phải làm từ vật liệu nhiễm từ như gang, thép. Thử bằng nam châm: hút chặt là dùng được."),
  ("a1", "Bếp từ đưa khoảng 85 đến 90% năng lượng vào nồi, trong khi bếp ga chỉ khoảng 40%.")]),
 ("Phần 2\nNồi chiên không dầu", [
  ("b1", "Nồi chiên không dầu thật ra là một lò nướng đối lưu thu nhỏ."),
  ("b2", "Bên trong có thanh nhiệt nóng tới khoảng 200 độ, và một chiếc quạt mạnh thổi khí nóng vù vù quanh thức ăn."),
  ("b1", "Luồng khí nóng thổi bay hơi nước trên bề mặt, làm thức ăn khô và giòn, đồng thời tạo màu vàng nâu thơm phức."),
  ("b2", "Lượng dầu giảm đáng kể, nên ít chất béo hơn chiên ngập dầu."),
  ("b1", "Nhưng đừng nghĩ món gì làm bằng nồi chiên cũng lành mạnh. Đồ chế biến sẵn vẫn là đồ chế biến sẵn.")]),
 ("Phần 3\nLò vi sóng", [
  ("c1", "Lò vi sóng ra đời gần như tình cờ. Năm 1945, một kỹ sư làm việc với ra đa thấy thanh kẹo trong túi bị chảy."),
  ("c2", "Vi sóng là sóng điện từ, làm các phân tử nước trong thức ăn xoay qua lại hàng tỷ lần mỗi giây, sinh ra nhiệt."),
  ("c1", "Vi sóng chỉ xuyên vào thức ăn vài phân, nên có chỗ nóng chỗ nguội. Hãy đảo đều và để thức ăn nghỉ một chút."),
  ("c2", "Không cho kim loại vào lò, vì ở các cạnh sắc có thể phóng tia lửa điện."),
  ("c1", "Và yên tâm: vi sóng chỉ làm nóng, không khiến thức ăn bị nhiễm xạ.")]),
 ], "Bếp từ, nồi chiên không dầu và lò vi sóng hoạt động ra sao? | Bách Khoa Tri Thức",
 "Vì sao bếp từ nấu nóng nồi mà mặt bếp không nóng? Nồi chiên không dầu thực chất là gì? Lò vi sóng làm nóng thức ăn bằng cách nào? Cùng khám phá bí mật căn bếp hiện đại.")

long("l0113", "2027-01-13", "17:00", ["ban-thao-voynich-cuon-sach-600-nam-tuoi-ma-chua-ai-tren-doi-doc-duoc", "tin-hieu-wow-nam-1977-72-giay-khien-nhan-loai-tu-hoi-co-ai-ngoai-do-khong", "duong-ve-nazca-nhung-hinh-khong-lo-tren-sa-mac-peru-chi-nhin-ro-tu-tren-cao"],
 "Chưa có lời giải\nBa bí ẩn kỳ lạ",
 "Hôm nay, chúng ta cùng tìm hiểu ba bí ẩn khiến các nhà khoa học đau đầu: cuốn sách không ai đọc được, tín hiệu lạ từ vũ trụ, và những hình vẽ khổng lồ trên sa mạc.", [
 ("Phần 1\nCuốn sách không ai đọc được", [
  ("a1", "Trong thư viện Đại học Y le ở Mỹ có một cuốn sách dày khoảng 240 trang, chữ viết nắn nót, hình vẽ đầy màu sắc."),
  ("a2", "Chỉ có một vấn đề: không ai trên thế giới đọc được dù chỉ một câu."),
  ("a3", "Cuốn sách mang tên Voi ních, nhà buôn sách đã mua nó năm 1912."),
  ("a1", "Trong sách có hơn một trăm loài cây không giống cây nào có thật, những biểu đồ sao và hình phụ nữ tắm trong bể nước xanh."),
  ("a2", "Kiểm tra bằng các bon 14 cho thấy da thuộc làm sách có từ đầu thế kỷ 15. Đến nay, chưa ai giải được bí mật của nó.")]),
 ("Phần 2\nTín hiệu Wow", [
  ("b1", "Năm 1977, một nhà thiên văn xem bản in từ kính thiên văn vô tuyến và thấy một dãy ký tự lạ. Ông khoanh đỏ và viết: Wow!"),
  ("b2", "Tín hiệu mạnh gấp khoảng 30 lần nhiễu nền, mạnh dần rồi yếu dần đúng 72 giây, như đến từ một điểm giữa các vì sao."),
  ("b1", "Nó nằm sát tần số mà nguyên tử hi đrô phát ra, đúng kênh mà các nhà khoa học đoán người ngoài hành tinh sẽ dùng."),
  ("b3", "Người ta đã hướng kính về chỗ đó rất nhiều lần, nhưng tín hiệu không bao giờ lặp lại."),
  ("b2", "Có giả thuyết cho rằng đó là một hiện tượng tự nhiên hiếm gặp. Nhưng đến nay vẫn chưa ai chắc chắn.")]),
 ("Phần 3\nĐường vẽ Nazca", [
  ("c1", "Trên sa mạc miền nam Pê ru có hàng trăm hình vẽ khổng lồ: một con nhện, một con khỉ, một con chim ruồi dài gần trăm mét."),
  ("c2", "Đứng dưới đất, bạn chỉ thấy những rãnh nông. Chỉ khi nhìn từ trên cao, hình vẽ mới hiện ra rõ ràng."),
  ("c3", "Người Na xca vẽ chúng khoảng hai nghìn năm trước, bằng cách nhặt bỏ lớp đá nâu đỏ để lộ ra lớp đất sáng màu bên dưới."),
  ("c1", "Nơi đây gần như không mưa và ít gió, nên các rãnh nông còn nguyên vẹn suốt hai thiên niên kỷ."),
  ("c2", "Vẽ để làm gì? Có thể cho nghi lễ cầu mưa, làm lối đi nghi lễ, hoặc làm lịch thiên văn. Còn chuyện đường băng của người ngoài hành tinh thì không có bằng chứng.")]),
 ], "Bản thảo Voynich, tín hiệu Wow và đường vẽ Nazca | Bách Khoa Tri Thức",
 "Cuốn sách 600 năm tuổi mà không ai đọc được. Tín hiệu 72 giây từ vũ trụ. Những hình vẽ khổng lồ chỉ nhìn rõ từ trên cao. Cùng tìm hiểu ba bí ẩn chưa có lời giải.")

long("l0114", "2027-01-14", "17:00", ["muc-ong-phun-muc-va-doi-mau-de-tron-ke-thu-nhu-the-nao", "ca-he-song-giua-xuc-tu-co-doc-va-co-the-doi-tu-duc-sang-cai", "tom-tit-cu-dam-nhanh-nhu-dan-va-doi-mat-nhin-duoc-thu-anh-sang-con-nguoi-khong-t"],
 "Đại dương\nBa siêu sao kỳ lạ",
 "Hôm nay, chúng ta lặn xuống biển để gặp ba siêu sao kỳ lạ: mực ống biết làm hình nhân thế mạng, cá hề ngủ giữa nọc độc, và tôm tít đấm nhanh như đạn.", [
 ("Phần 1\nMực ống", [
  ("a1", "Không có vỏ cứng bảo vệ, mực ống sống sót nhờ một bộ đồ nghề phòng thân ấn tượng."),
  ("a3", "Khi bị tấn công, mực phun ra một đám mực loang rộng như màn khói để chạy trốn."),
  ("a1", "Hoặc nó phun một cục mực đặc quánh có hình dạng gần giống chính nó. Kẻ săn mồi lao vào con mực giả, còn con thật đã chạy xa."),
  ("a3", "Da mực có hàng nghìn túi sắc tố điều khiển bằng thần kinh, nên nó đổi màu chỉ trong chưa tới một giây."),
  ("a2", "Mực ống còn di chuyển bằng phản lực, hút nước vào rồi phụt mạnh ra để lao vút đi.")]),
 ("Phần 2\nCá hề", [
  ("b1", "Nhà của cá hề là hải quỳ, loài vật trông như bông hoa nhưng xúc tu chứa vô số tế bào chích có nọc."),
  ("b2", "Bí quyết của cá hề là lớp chất nhầy trên da, khiến hải quỳ không nhận ra đó là con mồi."),
  ("b1", "Đôi bên cùng có lợi: cá được chỗ trốn, còn hải quỳ có vệ sĩ đuổi những loài cá thích rỉa xúc tu."),
  ("b3", "Mỗi nhóm cá hề có thứ bậc: con lớn nhất là cá cái, con thứ hai là cá đực, những con còn lại chưa trưởng thành."),
  ("b2", "Khi cá cái chết, cá đực lớn nhất sẽ đổi giới tính thành cá cái. Đời thật còn lạ hơn cả phim Đi tìm Nê mô.")]),
 ("Phần 3\nTôm tít", [
  ("c3", "Tôm tít, hay bề bề, là món hải sản quen thuộc. Nhưng chúng sở hữu một trong những cú đánh mạnh nhất thế giới động vật."),
  ("c1", "Đôi chân như chùy đạt tốc độ khoảng 23 mét mỗi giây, nhanh như viên đạn súng ngắn ở cự ly gần."),
  ("c2", "Bí mật là một cơ cấu lò xo và chốt: tôm tít nén chân, khóa lại, rồi thả ra đột ngột như nỏ bắn."),
  ("c1", "Cú đánh nhanh tới mức tạo ra bong bóng hơi phía sau. Khi bong bóng vỡ, con mồi hứng thêm một cú va đập thứ hai."),
  ("c2", "Đôi mắt của tôm tít trên cuống xoay độc lập, nhìn được cả tia cực tím và ánh sáng phân cực mà người không thấy.")]),
 ], "Mực ống, cá hề và tôm tít: ba siêu sao kỳ lạ của đại dương | Bách Khoa Tri Thức",
 "Mực ống tạo hình nhân thế mạng thế nào? Vì sao cá hề sống giữa xúc tu có độc và có thể đổi giới tính? Cú đấm của tôm tít nhanh như đạn ra sao? Cùng lặn xuống đại dương khám phá.")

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
SAY += [("Cassini", "Ca xi ni"), ("Juno", "Giu nô"), ("New Horizons", "Niu Hô ri dần"), ("American", "A mê ri can"), ("Wow", "Quao"), ("Voynich", "Voi ních"), ("Yale", "Y le"), ("km một giờ", "ki lô mét một giờ"), ("ke ra tin", "ke ra tin"), ("ga rô", "ga rô"), ("115", "một một năm"), ("Nê mô", "Nê mô"), ("Baikal", "Bai can"), ("Alexandria", "A lếch xan đri a"), ("Constantinople", "Công xtăng ti nốp"), ("Nazca", "Na xca")]
SAY.sort(key=lambda x: -len(x[0]))
