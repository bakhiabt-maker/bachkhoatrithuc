---
title: Drone giữ thăng bằng và bay lơ lửng như thế nào?
description: Một chiếc drone bốn cánh không có bánh lái hay cánh đuôi. Nó điều khiển mọi chuyển động chỉ bằng cách thay đổi tốc độ của từng cánh quạt, hàng trăm lần mỗi giây.
date: 2026-12-08
category: cong-nghe
imageQuery: quadcopter drone flying
tags:
  - drone
  - flycam
  - cảm biến
sources:
  - name: Wikipedia (English) – Quadcopter
    url: https://en.wikipedia.org/wiki/Quadcopter
  - name: Wikipedia (English) – Unmanned aerial vehicle
    url: https://en.wikipedia.org/wiki/Unmanned_aerial_vehicle
  - name: Wikipedia (English) – Inertial measurement unit
    url: https://en.wikipedia.org/wiki/Inertial_measurement_unit
images:
  - src: /images/drone-giu-thang-bang-va-bay-lo-lung-nhu-the-nao/1.jpg
    alt: A quadcopter camera drone in flight.
    author: Josh Sorenson
    license: CC0
    licenseUrl: http://creativecommons.org/publicdomain/zero/1.0/deed.en
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Quadcopter_camera_drone_in_flight.jpg
  - src: /images/drone-giu-thang-bang-va-bay-lo-lung-nhu-the-nao/2.png
    alt: Programming and testing autonomous quadcopter before flying
    author: Mais Jamal, Youshaa Murhij, Zain Alabiden Ali
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Programming_Autonomous_Quadcopter_02.png
  - src: /images/drone-giu-thang-bang-va-bay-lo-lung-nhu-the-nao/3.jpg
    alt: Programming autonomous quadcopter, preparing for the next flying experiment
    author: Mais Jamal, Youshaa Murhij, Zain Alabiden Ali
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Autonomous_Quadcopter_Project_01.jpg
---

Drone, hay **flycam**, ngày nay được dùng để quay phim cưới, phun thuốc trừ sâu, giao hàng và trình diễn ánh sáng. Điều kỳ diệu là một chiếc drone bốn cánh có thể đứng yên giữa không trung dù gió thổi.

## Bốn cánh quạt, hai chiều quay

Drone phổ biến nhất là loại **bốn cánh** (quadcopter). Điểm quan trọng: hai cánh quay **theo chiều kim đồng hồ**, hai cánh còn lại quay **ngược chiều**, xếp chéo nhau.

Mỗi cánh quạt khi quay không chỉ tạo lực nâng mà còn tạo một lực xoắn làm thân máy có xu hướng quay ngược lại. Hai cặp cánh quay ngược chiều giúp các lực xoắn **triệt tiêu nhau**, giữ cho drone không xoay vòng.

<!-- auto-img -->
<figure><img src="/images/drone-giu-thang-bang-va-bay-lo-lung-nhu-the-nao/2.png" alt="Programming and testing autonomous quadcopter before flying" loading="lazy" /><figcaption>Programming and testing autonomous quadcopter before flying. <span class="credit">Ảnh: Mais Jamal, Youshaa Murhij, Zain Alabiden Ali / <a href="https://commons.wikimedia.org/wiki/File:Programming_Autonomous_Quadcopter_02.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Điều khiển chỉ bằng tốc độ cánh

Drone không có bánh lái. Mọi chuyển động đều do **thay đổi tốc độ** của từng cánh:

- **Bay lên/hạ xuống:** cả bốn cánh cùng tăng hoặc giảm tốc.
- **Nghiêng tới trước:** hai cánh sau quay nhanh hơn hai cánh trước, thân máy chúi về trước và lực đẩy kéo drone đi tới.
- **Sang trái/phải:** tương tự, thay đổi tốc độ giữa hai bên.
- **Xoay tại chỗ:** tăng tốc cặp cánh quay cùng chiều và giảm tốc cặp còn lại, lực xoắn mất cân bằng làm drone xoay.

<!-- auto-img -->
<figure><img src="/images/drone-giu-thang-bang-va-bay-lo-lung-nhu-the-nao/3.jpg" alt="Programming autonomous quadcopter, preparing for the next flying experiment" loading="lazy" /><figcaption>Programming autonomous quadcopter, preparing for the next flying experiment. <span class="credit">Ảnh: Mais Jamal, Youshaa Murhij, Zain Alabiden Ali / <a href="https://commons.wikimedia.org/wiki/File:Autonomous_Quadcopter_Project_01.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Bộ não và các giác quan

Con người không thể tự điều chỉnh bốn động cơ nhanh đến mức giữ drone ổn định. Việc này do **bộ điều khiển bay** đảm nhận, với các cảm biến:

- **Con quay hồi chuyển và gia tốc kế:** đo độ nghiêng và chuyển động hàng trăm đến hàng nghìn lần mỗi giây.
- **Khí áp kế:** đo độ cao dựa vào áp suất không khí.
- **GPS và la bàn:** xác định vị trí, giúp drone **tự giữ vị trí** khi có gió và **tự bay về** điểm cất cánh khi mất sóng hoặc sắp hết pin.
- **Cảm biến tránh vật cản:** camera hoặc cảm biến hồng ngoại ở các mặt máy.

Bộ điều khiển liên tục so sánh trạng thái thực tế với trạng thái mong muốn và điều chỉnh tốc độ từng động cơ.

## Ứng dụng tại Việt Nam

- **Nông nghiệp:** drone phun thuốc, rải phân, gieo hạt trên đồng lúa miền Tây, nhanh hơn nhiều lần so với làm thủ công.
- **Trình diễn ánh sáng:** hàng nghìn drone xếp hình trên bầu trời trong các dịp lễ lớn.
- **Cứu hộ, khảo sát:** kiểm tra đường điện, cầu, theo dõi sạt lở, tìm người mất tích.

## Lưu ý pháp luật

Tại Việt Nam, bay flycam cần tuân thủ quy định về quản lý tàu bay không người lái, không bay gần **sân bay, khu quân sự** và khu vực cấm bay. Hãy tìm hiểu quy định và xin phép khi cần trước khi cất cánh.
