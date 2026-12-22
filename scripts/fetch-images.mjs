// Tự tìm 1–3 ảnh THẬT, có giấy phép tự do, cho mỗi bài viết và ghi rõ nguồn.
// Nguồn: Wikimedia Commons (CC0 / Public domain / CC BY / CC BY-SA), dự phòng: NASA Image Library (public domain).
//
// Cách dùng:
//   node scripts/fetch-images.mjs                 # mọi bài chưa có ảnh
//   node scripts/fetch-images.mjs --slug ten-bai  # một bài
//   node scripts/fetch-images.mjs --force         # lấy lại ảnh cho mọi bài
//   node scripts/fetch-images.mjs --count 2       # số ảnh mỗi bài (1–3, mặc định 3)
//
// Từ khóa tìm ảnh: trường `imageQuery` (tiếng Anh) trong bài; nếu không có thì dùng tags.

import { readdirSync, readFileSync, writeFileSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { join, extname } from 'node:path';
import YAML from 'yaml';

// Dịch chú thích ảnh sang tiếng Việt bằng Claude (chỉ khi có ANTHROPIC_API_KEY)
async function translateAlts(images, title) {
  if (!process.env.ANTHROPIC_API_KEY || FIXTURE) return images;
  try {
    const { default: Anthropic } = await import('@anthropic-ai/sdk');
    const { zodOutputFormat } = await import('@anthropic-ai/sdk/helpers/zod');
    const z = await import('zod/v4');
    const client = new Anthropic();
    const res = await client.beta.messages.parse({
      model: 'claude-opus-5-5', max_tokens: 4000,
      betas: ['server-side-fallback-2026-07-01'], fallbacks: 'default',
      output_config: { effort: 'low', format: zodOutputFormat(z.object({ captions: z.array(z.string()) })) },
      messages: [{ role: 'user', content: `Bài viết: "${title}". Dịch từng chú thích ảnh sau sang tiếng Việt tự nhiên, ngắn gọn (dưới 120 ký tự), bỏ mã số, đường link và chi tiết kỹ thuật thừa. Giữ đúng thứ tự, trả về đúng ${images.length} chú thích.\n` + images.map((x, i) => `${i + 1}. ${x.alt}`).join('\n') }],
    });
    const caps = res.parsed_output?.captions;
    if (caps?.length === images.length) return images.map((x, i) => ({ ...x, alt: caps[i] }));
  } catch (e) { console.warn('Không dịch được chú thích:', e.message); }
  return images;
}

const ARTICLES = 'src/content/articles';
const IMG_DIR = 'public/images';
const UA = 'BachKhoaTriThucImageBot/1.0 (static site image credits)';
const args = process.argv.slice(2);
const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : undefined; };
const FORCE = args.includes('--force');
const ONLY = opt('--slug');
const COUNT = Math.min(3, Math.max(1, Number(opt('--count') ?? 3)));
const FIXTURE = process.env.BKTT_FIXTURE; // dùng file JSON mẫu khi kiểm thử, không gọi mạng

