// Lập danh sách đề tài cho việc viết hàng loạt: đa dạng lĩnh vực, không trùng bài đã có.
//   node scripts/plan-topics.mjs --total 300
// Kết quả thêm vào data/topic-queue.json (mỗi đề tài: id, category, topic, angle, imageQuery).

import Anthropic from '@anthropic-ai/sdk';
import { zodOutputFormat } from '@anthropic-ai/sdk/helpers/zod';
import * as z from 'zod/v4';
import { readFileSync, writeFileSync, existsSync, readdirSync } from 'node:fs';
import YAML from 'yaml';
import { CATEGORY_GUIDE } from './categories.mjs';

const QUEUE = 'data/topic-queue.json';
const MODEL = process.env.BKTT_MODEL || 'claude-opus-5-5';
const args = process.argv.slice(2);
const TOTAL = Number(args[args.indexOf('--total') + 1] || 0) || 100;

const queue = existsSync(QUEUE) ? JSON.parse(readFileSync(QUEUE, 'utf8')) : [];
const titles = readdirSync('src/content/articles').filter((f) => f.endsWith('.md'))
  .map((f) => YAML.parse(readFileSync(`src/content/articles/${f}`, 'utf8').match(/^---\n([\s\S]*?)\n---/)[1]).title);
const known = () => [...titles, ...queue.map((q) => q.topic)];

const Schema = z.object({ topics: z.array(z.object({
  topic: z.string().describe('Câu hỏi hoặc tiêu đề đề tài bằng tiếng Việt'),
  angle: z.string().describe('Góc nhìn/ý chính cần làm rõ, 1 câu'),
  imageQuery: z.string().describe('2–4 từ khóa tiếng Anh để tìm ảnh thật trên Wikimedia Commons'),
})) });

const client = new Anthropic();
const cats = Object.keys(CATEGORY_GUIDE);
const perCat = Math.ceil(TOTAL / cats.length);
let nextId = queue.reduce((m, q) => Math.max(m, q.id), 0) + 1;

for (const cat of cats) {
  let need = perCat;
  while (need > 0) {
    const n = Math.min(need, 25);
    const res = await client.beta.messages.parse({
      model: MODEL, max_tokens: 16000, betas: ['server-side-fallback-2026-07-01'], fallbacks: 'default',
      output_config: { effort: 'medium', format: zodOutputFormat(Schema) },
      messages: [{ role: 'user', content: `Bạn lập kế hoạch nội dung cho trang tin kiến thức tiếng Việt "Bách Khoa Tri Thức".
Đề xuất ${n} đề tài cho chuyên mục: ${CATEGORY_GUIDE[cat]}.
Yêu cầu: đa dạng các tiểu lĩnh vực trong chuyên mục; mỗi đề tài là kiến thức có thật, kiểm chứng được bằng nguồn uy tín; hấp dẫn người đọc phổ thông Việt Nam (có thể liên hệ Việt Nam khi phù hợp); không giật tít; không trùng hoặc gần trùng các đề tài đã có dưới đây.
Đề tài đã có:
${known().map((t) => '- ' + t).join('\n')}` }],
    });
    const got = res.parsed_output?.topics ?? [];
    if (!got.length) { console.warn(`Không lập được đề tài cho ${cat}`); break; }
    for (const t of got.slice(0, n)) queue.push({ id: nextId++, category: cat, ...t, status: 'pending' });
    need -= got.length;
    writeFileSync(QUEUE, JSON.stringify(queue, null, 2));
    console.log(`✓ ${cat}: +${got.length} đề tài`);
  }
}
console.log(`Tổng số đề tài chờ viết: ${queue.filter((q) => q.status === 'pending').length}`);
