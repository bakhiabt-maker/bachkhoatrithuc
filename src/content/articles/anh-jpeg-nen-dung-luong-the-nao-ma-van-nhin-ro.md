---
title: Ảnh JPEG nén dung lượng thế nào mà vẫn nhìn rõ?
description: Một bức ảnh chụp có thể giảm từ vài chục MB xuống còn vài MB mà mắt thường khó nhận ra khác biệt. JPEG làm được điều đó bằng cách "vứt bỏ" những chi tiết mắt người ít để ý.
date: 2026-12-09
category: cong-nghe
imageQuery: JPEG compression artifacts comparison
tags:
  - JPEG
  - nén ảnh
  - định dạng ảnh
  - nhiếp ảnh số
sources:
  - name: Wikipedia (English) – JPEG
    url: https://en.wikipedia.org/wiki/JPEG
  - name: Wikipedia (English) – Discrete cosine transform
    url: https://en.wikipedia.org/wiki/Discrete_cosine_transform
  - name: Wikipedia (English) – Lossy compression
    url: https://en.wikipedia.org/wiki/Lossy_compression
images:
  - src: /images/anh-jpeg-nen-dung-luong-the-nao-ma-van-nhin-ro/1.png
    alt: JPEG compression image quality degradation with visible artifacts at higher compression setting.
    author: Marek Ślusarczyk ( Tupungato ) Photo portfolio
    license: CC BY 3.0
    licenseUrl: https://creativecommons.org/licenses/by/3.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:01_JPEG_JPG_compression_image_quality_degradation_-_comparison_of_photo_quality_and_file_size_saved_with_different_quality_settings.png
  - src: /images/anh-jpeg-nen-dung-luong-the-nao-ma-van-nhin-ro/2.jpg
    alt: "Example of excessive JPEG compression Right: Sample of Loss of detail due to JPEG artifacts and enlargement Left: original image"
    author: JJ Harrison , side-by-side comparison by Ibrahim.ID
    license: CC BY-SA 3.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/3.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:JPEG_compression_Example.jpg
  - src: /images/anh-jpeg-nen-dung-luong-the-nao-ma-van-nhin-ro/3.png
    alt: "Test: final image size comparison of the same original image exported trough Canva Affinity Design-like software."
    author: LucaLindholm
    license: CC BY 4.0
    licenseUrl: https://creativecommons.org/licenses/by/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Test_-_image_size_comparison_(Jpeg_vs_Png_vs_Jpeg_XL_vs_Heic).png
---

Một bức ảnh 12 megapixel chưa nén có thể nặng khoảng **36 MB**. Thế nhưng file ảnh trên điện thoại thường chỉ vài MB. Phần lớn công lao thuộc về **JPEG** – định dạng ảnh được chuẩn hóa từ năm **1992** và đến nay vẫn phổ biến bậc nhất thế giới.

## Nén có mất dữ liệu

JPEG là kiểu **nén có mất dữ liệu** (lossy): nó chủ động **bỏ đi** một phần thông tin mà mắt người khó nhận ra. Ý tưởng chính dựa trên đặc điểm thị giác:

- Mắt người nhạy với **độ sáng** hơn nhiều so với **màu sắc**.
- Mắt khó thấy những **chi tiết rất nhỏ, thay đổi nhanh** (như vân li ti) so với các mảng lớn.

<!-- auto-img -->
<figure><img src="/images/anh-jpeg-nen-dung-luong-the-nao-ma-van-nhin-ro/2.jpg" alt="Example of excessive JPEG compression Right: Sample of Loss of detail due to JPEG artifacts and enlargement Left: original image" loading="lazy" /><figcaption>Example of excessive JPEG compression Right: Sample of Loss of detail due to JPEG artifacts and enlargement Left: original image. <span class="credit">Ảnh: JJ Harrison , side-by-side comparison by Ibrahim.ID / <a href="https://commons.wikimedia.org/wiki/File:JPEG_compression_Example.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0" rel="nofollow noopener" target="_blank">CC BY-SA 3.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Các bước chính

**1. Tách sáng và màu.** Ảnh được chuyển từ RGB (đỏ – lục – lam) sang dạng gồm một kênh **độ sáng** và hai kênh **màu**.

**2. Giảm độ phân giải màu.** Vì mắt kém nhạy với màu, hai kênh màu thường được giảm còn một nửa hoặc một phần tư độ phân giải. Mắt gần như không nhận ra.

**3. Chia thành ô 8×8.** Ảnh được chia thành những ô vuông 8×8 điểm ảnh.

**4. Biến đổi DCT.** Mỗi ô được biến đổi toán học (biến đổi cosin rời rạc) thành các thành phần từ **"mảng lớn, thay đổi chậm"** đến **"chi tiết nhỏ, thay đổi nhanh"** – giống như tách một bản nhạc thành nốt trầm và nốt cao.

**5. Lượng tử hóa.** Đây là bước "vứt bỏ": các thành phần chi tiết nhỏ được làm tròn mạnh, nhiều cái trở thành **0**. Mức độ làm tròn chính là thông số **chất lượng** khi bạn lưu ảnh.

**6. Nén không mất dữ liệu.** Cuối cùng, chuỗi số (với rất nhiều số 0) được nén gọn bằng các thuật toán mã hóa thông thường.

<!-- auto-img -->
<figure><img src="/images/anh-jpeg-nen-dung-luong-the-nao-ma-van-nhin-ro/3.png" alt="Test: final image size comparison of the same original image exported trough Canva Affinity Design-like software." loading="lazy" /><figcaption>Test: final image size comparison of the same original image exported trough Canva Affinity Design-like software. <span class="credit">Ảnh: LucaLindholm / <a href="https://commons.wikimedia.org/wiki/File:Test_-_image_size_comparison_(Jpeg_vs_Png_vs_Jpeg_XL_vs_Heic).png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/4.0" rel="nofollow noopener" target="_blank">CC BY 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Vì sao ảnh bị "vỡ" khi lưu nhiều lần?

Mỗi lần mở và lưu lại một ảnh JPEG, thông tin lại bị làm tròn thêm. Ảnh bị chia sẻ qua nhiều ứng dụng sẽ dần xuất hiện **các ô vuông, viền nhòe quanh chữ** – gọi là **nhiễu nén (artifact)**.

Mẹo: nếu cần chỉnh sửa nhiều lần, hãy lưu bản gốc và làm việc trên định dạng **không mất dữ liệu** như **PNG** hoặc TIFF, chỉ xuất JPEG ở bước cuối.

## Những "người kế nhiệm"

Các định dạng mới như **HEIC/HEIF** (mặc định trên iPhone), **WebP**, **AVIF** cho chất lượng tương đương với dung lượng nhỏ hơn đáng kể. Tuy vậy, nhờ tính tương thích gần như tuyệt đối, JPEG vẫn chưa thể bị thay thế hoàn toàn.

- **JPEG**: ảnh chụp, chia sẻ phổ biến.
- **PNG**: ảnh chụp màn hình, logo, hình có chữ, cần nền trong suốt.
- **WebP/AVIF**: ảnh trên website, cần nhẹ để tải nhanh.