const OK_LICENSE = /^(cc0|cc-zero|public domain|pd\b|pd-|cc by(-sa)? \d|cc-by(-sa)?-\d|attribution)/i;
const BAD_TITLE = /(logo|flag|icon|coat of arms|signature|seal of|map of|locator|\.svg|stamp)/i;
const strip = (h = '') => h.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&amp;/g, '&')
  .replace(/<[^>]*>/g, ' ').replace(/&[a-z#0-9]+;/gi, ' ').replace(/\s+/g, ' ').trim();
// Chú thích ảnh: lấy câu đầu, tối đa 140 ký tự
const firstSentence = (t) => { const m = t.match(/^(.{20,140}?[.!?])(\s|$)/); return (m ? m[1] : t.slice(0, 140)).trim(); };

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
// Gọi mạng có thử lại khi bị giới hạn tốc độ (429) hoặc lỗi máy chủ (5xx)
async function fetchRetry(url) {
  for (let i = 0; ; i++) {
    const r = await fetch(url, { headers: { 'User-Agent': UA } });
    if ((r.status === 429 || r.status >= 500) && i < 5) {
      const wait = Number(r.headers.get('retry-after')) * 1000 || 2000 * 2 ** i;
      console.log(`… ${r.status}, chờ ${Math.round(wait / 1000)} giây rồi thử lại`);
      await sleep(wait); continue;
    }
    return r;
  }
}
async function getJSON(url) {
  const r = await fetchRetry(url);
  if (!r.ok) throw new Error(`${r.status} ${url}`);
  return r.json();
}

export async function searchCommons(query, want) {
  const ask = (gen) => {
    const u = new URL('https://commons.wikimedia.org/w/api.php');
    Object.entries({ action: 'query', format: 'json', ...gen, prop: 'imageinfo', iiprop: 'url|size|mime|extmetadata', iiurlwidth: '1280' })
      .forEach(([k, v]) => u.searchParams.set(k, v));
    return getJSON(u);
  };
  let data = FIXTURE ? JSON.parse(readFileSync(FIXTURE, 'utf8'))
    : await ask({ generator: 'search', gsrsearch: `${query} filetype:bitmap`, gsrnamespace: '6', gsrlimit: '30' });
  // Máy tìm kiếm của Commons hay báo quá tải (cirrussearch-too-busy-error): khi đó lấy ảnh từ thể loại trùng tên từ khóa
  if (!FIXTURE && data?.error) {
    console.log(`… Commons báo lỗi tìm kiếm (${data.error.code}), thử thể loại "${query}"`);
    data = await ask({ generator: 'categorymembers', gcmtitle: `Category:${query}`, gcmtype: 'file', gcmlimit: '50' });
  }
  const pages = Object.values(data?.query?.pages ?? {}).sort((a, b) => (a.index ?? 0) - (b.index ?? 0));
  const out = [];
  for (const p of pages) {
    const ii = p.imageinfo?.[0]; if (!ii) continue;
    const m = ii.extmetadata ?? {};
    const license = strip(m.LicenseShortName?.value);
    if (!/image\/(jpeg|png)/.test(ii.mime) || ii.width < 1000) continue;
    const ratio = ii.width / ii.height; if (ratio < 1 || ratio > 2.4) continue;
    if (!OK_LICENSE.test(license) || BAD_TITLE.test(p.title)) continue;
    if (/^(true|yes)$/i.test(strip(m.Restrictions?.value)) ) continue;
    const alt = firstSentence(strip(m.ImageDescription?.value || m.ObjectName?.value || p.title.replace(/^File:|\.\w+$/g, '')));
    // bỏ ảnh gần trùng (cùng chú thích = thường là cùng bộ ảnh chụp liên tiếp)
    if (out.some((o) => o.alt.slice(0, 40) === alt.slice(0, 40))) continue;
    out.push({
      download: ii.thumburl || ii.url,
      alt: alt || firstSentence(strip(m.ImageDescription?.value || m.ObjectName?.value || p.title.replace(/^File:|\.\w+$/g, ''))),
      author: strip(m.Artist?.value).slice(0, 80) || 'Không rõ',
      license,
      licenseUrl: strip(m.LicenseUrl?.value) || undefined,
      source: 'Wikimedia Commons',
      sourceUrl: ii.descriptionurl,
    });
    if (out.length >= want) break;
  }
  return out;
}

export async function searchNASA(query, want) {
  if (FIXTURE) return [];
  const data = await getJSON(`https://images-api.nasa.gov/search?media_type=image&q=${encodeURIComponent(query)}`);
  const out = [];
  for (const it of data?.collection?.items ?? []) {
    const d = it.data?.[0]; if (!d?.nasa_id) continue;
    const assets = await getJSON(`https://images-api.nasa.gov/asset/${encodeURIComponent(d.nasa_id)}`);
    const href = assets.collection.items.map((x) => x.href).find((h) => /~(medium|large)\.jpg$/i.test(h));
    if (!href) continue;
    out.push({
      download: href.replace(/^http:/, 'https:'),
      alt: strip(d.title).slice(0, 140),
      author: strip(d.photographer || d.secondary_creator || d.center || 'NASA').slice(0, 80),
      license: 'Public domain (NASA)',
      licenseUrl: 'https://www.nasa.gov/nasa-brand-center/images-and-media/',
      source: 'NASA Image Library',
      sourceUrl: `https://images.nasa.gov/details/${encodeURIComponent(d.nasa_id)}`,
    });
    if (out.length >= want) break;
  }
  return out;
}

async function download(url, file) {
  const r = await fetchRetry(url);
  if (!r.ok) throw new Error(`Tải ảnh lỗi ${r.status}: ${url}`);
  writeFileSync(file, Buffer.from(await r.arrayBuffer()));
}

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
function figureHtml(img) {
  const lic = img.licenseUrl ? `<a href="${esc(img.licenseUrl)}" rel="nofollow noopener" target="_blank">${esc(img.license)}</a>` : esc(img.license);
  return `<!-- auto-img -->\n<figure><img src="${esc(img.src)}" alt="${esc(img.alt)}" loading="lazy" /><figcaption>${esc(img.alt.replace(/[.\s]+$/, ""))}. <span class="credit">Ảnh: ${esc(img.author)} / <a href="${esc(img.sourceUrl)}" rel="nofollow noopener" target="_blank">${esc(img.source)}</a>, ${lic}</span></figcaption></figure>\n<!-- /auto-img -->\n`;
}

// Chèn ảnh 2 và 3 vào trước tiêu đề "## " thứ 2 và thứ 3 của bài
export function insertFigures(body, imgs) {
  body = body.replace(/<!-- auto-img -->[\s\S]*?<!-- \/auto-img -->\n?/g, '');
  const lines = body.split('\n');
  const heads = lines.map((l, i) => (l.startsWith('## ') ? i : -1)).filter((i) => i >= 0);
  const extra = imgs.slice(1);
  extra.map((img, k) => ({ img, at: heads[k + 1] })).reverse().forEach(({ img, at }) => {
    if (at === undefined) lines.push('', figureHtml(img));
    else lines.splice(at, 0, figureHtml(img));
  });
  return lines.join('\n');
}

async function processFile(file) {
  const slug = file.replace(/\.md$/, '');
  if (ONLY && ONLY !== slug) return;
  const raw = readFileSync(join(ARTICLES, file), 'utf8');
  const m = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) return console.warn('Bỏ qua (không có frontmatter):', file);
  const fm = YAML.parse(m[1]);
  if (fm.images?.length && !FORCE) return;
  const query = fm.imageQuery || (fm.tags ?? []).join(' ') || fm.title;
  let found = [];
  if (!FIXTURE) await sleep(700); // tránh bị Wikimedia giới hạn tốc độ
  try { found = await searchCommons(query, COUNT); } catch (e) { console.warn('Commons lỗi:', e.message); }
  if (found.length < COUNT && !FIXTURE && fm.category === 'vu-tru') { // NASA chỉ hợp với bài vũ trụ
    try { found.push(...(await searchNASA(query, COUNT - found.length))); } catch (e) { console.warn('NASA lỗi:', e.message); }
  }
  if (!found.length) return console.warn(`⚠ Không tìm được ảnh phù hợp cho "${slug}" (từ khóa: ${query}). Hãy thêm imageQuery.`);

  const dir = join(IMG_DIR, slug);
  rmSync(dir, { recursive: true, force: true });
  mkdirSync(dir, { recursive: true });
  const images = [];
  for (const [i, f] of found.entries()) {
    const ext = (extname(new URL(f.download).pathname) || '.jpg').toLowerCase();
    const name = `${i + 1}${ext}`;
    try { if (!FIXTURE) await download(f.download, join(dir, name)); } catch (e) { console.warn(e.message); continue; }
    const { download: _, ...meta } = f;
    images.push({ src: `/images/${slug}/${name}`, ...meta });
  }
  if (!images.length) return;
  fm.images = await translateAlts(images, fm.title);
  const body = insertFigures(m[2], fm.images);
  writeFileSync(join(ARTICLES, file), `---\n${YAML.stringify(fm, { lineWidth: 0 }).trimEnd()}\n---\n${body}`);
  console.log(`✓ ${slug}: ${images.length} ảnh (${images.map((x) => x.source).join(', ')})`);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  if (!existsSync(ARTICLES)) { console.error('Chạy lệnh này ở thư mục gốc của website.'); process.exit(1); }
  for (const f of readdirSync(ARTICLES).filter((f) => f.endsWith('.md'))) await processFile(f);
}
