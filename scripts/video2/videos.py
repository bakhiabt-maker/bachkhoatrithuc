import sys, re
sys.path.insert(0, "/tmp/work")
from art import load
I = "/home/user/repo/public"
END = ("END", "Theo dõi Bách Khoa Tri Thức để biết thêm điều thú vị mỗi ngày!")
INTRO0 = "Xin chào, đây là Bách Khoa Tri Thức. "
OUTRO = ("OUTRO", "Cảm ơn bạn đã xem. Hãy đăng ký kênh và ghé bachkhoatrithuc.com để đọc thêm mỗi ngày nhé!")
FIX = {"[Tycho]": "Tycho", "Per source. Please credit": "Family photos (Wikimedia Commons)"}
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

# ===================== SHORTS =====================
short("s1225a", "2026-12-25", "07:00", "sao-bac-cuc-co-that-su-dung-yen-tren-bau-troi", "Sao Bắc Cực\ncó đứng yên?", [
 ("a2", "Chụp ảnh bầu trời phía bắc suốt nhiều giờ, bạn sẽ thấy các ngôi sao vẽ thành những vòng tròn."),
 ("a2", "Ngay giữa tâm là một ngôi sao gần như không nhúc nhích: Sao Bắc Cực."),
 ("a1", "Thật ra các ngôi sao không quay quanh chúng ta. Chính Trái Đất tự quay, và trục quay của nó chỉ vào một điểm gọi là thiên cực Bắc."),
 ("a1", "Sao Bắc Cực nằm lệch điểm đó chưa tới 1 độ, nên trông như đứng yên."),
 ("a3", "Nó không phải ngôi sao sáng nhất, mà chỉ xếp khoảng thứ 48 trên bầu trời đêm."),
 ("a3", "Nó cũng sẽ không mãi là sao Bắc. Trục Trái Đất lắc chậm như con quay, nên khoảng năm 14.000, Sao Chức Nữ sẽ thay thế vai trò này."),
], "Sao Bắc Cực có thật sự đứng yên? ⭐ #shorts")
short("s1225b", "2026-12-25", "11:30", "vi-sao-soi-mi-an-lien-lai-xoan-tit", "Vì sao sợi mì\nlại xoăn tít?", [
 ("a3", "Vắt mì ăn liền nào cũng xoăn tít. Nhưng đó không phải để trông cho đẹp."),
 ("a2", "Mì ăn liền do ông Momofuku Ando phát minh ở Nhật Bản năm 1958, bằng cách chiên sợi mì trong dầu nóng."),
 ("a3", "Sợi xoăn tạo ra khe hở, giúp dầu nóng luồn qua đều, nên sợi mì chín và khô nhanh, không bị dính bết."),
 ("a3", "Khi chế nước sôi, nước len vào các khe hở, nên mì mềm chỉ sau 2 đến 3 phút."),
 ("a1", "Các sợi xoăn đan vào nhau thành vắt mì chắc chắn, ít gãy vụn, lại nhét được sợi mì dài vào một gói nhỏ."),
 ("a1", "Trong nhà máy, sợi mì rơi lên băng chuyền chạy chậm hơn, nên bị dồn lại và uốn sóng tự nhiên."),
], "Vì sao sợi mì ăn liền lại xoăn tít? 🍜 #shorts")
short("s1226a", "2026-12-26", "07:00", "vi-sao-ta-hay-ngap-va-ngap-lai-lay-sang-nguoi-khac", "Vì sao ngáp\nlại lây?", [
 ("a1", "Chỉ cần đọc chữ ngáp vài lần, có thể bạn đã muốn ngáp rồi."),
 ("a1", "Thai nhi đã biết ngáp từ khoảng tuần thứ 11 của thai kỳ."),
 ("a2", "Gần như mọi loài động vật có xương sống đều ngáp, từ chó, mèo, sư tử đến chim và cá."),
 ("a3", "Ta ngáp không hẳn vì thiếu oxy. Một giả thuyết được quan tâm hơn là ngáp giúp làm mát não và tăng tỉnh táo."),
 ("a2", "Còn ngáp lây thì liên quan tới sự đồng cảm. Ta dễ ngáp theo người thân quen hơn người lạ."),
 ("a1", "Trẻ dưới 4 đến 5 tuổi ít khi bị lây ngáp, vì khả năng hiểu cảm xúc người khác chưa phát triển đủ."),
], "Vì sao ngáp lại lây sang người khác? 🥱 #shorts")
short("s1226b", "2026-12-26", "11:30", "chim-ruoi-loai-chim-nho-nhat-co-the-bay-lui-va-tim-dap-1-200-lan-moi-phut", "Loài chim\nbay lùi được", [
 ("a1", "Chim ruồi là nhóm chim nhỏ bé, lấp lánh như ngọc, chỉ sống ở châu Mỹ."),
 ("a1", "Loài nhỏ nhất là chim ruồi ong ở Cuba, nặng chưa tới 2 gam, nhẹ hơn một đồng xu."),
 ("a2", "Cánh của chúng vỗ khoảng 50 đến 80 lần mỗi giây, giúp đứng yên giữa không trung để hút mật."),
 ("a2", "Nhờ khớp vai đặc biệt, chim ruồi là nhóm chim duy nhất có thể bay lùi thành thạo."),
 ("a3", "Khi hoạt động mạnh, tim chúng đập tới khoảng 1.200 lần mỗi phút."),
 ("a3", "Ban đêm, chúng rơi vào trạng thái ngủ lịm, giảm nhịp tim để tiết kiệm tới 90% năng lượng."),
], "Chim ruồi: loài chim duy nhất bay lùi được 🐦 #shorts")
short("s1227a", "2026-12-27", "07:00", "vi-sao-kim-dong-ho-quay-theo-chieu-kim-dong-ho", "Vì sao kim\nquay sang phải?", [
 ("a1", "Vì sao kim đồng hồ lại quay theo chiều kim đồng hồ, mà không phải ngược lại?"),
 ("a1", "Câu trả lời nằm ở bóng nắng. Trước khi có đồng hồ cơ, con người xem giờ bằng đồng hồ Mặt Trời."),
 ("a2", "Ở Bắc bán cầu, Mặt Trời mọc ở phía đông, lên cao ở phía nam rồi lặn ở phía tây."),
 ("a2", "Bóng của chiếc que vì thế di chuyển từ trái, qua trên, rồi sang phải."),
 ("a3", "Những chiếc đồng hồ cơ đầu tiên ra đời ở châu Âu, cũng ở Bắc bán cầu, nên kim được thiết kế quay theo đúng chiều bóng nắng quen thuộc."),
 ("a3", "Nếu đồng hồ cơ được phát minh ở Nam bán cầu, có lẽ ngày nay kim đã quay theo chiều ngược lại."),
], "Vì sao kim đồng hồ quay theo chiều kim đồng hồ? 🕐 #shorts")
short("s1227b", "2026-12-27", "11:30", "to-nhen-co-that-su-ben-hon-thep", "Tơ nhện\nbền hơn thép?", [
 ("a1", "Tơ nhện bền hơn thép, nghe như phóng đại. Nhưng nếu so trên cùng khối lượng, điều đó gần như đúng."),
 ("a1", "Tơ kéo của nhện bền tương đương thép cường độ cao, nhưng nhẹ hơn khoảng 6 lần."),
 ("a2", "Về độ dai, tơ nhện còn vượt cả sợi Kevlar dùng trong áo chống đạn, vì nó vừa bền vừa co giãn được."),
 ("a2", "Một con nhện có thể tạo ra tới 7 loại tơ khác nhau, từ tơ khung chịu lực đến tơ dính để bắt mồi."),
 ("a3", "Không thể nuôi nhện như nuôi tằm, vì chúng ăn thịt lẫn nhau. Người ta từng thu tơ từ hơn 1 triệu con nhện chỉ để dệt một tấm vải dài khoảng 3,4 mét."),
], "Tơ nhện có thật sự bền hơn thép? 🕸️ #shorts")
short("s1228a", "2026-12-28", "07:00", "vi-sao-bong-bong-xa-phong-co-mau-cau-vong", "Bong bóng xà phòng\ncó màu cầu vồng?", [
 ("a1", "Những dải màu lấp lánh trên bong bóng xà phòng không đến từ chất tạo màu nào cả."),
 ("a2", "Bong bóng là một lớp nước mỏng kẹp giữa hai lớp xà phòng, mỏng hơn sợi tóc hàng trăm lần."),
 ("a3", "Ánh sáng phản xạ ở mặt ngoài và mặt trong của màng, rồi gặp lại nhau."),
 ("a3", "Có màu được cộng hưởng sáng rực, có màu bị triệt tiêu. Hiện tượng này gọi là giao thoa màng mỏng."),
 ("a1", "Màng ở đỉnh mỏng dần vì nước chảy xuống, nên các dải màu xoáy và trôi không ngừng."),
 ("a2", "Vệt dầu loang trên mặt đường ướt hay mặt đĩa CD lấp lánh cũng nhờ cùng nguyên lý này."),
], "Vì sao bong bóng xà phòng có màu cầu vồng? 🫧 #shorts")
short("s1228b", "2026-12-28", "11:30", "buou-lac-da-chua-nuoc-hay-chua-mo", "Bướu lạc đà\nchứa gì?", [
 ("a1", "Nhiều người nghĩ bướu lạc đà chứa nước. Thực ra, bướu chủ yếu chứa mỡ, có thể nặng tới khoảng 35 kg."),
 ("a1", "Khi thiếu thức ăn, lạc đà đốt mỡ này lấy năng lượng, và cái bướu sẽ teo lại."),
 ("a2", "Vậy chúng chịu khát nhờ đâu? Một con lạc đà khát có thể uống khoảng 100 lít nước chỉ trong 10 phút."),
 ("a2", "Hồng cầu của lạc đà có hình bầu dục, không bị vỡ khi uống quá nhiều nước một lúc."),
 ("a3", "Chúng có thể mất tới khoảng 25% lượng nước cơ thể mà vẫn sống, trong khi con người đã nguy hiểm khi mất khoảng 15%."),
 ("a3", "Ban ngày, thân nhiệt lạc đà có thể tăng lên khoảng 40°C trước khi đổ mồ hôi, nhờ vậy đỡ mất nước."),
], "Bướu lạc đà chứa nước hay chứa mỡ? 🐪 #shorts")
short("s1229a", "2026-12-29", "07:00", "vi-sao-ban-phim-may-tinh-khong-xep-chu-theo-thu-tu-abc", "Bàn phím sao\nkhông xếp ABC?", [
 ("a1", "Hàng phím trên cùng của bàn phím bắt đầu bằng các chữ QWERTY. Vì sao lại lộn xộn như vậy?"),
 ("a2", "Bố cục này ra đời từ máy đánh chữ của nhà phát minh người Mỹ Christopher Sholes, vào những năm 1870."),
 ("a2", "Những phiên bản đầu tiên của ông xếp phím gần như theo thứ tự bảng chữ cái."),
 ("a3", "Nhưng máy cơ khí có các cần chữ dễ va vào nhau và bị kẹt khi gõ nhanh, nên các cặp chữ hay đi liền nhau được xếp ra xa."),
 ("a3", "Khi hàng triệu người đã quen gõ theo kiểu này, việc đổi sang bố cục khác trở nên quá tốn kém."),
 ("a1", "Người Việt vẫn dùng bàn phím ấy, kết hợp với kiểu gõ Telex hay VNI để thêm dấu."),
], "Vì sao bàn phím không xếp chữ theo ABC? ⌨️ #shorts")
short("s1229b", "2026-12-29", "11:30", "sao-la-ky-lan-chau-a-bi-an-cua-viet-nam", "Sao la\nkỳ lân châu Á", [
 ("a1", "Năm 1992, các nhà khoa học tìm thấy trong nhà một thợ săn ở Vũ Quang, Hà Tĩnh, một bộ sừng dài, thẳng, rất lạ."),
 ("a3", "Đó là bằng chứng đầu tiên về một loài thú lớn hoàn toàn mới với khoa học: sao la."),
 ("a1", "Sao la nặng khoảng 80 đến 100 kg, lông nâu sẫm, trên mặt có những vệt trắng nổi bật."),
 ("a2", "Cả con đực và con cái đều có cặp sừng gần như thẳng, dài tới khoảng 50 cm."),
 ("a1", "Chúng chỉ sống ở rừng Trường Sơn, và chưa nhà khoa học nào tận mắt thấy sao la trong tự nhiên."),
 ("a3", "Sao la đang cực kỳ nguy cấp. Mối đe dọa lớn nhất là bẫy dây đặt tràn lan trong rừng."),
], "Sao la: kỳ lân châu Á bí ẩn của Việt Nam 🦌 #shorts")
short("s1230a", "2026-12-30", "07:00", "vi-sao-sua-dun-soi-de-trao-ma-nuoc-thi-khong", "Vì sao sữa\ndễ trào?", [
 ("a1", "Đun nước, bạn có thể để đó vài phút. Nhưng đun sữa, chỉ quay đi một chút là sữa trào khắp bếp."),
 ("a2", "Sữa bò có khoảng 87% là nước, phần còn lại là chất béo, đạm và đường."),
 ("a2", "Khi đun, đạm và chất béo ở bề mặt kết lại thành một lớp váng mỏng."),
 ("a3", "Bọt hơi nước từ đáy nồi nổi lên bị đạm và chất béo bao quanh, nên khó vỡ."),
 ("a3", "Lớp váng giữ hơi nước lại như chiếc nắp, đẩy bọt phồng lên và tràn ra chỉ trong vài giây."),
 ("a1", "Mẹo nhỏ: đun lửa nhỏ, khuấy đều, hoặc đặt một chiếc thìa gỗ nằm ngang trên miệng nồi để phá bọt."),
], "Vì sao sữa đun sôi dễ trào mà nước thì không? 🥛 #shorts")
short("s1230b", "2026-12-30", "11:30", "gau-truc-la-loai-an-thit-sao-lai-chi-an-tre", "Gấu trúc ăn thịt\nsao chỉ ăn tre?", [
 ("a1", "Gấu trúc thuộc bộ Ăn thịt, cùng họ với gấu nâu. Ruột của chúng vẫn ngắn như thú ăn thịt."),
 ("a1", "Thế nhưng khoảng 99% thức ăn của gấu trúc hoang dã lại là tre."),
 ("a2", "Vì tiêu hóa kém, chúng chỉ hấp thụ được khoảng 17% dinh dưỡng, nên phải ăn 12 đến 38 kg tre mỗi ngày."),
 ("a2", "Gấu trúc có một xương cổ tay phát triển to ra, hoạt động như ngón cái giả để nắm chặt thân tre."),
 ("a3", "Gene cảm nhận vị ngọt thịt của chúng đã mất chức năng, có lẽ vì thế mà thịt không còn hấp dẫn nữa."),
 ("a3", "Nhờ bảo vệ rừng tre, số gấu trúc hoang dã đã tăng lên khoảng 1.800 cá thể."),
], "Gấu trúc là loài ăn thịt, sao lại chỉ ăn tre? 🐼 #shorts")
short("s1231a", "2026-12-31", "07:00", "vi-sao-cam-thay-thoi-gian-troi-nhanh-hon-khi-lon-tuoi", "Vì sao thời gian\ntrôi nhanh hơn?", [
 ("a1", "Mới đó mà đã hết năm. Vì sao càng lớn tuổi, thời gian dường như trôi càng nhanh?"),
 ("a2", "Với một đứa trẻ 5 tuổi, một năm là 20% cuộc đời. Với người 50 tuổi, một năm chỉ là 2%."),
 ("a3", "Một giải thích khác liên quan tới trí nhớ. Tuổi thơ đầy những lần đầu tiên, nên não ghi lại rất nhiều ký ức."),
 ("a3", "Khi trưởng thành, cuộc sống lặp lại, não ghi nhớ ít hơn, nên nhìn lại một năm như trôi vèo."),
 ("a1", "Muốn năm mới trôi chậm hơn? Hãy học điều mới, đi tới nơi mới và gặp gỡ người mới."),
], "Vì sao lớn tuổi thấy thời gian trôi nhanh hơn? ⏳ #shorts")
short("s1231b", "2026-12-31", "11:30", "vi-sao-cay-xau-ho-cup-la-khi-bi-cham-vao", "Vì sao cây xấu hổ\ncụp lá?", [
 ("a3", "Chạm nhẹ vào lá cây xấu hổ, chỉ vài giây sau lá đã khép lại. Thực vật làm sao phản ứng nhanh vậy?"),
 ("a1", "Ở gốc mỗi lá có một chỗ phình nhỏ gọi là thể gối, chứa đầy những tế bào căng nước."),
 ("a1", "Khi bị chạm, một tín hiệu điện lan dọc cuống lá đến thể gối."),
 ("a2", "Các tế bào ở một phía thải ion ra ngoài, nước thoát theo, khiến thể gối xẹp xuống như quả bóng xì hơi."),
 ("a2", "Lá chét khép lại, cuống lá rủ xuống. Khoảng 10 đến 20 phút sau, lá mới từ từ xòe ra."),
 ("a3", "Cách này có thể giúp cây dọa côn trùng và làm lộ ra những chiếc gai nhỏ trên thân."),
], "Vì sao cây xấu hổ cụp lá khi bị chạm vào? 🌿 #shorts")

