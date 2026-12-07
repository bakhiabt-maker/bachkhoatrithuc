// Chuyển link tuyệt đối thành link tương đối để xem trước ở bất kỳ đâu (dist -> dist-preview)
import { cpSync, readdirSync, readFileSync, writeFileSync, rmSync, statSync } from 'node:fs';
import { join, relative, sep } from 'node:path';
const src = 'dist', out = 'dist-preview';
rmSync(out, { recursive: true, force: true });
cpSync(src, out, { recursive: true });
const walk = (d) => readdirSync(d).flatMap((f) => (statSync(join(d, f)).isDirectory() ? walk(join(d, f)) : [join(d, f)]));
for (const file of walk(out)) {
  if (!/\.(html|js)$/.test(file)) continue;
  const depth = relative(out, file).split(sep).length - 1;
  const pre = depth ? '../'.repeat(depth) : './';
  let s = readFileSync(file, 'utf8');
  const fix = (p) => {
    let r = p.replace(/^\//, '');
    if (r === '' || r.endsWith('/')) r += 'index.html';
    else if (!/\.[a-z0-9]+$/i.test(r)) r += '/index.html';
    return file.endsWith('.js') ? r : pre + r;
  };
  if (file.endsWith('.html')) {
    s = s.replace(/(href|src|action)="(\/(?!\/)[^"#?]*)"/g, (_, a, p) => `${a}="${fix(p)}"`);
    s = s.replace(/fetch\(`\/search\.json`\)/g, `fetch("${pre}search.json")`);
  }
  // kết quả tìm kiếm: url trong search.json
  writeFileSync(file, s);
}
// search.json: url tuyệt đối -> tương đối so với trang tim-kiem/
const sj = join(out, 'search.json');
writeFileSync(sj, readFileSync(sj, 'utf8').replace(/"url":"\/([^"]*)\/"/g, '"url":"../$1/index.html"'));
console.log('OK', out);
// Đổi thư mục _astro -> assets (một số nơi lưu trữ không nhận tên bắt đầu bằng _)
import { renameSync } from 'node:fs';
renameSync(join(out, '_astro'), join(out, 'assets'));
for (const f of walk(out)) if (f.endsWith('.html')) writeFileSync(f, readFileSync(f, 'utf8').replaceAll('_astro/', 'assets/'));
