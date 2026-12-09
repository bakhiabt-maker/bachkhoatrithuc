---
title: Vì sao bánh xe trong video đôi khi như đang quay ngược?
description: Xe chạy về phía trước nhưng bánh xe trên video lại quay chậm, đứng yên hoặc quay ngược. Đây là "hiệu ứng bánh xe ngựa", sinh ra từ cách máy quay ghi hình.
date: 2026-12-08
category: kham-pha
imageQuery: wagon-wheel effect
tags:
  - ảo ảnh
  - video
  - vật lý
sources:
  - name: Wikipedia (English) – Wagon-wheel effect
    url: https://en.wikipedia.org/wiki/Wagon-wheel_effect
  - name: Wikipedia (English) – Stroboscopic effect
    url: https://en.wikipedia.org/wiki/Stroboscopic_effect
  - name: Wikipedia (English) – Aliasing
    url: https://en.wikipedia.org/wiki/Aliasing
images:
  - src: /images/vi-sao-banh-xe-trong-video-doi-khi-nhu-dang-quay-nguoc/1.jpg
    alt: This illusion only occurs when this rotating disc is recorded with a camera.
    author: Pixelmaniac pictures ( Leave a reply )
    license: Public domain
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Wagon-wheel_effect.jpg
  - src: /images/vi-sao-banh-xe-trong-video-doi-khi-nhu-dang-quay-nguoc/2.jpg
    alt: A bouncing ball captured with a stroboscopic flash at 25 images per second.
    author: MichaelMaggs Edit by Richard Bartz
    license: CC BY-SA 3.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/3.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Bouncing_ball_strobe_edit.jpg
  - src: /images/vi-sao-banh-xe-trong-video-doi-khi-nhu-dang-quay-nguoc/3.jpg
    alt: Digital Clock Display reading 20250709 131211 with Rolling Shutter Effect
    author: TheresNothingOutThere
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Digital_Clock_Display_reading_20250709_131211_with_Rolling_Shutter_Effect.jpg
---

Trong những bộ phim cao bồi cũ, bánh xe ngựa đang lao nhanh lại có vẻ như **quay ngược chiều**. Bạn cũng có thể thấy hiện tượng này khi quay video bánh xe ô tô, cánh quạt hay cánh máy bay trực thăng. Nó được gọi là **hiệu ứng bánh xe ngựa**.

## Video thực chất là chuỗi ảnh tĩnh

Máy quay không ghi lại chuyển động liên tục. Nó chụp **nhiều bức ảnh tĩnh** mỗi giây, thường là **24, 30 hoặc 60 khung hình/giây**. Khi phát lại nhanh, não ta "nối" các ảnh lại và cảm nhận như chuyển động liền mạch.

<!-- auto-img -->
<figure><img src="/images/vi-sao-banh-xe-trong-video-doi-khi-nhu-dang-quay-nguoc/2.jpg" alt="A bouncing ball captured with a stroboscopic flash at 25 images per second." loading="lazy" /><figcaption>A bouncing ball captured with a stroboscopic flash at 25 images per second. <span class="credit">Ảnh: MichaelMaggs Edit by Richard Bartz / <a href="https://commons.wikimedia.org/wiki/File:Bouncing_ball_strobe_edit.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0" rel="nofollow noopener" target="_blank">CC BY-SA 3.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Bánh xe "đánh lừa" máy quay

Hãy tưởng tượng một bánh xe có **các nan** giống nhau, cách đều. Máy quay chụp 24 hình/giây.

- **Trường hợp 1:** giữa hai lần chụp, bánh xe quay đúng **khoảng cách giữa hai nan**. Mỗi khung hình, một nan mới nằm đúng chỗ nan cũ. Bánh xe trông như **đứng yên**.
- **Trường hợp 2:** bánh xe quay **gần đủ** khoảng cách giữa hai nan, thiếu một chút. Não thấy nan "lùi lại" một chút mỗi khung hình, nên bánh xe trông như **quay ngược chậm rãi**.
- **Trường hợp 3:** bánh xe quay **hơn** một chút. Nó trông như quay **xuôi chậm**.

Não bộ luôn chọn cách giải thích **đơn giản nhất**: một nan di chuyển một quãng ngắn, chứ không phải nan nhảy gần một vòng.

Trong kỹ thuật xử lý tín hiệu, hiện tượng này gọi là **răng cưa** (aliasing), xảy ra khi tần số lấy mẫu không đủ cao so với tốc độ của vật chuyển động.

<!-- auto-img -->
<figure><img src="/images/vi-sao-banh-xe-trong-video-doi-khi-nhu-dang-quay-nguoc/3.jpg" alt="Digital Clock Display reading 20250709 131211 with Rolling Shutter Effect" loading="lazy" /><figcaption>Digital Clock Display reading 20250709 131211 with Rolling Shutter Effect. <span class="credit">Ảnh: TheresNothingOutThere / <a href="https://commons.wikimedia.org/wiki/File:Digital_Clock_Display_reading_20250709_131211_with_Rolling_Shutter_Effect.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Cánh quạt máy bay "uốn cong"

Nhiều điện thoại dùng cảm biến quét ảnh **từng dòng từ trên xuống** thay vì chụp cả khung hình một lúc. Khi quay cánh quạt máy bay đang quay nhanh, mỗi dòng ghi nhận cánh quạt ở một vị trí khác nhau, khiến cánh quạt trông **cong queo, đứt đoạn** kỳ lạ. Đây là hiệu ứng **"màn trập cuộn"**.

## Có thấy được bằng mắt thường?

Đáng ngạc nhiên là có. Dưới **đèn huỳnh quang** hoặc một số đèn LED nhấp nháy theo tần số điện lưới (50 lần/giây ở Việt Nam), quạt trần hay máy tiện có thể trông như đứng yên hoặc quay chậm. Đây là **hiệu ứng hoạt nghiệm**.

Hiện tượng này từng gây **tai nạn** trong nhà máy khi công nhân tưởng máy đã ngừng quay. Vì vậy, xưởng sản xuất thường dùng đèn đặc biệt hoặc nhiều nguồn sáng khác pha.

Kỳ lạ hơn, một số người vẫn thấy hiệu ứng bánh xe quay ngược dưới **ánh sáng Mặt Trời liên tục**. Nguyên nhân hiện tượng này vẫn đang được các nhà khoa học thần kinh tranh luận.

## Ứng dụng

Nguyên lý hoạt nghiệm được dùng trong **đèn chớp kiểm tra** động cơ, giúp thợ máy "đóng băng" chuyển động của các bộ phận đang quay để kiểm tra mà không cần tắt máy.
