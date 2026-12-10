---
title: 'Thu phí không dừng: trạm thu phí "nhận ra" xe bạn bằng cách nào?'
description: Xe chỉ cần chạy chậm qua là barie tự mở. Chiếc thẻ dán trên kính không có pin, vậy nó "nói chuyện" với trạm thu phí bằng cách nào?
date: 2026-12-16
category: cong-nghe
imageQuery: electronic toll collection
tags:
  - điện
  - viễn thông
  - Việt Nam
sources:
  - name: Wikipedia (English) – Electronic toll collection
    url: https://en.wikipedia.org/wiki/Electronic_toll_collection
  - name: Wikipedia (English) – Radio-frequency identification
    url: https://en.wikipedia.org/wiki/Radio-frequency_identification
  - name: Wikipedia (English) – Toll road
    url: https://en.wikipedia.org/wiki/Toll_road
images:
  - src: /images/thu-phi-khong-dung-tram-thu-phi-nhan-ra-xe-ban-bang-cach-nao/1.jpg
    alt: Một trạm thu phí trên đường cao tốc
    author: Zeitblick
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Electronic_toll_collection_Traffic_detection_Bosrucktunnel_(road)_03.jpg
  - src: /images/thu-phi-khong-dung-tram-thu-phi-nhan-ra-xe-ban-bang-cach-nao/2.png
    alt: Tờ hướng dẫn dán thẻ thu phí điện tử FasTrak trên kính xe (Mỹ)
    author: Transportation Corridor Agencies
    license: Public domain
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:FasTrak_Sticker_Brochure.png
  - src: /images/thu-phi-khong-dung-tram-thu-phi-nhan-ra-xe-ban-bang-cach-nao/3.jpg
    alt: Thiết bị thu phí điện tử ETC 2.0 gắn trong ô tô ở Nhật Bản
    author: Kalmarle
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:ETC_2.0.jpg
---

Ở Việt Nam, từ năm 2022 các trạm trên đường cao tốc dần chuyển sang **thu phí không dừng** (ETC – Electronic Toll Collection). Xe dán một chiếc **thẻ nhỏ trên kính chắn gió**, chạy chậm qua làn, barie tự mở và tiền tự trừ vào tài khoản. Toàn bộ quá trình chỉ mất chưa đầy một giây.

## Chiếc thẻ không có pin

Thẻ dán trên kính (thường gọi là **thẻ eTag**) dùng công nghệ **RFID** – nhận dạng bằng sóng vô tuyến. Bên trong là một **con chip rất nhỏ** nối với một **ăng-ten** mỏng, tất cả ép trong lớp nhãn dán.

Điều thú vị là thẻ **không hề có pin**. Vậy nó lấy năng lượng ở đâu?


<!-- auto-img -->
<figure><img src="/images/thu-phi-khong-dung-tram-thu-phi-nhan-ra-xe-ban-bang-cach-nao/2.png" alt="Tờ hướng dẫn dán thẻ thu phí điện tử FasTrak trên kính xe (Mỹ)" loading="lazy" /><figcaption>Tờ hướng dẫn dán thẻ thu phí điện tử FasTrak trên kính xe (Mỹ). <span class="credit">Ảnh: Transportation Corridor Agencies / <a href="https://commons.wikimedia.org/wiki/File:FasTrak_Sticker_Brochure.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, Public domain</span></figcaption></figure>
<!-- /auto-img -->

## Trạm thu phí "đánh thức" chiếc thẻ

Phía trên mỗi làn thu phí có **đầu đọc** với ăng-ten phát sóng vô tuyến liên tục, ở dải tần **UHF** (khoảng 860–960 MHz). Khi xe tiến vào làn:

1. Sóng vô tuyến từ đầu đọc chạm vào ăng-ten của thẻ, tạo ra một **dòng điện cảm ứng nhỏ** – đủ để "đánh thức" con chip.
2. Chip gửi lại **mã định danh** của nó bằng cách thay đổi cách ăng-ten phản xạ sóng (kỹ thuật gọi là **tán xạ ngược**), giống như dùng gương để nháy đèn ra tín hiệu.
3. Đầu đọc nhận mã, gửi về **máy chủ** để tra tài khoản gắn với xe, trừ tiền và ra lệnh mở barie.

Thẻ chỉ chứa một **dãy số định danh**, không chứa tiền hay thông tin cá nhân. Tiền nằm trong **tài khoản giao thông** liên kết với ngân hàng hoặc ví điện tử.


<!-- auto-img -->
<figure><img src="/images/thu-phi-khong-dung-tram-thu-phi-nhan-ra-xe-ban-bang-cach-nao/3.jpg" alt="Thiết bị thu phí điện tử ETC 2.0 gắn trong ô tô ở Nhật Bản" loading="lazy" /><figcaption>Thiết bị thu phí điện tử ETC 2.0 gắn trong ô tô ở Nhật Bản. <span class="credit">Ảnh: Kalmarle / <a href="https://commons.wikimedia.org/wiki/File:ETC_2.0.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Camera làm "người kiểm tra"

Cùng lúc đó, **camera** chụp biển số xe. Hệ thống đối chiếu biển số với mã thẻ để phát hiện trường hợp dán thẻ của xe này lên xe khác, hoặc xe không có thẻ đi nhầm làn. Một số nước còn thu phí hoàn toàn bằng camera đọc biển số, không cần thẻ.

## Vì sao đôi khi barie không mở?

Một vài nguyên nhân thường gặp:

- **Thẻ dán sai vị trí**, bị bong, gấp nếp hoặc ăng-ten bên trong bị hỏng.
- **Phim cách nhiệt có lớp kim loại** trên kính có thể chặn bớt sóng vô tuyến.
- **Tài khoản không đủ tiền** hoặc chưa liên kết.
- Xe chạy **quá nhanh** hoặc **bám quá sát** xe trước.

## RFID có mặt ở khắp nơi

Công nghệ RFID không chỉ dùng ở trạm thu phí. Nó có trong **tem chống trộm** ở siêu thị, **thẻ ra vào** tòa nhà, thẻ thư viện, chip gắn cho thú cưng, và việc theo dõi hàng hóa trong kho. **Hộ chiếu điện tử** và **thẻ căn cước gắn chip** dùng một biến thể tầm rất ngắn (NFC), chỉ đọc được khi đặt sát đầu đọc.

Thu phí điện tử cũng không mới trên thế giới: **Na Uy** đã dùng từ cuối thập niên 1980, còn **Singapore** từ năm 1998 đã thu phí tự động khi xe đi vào trung tâm thành phố giờ cao điểm.

## Lợi ích lớn nhất: không phải dừng lại

Mỗi lần xe phanh, dừng rồi tăng tốc trở lại đều **tốn nhiên liệu**, xả nhiều khí thải và gây ùn tắc. Thu phí không dừng giúp một làn xe thông qua **nhiều xe hơn hẳn** so với thu phí bằng tiền mặt, giảm hàng dài xe chờ ở trạm vào những dịp lễ Tết. Một chiếc nhãn dán nhỏ, không có pin, đang giúp giao thông trôi chảy hơn mỗi ngày.
