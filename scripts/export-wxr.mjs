// Xuất toàn bộ bài viết ra file WXR để nhập vào WordPress (Công cụ → Nhập → WordPress).
// Ảnh được tham chiếu bằng đường dẫn tuyệt đối trên trang xem trước (GitHub Pages); khi nhập,
// chọn "Tải về và nhập các tệp đính kèm" để WordPress tự tải ảnh về thư viện và đặt ảnh đại diện.
//
// Cách chạy: node scripts/export-wxr.mjs [đường-dẫn-ra.xml]
//   IMAGE_BASE=https://.../bachkhoatrithuc   (mặc định: trang GitHub Pages hiện tại)
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import YAML from 'yaml';
import { marked } from 'marked';
import { CATEGORIES } from './categories.mjs';

const ARTICLES = 'src/content/articles';
const OUT = process.argv[2] || 'bachkhoatrithuc-wordpress.xml';
const BASE = (process.env.IMAGE_BASE || 'https://bakhiabt-maker.github.io/bachkhoatrithuc').replace(/\/$/, '');
const AUTHOR = 'admin';

const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const cdata = (s) => `<![CDATA[${String(s ?? '').replace(/]]>/g, ']]]]><![CDATA[>')}]]>`;
const abs = (src) => (src.startsWith('http') ? src : BASE + src);
const pad = (n) => String(n).padStart(2, '0');
const wpDate = (d) => `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())} ${pad(d.getUTCHours())}:${pad(d.getUTCMinutes())}:00`;
const tagSlug = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D')
  .toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const credit = (img) => `Ảnh: ${esc(img.author)} / <a href="${esc(img.sourceUrl)}" rel="nofollow noopener" target="_blank">${esc(img.source)}</a>, `
  + (img.licenseUrl ? `<a href="${esc(img.licenseUrl)}" rel="nofollow noopener" target="_blank">${esc(img.license)}</a>` : esc(img.license));

const posts = readdirSync(ARTICLES).filter((f) => f.endsWith('.md')).map((f) => {
  const raw = readFileSync(join(ARTICLES, f), 'utf8');
  const m = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  return { slug: f.replace(/\.md$/, ''), fm: YAML.parse(m[1]), body: m[2] };
}).filter((p) => !p.fm.draft).sort((a, b) => new Date(a.fm.date) - new Date(b.fm.date));

