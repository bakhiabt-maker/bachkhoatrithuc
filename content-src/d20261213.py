from urllib.parse import quote
from mk import write, E, W

items = [
dict(c='cong-nghe', t='Máy chụp cộng hưởng từ (MRI) nhìn vào bên trong cơ thể bằng cách nào?', img='MRI scanner',
d='Máy MRI dùng nam châm mạnh gấp hàng chục nghìn lần từ trường Trái Đất và sóng vô tuyến để chụp não, cơ, khớp mà không cần tia X.',
tags=['phát minh', 'cơ thể người', 'vật lý', 'nam châm'], src=[W(quote('Chụp_cộng_hưởng_từ')), E('Magnetic_resonance_imaging'), E('Physics_of_magnetic_resonance_imaging')],
b='''
Nằm trong một chiếc "ống" lớn, nghe tiếng gõ ầm ầm suốt vài chục phút, rồi bác sĩ có được những hình ảnh rõ nét về não, tủy sống, dây chằng đầu gối… Đó là **chụp cộng hưởng từ**, hay **MRI**. Điều kỳ diệu là máy không hề dùng tia X, mà dựa vào **nam châm** và **sóng vô tuyến**.

## Cơ thể chúng ta đầy "nam châm tí hon"

Khoảng **60%** cơ thể người là nước, và mỗi phân tử nước có hai nguyên tử **hydro**. Hạt nhân của hydro là một **proton**, có một tính chất gọi là spin khiến nó cư xử như một **kim nam châm cực nhỏ**.

Bình thường, hàng tỉ tỉ "kim nam châm" này chĩa lung tung theo mọi hướng. Nhưng khi đặt vào một từ trường rất mạnh, một phần nhỏ trong số chúng sẽ **xếp hàng theo hướng từ trường**.

## Ba bước tạo nên hình ảnh

**1. Nam châm cực mạnh.** Hầu hết máy MRI trong bệnh viện có từ trường **1,5 tesla hoặc 3 tesla**, tức mạnh gấp khoảng **30.000–60.000 lần** từ trường Trái Đất. Để đạt được, cuộn dây nam châm được làm bằng vật liệu **siêu dẫn** và ngâm trong **heli lỏng** ở khoảng **-269°C**. Vì thế nam châm luôn bật, kể cả khi máy không chụp.

**2. Bắn sóng vô tuyến.** Máy phát những xung **sóng vô tuyến** có tần số vừa khớp để "đẩy lệch" các proton đang xếp hàng. Hiện tượng hấp thụ năng lượng ở đúng tần số này gọi là **cộng hưởng từ hạt nhân**.

**3. Lắng nghe tín hiệu.** Khi xung sóng tắt, các proton dần quay về vị trí cũ và **phát ra tín hiệu vô tuyến** yếu. Tốc độ "quay về" khác nhau tùy loại mô: mỡ, nước, cơ, chất xám, chất trắng hay khối u. Máy tính thu các tín hiệu này và dựng thành hình ảnh, phân biệt rõ các mô mềm – điều mà phim X-quang làm kém.

Để biết tín hiệu đến từ **vị trí nào** trong cơ thể, máy dùng thêm các **cuộn dây gradient** làm từ trường thay đổi nhẹ theo từng hướng. Những cuộn dây này bật tắt liên tục và rung lên, tạo ra **tiếng gõ ồn ào**, có thể vượt **100 decibel** – ngang tiếng khoan bê tông. Vì vậy người bệnh được phát nút bịt tai hoặc tai nghe.

## Ưu điểm và những lưu ý

MRI **không dùng bức xạ ion hóa** như X-quang hay CT, nên an toàn khi cần chụp nhiều lần. Nó đặc biệt giỏi chụp **não, tủy sống, khớp, cơ, dây chằng** và các cơ quan trong ổ bụng. Kỹ thuật **MRI chức năng (fMRI)** còn cho thấy vùng não nào đang hoạt động khi ta suy nghĩ, nói hay nhìn.

Tuy nhiên:

- **Kim loại là đại kỵ.** Từ trường mạnh có thể hút bay bình oxy, ghế kim loại, kéo vào trong máy với tốc độ nguy hiểm. Người có **máy tạo nhịp tim** kiểu cũ, mảnh kim loại trong người hay một số loại cấy ghép phải báo trước cho bác sĩ.
- Thời gian chụp khá lâu, thường **15–60 phút**, phải nằm yên. Người sợ không gian hẹp có thể thấy khó chịu.
- Đôi khi cần tiêm **thuốc tương phản** chứa gadolini để hình ảnh rõ hơn.

## Ai đã phát minh ra MRI?

Hiện tượng cộng hưởng từ hạt nhân được phát hiện từ cuối thập niên **1930–1940**. Đến những năm 1970, **Paul Lauterbur** (Mỹ) nghĩ ra cách dùng từ trường biến đổi để định vị tín hiệu và tạo ảnh, còn **Peter Mansfield** (Anh) phát triển các phương pháp toán học giúp chụp nhanh hơn. Hai ông được trao **giải Nobel Sinh lý học hoặc Y học năm 2003**.

Năm **1977**, nhóm của bác sĩ **Raymond Damadian** thực hiện một trong những lần chụp MRI toàn thân người đầu tiên, mất gần **5 giờ** cho một hình ảnh. Ngày nay, mỗi lát cắt chỉ mất vài giây, và các máy nghiên cứu mạnh nhất như **Iseult 11,7 tesla** ở Pháp đã cho ra những hình ảnh não người chi tiết chưa từng có.
'''),
]

write(items, '2026-12-13', per_day=3)
