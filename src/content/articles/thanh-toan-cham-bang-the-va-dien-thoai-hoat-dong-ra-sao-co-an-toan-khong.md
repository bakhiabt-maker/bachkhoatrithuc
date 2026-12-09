---
title: Thanh toán chạm bằng thẻ và điện thoại hoạt động ra sao? Có an toàn không?
description: Chỉ cần chạm thẻ hay điện thoại vào máy POS là thanh toán xong. Công nghệ NFC và mã thanh toán dùng một lần giúp giao dịch nhanh mà vẫn an toàn.
date: 2026-12-09
category: cong-nghe
imageQuery: contactless payment card terminal
tags:
  - NFC
  - thanh toán không tiếp xúc
  - ngân hàng
sources:
  - name: Wikipedia (English) – Near-field communication
    url: https://en.wikipedia.org/wiki/Near-field_communication
  - name: Wikipedia (English) – Contactless payment
    url: https://en.wikipedia.org/wiki/Contactless_payment
  - name: Wikipedia (English) – Tokenization (data security)
    url: https://en.wikipedia.org/wiki/Tokenization_(data_security)
images:
  - src: /images/thanh-toan-cham-bang-the-va-dien-thoai-hoat-dong-ra-sao-co-an-toan-khong/1.jpg
    alt: キャッシュレス決済の端末。左はクレジットカードやデビットカードでの決済またはタッチ決済、Suicaやnanaco、WAONなどの電子マネーで支払う時に利用する端末、右はコード決済で支払う際に使う読み取り端末。
    author: RuinDig/Yuki Uchida
    license: CC BY 4.0
    licenseUrl: https://creativecommons.org/licenses/by/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Cashless-Payment-Devices_CreditCard-and-Code-payment.jpg
  - src: /images/thanh-toan-cham-bang-the-va-dien-thoai-hoat-dong-ra-sao-co-an-toan-khong/2.jpg
    alt: Tappr Card Reader
    author: SteveMccabe45
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Tappr_Card_Reader_White.jpg
  - src: /images/thanh-toan-cham-bang-the-va-dien-thoai-hoat-dong-ra-sao-co-an-toan-khong/3.jpg
    alt: Kontaktfeld auf der Vorderseite einer Kreditkarte von Mastercard mit elektrischen Kontakten
    author: Bautsch
    license: CC0
    licenseUrl: http://creativecommons.org/publicdomain/zero/1.0/deed.en
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Kontaktfeld.Kreditkarte.EMV-Standard.jpg
---

Ngày nay, ở siêu thị hay cửa hàng tiện lợi, nhiều người chỉ cần **chạm** thẻ ngân hàng hoặc điện thoại vào máy thanh toán. Một tiếng "bíp" là xong. Đằng sau đó là công nghệ **NFC** cùng nhiều lớp bảo mật.

## NFC là gì?

**NFC** (giao tiếp trường gần) là công nghệ truyền dữ liệu không dây ở khoảng cách **rất ngắn**, thường **dưới 4 cm**. Nó dựa trên nguyên lý **cảm ứng điện từ**.

Máy POS phát ra một từ trường nhỏ. Khi thẻ ngân hàng lại gần, ăng-ten cuộn dây giấu trong thẻ nhận năng lượng từ từ trường đó, đủ để **cấp điện cho con chip** trong thẻ hoạt động. Vì vậy, thẻ không cần pin.

Thẻ có biểu tượng **bốn vạch sóng cong** là thẻ hỗ trợ thanh toán không tiếp xúc.



<!-- auto-img -->
<figure><img src="/images/thanh-toan-cham-bang-the-va-dien-thoai-hoat-dong-ra-sao-co-an-toan-khong/2.jpg" alt="Tappr Card Reader" loading="lazy" /><figcaption>Tappr Card Reader. <span class="credit">Ảnh: SteveMccabe45 / <a href="https://commons.wikimedia.org/wiki/File:Tappr_Card_Reader_White.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Mỗi lần chạm là một mã khác nhau

Khi bạn chạm thẻ, chip **không gửi đi** toàn bộ thông tin thẻ như dải từ ngày xưa. Thay vào đó, nó tạo ra một **mã xác thực dùng một lần** cho riêng giao dịch đó. Kẻ gian có lấy được mã này cũng **không dùng lại được**.



<!-- auto-img -->
<figure><img src="/images/thanh-toan-cham-bang-the-va-dien-thoai-hoat-dong-ra-sao-co-an-toan-khong/3.jpg" alt="Kontaktfeld auf der Vorderseite einer Kreditkarte von Mastercard mit elektrischen Kontakten" loading="lazy" /><figcaption>Kontaktfeld auf der Vorderseite einer Kreditkarte von Mastercard mit elektrischen Kontakten. <span class="credit">Ảnh: Bautsch / <a href="https://commons.wikimedia.org/wiki/File:Kontaktfeld.Kreditkarte.EMV-Standard.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="http://creativecommons.org/publicdomain/zero/1.0/deed.en" rel="nofollow noopener" target="_blank">CC0</a></span></figcaption></figure>
<!-- /auto-img -->

## Điện thoại còn an toàn hơn

Khi thêm thẻ vào **Apple Pay, Google Pay** hay **Samsung Pay**, số thẻ thật được thay bằng một **số thẻ đại diện (token)** chỉ dành cho thiết bị đó.

- Cửa hàng **không bao giờ thấy** số thẻ thật của bạn.
- Mỗi lần thanh toán đều cần xác thực bằng **vân tay, khuôn mặt** hoặc mã PIN.
- Nếu mất điện thoại, bạn có thể **xóa token từ xa** mà không cần khóa thẻ.

## Có bị "quẹt trộm" khi đi ngoài đường?

Về lý thuyết, kẻ gian có thể mang máy đọc lại gần ví bạn ở nơi đông người. Nhưng trên thực tế, rủi ro **rất thấp** vì:

- Khoảng cách đọc cực ngắn, phải gần như chạm vào.
- Kẻ gian phải có tài khoản cửa hàng được ngân hàng cấp phép, nên dễ bị truy vết.
- Giao dịch chạm thường có **hạn mức**. Ở Việt Nam, giao dịch vượt hạn mức sẽ yêu cầu nhập PIN.

## Lời khuyên an toàn

- **Bật thông báo biến động số dư** để phát hiện giao dịch lạ ngay lập tức.
- Đặt **hạn mức thanh toán** phù hợp trên ứng dụng ngân hàng.
- Khóa thẻ ngay trên ứng dụng nếu mất thẻ.
- Không đưa thẻ cho người khác cầm đi khuất tầm mắt.
- **Không bao giờ cung cấp mã OTP** cho bất kỳ ai, kể cả người xưng là nhân viên ngân hàng.

NFC còn được dùng để quẹt thẻ đi xe buýt, metro, mở khóa cửa khách sạn và ghép nối nhanh tai nghe với điện thoại.