let nextId = 1000;
const tags = new Map();
const items = [];
for (const p of posts) {
  const { fm } = p;
  const postId = nextId++;
  const date = new Date(fm.date); date.setUTCHours(1, (postId * 7) % 60); // 8 giờ sáng giờ Việt Nam
  const images = fm.images ?? [];
  const attachIds = images.map(() => nextId++);

  let html = marked.parse(p.body.replace(/src="(\/images\/[^"]+)"/g, (_, s) => `src="${abs(s)}"`));
  if (images[0]) html += `\n<p class="anh-bia-nguon"><em>Ảnh đầu bài: ${esc(images[0].alt)}. ${credit(images[0])}</em></p>`;
  if (fm.sources?.length) {
    html += `\n<h2>Nguồn tham khảo</h2>\n<ul class="nguon-tham-khao">\n${fm.sources.map((s) => `<li><a href="${esc(s.url)}" rel="nofollow noopener" target="_blank">${esc(s.name)}</a></li>`).join('\n')}\n</ul>`;
  }
  (fm.tags ?? []).forEach((t) => tags.set(tagSlug(t), t));

  items.push(`  <item>
    <title>${cdata(fm.title)}</title>
    <dc:creator>${cdata(AUTHOR)}</dc:creator>
    <content:encoded>${cdata(html)}</content:encoded>
    <excerpt:encoded>${cdata(fm.description)}</excerpt:encoded>
    <wp:post_id>${postId}</wp:post_id>
    <wp:post_date>${cdata(wpDate(date))}</wp:post_date>
    <wp:post_date_gmt>${cdata(wpDate(date))}</wp:post_date_gmt>
    <wp:comment_status>${cdata('open')}</wp:comment_status>
    <wp:post_name>${cdata(p.slug)}</wp:post_name>
    <wp:status>${cdata('publish')}</wp:status>
    <wp:post_parent>0</wp:post_parent>
    <wp:post_type>${cdata('post')}</wp:post_type>
    <wp:is_sticky>${fm.featured ? 1 : 0}</wp:is_sticky>
    <category domain="category" nicename="${esc(fm.category)}">${cdata(CATEGORIES[fm.category])}</category>
${(fm.tags ?? []).map((t) => `    <category domain="post_tag" nicename="${esc(tagSlug(t))}">${cdata(t)}</category>`).join('\n')}
${images.length ? `    <wp:postmeta><wp:meta_key>${cdata('_thumbnail_id')}</wp:meta_key><wp:meta_value>${cdata(attachIds[0])}</wp:meta_value></wp:postmeta>` : ''}
  </item>`);

  images.forEach((img, i) => {
    const url = abs(img.src);
    items.push(`  <item>
    <title>${cdata(`${p.slug}-${i + 1}`)}</title>
    <dc:creator>${cdata(AUTHOR)}</dc:creator>
    <content:encoded>${cdata('')}</content:encoded>
    <excerpt:encoded>${cdata(`${esc(img.alt)}. ${credit(img)}`)}</excerpt:encoded>
    <wp:post_id>${attachIds[i]}</wp:post_id>
    <wp:post_date>${cdata(wpDate(date))}</wp:post_date>
    <wp:post_date_gmt>${cdata(wpDate(date))}</wp:post_date_gmt>
    <wp:post_name>${cdata(`${p.slug}-${i + 1}`)}</wp:post_name>
    <wp:status>${cdata('inherit')}</wp:status>
    <wp:post_parent>${postId}</wp:post_parent>
    <wp:post_type>${cdata('attachment')}</wp:post_type>
    <wp:attachment_url>${cdata(url)}</wp:attachment_url>
    <wp:postmeta><wp:meta_key>${cdata('_wp_attachment_image_alt')}</wp:meta_key><wp:meta_value>${cdata(img.alt)}</wp:meta_value></wp:postmeta>
  </item>`);
  });
}

const cats = Object.entries(CATEGORIES).map(([slug, name], i) =>
  `  <wp:category><wp:term_id>${i + 1}</wp:term_id><wp:category_nicename>${cdata(slug)}</wp:category_nicename><wp:category_parent>${cdata('')}</wp:category_parent><wp:cat_name>${cdata(name)}</wp:cat_name></wp:category>`).join('\n');
const tagXml = [...tags].map(([slug, name], i) =>
  `  <wp:tag><wp:term_id>${100 + i}</wp:term_id><wp:tag_slug>${cdata(slug)}</wp:tag_slug><wp:tag_name>${cdata(name)}</wp:tag_name></wp:tag>`).join('\n');

const xml = `<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0"
  xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/"
  xmlns:content="http://purl.org/rss/1.0/modules/content/"
  xmlns:wfw="http://wellformedweb.org/CommentAPI/"
  xmlns:dc="http://purl.org/dc/elements/1.1/"
  xmlns:wp="http://wordpress.org/export/1.2/">
<channel>
  <title>Bách Khoa Tri Thức</title>
  <link>${BASE}</link>
  <description>Kiến thức khoa học mỗi ngày</description>
  <language>vi</language>
  <wp:wxr_version>1.2</wp:wxr_version>
  <wp:base_site_url>${BASE}</wp:base_site_url>
  <wp:base_blog_url>${BASE}</wp:base_blog_url>
  <wp:author><wp:author_id>1</wp:author_id><wp:author_login>${cdata(AUTHOR)}</wp:author_login><wp:author_display_name>${cdata('Ban biên tập')}</wp:author_display_name></wp:author>
${cats}
${tagXml}
${items.join('\n')}
</channel>
</rss>
`;
writeFileSync(OUT, xml);
const nImg = posts.reduce((s, p) => s + (p.fm.images?.length ?? 0), 0);
console.log(`Đã xuất ${posts.length} bài, ${nImg} ảnh, ${tags.size} thẻ → ${OUT}`);
