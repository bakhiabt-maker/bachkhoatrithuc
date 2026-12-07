// Áp chú thích ảnh tiếng Việt (viết tay) từ file JSON: { "slug": ["chú thích 1", null, "chú thích 3"] }
// true = giữ nguyên ảnh. Dạng {"q": "truy vấn mới", "c": [...]} để đổi imageQuery (bỏ hết ảnh → CI lấy lại theo truy vấn mới).
// null = bỏ ảnh đó (không hợp/ trùng). Ảnh đầu còn lại làm ảnh bìa; ảnh còn lại chèn vào thân bài.
// Cách chạy: node scripts/apply-captions.mjs data/captions-vi.json
import { readFileSync, writeFileSync, existsSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import YAML from 'yaml';
import { insertFigures } from './fetch-images.mjs';

const ARTICLES = 'src/content/articles';
const map = JSON.parse(readFileSync(process.argv[2], 'utf8'));
let n = 0;
for (const [slug, entry] of Object.entries(map)) {
  const caps = Array.isArray(entry) ? entry : (entry.c || []);
  const file = join(ARTICLES, `${slug}.md`);
  if (!existsSync(file)) { console.warn('Không có bài:', slug); continue; }
  const raw = readFileSync(file, 'utf8');
  const m = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  const fm = YAML.parse(m[1]);
  if (!Array.isArray(entry) && entry.q) fm.imageQuery = entry.q;
  if (!fm.images?.length) {
    if (!Array.isArray(entry) && entry.q) { writeFileSync(file, `---\n${YAML.stringify(fm, { lineWidth: 0 }).trimEnd()}\n---\n${m[2]}`); n++; }
    else console.warn('Bài chưa có ảnh:', slug);
    continue;
  }
  const kept = [];
  fm.images.forEach((img, i) => {
    const cap = caps[i];
    if (cap === null) { rmSync(join('public', img.src), { force: true }); return; }
    kept.push(cap === undefined || cap === true ? img : { ...img, alt: cap });
  });
  if (kept.length) fm.images = kept; else delete fm.images;
  const body = insertFigures(m[2], kept);
  writeFileSync(file, `---\n${YAML.stringify(fm, { lineWidth: 0 }).trimEnd()}\n---\n${body}`);
  n++;
}
console.log(`Đã cập nhật chú thích cho ${n} bài.`);
