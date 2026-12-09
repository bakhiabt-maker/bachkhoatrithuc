---
title: AI tạo ảnh từ câu chữ như thế nào?
description: 'Chỉ cần gõ "một chú mèo phi hành gia trên Sao Hỏa", vài giây sau AI đã vẽ xong bức tranh. Bí mật nằm ở mô hình khuếch tán: học cách biến nhiễu hỗn loạn thành hình ảnh có nghĩa.'
date: 2026-12-06
category: cong-nghe
imageQuery: diffusion model generated image
tags:
  - trí tuệ nhân tạo
  - AI tạo ảnh
  - học máy
  - công nghệ
sources:
  - name: Wikipedia (English) – Text-to-image model
    url: https://en.wikipedia.org/wiki/Text-to-image_model
  - name: Wikipedia (English) – Diffusion model
    url: https://en.wikipedia.org/wiki/Diffusion_model
  - name: Wikipedia (English) – Contrastive Language-Image Pre-training
    url: https://en.wikipedia.org/wiki/Contrastive_Language-Image_Pre-training
images:
  - src: /images/ai-tao-anh-tu-cau-chu-nhu-the-nao/1.png
    alt: Stable Diffusion - In Spain
    author: Stable Diffusion / Tullius Detritus
    license: Public domain
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Stable_Diffusion_-_In_Spain_-_1.png
  - src: /images/ai-tao-anh-tu-cau-chu-nhu-the-nao/2.png
    alt: Result of a Stable Diffusion prompt asking for a simple Venn diagram, in the context of the English Wikipedia RfC on AI-generated content ().
    author: Stable Diffusion
    license: Public domain
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Stable_Diffusion_Venn_diagram.png
  - src: /images/ai-tao-anh-tu-cau-chu-nhu-the-nao/3.png
    alt: Wooden mannequin techniques to generate an pose.To be used in Wikibooks
    author: MrAlanKoh
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Automatic1111_with_3D_Model_Pose.png
---

Từ năm **2022**, các công cụ như **DALL·E, Midjourney, Stable Diffusion** khiến nhiều người kinh ngạc: gõ một câu mô tả, AI trả về bức ảnh như thật hoặc như tranh vẽ. Chúng hoạt động thế nào?

## Bước 1: Học mối liên hệ giữa chữ và hình

AI được cho xem **hàng trăm triệu đến hàng tỷ cặp ảnh – chú thích** lấy từ Internet. Một mô hình (ví dụ **CLIP**) học cách đặt chữ và hình vào cùng một "không gian ý nghĩa": câu "con chó đang chạy trên bãi biển" sẽ nằm gần những bức ảnh có nội dung đó.

Nhờ vậy, AI "hiểu" được rằng **"hoàng hôn"** thường gắn với màu cam, đỏ; **"tranh sơn dầu"** có nét cọ dày; **"phi hành gia"** mặc bộ đồ trắng có mũ kính.

<!-- auto-img -->
<figure><img src="/images/ai-tao-anh-tu-cau-chu-nhu-the-nao/2.png" alt="Result of a Stable Diffusion prompt asking for a simple Venn diagram, in the context of the English Wikipedia RfC on AI-generated content ()." loading="lazy" /><figcaption>Result of a Stable Diffusion prompt asking for a simple Venn diagram, in the context of the English Wikipedia RfC on AI-generated content (). <span class="credit">Ảnh: Stable Diffusion / <a href="https://commons.wikimedia.org/wiki/File:Stable_Diffusion_Venn_diagram.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, Public domain</span></figcaption></figure>
<!-- /auto-img -->

## Bước 2: Học cách "khử nhiễu"

Phần cốt lõi của đa số công cụ hiện nay là **mô hình khuếch tán** (diffusion model). Quá trình huấn luyện như sau:

1. Lấy một bức ảnh thật.
2. Thêm **nhiễu** (các chấm ngẫu nhiên như màn hình tivi mất sóng) từng chút một, cho đến khi ảnh chỉ còn là nhiễu.
3. Dạy mạng nơ-ron làm **ngược lại**: nhìn ảnh bị nhiễu và đoán xem nên bớt đi phần nhiễu nào để ảnh rõ hơn một chút.

Sau hàng tỷ lần luyện tập, mô hình trở nên rất giỏi việc "lọc" nhiễu.

<!-- auto-img -->
<figure><img src="/images/ai-tao-anh-tu-cau-chu-nhu-the-nao/3.png" alt="Wooden mannequin techniques to generate an pose.To be used in Wikibooks" loading="lazy" /><figcaption>Wooden mannequin techniques to generate an pose.To be used in Wikibooks. <span class="credit">Ảnh: MrAlanKoh / <a href="https://commons.wikimedia.org/wiki/File:Automatic1111_with_3D_Model_Pose.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Bước 3: Vẽ từ con số không

Khi bạn gõ câu lệnh:

- AI bắt đầu từ một khung ảnh **hoàn toàn là nhiễu ngẫu nhiên**.
- Qua khoảng **vài chục bước**, nó lần lượt khử nhiễu, mỗi bước đều được **câu chữ của bạn "dẫn đường"** để hình ảnh dần hiện ra đúng nội dung mô tả.

Vì nhiễu ban đầu ngẫu nhiên, mỗi lần tạo với cùng một câu lệnh lại ra **một bức khác nhau**. Để chạy nhanh, nhiều mô hình làm việc trong một "không gian nén" nhỏ hơn ảnh thật rồi mới phóng to ra ở bước cuối.

## Vì sao AI hay vẽ sai bàn tay, chữ viết?

AI không "biết" bàn tay có 5 ngón; nó chỉ học các **mẫu hình thống kê**. Bàn tay xuất hiện trong ảnh ở vô số tư thế, ngón che khuất lẫn nhau nên khó học. Chữ viết cũng vậy. Các thế hệ mô hình mới đã cải thiện đáng kể những lỗi này.

## Những vấn đề cần lưu ý

- **Bản quyền**: nhiều nghệ sĩ phản đối việc tranh của họ được dùng để huấn luyện mà không xin phép.
- **Ảnh giả**: ảnh AI có thể bị dùng để lừa đảo, tung tin sai. Nhiều công ty đã gắn **thủy vân ẩn** hoặc thông tin nguồn gốc vào ảnh do AI tạo.
- Khi xem một bức ảnh "quá hoàn hảo" trên mạng, hãy kiểm tra **nguồn** trước khi tin và chia sẻ.
