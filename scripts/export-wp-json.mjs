// Xuất toàn bộ bài ra JSON để nhập vào WordPress qua REST API (chạy script nhập trong trang quản trị).
// Cách chạy: node scripts/export-wp-json.mjs public/wxr/posts.json
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import YAML from 'yaml';
import { marked } from 'marked';
import { CATEGORIES } from './categories.mjs';

const BASE = (process.env.IMAGE_BASE || 'https://bakhiabt-maker.github.io/bachkhoatrithuc').replace(/\/$/, '');
const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const abs = (src) => (src.startsWith('http') ? src : BASE + src);
const credit = (img) => `Ảnh: ${esc(img.author)} / <a href="${esc(img.sourceUrl)}" rel="nofollow noopener" target="_blank">${esc(img.source)}</a>, `
  + (img.licenseUrl ? `<a href="${esc(img.licenseUrl)}" rel="nofollow noopener" target="_blank">${esc(img.license)}</a>` : esc(img.license));

const SLOT = {};
const CAT_HOUR = { 'vu-tru': 6, 'khoa-hoc': 8, 'cong-nghe': 10, 'sinh-hoc': 12, 'suc-khoe': 14, 'lich-su': 17, 'trai-dat': 19, 'kham-pha': 21 };
const posts = readdirSync('src/content/articles').filter((f) => f.endsWith('.md')).sort().map((f) => {
  const raw = readFileSync(join('src/content/articles', f), 'utf8');
  const m = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  const fm = YAML.parse(m[1]);
  if (fm.draft) return null;
  const images = (fm.images ?? []).map((img) => ({ url: abs(img.src), alt: img.alt, caption: `${esc(img.alt)}. ${credit(img)}` }));
  let html = marked.parse(m[2].replace(/src="(\/images\/[^"]+)"/g, (_, s) => `src="${abs(s)}"`));
  if (fm.images?.[0]) html += `\n<p class="anh-bia-nguon"><em>Ảnh đầu bài: ${esc(fm.images[0].alt)}. ${credit(fm.images[0])}</em></p>`;
  if (fm.sources?.length) html += `\n<h2>Nguồn tham khảo</h2>\n<ul class="nguon-tham-khao">\n${fm.sources.map((s) => `<li><a href="${esc(s.url)}" rel="nofollow noopener" target="_blank">${esc(s.name)}</a></li>`).join('\n')}\n</ul>`;
  const d = new Date(fm.date);
  const day = d.toISOString().slice(0, 10);
  // Bài từ 10/12/2026 trở đi: giờ đăng cố định 7h, 12h, 19h (giờ VN) theo thứ tự tên tệp trong ngày; bài cũ giữ 8h như trước.
  // Tuần thử 14–20/12/2026: mỗi ngày 8 bài, mỗi chuyên mục 1 bài, giờ đăng cố định theo chuyên mục (bài thứ 2 cùng chuyên mục +30 phút).
  const k = `${day}|${fm.category}`; const nth = (SLOT[k] = (SLOT[k] ?? -1) + 1);
  const date = day >= '2026-12-14' && day <= '2026-12-20'
    ? `${day}T${String(CAT_HOUR[fm.category] ?? 22).padStart(2, '0')}:${String(5 + 30 * Math.min(nth, 1)).padStart(2, '0')}:00`
    : day >= '2026-12-10'
    ? `${day}T${['07:05', '12:05', '19:05', '21:05'][Math.min(3, (SLOT[day] = (SLOT[day] ?? -1) + 1))]}:00`
    : `${day}T08:${String((f.length * 7) % 60).padStart(2, '0')}:00`;
  return { slug: f.replace(/\.md$/, ''), title: fm.title, date, excerpt: fm.description, category: fm.category, tags: fm.tags ?? [], sticky: !!fm.featured, html, images };
}).filter(Boolean).sort((a, b) => a.date.localeCompare(b.date));

writeFileSync(process.argv[2] || 'posts.json', JSON.stringify({ categories: CATEGORIES, posts }));
console.log(posts.length, 'bài,', posts.reduce((s, p) => s + p.images.length, 0), 'ảnh');
