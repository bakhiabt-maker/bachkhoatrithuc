---
title: "Mã hóa đầu cuối là gì? Vì sao ngay cả nhà mạng cũng không đọc được tin nhắn?"
description: "Với mã hóa đầu cuối, chỉ người gửi và người nhận giữ chìa khóa giải mã. Máy chủ trung gian chỉ chuyển đi những dãy ký tự vô nghĩa."
date: 2026-12-08
category: cong-nghe
imageQuery: "end-to-end encryption padlock"
tags:
  - "mã hóa"
  - "bảo mật"
  - "tin nhắn"
sources:
  - name: "Wikipedia (English) – End-to-end encryption"
    url: "https://en.wikipedia.org/wiki/End-to-end_encryption"
  - name: "Wikipedia (English) – Public-key cryptography"
    url: "https://en.wikipedia.org/wiki/Public-key_cryptography"
---

Nhiều ứng dụng nhắn tin hiện ghi dòng chữ "Tin nhắn được mã hóa đầu cuối". Điều đó có nghĩa là gì, và nó bảo vệ bạn đến đâu?

## Hai kiểu mã hóa

**Mã hóa trên đường truyền:** tin nhắn được khóa khi đi từ điện thoại tới máy chủ, nhưng máy chủ **mở khóa** ra để xử lý rồi mới khóa lại gửi đi. Công ty vận hành dịch vụ có thể đọc được nội dung.

**Mã hóa đầu cuối (E2EE):** tin nhắn được khóa ngay trên máy người gửi và chỉ được mở trên máy người nhận. Máy chủ ở giữa chỉ thấy **chuỗi ký tự vô nghĩa**.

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
