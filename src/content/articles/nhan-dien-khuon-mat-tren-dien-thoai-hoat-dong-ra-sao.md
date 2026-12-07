---
title: Nhận diện khuôn mặt trên điện thoại hoạt động ra sao?
description: Một số điện thoại chiếu hàng chục nghìn chấm hồng ngoại để dựng bản đồ 3D khuôn mặt, nên không bị đánh lừa bởi một tấm ảnh.
date: 2026-11-29
category: cong-nghe
imageQuery: facial recognition system
tags:
  - nhận diện khuôn mặt
  - sinh trắc học
  - bảo mật
sources:
  - name: Wikipedia (English) – Facial recognition system
    url: https://en.wikipedia.org/wiki/Facial_recognition_system
  - name: Wikipedia (English) – Face ID
    url: https://en.wikipedia.org/wiki/Face_ID
images:
  - src: /images/nhan-dien-khuon-mat-tren-dien-thoai-hoat-dong-ra-sao/1.jpg
    alt: On August 1st, 2017 a field test on face recognition was started at the Berlin Südkreuz railway station
    author: This image is a work by Wikipedia and Wikimedia Commons user C.Suthorn. When reu
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Face_Recognition_Field_Test_at_S%C3%BCdkreuz_12.jpg
  - src: /images/nhan-dien-khuon-mat-tren-dien-thoai-hoat-dong-ra-sao/2.png
    alt: Flat Recognition Facial Face Woman System
    author: teguhjatipras
    license: CC0
    licenseUrl: http://creativecommons.org/publicdomain/zero/1.0/deed.en
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Face_Recognition_3252983.png
  - src: /images/nhan-dien-khuon-mat-tren-dien-thoai-hoat-dong-ra-sao/3.jpg
    alt: Illustration depicting Facebook use of facial recognition.
    author: Gibrán Aquino
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Meta_limita_el_reconocimiento_facial_en_Facebook,_pero_seguir%C3%A1_us%C3%A1ndolo_en_sus_futuros_productos.jpg
---

Chỉ cần nhìn vào màn hình, điện thoại đã mở khóa. Công nghệ nhận diện khuôn mặt nay có mặt khắp nơi: từ điện thoại, cửa ra vào tòa nhà, sân bay đến thanh toán. Nhưng không phải hệ thống nào cũng giống nhau.

## Hai cách "nhìn" khuôn mặt

**1. Nhận diện 2D bằng camera thường.** Camera trước chụp ảnh khuôn mặt, phần mềm tìm vị trí mắt, mũi, miệng và so sánh với ảnh đã lưu. Cách này rẻ, nhưng ở một số máy đời cũ có thể bị đánh lừa bằng ảnh chụp hoặc video.

**2. Nhận diện 3D.** Một số điện thoại có cụm cảm biến chuyên dụng:

- Bộ chiếu **hàng chục nghìn chấm hồng ngoại** vô hình lên khuôn mặt.
- Camera hồng ngoại ghi lại cách các chấm biến dạng theo độ lồi lõm của khuôn mặt, từ đó dựng bản đồ độ sâu 3D.
- Đèn hồng ngoại giúp nhận diện cả trong bóng tối.

Vì đo được độ sâu, hệ thống 3D khó bị đánh lừa bằng ảnh phẳng hơn rất nhiều.

<!-- auto-img -->
<figure><img src="/images/nhan-dien-khuon-mat-tren-dien-thoai-hoat-dong-ra-sao/2.png" alt="Flat Recognition Facial Face Woman System" loading="lazy" /><figcaption>Flat Recognition Facial Face Woman System. <span class="credit">Ảnh: teguhjatipras / <a href="https://commons.wikimedia.org/wiki/File:Face_Recognition_3252983.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="http://creativecommons.org/publicdomain/zero/1.0/deed.en" rel="nofollow noopener" target="_blank">CC0</a></span></figcaption></figure>
<!-- /auto-img -->

## Từ khuôn mặt thành con số

Dù dùng cách nào, hệ thống không lưu "ảnh chân dung" để so sánh. Một mạng nơ-ron (trí tuệ nhân tạo) chuyển khuôn mặt thành một **dãy số đặc trưng**, giống như "dấu vân tay toán học". Khi mở khóa, dãy số mới được so với dãy đã lưu; nếu đủ giống thì chấp nhận.

Trên điện thoại hiện đại, dữ liệu này thường được mã hóa và lưu trong vùng bảo mật riêng của chip, không gửi lên máy chủ.

<!-- auto-img -->
<figure><img src="/images/nhan-dien-khuon-mat-tren-dien-thoai-hoat-dong-ra-sao/3.jpg" alt="Illustration depicting Facebook use of facial recognition." loading="lazy" /><figcaption>Illustration depicting Facebook use of facial recognition. <span class="credit">Ảnh: Gibrán Aquino / <a href="https://commons.wikimedia.org/wiki/File:Meta_limita_el_reconocimiento_facial_en_Facebook,_pero_seguir%C3%A1_us%C3%A1ndolo_en_sus_futuros_productos.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Có chính xác không?

Các hãng thường công bố tỷ lệ người lạ mở khóa được rất thấp, cỡ một phần triệu với hệ thống 3D. Tuy vậy, anh chị em sinh đôi cùng trứng hoặc trẻ em (khuôn mặt chưa phát triển hoàn chỉnh) có thể khiến hệ thống nhầm lẫn.

## Những lo ngại

Nhận diện khuôn mặt ở nơi công cộng đặt ra câu hỏi về **quyền riêng tư**: ai thu thập dữ liệu, lưu trữ bao lâu, dùng vào việc gì. Một số nghiên cứu cũng cho thấy các hệ thống cũ có độ chính xác khác nhau giữa các nhóm người. Nhiều quốc gia đang xây dựng luật để quản lý việc sử dụng công nghệ này.
