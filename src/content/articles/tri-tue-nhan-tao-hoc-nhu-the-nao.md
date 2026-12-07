---
title: Trí tuệ nhân tạo học như thế nào?
description: Các hệ thống AI hiện đại không được lập trình từng quy tắc mà "học" từ dữ liệu, bằng cách điều chỉnh hàng triệu đến hàng tỷ tham số.
date: 2026-11-30
category: cong-nghe
imageQuery: artificial neural network diagram
tags:
  - trí tuệ nhân tạo
  - học máy
  - mạng nơ-ron
sources:
  - name: Wikipedia (English) – Machine learning
    url: https://en.wikipedia.org/wiki/Machine_learning
  - name: Wikipedia (English) – Artificial neural network
    url: https://en.wikipedia.org/wiki/Artificial_neural_network
images:
  - src: /images/tri-tue-nhan-tao-hoc-nhu-the-nao/1.png
    alt: A flowchart diagram that comments on the impossibility of neural networks' to deliver "infallible results" as advertised.
    author: hikari_no_yume
    license: CC BY 4.0
    licenseUrl: https://creativecommons.org/licenses/by/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Neural_networks_diagram.png
  - src: /images/tri-tue-nhan-tao-hoc-nhu-the-nao/2.png
    alt: A diagram that comments on the impossibility of deep neural networks to turn untrustworthy data into infallible results.
    author: hikari_no_yume
    license: CC BY 4.0
    licenseUrl: https://creativecommons.org/licenses/by/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Deep_neural_networks_diagram.png
  - src: /images/tri-tue-nhan-tao-hoc-nhu-the-nao/3.jpg
    alt: Sketch of the information flow in the Neural Abstraction Pyramid.
    author: Sven Behnke
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Neural_Abstraction_Pyramid.jpg
---

Làm sao dạy máy tính nhận ra con mèo trong ảnh? Cách cũ là viết quy tắc: có tai nhọn, có ria, có đuôi… Nhưng mèo có muôn hình vạn trạng, quy tắc nào cũng có ngoại lệ. Trí tuệ nhân tạo (AI) hiện đại đi theo hướng khác: cho máy **xem thật nhiều ví dụ** và để nó tự tìm ra quy luật.

## Học máy: học từ dữ liệu

**Học máy** (machine learning) là cách xây dựng chương trình bằng dữ liệu thay vì quy tắc viết tay. Ta đưa vào hàng nghìn, hàng triệu ảnh đã gắn nhãn "mèo" hoặc "không phải mèo". Chương trình đoán, so với đáp án đúng, rồi tự điều chỉnh để lần sau đoán chính xác hơn. Lặp lại rất nhiều lần, nó dần giỏi lên.

<!-- auto-img -->
<figure><img src="/images/tri-tue-nhan-tao-hoc-nhu-the-nao/2.png" alt="A diagram that comments on the impossibility of deep neural networks to turn untrustworthy data into infallible results." loading="lazy" /><figcaption>A diagram that comments on the impossibility of deep neural networks to turn untrustworthy data into infallible results.. <span class="credit">Ảnh: hikari_no_yume / <a href="https://commons.wikimedia.org/wiki/File:Deep_neural_networks_diagram.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/4.0" rel="nofollow noopener" target="_blank">CC BY 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Mạng nơ-ron nhân tạo

Phần lớn AI ngày nay dùng **mạng nơ-ron nhân tạo**, lấy cảm hứng rất lỏng lẻo từ não người. Mạng gồm nhiều lớp "nơ-ron" là các phép tính đơn giản, nối với nhau bằng các **trọng số**. Lớp đầu có thể nhận ra nét, cạnh. Lớp sau ghép thành hình dạng như mắt, tai. Lớp cuối kết luận "đây là mèo". Khi mạng có nhiều lớp, ta gọi là **học sâu** (deep learning).

Quá trình huấn luyện là tìm bộ trọng số tốt nhất. Thuật toán **lan truyền ngược** tính xem mỗi trọng số góp phần vào sai số bao nhiêu, rồi chỉnh từng chút một.

<!-- auto-img -->
<figure><img src="/images/tri-tue-nhan-tao-hoc-nhu-the-nao/3.jpg" alt="Sketch of the information flow in the Neural Abstraction Pyramid." loading="lazy" /><figcaption>Sketch of the information flow in the Neural Abstraction Pyramid.. <span class="credit">Ảnh: Sven Behnke / <a href="https://commons.wikimedia.org/wiki/File:Neural_Abstraction_Pyramid.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Mô hình ngôn ngữ lớn

Các trợ lý trò chuyện như ChatGPT hay Claude dựa trên **mô hình ngôn ngữ lớn**. Chúng được huấn luyện trên lượng văn bản khổng lồ với nhiệm vụ cơ bản là dự đoán từ tiếp theo. Từ nhiệm vụ đơn giản đó, kết hợp với các bước huấn luyện thêm, mô hình học được ngữ pháp, kiến thức và cách lập luận ở mức nhất định.

## Giới hạn cần biết

AI có thể sai một cách rất tự tin, đôi khi "bịa" ra thông tin nghe hợp lý. Nó cũng có thể học theo thiên kiến có sẵn trong dữ liệu. Vì vậy, với thông tin quan trọng, người dùng nên kiểm tra lại từ nguồn đáng tin cậy.