# ===================== LONG =====================
long("l1225", "2026-12-25", "17:00", ["mat-trang-ra-doi-nhu-the-nao", "vi-sao-mat-trang-co-luc-tron-luc-khuyet", "nhat-thuc-va-nguyet-thuc-xay-ra-nhu-the-nao"],
 "Mặt Trăng\nBa bí mật của chị Hằng",
 "Hôm nay, chúng ta cùng tìm hiểu ba bí mật của Mặt Trăng, người hàng xóm gần gũi nhất của Trái Đất.", [
 ("Phần 1\nMặt Trăng ra đời thế nào?", [
  ("a1", "Nguồn gốc của Mặt Trăng từng là một câu đố lớn. Manh mối quan trọng đến từ hơn 380 kg đá do các phi hành gia Apollo mang về."),
  ("a2", "Giả thuyết được ủng hộ nhiều nhất là va chạm khổng lồ. Khoảng 4,5 tỷ năm trước, một hành tinh cỡ Sao Hỏa tên là Theia đã đâm vào Trái Đất."),
  ("a2", "Cú va chạm hất tung vật chất nóng chảy lên quỹ đạo, rồi chúng tụ lại thành Mặt Trăng."),
  ("a3", "Bằng chứng là đá Mặt Trăng có thành phần gần giống hệt đá Trái Đất, còn lõi sắt của Mặt Trăng lại rất nhỏ."),
  ("a1", "Ngày nay, Mặt Trăng vẫn đang lùi xa Trái Đất khoảng 3,8 cm mỗi năm.")]),
 ("Phần 2\nVì sao trăng tròn, trăng khuyết?", [
  ("b1", "Mặt Trăng không tự phát sáng, nó chỉ phản chiếu ánh sáng Mặt Trời. Lúc nào cũng có một nửa Mặt Trăng được chiếu sáng."),
  ("b2", "Mặt Trăng quay quanh Trái Đất khoảng 29,5 ngày. Góc nhìn của ta tới nửa sáng thay đổi liên tục, nên trăng lớn dần rồi khuyết dần."),
  ("b2", "Mùng 1 âm lịch là trăng non, gần như không thấy. Ngày rằm, ta thấy trọn nửa được chiếu sáng: trăng tròn."),
  ("b3", "Nhiều người nghĩ trăng khuyết là do bóng Trái Đất che. Thực ra đó chỉ là vấn đề góc nhìn."),
  ("b1", "Tháng âm lịch của người Việt dựa vào chu kỳ này, nên có tháng đủ 30 ngày và tháng thiếu 29 ngày.")]),
 ("Phần 3\nNhật thực và nguyệt thực", [
  ("c1", "Nhật thực xảy ra khi Mặt Trăng đi vào giữa Mặt Trời và Trái Đất, che khuất Mặt Trời."),
  ("c2", "Thật trùng hợp, Mặt Trời lớn hơn Mặt Trăng khoảng 400 lần, nhưng cũng ở xa hơn khoảng 400 lần, nên nhìn từ Trái Đất, hai thiên thể trông gần bằng nhau."),
  ("c3", "Khi nhật thực toàn phần, bầu trời tối sầm giữa ban ngày, và quanh vầng Mặt Trời đen là vầng hào quang trắng bạc."),
  ("c1", "Còn nguyệt thực xảy ra khi bóng Trái Đất phủ lên Mặt Trăng vào đêm rằm. Khi đó, Mặt Trăng chuyển sang màu đỏ đồng, gọi là trăng máu."),
  ("c2", "Lưu ý: tuyệt đối không nhìn thẳng vào Mặt Trời khi có nhật thực nếu không có kính lọc chuyên dụng. Còn nguyệt thực thì xem bằng mắt thường an toàn.")]),
 ], "Mặt Trăng: nguồn gốc, tuần trăng, nhật thực và nguyệt thực | Bách Khoa Tri Thức",
 "Mặt Trăng ra đời thế nào? Vì sao trăng có lúc tròn, lúc khuyết? Nhật thực và nguyệt thực xảy ra ra sao? Cùng khám phá ba bí mật của Mặt Trăng.")

