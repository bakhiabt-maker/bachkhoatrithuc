import { readFileSync, readdirSync } from 'node:fs';
import YAML from 'yaml';
const out=[];
for (const f of readdirSync('src/content/articles').sort()) {
  const raw=readFileSync('src/content/articles/'+f,'utf8');
  const fm=YAML.parse(raw.match(/^---\n([\s\S]*?)\n---/)[1]);
  if(!fm.images?.length) continue;
  if (process.argv[2]==='vi-skip' && fm.images.every(i=>/[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/i.test(i.alt))) continue;
  out.push('#'+f.replace('.md','')+' | '+fm.title);
  fm.images.forEach((im,i)=>out.push(`  ${i+1}. ${im.alt.replace(/\s+/g,' ').slice(0,120)}`));
}
console.log(out.join('\n'));
