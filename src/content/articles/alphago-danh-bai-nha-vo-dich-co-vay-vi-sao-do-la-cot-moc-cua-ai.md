---
title: "AlphaGo đánh bại nhà vô địch cờ vây: vì sao đó là cột mốc của AI?"
description: Năm 2016, chương trình AlphaGo thắng kỳ thủ Lee Sedol 4–1 ở môn cờ vây – trò chơi có số thế cờ nhiều hơn số nguyên tử trong vũ trụ. Đó là lúc thế giới nhận ra sức mạnh của học sâu.
date: 2026-12-06
category: cong-nghe
imageQuery: Go board game stones
tags:
  - trí tuệ nhân tạo
  - cờ vây
  - học sâu
  - kỷ lục
sources:
  - name: Wikipedia (English) – AlphaGo
    url: https://en.wikipedia.org/wiki/AlphaGo
  - name: Wikipedia (English) – AlphaGo versus Lee Sedol
    url: https://en.wikipedia.org/wiki/AlphaGo_versus_Lee_Sedol
  - name: Wikipedia (English) – Deep Blue (chess computer)
    url: https://en.wikipedia.org/wiki/Deep_Blue_(chess_computer)
images:
  - src: /images/alphago-danh-bai-nha-vo-dich-co-vay-vi-sao-do-la-cot-moc-cua-ai/1.jpg
    alt: Go (game) with game pieces The board with 13×13 nodes is suitable for short games or for training.
    author: Dietmar Rabich
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Go_(13%C3%9713)_--_2021_--_6741.jpg
  - src: /images/alphago-danh-bai-nha-vo-dich-co-vay-vi-sao-do-la-cot-moc-cua-ai/2.jpg
    alt: Sinan Shipwreck Gallery, National Museum of Korea, Seoul.
    author: Gary Todd from Xinzheng, China
    license: CC0
    licenseUrl: http://creativecommons.org/publicdomain/zero/1.0/deed.en
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Stone_Pieces_for_Baduk_(Board_Game)_(17173187033).jpg
  - src: /images/alphago-danh-bai-nha-vo-dich-co-vay-vi-sao-do-la-cot-moc-cua-ai/3.jpg
    alt: Go (game) with game pieces
    author: Dietmar Rabich
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Go_--_2021_--_6732.jpg
---

Tháng **3 năm 2016**, tại Seoul (Hàn Quốc), chương trình **AlphaGo** của công ty **DeepMind** (thuộc Google) thi đấu 5 ván cờ vây với **Lee Sedol** – một trong những kỳ thủ xuất sắc nhất thế giới. Kết quả: **AlphaGo thắng 4–1**. Hơn 200 triệu người đã theo dõi trận đấu.

## Vì sao cờ vây khó hơn cờ vua?

Năm **1997**, máy tính **Deep Blue** của IBM đã thắng nhà vô địch cờ vua **Garry Kasparov**. Nhưng cờ vây khó hơn rất nhiều:

- Bàn cờ vây có **19 × 19 = 361 điểm**, mỗi lượt có trung bình khoảng **250 nước đi** hợp lệ (cờ vua khoảng 35).
- Số thế cờ hợp lệ khoảng **10¹⁷⁰** – lớn hơn rất nhiều so với số nguyên tử trong vũ trụ quan sát được (khoảng 10⁸⁰).
- Rất khó viết công thức đánh giá thế cờ "đang tốt hay xấu"; các kỳ thủ thường dựa vào **trực giác**.

Deep Blue thắng chủ yếu nhờ **tính toán vét cạn** hàng trăm triệu nước mỗi giây. Cách đó không dùng được cho cờ vây. Trước AlphaGo, nhiều chuyên gia nghĩ máy phải mất thêm **khoảng 10 năm** nữa mới thắng được người giỏi nhất.

<!-- auto-img -->
<figure><img src="/images/alphago-danh-bai-nha-vo-dich-co-vay-vi-sao-do-la-cot-moc-cua-ai/2.jpg" alt="Sinan Shipwreck Gallery, National Museum of Korea, Seoul." loading="lazy" /><figcaption>Sinan Shipwreck Gallery, National Museum of Korea, Seoul. <span class="credit">Ảnh: Gary Todd from Xinzheng, China / <a href="https://commons.wikimedia.org/wiki/File:Stone_Pieces_for_Baduk_(Board_Game)_(17173187033).jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="http://creativecommons.org/publicdomain/zero/1.0/deed.en" rel="nofollow noopener" target="_blank">CC0</a></span></figcaption></figure>
<!-- /auto-img -->

## AlphaGo "học" như thế nào?

AlphaGo kết hợp hai **mạng nơ-ron sâu**:

- **Mạng chính sách**: gợi ý những nước đi đáng thử.
- **Mạng giá trị**: đánh giá thế cờ hiện tại có lợi cho bên nào.

Ban đầu, nó học từ khoảng **30 triệu nước đi** trong các ván của kỳ thủ chuyên nghiệp. Sau đó, nó **tự chơi với chính mình** hàng triệu ván để tiến bộ – phương pháp gọi là **học tăng cường**. Kết hợp với thuật toán tìm kiếm cây Monte Carlo, AlphaGo chỉ cần xét những nước "đáng giá" thay vì mọi khả năng.

<!-- auto-img -->
<figure><img src="/images/alphago-danh-bai-nha-vo-dich-co-vay-vi-sao-do-la-cot-moc-cua-ai/3.jpg" alt="Go (game) with game pieces" loading="lazy" /><figcaption>Go (game) with game pieces. <span class="credit">Ảnh: Dietmar Rabich / <a href="https://commons.wikimedia.org/wiki/File:Go_--_2021_--_6732.jpg" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## "Nước đi 37" và "nước đi 78"

Ở ván 2, AlphaGo chơi **nước đi thứ 37** mà các bình luận viên ban đầu tưởng là sai lầm. Theo tính toán của chính AlphaGo, xác suất một kỳ thủ người chơi nước này chỉ khoảng **1/10.000**. Về sau, nó được xem là nước đi sáng tạo, góp phần quyết định chiến thắng.

Còn ở ván 4, Lee Sedol đáp trả bằng **nước đi 78** xuất sắc khiến AlphaGo rối loạn – đó là ván duy nhất con người thắng.

## Sau AlphaGo

Năm **2017**, **AlphaGo Zero** ra đời: không học từ ván cờ của người, chỉ tự chơi từ con số không, và sau **3 ngày** đã thắng phiên bản cũ 100–0. Các kỹ thuật này sau đó được dùng cho những bài toán khoa học, nổi bật là **AlphaFold** – dự đoán cấu trúc protein, công trình đã giúp các tác giả nhận **giải Nobel Hóa học 2024**.

Năm 2019, Lee Sedol tuyên bố giải nghệ, một phần vì cho rằng AI là đối thủ "**không thể bị đánh bại**".
