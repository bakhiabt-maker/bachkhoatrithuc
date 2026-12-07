---
title: GPS biết vị trí của bạn bằng cách nào?
description: Điện thoại nhận tín hiệu thời gian từ ít nhất bốn vệ tinh rồi tính khoảng cách để xác định vị trí. Thuyết tương đối của Einstein cũng góp mặt trong đó.
date: 2026-11-30
category: cong-nghe
imageQuery: GPS satellite navigation
tags:
  - gps
  - vệ tinh
  - định vị
sources:
  - name: Wikipedia (English) – Global Positioning System
    url: https://en.wikipedia.org/wiki/Global_Positioning_System
  - name: GPS.gov
    url: https://www.gps.gov/systems/gps/
images:
  - src: /images/gps-biet-vi-tri-cua-ban-bang-cach-nao/1.jpg
    alt: GPS receivers from Trimble, Garmin und Leica
    author: User:Stefan Kühn
    license: CC BY 3.0
    licenseUrl: https://creativecommons.org/licenses/by/3.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:GPS_Receivers.jpg
  - src: /images/gps-biet-vi-tri-cua-ban-bang-cach-nao/2.png
    alt: Drawing showing the main components of the first generation ("Block 1") of the NAVSTAR satellites of the Global Positioning System (GPS)
    author: JOHN T. GREENWOOD
    license: Public domain
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:GPS_Block1_ExplodedView.png
  - src: /images/gps-biet-vi-tri-cua-ban-bang-cach-nao/3.png
    alt: A National Geodetic Survey GPS antenna and receiver at an altitude of 14,266 feet (4,348 meters) on Mount Blue Sky in Colorado.
    author: Brian Shaw/NOAA National Geodetic Survey
    license: Public domain
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:GPS_antenna_and_receiver_Mount_Blue_Sky_Colorado_23_August_2023.png
---

Mở bản đồ trên điện thoại, chấm xanh hiện ngay đúng chỗ bạn đứng. Điện thoại không gửi gì lên vệ tinh cả. Nó chỉ **lắng nghe**.

## Chòm vệ tinh trên đầu

Hệ thống GPS của Mỹ gồm khoảng 30 vệ tinh hoạt động, bay ở độ cao khoảng 20.200 km. Chúng được bố trí để ở bất kỳ đâu trên Trái Đất, lúc nào cũng có ít nhất 4 vệ tinh "nhìn thấy" bạn. Mỗi vệ tinh mang đồng hồ nguyên tử cực chính xác và liên tục phát tín hiệu: "Tôi là vệ tinh số X, bây giờ là thời điểm Y".


<!-- auto-img -->
<figure><img src="/images/gps-biet-vi-tri-cua-ban-bang-cach-nao/2.png" alt="Drawing showing the main components of the first generation (&quot;Block 1&quot;) of the NAVSTAR satellites of the Global Positioning System (GPS)" loading="lazy" /><figcaption>Drawing showing the main components of the first generation (&quot;Block 1&quot;) of the NAVSTAR satellites of the Global Positioning System (GPS). <span class="credit">Ảnh: JOHN T. GREENWOOD / <a href="https://commons.wikimedia.org/wiki/File:GPS_Block1_ExplodedView.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, Public domain</span></figcaption></figure>
<!-- /auto-img -->

## Đo khoảng cách bằng thời gian

Tín hiệu đi với tốc độ ánh sáng. Điện thoại so thời điểm tín hiệu được phát với lúc nhận, suy ra tín hiệu đã đi bao lâu, từ đó tính **khoảng cách** tới vệ tinh. Biết khoảng cách tới một vệ tinh, bạn nằm đâu đó trên một mặt cầu. Với ba vệ tinh, các mặt cầu giao nhau tại một điểm. Vệ tinh thứ tư giúp hiệu chỉnh sai số đồng hồ của điện thoại. Phương pháp này gọi là **định vị đa điểm**.


<!-- auto-img -->
<figure><img src="/images/gps-biet-vi-tri-cua-ban-bang-cach-nao/3.png" alt="A National Geodetic Survey GPS antenna and receiver at an altitude of 14,266 feet (4,348 meters) on Mount Blue Sky in Colorado." loading="lazy" /><figcaption>A National Geodetic Survey GPS antenna and receiver at an altitude of 14,266 feet (4,348 meters) on Mount Blue Sky in Colorado. <span class="credit">Ảnh: Brian Shaw/NOAA National Geodetic Survey / <a href="https://commons.wikimedia.org/wiki/File:GPS_antenna_and_receiver_Mount_Blue_Sky_Colorado_23_August_2023.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, Public domain</span></figcaption></figure>
<!-- /auto-img -->

## Einstein trong túi quần bạn

Vì ánh sáng đi khoảng 300.000 km mỗi giây, sai một phần triệu giây là sai khoảng 300 mét. Thuyết tương đối cho thấy đồng hồ trên vệ tinh chạy khác dưới mặt đất: chậm đi do bay nhanh, nhanh lên do lực hấp dẫn yếu hơn. Tổng cộng, đồng hồ vệ tinh nhanh hơn khoảng **38 micro giây mỗi ngày**. Nếu không hiệu chỉnh, sai số định vị sẽ tích lũy khoảng 10 km mỗi ngày.

## Không chỉ có GPS

Ngoài GPS của Mỹ còn có GLONASS (Nga), Galileo (châu Âu) và BeiDou (Trung Quốc). Điện thoại hiện đại thường dùng nhiều hệ cùng lúc, kết hợp sóng Wi-Fi và trạm điện thoại để định vị nhanh và chính xác hơn, đặc biệt trong đô thị nhiều nhà cao tầng.
