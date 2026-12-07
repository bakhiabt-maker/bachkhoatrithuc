// Đăng bài (kèm ảnh thật và ghi nguồn) từ website này sang WordPress qua REST API.
// Dùng khi anh chuyển sang WordPress: AI vẫn viết bài + lấy ảnh như cũ, script này đẩy bài sang WP.
//
// Biến môi trường:
//   WP_URL=https://ten-mien.vn          (địa chỉ WordPress)
//   WP_USER=ten-dang-nhap               (tài khoản quản trị/biên tập)
//   WP_APP_PASSWORD="xxxx xxxx xxxx"    (Users → Profile → Application Passwords trong WP)
//   WP_STATUS=publish | draft           (mặc định publish)
// Cách dùng:
//   node scripts/publish-wordpress.mjs            # đăng các bài chưa đăng
//   node scripts/publish-wordpress.mjs --dry      # xem trước, không gửi gì
//
// Bài đã đăng được ghi vào wordpress-published.json để không đăng trùng.

import { readdirSync, readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join, basename, extname } from 'node:path';
import YAML from 'yaml';
import { marked } from 'marked';
import { CATEGORIES } from './categories.mjs';

const ARTICLES = 'src/content/articles';
const LOG = 'wordpress-published.json';
const DRY = process.argv.includes('--dry');
const { WP_URL, WP_USER, WP_APP_PASSWORD } = process.env;
const STATUS = process.env.WP_STATUS || 'publish';
if (!DRY && !(WP_URL && WP_USER && WP_APP_PASSWORD)) { console.error('Thiếu WP_URL / WP_USER / WP_APP_PASSWORD'); process.exit(1); }

const api = (p) => `${WP_URL.replace(/\/$/, '')}/wp-json/wp/v2/${p}`;
const auth = 'Basic ' + Buffer.from(`${WP_USER}:${WP_APP_PASSWORD}`).toString('base64');
async function wp(path, init = {}) {
  const r = await fetch(api(path), { ...init, headers: { Authorization: auth, ...(init.headers || {}) } });
  if (!r.ok) throw new Error(`WordPress ${r.status} ${path}: ${(await r.text()).slice(0, 300)}`);
  return r.json();
}
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const termCache = {};
async function term(kind, name, extra = {}) {
  const key = `${kind}:${name}`;
  if (termCache[key]) return termCache[key];
  const found = await wp(`${kind}?search=${encodeURIComponent(name)}&per_page=100`);
  const hit = found.find((t) => t.name.toLowerCase() === name.toLowerCase());
  const id = hit ? hit.id : (await wp(kind, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ name, ...extra }) })).id;
  return (termCache[key] = id);
}

const MIME = { '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp' };
async function uploadImage(img, slug, i) {
  const file = join('public', img.src);
  const name = `${slug}-${i + 1}${extname(file)}`;
  const media = await wp('media', {
    method: 'POST',
    headers: { 'Content-Type': MIME[extname(file).toLowerCase()] || 'image/jpeg', 'Content-Disposition': `attachment; filename="${name}"` },
    body: readFileSync(file),
  });
  const caption = `${esc(img.alt)}. Ảnh: ${esc(img.author)} / <a href="${esc(img.sourceUrl)}" rel="nofollow noopener">${esc(img.source)}</a>, ${img.licenseUrl ? `<a href="${esc(img.licenseUrl)}" rel="nofollow noopener">${esc(img.license)}</a>` : esc(img.license)}`;
  await wp(`media/${media.id}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ alt_text: img.alt, caption }) });
  return { id: media.id, url: media.source_url };
}

const log = existsSync(LOG) ? JSON.parse(readFileSync(LOG, 'utf8')) : {};
const files = readdirSync(ARTICLES).filter((f) => f.endsWith('.md')).sort();
for (const f of files) {
  const slug = basename(f, '.md');
  if (log[slug]) continue;
  const m = readFileSync(join(ARTICLES, f), 'utf8').match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  const fm = YAML.parse(m[1]);
  if (fm.draft) continue;
  if (DRY) { console.log(`[thử] sẽ đăng: ${fm.title} (${(fm.images || []).length} ảnh)`); continue; }
  try {
    const images = fm.images || [];
    const uploaded = [];
    for (const [i, img] of images.entries()) uploaded.push(await uploadImage(img, slug, i));
    let html = marked.parse(m[2]);
    images.forEach((img, i) => { html = html.split(`src="${img.src}"`).join(`src="${uploaded[i].url}"`); });
    if (fm.sources?.length) html += `<h3>Nguồn tham khảo</h3><ul>${fm.sources.map((s) => `<li><a href="${esc(s.url)}" rel="nofollow noopener" target="_blank">${esc(s.name)}</a></li>`).join('')}</ul>`;
    const cat = CATEGORIES[fm.category] ?? fm.category;
    const post = await wp('posts', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        title: fm.title, slug, excerpt: fm.description, content: html, status: STATUS,
        date: `${String(fm.date).slice(0, 10)}T07:00:00`,
        categories: [await term('categories', cat)],
        tags: await Promise.all((fm.tags || []).map((t) => term('tags', t))),
        ...(uploaded[0] ? { featured_media: uploaded[0].id } : {}),
      }),
    });
    log[slug] = { id: post.id, link: post.link };
    writeFileSync(LOG, JSON.stringify(log, null, 2));
    console.log(`✓ Đã đăng: ${fm.title} -> ${post.link}`);
  } catch (e) { console.error(`✗ ${slug}: ${e.message}`); }
}