long("l1226", "2026-12-26", "17:00", ["da-rosetta-chia-khoa-giai-ma-chu-tuong-hinh-ai-cap", "doi-quan-dat-nung-cua-tan-thuy-hoang-co-gi-dac-biet", "hang-lascaux-nha-nguyen-sistine-cua-nguoi-tien-su"],
 "Kho báu khảo cổ\nBa phát hiện chấn động",
 "Hôm nay, chúng ta cùng khám phá ba phát hiện khảo cổ đã thay đổi hiểu biết của nhân loại về quá khứ.", [
 ("Phần 1\nĐá Rosetta", [
  ("a1", "Trong nhiều thế kỷ, chữ tượng hình Ai Cập là câu đố không ai giải được."),
  ("a1", "Năm 1799, lính Pháp tìm thấy một phiến đá gần thị trấn Rosetta. Nó cao khoảng 1,1 mét, nặng khoảng 760 kg."),
  ("a3", "Phiến đá khắc cùng một sắc lệnh bằng ba loại chữ: chữ tượng hình, chữ Demotic và chữ Hy Lạp cổ."),
  ("a3", "Vì đọc được tiếng Hy Lạp, các học giả có một bản dịch song song để đối chiếu."),
  ("a1", "Năm 1822, học giả Pháp Champollion giải mã thành công, mở ra cả ngành Ai Cập học. Ngày nay, đá Rosetta nằm ở Bảo tàng Anh tại Luân Đôn.")]),
 ("Phần 2\nĐội quân đất nung", [
  ("b1", "Năm 1974, những người nông dân đào giếng gần thành phố Tây An, Trung Quốc, bất ngờ đào trúng mảnh vỡ của một bức tượng đất nung."),
  ("b1", "Đó là đội quân được chôn để bảo vệ Tần Thủy Hoàng, vị hoàng đế đầu tiên của Trung Hoa, ở thế giới bên kia."),
  ("b2", "Ba hố chính được ước tính chứa hơn 8.000 tượng binh lính, khoảng 130 chiến xa và hàng trăm tượng ngựa."),
  ("b3", "Tượng to như người thật, mỗi tượng có gương mặt và kiểu tóc khác nhau. Ban đầu chúng còn được sơn màu rực rỡ."),
  ("b2", "Lăng chính của Tần Thủy Hoàng đến nay vẫn chưa được khai quật.")]),
 ("Phần 3\nHang Lascaux", [
  ("c1", "Năm 1940, bốn thiếu niên Pháp đi tìm con chó lọt xuống hố, và bước vào một hang động có những con vật khổng lồ vẽ trên vách."),
  ("c3", "Đó là hang Lascaux, với khoảng 600 hình vẽ có tuổi khoảng 17.000 năm."),
  ("c2", "Người tiền sử dùng đất son cho màu đỏ, vàng, dùng than cho màu đen, và thắp đèn mỡ động vật để vẽ trong hang tối."),
  ("c3", "Họ còn tận dụng chỗ lồi lõm của vách đá để con vật trông như có khối."),
  ("c2", "Hơi thở của du khách làm tranh bị hư hại, nên từ năm 1963 hang bị đóng cửa. Người Pháp đã xây những bản sao giống hệt để mọi người tham quan.")]),
 ], "Đá Rosetta, đội quân đất nung, hang Lascaux: 3 phát hiện khảo cổ chấn động | Bách Khoa Tri Thức",
 "Ba phát hiện khảo cổ đã thay đổi hiểu biết của nhân loại: đá Rosetta giải mã chữ tượng hình, đội quân đất nung của Tần Thủy Hoàng và tranh hang Lascaux 17.000 năm tuổi.")

