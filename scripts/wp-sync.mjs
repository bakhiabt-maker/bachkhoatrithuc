// Đưa bài mới lên WordPress (chạy trong GitHub Actions sau bước lấy ảnh).
// Chỉ đăng bài CHƯA có trên WP (so theo slug) và đã có chú thích ảnh tiếng Việt.
// Biến môi trường (đặt trong GitHub → Settings → Secrets and variables → Actions):
//   WP_URL (mặc định https://bachkhoatrithuc.com), WP_USER, WP_APP_PASSWORD (Application Password của WP)
// Thử không gửi gì: node scripts/wp-sync.mjs --dry
import { execFileSync } from 'node:child_process';
import { readFileSync, mkdtempSync } from 'node:fs';
import { join, extname } from 'node:path';
import { tmpdir } from 'node:os';

const DRY = process.argv.includes('--dry');
const WP_URL = (process.env.WP_URL || 'https://bachkhoatrithuc.com').replace(/\/$/, '');
const { WP_USER, WP_APP_PASSWORD } = process.env;
if (!WP_USER || !WP_APP_PASSWORD) { console.log('Chưa có WP_USER / WP_APP_PASSWORD – bỏ qua đăng WordPress'); process.exit(0); }
const BASE = 'https://bakhiabt-maker.github.io/bachkhoatrithuc';
const auth = 'Basic ' + Buffer.from(`${WP_USER}:${WP_APP_PASSWORD.replace(/\s+/g, '')}`).toString('base64');
async function wp(path, init = {}) {
  const r = await fetch(`${WP_URL}/wp-json/wp/v2/${path}`, { ...init, headers: { Authorization: auth, ...(init.headers || {}) } });
  if (!r.ok) throw new Error(`WP ${r.status} ${path}: ${(await r.text()).slice(0, 200)}`);
  return r;
}
const VI = /[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/i;

const out = join(mkdtempSync(join(tmpdir(), 'wp-')), 'posts.json');
execFileSync('node', ['scripts/export-wp-json.mjs', out], { stdio: 'inherit' });
const { posts } = JSON.parse(readFileSync(out, 'utf8'));

const have = new Set();
for (let page = 1; ; page++) {
  const r = await wp(`posts?per_page=100&page=${page}&_fields=slug&status=publish,future,draft,pending,private`).catch(() => null);
  if (!r) break;
  const a = await r.json(); a.forEach((p) => have.add(p.slug));
  if (a.length < 100) break;
}
console.log('WordPress đang có', have.size, 'bài');

const cats = {}; for (const c of await (await wp('categories?per_page=100&_fields=id,slug')).json()) cats[c.slug] = c.id;
const tagCache = {};
async function tagId(name) {
  const k = name.toLowerCase(); if (tagCache[k]) return tagCache[k];
  const r = await fetch(`${WP_URL}/wp-json/wp/v2/tags`, { method: 'POST', headers: { Authorization: auth, 'Content-Type': 'application/json' }, body: JSON.stringify({ name }) });
  const j = await r.json(); return (tagCache[k] = j.id || j.data?.term_id);
}
const MIME = { '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.gif': 'image/gif' };

let n = 0;
for (const p of posts) {
  if (have.has(p.slug)) continue;
  if (p.images.some((i) => !VI.test(i.alt))) { console.log('Chờ chú thích ảnh tiếng Việt:', p.slug); continue; }
  if (DRY) { console.log('[thử] sẽ đăng:', p.title); continue; }
  try {
    let html = p.html; let feat = 0;
    for (const [i, img] of p.images.entries()) {
      const file = join('public', img.url.replace(BASE, ''));
      const ext = extname(file).toLowerCase();
      const m = await (await wp('media', { method: 'POST', headers: { 'Content-Type': MIME[ext] || 'image/jpeg', 'Content-Disposition': `attachment; filename="${p.slug}-${i + 1}${ext}"` }, body: readFileSync(file) })).json();
      await wp(`media/${m.id}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ alt_text: img.alt, caption: img.caption, title: img.alt.slice(0, 90) }) });
      if (i === 0) feat = m.id;
      html = html.split(img.url).join(m.source_url);
    }
    const tags = []; for (const t of p.tags) { const id = await tagId(t); if (id) tags.push(id); }
    const r = await (await wp('posts', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ title: p.title, slug: p.slug, content: html, excerpt: p.excerpt, status: 'publish', date: p.date, categories: [cats[p.category]].filter(Boolean), tags, featured_media: feat }) })).json();
    console.log(`✓ ${r.status === 'future' ? 'Hẹn giờ' : 'Đã đăng'}: ${p.title} (${r.date})`); n++;
  } catch (e) { console.error('✗', p.slug, e.message); }
}
console.log('Xong, đăng thêm', n, 'bài');
