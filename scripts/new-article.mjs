// Tạo nhanh bài viết mới: npm run new -- "Tiêu đề bài viết" vu-tru
import { writeFileSync, existsSync } from 'node:fs';

const [title, category = 'kham-pha'] = process.argv.slice(2);
if (!title) {
  console.log('Cách dùng: npm run new -- "Tiêu đề bài viết" <chuyen-muc>');
  console.log('Chuyên mục: vu-tru, khoa-hoc, cong-nghe, sinh-hoc, suc-khoe, lich-su, trai-dat, kham-pha');
  process.exit(1);
}
const slug = title.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd')
  .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const file = `src/content/articles/${slug}.md`;
if (existsSync(file)) { console.error('Đã có bài: ' + file); process.exit(1); }
const today = new Date().toISOString().slice(0, 10);
writeFileSync(file, `---
title: "${title.replace(/"/g, '\\"')}"
description: "Tóm tắt 1-2 câu (hiện ở trang chủ và khi chia sẻ Facebook)."
date: ${today}
category: ${category}
tags: []
# image: /images/ten-anh.jpg
sources:
  - name: "Tên nguồn"
    url: "https://..."
---

Mở bài...

## Ý chính 1

Nội dung...
`);
console.log('Đã tạo: ' + file);
