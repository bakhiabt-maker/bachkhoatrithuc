---
title: Blockchain là gì? Giải thích dễ hiểu cho người mới
description: Blockchain là một cuốn sổ cái được chép ra hàng nghìn bản và khóa bằng mật mã, khiến việc sửa đổi lịch sử gần như không thể.
date: 2026-11-28
category: cong-nghe
imageQuery: blockchain concept
tags:
  - blockchain
  - tiền mã hóa
  - mật mã học
sources:
  - name: Wikipedia (English) – Blockchain
    url: https://en.wikipedia.org/wiki/Blockchain
  - name: Wikipedia (English) – Bitcoin
    url: https://en.wikipedia.org/wiki/Bitcoin
  - name: Satoshi Nakamoto – Bitcoin whitepaper (2008)
    url: https://bitcoin.org/bitcoin.pdf
images:
  - src: /images/blockchain-la-gi-giai-thich-de-hieu-cho-nguoi-moi/1.jpg
    alt: Books about Bitcoin, cryptocurrency and blockchain at Donner Rotterdam, 22 December 2017
    author: Someone Not Awful
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:Blockchain_books_Donner_Rotterdam_22_Dec_2017.jpg
  - src: /images/blockchain-la-gi-giai-thich-de-hieu-cho-nguoi-moi/2.png
    alt: Non Fungible Technology - Sale
    author: NonFungibleTechnology
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:NFT-Consulting-Blockchain-Background-Decentralized-Finance-112.png
  - src: /images/blockchain-la-gi-giai-thich-de-hieu-cho-nguoi-moi/3.png
    alt: NFT Liquidity Protocol - Overview
    author: NonFungibleTechnology
    license: CC BY-SA 4.0
    licenseUrl: https://creativecommons.org/licenses/by-sa/4.0
    source: Wikimedia Commons
    sourceUrl: https://commons.wikimedia.org/wiki/File:NFT-Consulting-Blockchain-Background-Decentralized-Finance-Defi-Protocol2.png
---

Blockchain thường được nhắc tới cùng Bitcoin và tiền mã hóa. Nhưng bản thân công nghệ này là một ý tưởng khá đơn giản về cách ghi chép dữ liệu.

## Cuốn sổ cái chung

Hãy tưởng tượng một lớp học có quỹ lớp. Thay vì chỉ thủ quỹ giữ sổ ghi chép thu chi, **mọi học sinh** đều giữ một bản sao giống hệt nhau. Mỗi khi có khoản thu chi mới, cả lớp cùng kiểm tra rồi ghi vào sổ của mình. Nếu một người cố sửa sổ của riêng mình, bản đó sẽ khác với hàng chục bản còn lại và bị phát hiện ngay.

Blockchain chính là một cuốn sổ cái như vậy, được sao chép trên hàng nghìn máy tính khắp thế giới.

<!-- auto-img -->
<figure><img src="/images/blockchain-la-gi-giai-thich-de-hieu-cho-nguoi-moi/2.png" alt="Non Fungible Technology - Sale" loading="lazy" /><figcaption>Non Fungible Technology - Sale. <span class="credit">Ảnh: NonFungibleTechnology / <a href="https://commons.wikimedia.org/wiki/File:NFT-Consulting-Blockchain-Background-Decentralized-Finance-112.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## "Khối" và "chuỗi"

- Dữ liệu (ví dụ các giao dịch) được gom thành từng **khối** (block).
- Mỗi khối chứa một **mã băm** (hash), một dạng "dấu vân tay số" của khối trước đó.
- Các khối nối với nhau thành **chuỗi** (chain).

Mã băm có đặc điểm: chỉ cần thay đổi một ký tự trong dữ liệu, mã băm sẽ thay đổi hoàn toàn. Vì vậy, nếu ai đó sửa một khối cũ, mọi khối phía sau đều bị "gãy", phải tính lại toàn bộ, điều gần như bất khả thi trên mạng lưới lớn.

<!-- auto-img -->
<figure><img src="/images/blockchain-la-gi-giai-thich-de-hieu-cho-nguoi-moi/3.png" alt="NFT Liquidity Protocol - Overview" loading="lazy" /><figcaption>NFT Liquidity Protocol - Overview. <span class="credit">Ảnh: NonFungibleTechnology / <a href="https://commons.wikimedia.org/wiki/File:NFT-Consulting-Blockchain-Background-Decentralized-Finance-Defi-Protocol2.png" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0" rel="nofollow noopener" target="_blank">CC BY-SA 4.0</a></span></figcaption></figure>
<!-- /auto-img -->

## Ai được ghi khối mới?

Mỗi blockchain có quy tắc đồng thuận riêng. Bitcoin dùng **bằng chứng công việc**: các máy tính ("thợ đào") cạnh tranh giải một câu đố toán học cần nhiều sức tính toán; ai giải được trước được quyền thêm khối và nhận thưởng. Cách này rất an toàn nhưng tiêu thụ nhiều điện năng. Một số blockchain khác như Ethereum đã chuyển sang **bằng chứng cổ phần**, tiết kiệm năng lượng hơn nhiều.

## Bitcoin – ứng dụng đầu tiên

Năm 2008, một người (hoặc nhóm người) dưới bút danh **Satoshi Nakamoto** công bố bài viết mô tả Bitcoin, hệ thống tiền điện tử ngang hàng không cần ngân hàng trung gian. Danh tính thật của Satoshi đến nay vẫn là bí ẩn.

## Lưu ý quan trọng

Blockchain có thể được ứng dụng trong truy xuất nguồn gốc hàng hóa, chứng nhận văn bằng, thanh toán quốc tế. Nhưng giá tiền mã hóa biến động rất mạnh, và có vô số dự án lừa đảo mượn danh blockchain. Hãy hết sức thận trọng với những lời mời đầu tư "lợi nhuận cao, không rủi ro", và tìm hiểu quy định pháp luật hiện hành trước khi tham gia.
