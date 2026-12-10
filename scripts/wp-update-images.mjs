// Thêm/cập nhật ảnh cho bài ĐÃ có trên WordPress (wp-sync bỏ qua bài đã có).
// Tải ảnh trong public/images lên thư viện media, thay nội dung bài và ảnh đại diện. Giữ nguyên ngày giờ, trạng thái.
// Cách chạy (trong phiên Claude): NODE_USE_ENV_PROXY=1 node scripts/wp-update-images.mjs --slug ten-bai [--slug ...]
import { execFileSync } from 'node:child_process';
import { readFileSync, mkdtempSync, existsSync } from 'node:fs';
import { join, extname } from 'node:path';
import { tmpdir } from 'node:os';

const WP_URL = (process.env.WP_URL || 'https://bachkhoatrithuc.com').replace(/\/$/, '');
const BASE = 'https://bakhiabt-maker.github.io/bachkhoatrithuc';
const ONLY = process.argv.flatMap((a, i, all) => (a === '--slug' && all[i + 1] ? [all[i + 1]] : []));
if (!ONLY.length) { console.log('Cần --slug'); process.exit(1); }
async function wp(path, init = {}) {
  const r = await fetch(`${WP_URL}/wp-json/wp/v2/${path}`, init);
  if (!r.ok) throw new Error(`WP ${r.status} ${path}: ${(await r.text()).slice(0, 200)}`);
  return r.json();
}
const MIME = { '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp' };
const out = join(mkdtempSync(join(tmpdir(), 'wp-')), 'posts.json');
execFileSync('node', ['scripts/export-wp-json.mjs', out], { stdio: 'inherit' });
const { posts } = JSON.parse(readFileSync(out, 'utf8'));
for (const slug of ONLY) {
  const p = posts.find((x) => x.slug === slug);
  if (!p) { console.log('Không có bài trong kho:', slug); continue; }
  const [wpPost] = await wp(`posts?slug=${slug}&status=publish,future,draft,pending,private&_fields=id,date,status`);
  if (!wpPost) { console.log('Chưa có trên WP:', slug); continue; }
  if (!p.images.length) { console.log('Bài chưa có ảnh trong kho:', slug); continue; }
  let html = p.html; let feat = 0;
  for (const [i, img] of p.images.entries()) {
    const file = join('public', decodeURI(img.url.replace(BASE, '')));
    if (!existsSync(file)) throw new Error('Thiếu ảnh ' + file);
    const ext = extname(file).toLowerCase();
    const m = await wp('media', { method: 'POST', headers: { 'Content-Type': MIME[ext] || 'image/jpeg', 'Content-Disposition': `attachment; filename="${slug}-${i + 1}${ext}"` }, body: readFileSync(file) });
    await wp(`media/${m.id}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ alt_text: img.alt, caption: img.caption, title: img.alt.slice(0, 90), post: wpPost.id }) });
    if (i === 0) feat = m.id;
    html = html.split(img.url).join(m.source_url);
  }
  const r = await wp(`posts/${wpPost.id}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content: html, featured_media: feat }) });
  console.log(`✓ ${slug}: ${p.images.length} ảnh, ${r.status} ${r.date}`);
}