long("l1227", "2026-12-27", "17:00", ["cao-nguyen-da-dong-van-cong-vien-dia-chat-toan-cau-dau-tien-cua-viet-nam", "fansipan-noc-nha-dong-duong-cao-bao-nhieu-va-hinh-thanh-the-nao", "ho-ba-be-ho-nuoc-ngot-tu-nhien-lon-nhat-viet-nam"],
 "Kỳ quan miền Bắc\nNúi đá, đỉnh cao, hồ xanh",
 "Hôm nay, chúng ta cùng du lịch tới ba kỳ quan thiên nhiên của miền Bắc Việt Nam.", [
 ("Phần 1\nCao nguyên đá Đồng Văn", [
  ("a3", "Ở vùng cực bắc Tổ quốc có một vùng đất mênh mông đá xám, rộng khoảng 2.350 km²: Cao nguyên đá Đồng Văn."),
  ("a1", "Năm 2010, nơi đây được UNESCO công nhận là Công viên địa chất toàn cầu đầu tiên của Việt Nam."),
  ("a1", "Phần lớn cao nguyên là đá vôi hình thành dưới đáy biển cổ, có những lớp đá tuổi hơn 500 triệu năm."),
  ("a3", "Nước mưa hòa tan đá vôi qua hàng triệu năm, tạo nên vô số đỉnh đá tai mèo, hang động và hẻm vực sâu."),
  ("a2", "Đất canh tác rất hiếm, người dân phải gùi từng gùi đất đổ vào hốc đá để trồng ngô.")]),
 ("Phần 2\nFansipan, nóc nhà Đông Dương", [
  ("b1", "Với độ cao 3.143 mét, Fansipan ở dãy Hoàng Liên Sơn là đỉnh núi cao nhất ba nước Đông Dương."),
  ("b3", "Vùng núi này được nâng lên do va chạm giữa mảng Ấn Độ và mảng Á Âu, cũng là va chạm đã tạo nên dãy Himalaya."),
  ("b2", "Đá ở Fansipan chủ yếu là granit rất cứng, ít bị bào mòn, nên tạo thành những đỉnh núi cao và sắc."),
  ("b3", "Nhiệt độ trung bình trên đỉnh chỉ khoảng 8 đến 10°C, mùa đông có khi có tuyết và băng giá."),
  ("b1", "Trước kia leo Fansipan mất 2 đến 3 ngày. Từ năm 2016, cáp treo đưa du khách lên gần đỉnh chỉ trong 15 đến 20 phút.")]),
 ("Phần 3\nHồ Ba Bể", [
  ("c1", "Giữa núi đá vôi trùng điệp là hồ Ba Bể, hồ nước ngọt tự nhiên lớn nhất Việt Nam, dài khoảng 8 km."),
  ("c2", "Hồ gồm ba nhánh thông nhau là Pé Lầm, Pé Lù và Pé Lèng. Trong tiếng Tày, pé nghĩa là bể."),
  ("c3", "Hồ hình thành khi nước hòa tan đá vôi, cùng với đứt gãy kiến tạo làm sụt lún một thung lũng."),
  ("c1", "Quanh hồ là rừng nguyên sinh, động Puông và thác Đầu Đẳng, nơi sinh sống của nhiều loài quý hiếm."),
  ("c3", "Năm 2011, hồ Ba Bể được công nhận là khu Ramsar, vùng đất ngập nước có tầm quan trọng quốc tế.")]),
 ], "Cao nguyên đá Đồng Văn, Fansipan, hồ Ba Bể: 3 kỳ quan thiên nhiên miền Bắc | Bách Khoa Tri Thức",
 "Cùng du lịch tới ba kỳ quan thiên nhiên của miền Bắc Việt Nam: Cao nguyên đá Đồng Văn, đỉnh Fansipan nóc nhà Đông Dương và hồ Ba Bể.")

