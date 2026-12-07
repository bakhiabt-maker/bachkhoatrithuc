# Bách Khoa Tri Thức

Trang tin kiến thức khoa học, xây bằng [Astro](https://astro.build) – trang tĩnh, tải nhanh, chuẩn SEO, hosting miễn phí.

## Chạy thử trên máy

```bash
npm install
npm run dev      # mở http://localhost:4321
npm run build    # xuất trang tĩnh ra thư mục dist/
```

## Đăng bài mới

```bash
npm run new -- "Vì sao cá voi hát?" sinh-hoc
```

Lệnh trên tạo file `src/content/articles/vi-sao-ca-voi-hat.md`. Mở file, viết nội dung bằng Markdown, lưu lại là xong.
Ảnh minh họa: điền `imageQuery` (từ khóa tiếng Anh, ví dụ `"Great Pyramid of Giza"`) rồi chạy
`npm run images`. Công cụ tự tìm 1–3 ảnh thật có giấy phép tự do trên Wikimedia Commons (dự phòng: thư viện ảnh NASA),
tải về `public/images/<tên-bài>/`, ghi tác giả, giấy phép, link nguồn dưới mỗi ảnh. Ảnh 1 làm ảnh bìa, ảnh 2–3 được chèn vào giữa bài.
Khi đưa lên GitHub, việc này chạy tự động mỗi khi có bài mới (`.github/workflows/images.yml`).
Chưa có ảnh thì trang tự vẽ bìa theo màu chuyên mục.

Bộ nhận diện thương hiệu (logo, ảnh đại diện, ảnh bìa Facebook/YouTube, mẫu bài đăng) nằm trong `brand/`.
Đặt `featured: true` để đưa bài lên ô lớn ở trang chủ. Đặt `draft: true` để ẩn bài.

Chuyên mục: `vu-tru`, `khoa-hoc`, `cong-nghe`, `sinh-hoc`, `suc-khoe`, `lich-su`, `trai-dat`, `kham-pha` (sửa trong `src/data/categories.ts`).

## Cấu hình

- Tên miền: `astro.config.mjs` (`site`) và `public/robots.txt`
- Link Facebook/YouTube, tên trang: `src/data/site.ts`

## Có sẵn

Trang chủ, 8 chuyên mục, trang bài viết (mục lục nguồn, bài liên quan, nút chia sẻ Facebook/Zalo), tìm kiếm tiếng Việt không dấu, RSS (`/rss.xml`), sitemap, thẻ Open Graph cho Facebook, dữ liệu có cấu trúc (schema.org) cho Google.
