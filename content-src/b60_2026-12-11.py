from mk import write, E, W

items = [
dict(c='trai-dat', t='Sét hình thành như thế nào và nóng đến mức nào?', img='lightning strike thunderstorm night',
d='Một tia sét có thể nóng gấp khoảng 5 lần bề mặt Mặt Trời. Vì sao những đám mây dông lại tích được lượng điện khổng lồ, và làm sao để an toàn khi trời mưa giông?',
tags=['thời tiết', 'điện', 'an toàn', 'khí quyển'], src=[W('S%C3%A9t'), E('Lightning'), E('Lightning_safety')],
b='''
**Sét** là một tia lửa điện khổng lồ phóng ra giữa đám mây dông với mặt đất, giữa hai đám mây hoặc ngay bên trong một đám mây. Mỗi giây, trên toàn Trái Đất có khoảng **40–50 tia sét**, tức hơn **1 tỉ tia mỗi năm**.

## Mây dông "nạp điện" ra sao?

Sét sinh ra trong những đám mây dông cao lớn (mây vũ tích), có thể vươn lên tới **12–15 km**. Bên trong mây, luồng khí nóng bốc lên mạnh mang theo giọt nước và tinh thể băng, trong khi những hạt băng nặng hơn (mưa đá nhỏ) rơi xuống.

Khi các hạt này **va chạm** vào nhau, điện tích bị tách ra:

- Tinh thể băng nhỏ, nhẹ thường mang **điện tích dương** và bị đẩy lên **đỉnh mây**.
- Hạt băng nặng hơn mang **điện tích âm**, tập trung ở **phần dưới** của mây.

Phần đáy mây tích điện âm khiến mặt đất bên dưới tích điện dương. Khi chênh lệch điện thế lên tới hàng trăm triệu vôn, không khí – vốn là chất cách điện – bị "đánh thủng" và tia sét lóe lên.

## Một tia sét diễn ra như thế nào?

Từ đáy mây, một dòng điện yếu gọi là **tia tiên đạo** dò dẫm đi xuống theo từng bậc ngoằn ngoèo, mỗi bậc dài vài chục mét. Khi nó tới gần mặt đất, một tia phóng ngược từ cây cao, cột điện hay nóc nhà vọt lên gặp nó. Kênh dẫn điện vừa nối thông, dòng điện cực mạnh – thường khoảng **30.000 ampe**, có khi tới hơn **200.000 ampe** – lao qua trong chưa tới **một phần nghìn giây**. Đó là ánh chớp chói lòa mà ta nhìn thấy.

Nhiều tia sét gồm vài lần phóng điện nối tiếp trên cùng một kênh, nên ta thấy ánh chớp như **nhấp nháy**.

## Nóng gấp 5 lần bề mặt Mặt Trời

Kênh sét chỉ rộng cỡ **vài centimet** nhưng bị đốt nóng tới khoảng **30.000 °C** – gấp khoảng **5 lần** nhiệt độ bề mặt Mặt Trời. Không khí trong kênh **giãn nở đột ngột** như một vụ nổ, tạo ra sóng âm mà ta nghe thành **tiếng sấm**.

Khi sét đánh xuống cát, nhiệt độ cao có thể nung chảy cát thành những ống thủy tinh ngoằn ngoèo gọi là **fulgurite** ("sét hóa đá").

## Sét cũng có ích

Năng lượng của sét **bẻ gãy phân tử nitơ** trong không khí, giúp tạo ra hợp chất nitơ theo nước mưa xuống đất – một loại "phân bón tự nhiên" cho cây. Một số nhà khoa học còn cho rằng sét có thể đã góp phần tạo ra những phân tử hữu cơ đầu tiên trên Trái Đất sơ khai.

## Làm sao tránh bị sét đánh?

Việt Nam nằm trong vùng nhiệt đới, có nhiều ngày dông, nên sét gây thương vong không ít, nhất là với người làm đồng hay đánh cá. Vài nguyên tắc đơn giản:

- **Nghe tiếng sấm là vào nhà.** Nếu nghe được sấm, bạn đã ở đủ gần để bị sét đánh.
- Trú trong **nhà kiên cố** hoặc trong **ô tô** đóng kín cửa. Lớp vỏ kim loại của xe dẫn dòng điện chạy vòng bên ngoài.
- **Không** đứng dưới cây cao đơn độc, không đứng ở nơi trống trải, đỉnh đồi, bãi biển; tránh xa mặt nước.
- Trong nhà, hạn chế dùng thiết bị cắm điện, tránh tắm hoặc đứng gần ống nước kim loại khi đang có dông.
- Chờ khoảng **30 phút** sau tiếng sấm cuối cùng rồi mới ra ngoài.

Người bị sét đánh **không mang điện**, có thể chạm vào an toàn. Hãy gọi cấp cứu **115** ngay và **hô hấp nhân tạo, ép tim** nếu nạn nhân ngừng thở – nhiều người đã được cứu sống nhờ sơ cứu kịp thời.
'''),
]

write(items, '2026-12-11', per_day=3)