long("l1228", "2026-12-28", "17:00", ["nha-may-thuy-dien-bien-suc-nuoc-thanh-dien-nhu-the-nao", "tua-bin-gio-bien-gio-thanh-dien-nhu-the-nao", "tam-pin-mat-troi-bien-anh-nang-thanh-dien-nhu-the-nao"],
 "Điện sạch\nTừ nước, gió và nắng",
 "Hôm nay, chúng ta cùng tìm hiểu cách con người biến sức nước, sức gió và ánh nắng thành điện.", [
 ("Phần 1\nThủy điện", [
  ("a1", "Nguyên lý của thủy điện khá đơn giản. Đập chắn ngang dòng sông, tạo ra một hồ nước ở trên cao."),
  ("a2", "Khi mở van, nước lao xuống qua đường ống, đập vào cánh tua-bin và làm tua-bin quay."),
  ("a2", "Tua-bin nối với máy phát điện. Nam châm quay giữa các cuộn dây tạo ra dòng điện."),
  ("a3", "Thủy điện Hòa Bình trên sông Đà hoàn thành năm 1994, vừa phát điện vừa cắt lũ cho đồng bằng sông Hồng."),
  ("a3", "Thủy điện Sơn La khánh thành năm 2012, công suất 2.400 MW, lớn nhất Đông Nam Á.")]),
 ("Phần 2\nĐiện gió", [
  ("b1", "Cánh tua-bin gió có tiết diện giống cánh máy bay. Gió thổi qua tạo ra lực nâng, đẩy cánh quay."),
  ("b3", "Cánh quạt chỉ quay khoảng 10 đến 20 vòng mỗi phút. Hộp số trên đỉnh tháp tăng tốc độ lên hàng nghìn vòng để chạy máy phát."),
  ("b1", "Cảm biến đo hướng gió giúp tua-bin tự xoay để luôn đón gió trực diện, và dừng lại khi có bão."),
  ("b2", "Những tua-bin ngoài khơi hiện đại có cánh dài hơn 100 mét, công suất trên 15 MW."),
  ("b3", "Việt Nam có bờ biển dài hơn 3.200 km, với tiềm năng điện gió ngoài khơi rất lớn.")]),
 ("Phần 3\nPin mặt trời", [
  ("c1", "Tấm pin mặt trời biến ánh nắng thành điện mà không có bộ phận nào chuyển động."),
  ("c2", "Ánh sáng gồm những hạt năng lượng gọi là photon. Khi chiếu vào tấm pin silic, photon đánh bật electron ra khỏi nguyên tử."),
  ("c2", "Điện trường ở chỗ tiếp giáp giữa hai lớp silic đẩy electron chạy qua mạch ngoài, tạo ra dòng điện."),
  ("c3", "Tấm pin phổ biến hiện nay biến được khoảng 20 đến 23% năng lượng ánh nắng thành điện."),
  ("c1", "Nghe có vẻ ngược đời, nhưng pin mặt trời lại hoạt động kém hơn khi quá nóng.")]),
 ], "Thủy điện, điện gió, pin mặt trời hoạt động thế nào? | Bách Khoa Tri Thức",
 "Con người biến sức nước, sức gió và ánh nắng thành điện như thế nào? Cùng tìm hiểu nguyên lý của thủy điện, tua-bin gió và tấm pin mặt trời.")

