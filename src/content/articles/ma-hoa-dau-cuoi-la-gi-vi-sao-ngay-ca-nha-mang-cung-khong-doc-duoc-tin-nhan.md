---
title: Mã hóa đầu cuối là gì? Vì sao ngay cả nhà mạng cũng không đọc được tin nhắn?
description: Với mã hóa đầu cuối, chỉ người gửi và người nhận giữ chìa khóa giải mã. Máy chủ trung gian chỉ chuyển đi những dãy ký tự vô nghĩa.
date: 2026-06-29
category: cong-nghe
imageQuery: public key cryptography
tags:
  - mã hóa
  - bảo mật
  - tin nhắn
sources:
  - name: Wikipedia (English) – End-to-end encryption
    url: https://en.wikipedia.org/wiki/End-to-end_encryption
  - name: Wikipedia (English) – Public-key cryptography
    url: https://en.wikipedia.org/wiki/Public-key_cryptography
images:
  - src: /images/ma-hoa-dau-cuoi-la-gi-vi-sao-ngay-ca-nha-mang-cung-khong-doc-duoc-tin-nhan/1.png
    alt: Mã hóa và giải mã tài liệu bằng mật mã bất đối xứng (khóa công khai)
    author: MarcT0K (icons by JGraph)
    license: CC BY 4.0
    licenseUrl: https://creativecommons.org/licenses/by/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Asymmetric_encryption_scheme.png
  - src: /images/ma-hoa-dau-cuoi-la-gi-vi-sao-ngay-ca-nha-mang-cung-khong-doc-duoc-tin-nhan/3.jpg
    alt: "Mật mã bất đối xứng dùng cặp khóa: khóa công khai và khóa bí mật"
    author: Exey Panteleev from Moscow, Russia
    license: CC BY 2.0
    licenseUrl: https://creativecommons.org/licenses/by/2.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Asymmetrical_cryptography_(36848396625).jpg
---

Nhiều ứng dụng nhắn tin hiện ghi dòng chữ "Tin nhắn được mã hóa đầu cuối". Điều đó có nghĩa là gì, và nó bảo vệ bạn đến đâu?

## Hai kiểu mã hóa

**Mã hóa trên đường truyền:** tin nhắn được khóa khi đi từ điện thoại tới máy chủ, nhưng máy chủ **mở khóa** ra để xử lý rồi mới khóa lại gửi đi. Công ty vận hành dịch vụ có thể đọc được nội dung.

**Mã hóa đầu cuối (E2EE):** tin nhắn được khóa ngay trên máy người gửi và chỉ được mở trên máy người nhận. Máy chủ ở giữa chỉ thấy **chuỗi ký tự vô nghĩa**.


<!-- auto-img -->
<figure><img src="/images/ma-hoa-dau-cuoi-la-gi-vi-sao-ngay-ca-nha-mang-cung-khong-doc-duoc-tin-nhan/3.jpg" alt="Mật mã bất đối xứng dùng cặp khóa: khóa công khai và khóa bí mật" loading="lazy" /><figcaption>Mật mã bất đối xứng dùng cặp khóa: khóa công khai và khóa bí mật. <span class="credit">Ảnh: Exey Panteleev from Moscow, Russia / <a href="https://commons.wikimedia.org/wiki/File:Asymmetrical_cryptography_(36848396625).jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/2.0" rel="nofollow noopener" target="_blank">CC BY 2.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Bí quyết: cặp chìa khóa công khai và riêng tư

E2EE dựa trên **mật mã khóa công khai**. Mỗi thiết bị tạo ra một cặp khóa:

- **Khóa công khai** có thể đưa cho bất kỳ ai. Nó giống chiếc ổ khóa đang mở.
- **Khóa riêng tư** chỉ nằm trên máy bạn. Nó là chiếc chìa duy nhất mở được ổ khóa đó.

Khi bạn nhắn tin cho bạn bè, ứng dụng dùng khóa công khai của họ để khóa tin nhắn. Chỉ khóa riêng tư trên điện thoại của họ mới mở được. Vì khóa riêng tư không bao giờ rời thiết bị, công ty cung cấp dịch vụ cũng không có chìa.

Nhiều ứng dụng như WhatsApp và Signal dùng **giao thức Signal**, còn liên tục thay khóa mới cho từng tin nhắn. Nếu một khóa bị lộ, các tin nhắn cũ vẫn an toàn.


## E2EE không bảo vệ được gì?

- **Điện thoại bị mở khóa** hoặc nhiễm mã độc: kẻ xấu đọc tin nhắn ngay trên màn hình.
- **Bản sao lưu** lên đám mây có thể không được mã hóa đầu cuối nếu bạn chưa bật tùy chọn này.
- **Siêu dữ liệu** như ai nhắn cho ai, lúc nào vẫn có thể bị thu thập.
- Người nhận vẫn có thể **chụp màn hình** và chia sẻ.

## Lời khuyên

Hãy đặt mã khóa màn hình mạnh, bật mã hóa cho bản sao lưu nếu ứng dụng hỗ trợ, và kiểm tra **mã an toàn** với người quan trọng khi cần trao đổi thông tin nhạy cảm.
