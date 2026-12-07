---
title: Biểu tượng ổ khóa trên trình duyệt có ý nghĩa gì? Mã hóa HTTPS hoạt động ra sao
description: HTTPS mã hóa dữ liệu giữa bạn và trang web, để người ở giữa không đọc trộm được. Nhưng ổ khóa không có nghĩa trang web đó đáng tin.
date: 2026-11-30
category: cong-nghe
imageQuery: HTTPS padlock address bar
tags:
  - https
  - mã hóa
  - an toàn mạng
sources:
  - name: Wikipedia (English) – HTTPS
    url: https://en.wikipedia.org/wiki/HTTPS
  - name: Wikipedia (English) – Public-key cryptography
    url: https://en.wikipedia.org/wiki/Public-key_cryptography
images:
  - src: /images/bieu-tuong-o-khoa-tren-trinh-duyet-co-y-nghia-gi-ma-hoa-https-hoat-dong-ra-sao/1.jpg
    alt: HTTPS and padlock in web broser website address bar.
    author: Santeri Viinamäki
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:HTTPS_and_padlock_in_website_address_bar.jpg
  - src: /images/bieu-tuong-o-khoa-tren-trinh-duyet-co-y-nghia-gi-ma-hoa-https-hoat-dong-ra-sao/2.jpg
    alt: Caged tiger at the Los Angeles Zoo, ca.1920 Photograph of a caged tiger at the Los Angeles Zoo, ca.1920.
    author: C. C. Pierce
    license: Public domain
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Caged_tiger_at_the_Los_Angeles_Zoo,_ca.1920_(CHS-9748).jpg
---

Khi truy cập ngân hàng trực tuyến hay trang mua sắm, bạn thường thấy chữ **https://** và một biểu tượng ổ khóa (hoặc biểu tượng cài đặt) ở thanh địa chỉ. Điều đó có nghĩa là kết nối của bạn đang được mã hóa.

## Vấn đề: dữ liệu đi qua nhiều "tay"

Từ điện thoại tới máy chủ của trang web, dữ liệu đi qua bộ phát Wi-Fi, nhà mạng, nhiều bộ định tuyến trung gian. Nếu không được mã hóa, bất kỳ ai ở giữa, ví dụ kẻ xấu dùng chung mạng Wi-Fi quán cà phê, đều có thể đọc được mật khẩu hay số thẻ của bạn.

<!-- auto-img -->
<figure><img src="/images/bieu-tuong-o-khoa-tren-trinh-duyet-co-y-nghia-gi-ma-hoa-https-hoat-dong-ra-sao/2.jpg" alt="Caged tiger at the Los Angeles Zoo, ca.1920 Photograph of a caged tiger at the Los Angeles Zoo, ca.1920." loading="lazy" /><figcaption>Caged tiger at the Los Angeles Zoo, ca.1920 Photograph of a caged tiger at the Los Angeles Zoo, ca.1920. <span class="credit">Ảnh: C. C. Pierce / <a href="https://commons.wikimedia.org/wiki/File:Caged_tiger_at_the_Los_Angeles_Zoo,_ca.1920_(CHS-9748).jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, Public domain</span></figcaption></figure>
<!-- /auto-img -->

## Hai chiếc chìa khóa

HTTPS dựa trên **mã hóa khóa công khai**. Mỗi trang web có một cặp khóa:

- **Khóa công khai**: ai cũng có thể biết, dùng để "khóa" dữ liệu.
- **Khóa riêng tư**: chỉ máy chủ giữ, là thứ duy nhất "mở" được dữ liệu đã khóa.

Hãy tưởng tượng chiếc hộp có ổ khóa bấm: ai cũng có thể bấm khóa hộp lại, nhưng chỉ người có chìa mới mở được.

## Cái bắt tay bí mật

Khi bạn truy cập một trang HTTPS, trình duyệt và máy chủ thực hiện một "cái bắt tay" trong vài phần nghìn giây:

1. Máy chủ gửi **chứng chỉ số** chứa khóa công khai, được một tổ chức chứng thực uy tín ký xác nhận.
2. Trình duyệt kiểm tra chứng chỉ có hợp lệ và đúng tên miền không.
3. Hai bên cùng thỏa thuận một **khóa phiên** bí mật, sau đó dùng nó để mã hóa toàn bộ dữ liệu trao đổi với tốc độ cao.

## Ổ khóa không có nghĩa là trang web an toàn

Đây là hiểu lầm phổ biến. Ổ khóa chỉ cho biết **kết nối được mã hóa** và bạn đang nói chuyện với đúng tên miền hiển thị. Kẻ lừa đảo hoàn toàn có thể tạo trang giả mạo như "nganhang-xacminh-taikhoan.com" có HTTPS đầy đủ.

## Mẹo an toàn

- Luôn kiểm tra kỹ **tên miền** trước khi nhập mật khẩu, mã OTP.
- Không nhấn vào đường link lạ gửi qua tin nhắn, kể cả khi trang có ổ khóa.
- Cảnh giác nếu trình duyệt báo "Kết nối không an toàn" ở trang cần đăng nhập.

Ngày nay, phần lớn lưu lượng web trên thế giới đã được mã hóa bằng HTTPS, phần lớn nhờ các dịch vụ cấp chứng chỉ miễn phí như Let's Encrypt.