long("l1229", "2026-12-29", "17:00", ["ca-hoi-boi-nguoc-dong-hang-nghin-cay-so-de-lam-gi", "rua-bien-tim-ve-dung-bai-bien-noi-minh-sinh-ra-nhu-the-nao", "vi-sao-chim-di-cu-bay-theo-doi-hinh-chu-v"],
 "Hành trình di cư\nCá hồi, rùa biển, chim trời",
 "Hôm nay, chúng ta cùng theo chân ba cuộc di cư kỳ diệu nhất của thế giới động vật.", [
 ("Phần 1\nCá hồi bơi ngược dòng", [
  ("a1", "Mỗi mùa thu ở Alaska hay Canada, hàng triệu con cá hồi bơi ngược dòng sông, nhảy vượt cả thác nước."),
  ("a2", "Cá hồi nở ở suối nước ngọt, bơi ra biển để lớn lên, rồi quay về đúng con suối nơi mình sinh ra để đẻ trứng."),
  ("a3", "Chúng tìm đường nhờ từ trường Trái Đất và khứu giác cực nhạy, nhận ra mùi của con suối quê nhà."),
  ("a1", "Có đàn bơi ngược dòng gần 3.000 km, gần như không ăn gì, và nhảy cao tới khoảng 3 mét để vượt thác."),
  ("a3", "Hầu hết cá hồi Thái Bình Dương chết sau khi đẻ trứng. Xác của chúng mang dinh dưỡng từ biển vào nuôi cả cánh rừng ven sông.")]),
 ("Phần 2\nRùa biển tìm về nơi sinh ra", [
  ("b1", "Rùa con nở dưới cát rồi hối hả bò ra biển. Chỉ khoảng 1 trong 1.000 con sống tới tuổi trưởng thành."),
  ("b2", "Khoảng 20 đến 30 năm sau, rùa cái bơi hàng nghìn km để trở về gần đúng bãi biển nơi chúng sinh ra."),
  ("b2", "Mỗi vùng bờ biển có một dấu vân tay từ trường riêng, và rùa con được cho là ghi nhớ dấu vân tay ấy."),
  ("b3", "Ở Florida, khi từ trường dọc bờ biển dịch chuyển, các tổ rùa cũng dịch chuyển theo."),
  ("b3", "Đèn điện ven biển có thể khiến rùa con nhầm hướng, bò vào đất liền thay vì ra biển.")]),
 ("Phần 3\nChim bay hình chữ V", [
  ("c1", "Những đàn ngỗng trời thường bay thành hình chữ V khổng lồ. Đây là một chiến lược tiết kiệm sức tuyệt vời."),
  ("c2", "Ở đầu mút cánh của con chim phía trước có luồng khí đi lên. Con phía sau bay chếch sang bên để được nâng miễn phí."),
  ("c2", "Năm 2014, các nhà khoa học phát hiện chim còn vỗ cánh đồng nhịp với con phía trước để đón đúng luồng khí."),
  ("c3", "Con dẫn đầu mệt nhất, nên cả đàn thay phiên nhau bay ở vị trí đầu."),
  ("c3", "Đội hình chữ V còn giúp chúng dễ quan sát nhau, tránh va chạm khi bay đường dài.")]),
 ], "Cá hồi, rùa biển, chim trời: 3 cuộc di cư kỳ diệu nhất | Bách Khoa Tri Thức",
 "Cá hồi bơi ngược dòng hàng nghìn km, rùa biển tìm về đúng bãi biển nơi sinh ra, chim bay theo hình chữ V. Cùng khám phá ba cuộc di cư kỳ diệu của thế giới động vật.")

