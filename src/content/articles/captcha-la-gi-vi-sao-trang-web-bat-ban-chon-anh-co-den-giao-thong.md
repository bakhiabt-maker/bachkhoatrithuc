---
title: CAPTCHA là gì? Vì sao trang web bắt bạn chọn ảnh có đèn giao thông?
description: '"Tôi không phải người máy" – ô vuông quen thuộc ấy là một bài kiểm tra Turing thu nhỏ giúp phân biệt người thật với phần mềm tự động.'
date: 2026-12-07
category: cong-nghe
imageQuery: CAPTCHA
tags:
  - CAPTCHA
  - bảo mật web
  - bot
  - trí tuệ nhân tạo
sources:
  - name: Wikipedia (English) – CAPTCHA
    url: https://en.wikipedia.org/wiki/CAPTCHA
  - name: Wikipedia (English) – ReCAPTCHA
    url: https://en.wikipedia.org/wiki/ReCAPTCHA
  - name: Wikipedia (English) – Turing test
    url: https://en.wikipedia.org/wiki/Turing_test
images:
  - src: /images/captcha-la-gi-vi-sao-trang-web-bat-ban-chon-anh-co-den-giao-thong/1.jpg
    alt: Captcha zine by Anonymous Press (Karolis Kosas) (2013), included in Library of the Printed Web.
    author: Daysof1971
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Captcha_zine.JPG
  - src: /images/captcha-la-gi-vi-sao-trang-web-bat-ban-chon-anh-co-den-giao-thong/2.jpg
    alt: We can see a few numbers of CAPTCHA fas
    author: Mahdi Kalayeh
    license: CC BY-SA 3.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/3.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:CAPTCHA_fa.jpg
  - src: /images/captcha-la-gi-vi-sao-trang-web-bat-ban-chon-anh-co-den-giao-thong/3.jpg
    alt: A Wikipedia CAPTCHA that says the word "headshits"
    author: Tom Morris
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:CAPTCHA_headshits.jpg
---

Khi đăng ký tài khoản hay đăng nhập nhiều lần, bạn có thể bị yêu cầu gõ lại những chữ cái méo mó, hoặc **chọn tất cả ô có đèn giao thông, xe buýt, vạch qua đường**. Đó là **CAPTCHA**.

## CAPTCHA nghĩa là gì?

CAPTCHA là viết tắt của "**C**ompletely **A**utomated **P**ublic **T**uring test to tell **C**omputers and **H**umans **A**part" – tạm dịch: **bài kiểm tra Turing tự động công khai để phân biệt máy tính và con người**. Thuật ngữ được nhóm nghiên cứu tại Đại học Carnegie Mellon (Mỹ), trong đó có **Luis von Ahn**, đặt ra vào khoảng năm **2000–2003**.

Tên gọi dựa trên **phép thử Turing** do nhà toán học Alan Turing đề xuất năm 1950: một cách đánh giá máy có thể "suy nghĩ" giống người hay không.

<!-- auto-img -->
<figure><img src="/images/captcha-la-gi-vi-sao-trang-web-bat-ban-chon-anh-co-den-giao-thong/2.jpg" alt="We can see a few numbers of CAPTCHA fas" loading="lazy" /><figcaption>We can see a few numbers of CAPTCHA fas. <span class="credit">Ảnh: Mahdi Kalayeh / <a href="https://commons.wikimedia.org/wiki/File:CAPTCHA_fa.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0" rel="nofollow noopener" target="_blank">CC BY-SA 3.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Vì sao cần CAPTCHA?

Các **bot** (phần mềm tự động) có thể:

- Tạo hàng nghìn **tài khoản giả** để spam, lừa đảo.
- **Dò mật khẩu** bằng cách thử liên tục.
- **Mua vé, săn hàng** khuyến mãi tự động, khiến người thật không mua được.
- **Gửi bình luận rác**, quảng cáo tràn lan.

CAPTCHA đặt ra một nhiệm vụ **dễ với người nhưng khó với máy** để chặn bot.

<!-- auto-img -->
<figure><img src="/images/captcha-la-gi-vi-sao-trang-web-bat-ban-chon-anh-co-den-giao-thong/3.jpg" alt="A Wikipedia CAPTCHA that says the word &quot;headshits&quot;" loading="lazy" /><figcaption>A Wikipedia CAPTCHA that says the word &quot;headshits&quot;. <span class="credit">Ảnh: Tom Morris / <a href="https://commons.wikimedia.org/wiki/File:CAPTCHA_headshits.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Từ chữ méo đến "ô vuông thần kỳ"

- **Chữ méo mó**: máy đọc chữ (OCR) thời ấy rất khó nhận diện chữ bị bóp méo, có nhiễu.
- **reCAPTCHA** (2007): người dùng gõ những từ mà máy không đọc được khi **số hóa sách và báo cũ**. Mỗi lần bạn vượt qua, bạn vô tình giúp số hóa sách. Google mua lại reCAPTCHA năm 2009.
- **Chọn hình ảnh**: chọn ô có xe, đèn giao thông… Câu trả lời của người dùng cũng có thể giúp cải thiện dữ liệu cho các hệ thống nhận diện hình ảnh.
- **Ô "Tôi không phải người máy"**: hệ thống phân tích **cách bạn di chuột**, lịch sử duyệt web, thời gian thao tác… để đoán bạn là người hay máy. Nếu "nghi ngờ", mới hiện bài kiểm tra hình ảnh.
- **CAPTCHA vô hình**: nhiều trang hiện nay chấm điểm rủi ro ngầm phía sau, người dùng gần như không thấy gì.

## Cuộc đua với AI

Trí tuệ nhân tạo ngày càng giỏi đọc chữ, nhận diện ảnh, nên nhiều kiểu CAPTCHA cũ đã **bị AI vượt qua** dễ dàng – thậm chí nhanh và chính xác hơn người. Vì vậy, các hệ thống mới dựa nhiều hơn vào **phân tích hành vi** và tín hiệu từ thiết bị, thay vì chỉ một câu đố.

## Lưu ý về khả năng tiếp cận

CAPTCHA hình ảnh có thể gây khó khăn cho **người khiếm thị** hoặc người lớn tuổi. Các trang web tốt nên cung cấp **lựa chọn âm thanh** hoặc phương thức xác minh khác để không bỏ rơi ai.