long("l1230", "2026-12-30", "17:00", ["set-hinh-thanh-nhu-the-nao-va-nong-den-muc-nao", "loc-xoay-khac-bao-nhu-the-nao", "du-bao-thoi-tiet-duoc-lam-nhu-the-nao"],
 "Thời tiết dữ dội\nSét, lốc xoáy và dự báo",
 "Hôm nay, chúng ta cùng tìm hiểu sét, lốc xoáy, và cách các nhà khoa học dự báo thời tiết.", [
 ("Phần 1\nSét hình thành thế nào?", [
  ("a1", "Mỗi giây, trên toàn Trái Đất có khoảng 40 đến 50 tia sét."),
  ("a2", "Trong đám mây dông cao lớn, các hạt băng va chạm vào nhau làm tách điện tích. Đỉnh mây tích điện dương, đáy mây tích điện âm."),
  ("a2", "Khi chênh lệch điện thế lên tới hàng trăm triệu vôn, không khí bị đánh thủng và tia sét lóe lên."),
  ("a3", "Kênh sét chỉ rộng vài cm nhưng nóng tới khoảng 30.000°C, gấp khoảng 5 lần bề mặt Mặt Trời."),
  ("a1", "Không khí trong kênh sét giãn nở đột ngột như một vụ nổ, tạo ra tiếng sấm.")]),
 ("Phần 2\nLốc xoáy khác bão thế nào?", [
  ("b1", "Bão hình thành trên biển ấm, đường kính tới hàng trăm km, kéo dài nhiều ngày và có thể dự báo trước."),
  ("b3", "Lốc xoáy thì nhỏ hơn nhiều, thường chỉ rộng vài chục đến vài trăm mét, và chỉ kéo dài vài phút."),
  ("b3", "Nhưng sức gió của lốc xoáy có thể vượt 300 km/h, mạnh nhất trong các hiện tượng thời tiết."),
  ("b1", "Lốc xoáy thường sinh ra từ những đám mây siêu dông. Cột khí xoay bị kéo căng và quay ngày càng nhanh, giống vận động viên trượt băng thu tay lại."),
  ("b2", "Vì vậy, lốc xoáy rất khó dự báo, thường chỉ cảnh báo được trước vài phút đến vài chục phút.")]),
 ("Phần 3\nDự báo thời tiết", [
  ("c1", "Để dự báo thời tiết, dữ liệu được thu thập liên tục từ trạm mặt đất, bóng thám không, radar, máy bay và tàu biển."),
  ("c3", "Vệ tinh khí tượng chụp mây, đo nhiệt độ mặt biển và hơi nước trong không khí."),
  ("c2", "Siêu máy tính chia khí quyển thành một lưới ô khổng lồ, rồi giải các phương trình vật lý cho từng ô."),
  ("c2", "Các trung tâm lớn chạy cùng một mô hình hàng chục lần với số liệu hơi khác nhau."),
  ("c1", "Khi bản tin nói khả năng mưa 70%, nghĩa là trong điều kiện tương tự, khoảng 7 trên 10 lần sẽ có mưa.")]),
 ], "Sét, lốc xoáy và dự báo thời tiết: khoa học đằng sau | Bách Khoa Tri Thức",
 "Sét hình thành thế nào và nóng đến mức nào? Lốc xoáy khác bão ra sao? Các nhà khoa học dự báo thời tiết bằng cách nào?")

long("l1231", "2026-12-31", "17:00", ["sputnik-1-qua-cau-kim-loai-mo-ra-ky-nguyen-vu-tru", "yuri-gagarin-108-phut-dua-con-nguoi-len-vu-tru", "apollo-11-hanh-trinh-dua-con-nguoi-len-mat-trang"],
 "Chinh phục vũ trụ\nBa cột mốc lịch sử",
 "Ngày cuối năm, chúng ta cùng nhìn lại ba cột mốc vĩ đại đưa loài người vào vũ trụ.", [
 ("Phần 1\nSputnik 1", [
  ("a3", "Ngày 4 tháng 10 năm 1957, Liên Xô phóng Sputnik 1, vệ tinh nhân tạo đầu tiên của loài người."),
  ("a1", "Nó chỉ là một quả cầu kim loại đường kính 58 cm, nặng khoảng 83,6 kg, với bốn chiếc ăng-ten dài."),
  ("a2", "Sputnik bay quanh Trái Đất mỗi 96 phút, phát tín hiệu bíp bíp mà người chơi vô tuyến khắp thế giới đều bắt được."),
  ("a1", "Tín hiệu kéo dài 21 ngày cho đến khi pin cạn."),
  ("a2", "Thành công này gây chấn động nước Mỹ, và năm 1958, Mỹ thành lập NASA.")]),
 ("Phần 2\nYuri Gagarin bay vào vũ trụ", [
  ("b3", "Ngày 12 tháng 4 năm 1961, phi công 27 tuổi Yuri Gagarin bay vào vũ trụ trên tàu Vostok 1."),
  ("b3", "Khi tên lửa cất cánh, ông thốt lên: Ta đi nào!"),
  ("b1", "Chuyến bay vòng quanh Trái Đất kéo dài khoảng 108 phút. Từ cửa sổ, ông nói: Tôi nhìn thấy Trái Đất. Nó thật đẹp!"),
  ("b2", "Các bác sĩ khi đó chưa chắc con người có thể hành động bình thường khi không trọng lực, nên mọi thao tác đều tự động."),
  ("b1", "Khi trở về, ở độ cao khoảng 7 km, Gagarin bật ra khỏi khoang tàu và hạ cánh bằng dù.")]),
 ("Phần 3\nApollo 11 lên Mặt Trăng", [
  ("c2", "Ngày 16 tháng 7 năm 1969, tên lửa Saturn V cao khoảng 110 mét phóng ba phi hành gia của tàu Apollo 11."),
  ("c3", "Khi hạ cánh, Armstrong phải tự điều khiển để tránh bãi đá tảng, lúc nhiên liệu chỉ còn đủ cho vài chục giây."),
  ("c1", "Ngày 20 tháng 7 năm 1969, Neil Armstrong trở thành người đầu tiên đặt chân lên Mặt Trăng, theo sau là Buzz Aldrin."),
  ("c1", "Ông nói: Đó là một bước nhỏ của một con người, nhưng là bước nhảy vọt khổng lồ của nhân loại."),
  ("c3", "Khoảng 600 triệu người trên thế giới đã theo dõi khoảnh khắc ấy qua truyền hình.")]),
 ], "Sputnik, Gagarin, Apollo 11: 3 cột mốc chinh phục vũ trụ | Bách Khoa Tri Thức",
 "Ba cột mốc vĩ đại đưa loài người vào vũ trụ: vệ tinh Sputnik 1, chuyến bay 108 phút của Yuri Gagarin và Apollo 11 đặt chân lên Mặt Trăng.",
 outro=("OUTRO", "Cảm ơn bạn đã đồng hành cùng Bách Khoa Tri Thức. Chúc bạn một năm mới thật nhiều khám phá. Hãy đăng ký kênh và ghé bachkhoatrithuc.com nhé!"))

for v in V: v["items"] = [list(x) for x in v["items"]]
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
SAY.sort(key=lambda x: -len(x[0]))
