// AI tự chọn đề tài, tra cứu trên web và viết 1 bài kiến thức tiếng Việt mỗi ngày.
//
// Cần biến môi trường ANTHROPIC_API_KEY (đặt trong GitHub: Settings → Secrets → Actions).
// Cách dùng:
//   node scripts/write-article.mjs                 # 1 bài, tự chọn chuyên mục
//   node scripts/write-article.mjs --count 2       # 2 bài
//   node scripts/write-article.mjs --category vu-tru
//   BKTT_MOCK=1 node scripts/write-article.mjs     # chạy thử không gọi AI
//
// Bài được lưu vào src/content/articles/<slug>.md. Ảnh thật do scripts/fetch-images.mjs lấy sau đó.
// Đặt PUBLISH_MODE=draft nếu muốn bài vào dạng nháp (draft: true) để duyệt trước.

import Anthropic from '@anthropic-ai/sdk';
import { zodOutputFormat } from '@anthropic-ai/sdk/helpers/zod';
import * as z from 'zod/v4';
import { readdirSync, readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import YAML from 'yaml';
import { CATEGORY_GUIDE } from './categories.mjs';

const ARTICLES = 'src/content/articles';
const MODEL = process.env.BKTT_MODEL || 'claude-opus-5-5';
const BETAS = ['server-side-fallback-2026-07-01'];

const CATEGORIES = CATEGORY_GUIDE;

const args = process.argv.slice(2);
const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : undefined; };
const COUNT = Math.max(1, Number(opt('--count') ?? 1));
const MOCK = !!process.env.BKTT_MOCK;
const DRAFT = process.env.PUBLISH_MODE === 'draft';
// Viết theo danh sách đề tài: --shard 0/4 --limit 25 (lấy đề tài pending có id % 4 == 0)
const QUEUE = 'data/topic-queue.json';
const SHARD = opt('--shard');

const slugify = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd')
  .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 80).replace(/-$/, '');
const today = () => new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10); // giờ Việt Nam

function existingArticles() {
  return readdirSync(ARTICLES).filter((f) => f.endsWith('.md')).map((f) => {
    const m = readFileSync(join(ARTICLES, f), 'utf8').match(/^---\n([\s\S]*?)\n---/);
    const fm = m ? YAML.parse(m[1]) : {};
    return { slug: f.replace(/\.md$/, ''), title: fm.title, category: fm.category, date: String(fm.date ?? ''), topicId: fm.topicId };
  });
}

// Chọn chuyên mục lâu chưa có bài nhất
function pickCategory(list) {
  const forced = opt('--category');
  if (forced) return forced;
  const last = Object.fromEntries(Object.keys(CATEGORIES).map((c) => [c, '']));
  for (const a of list) if (a.category in last && a.date > last[a.category]) last[a.category] = a.date;
  return Object.entries(last).sort((a, b) => a[1].localeCompare(b[1]))[0][0];
}

const ArticleSchema = z.object({
  title: z.string().describe('Tiêu đề tiếng Việt hấp dẫn, đúng sự thật, không giật tít, dưới 90 ký tự'),
  description: z.string().describe('Sapo 1–2 câu, dưới 200 ký tự'),
  tags: z.array(z.string()).describe('3–5 thẻ tiếng Việt viết thường'),
  imageQuery: z.string().describe('2–4 từ khóa TIẾNG ANH để tìm ảnh thật minh họa trên Wikimedia Commons, ví dụ "Great Pyramid of Giza"'),
  body: z.string().describe('Thân bài Markdown tiếng Việt, 600–900 từ, 3–5 tiêu đề "## ", không lặp lại tiêu đề bài, không chèn ảnh'),
  sources: z.array(z.object({ name: z.string(), url: z.string() })).describe('2–4 nguồn đã thực sự đọc khi tra cứu'),
});

const SYSTEM = `Bạn là biên tập viên của "Bách Khoa Tri Thức", trang tin kiến thức khoa học tiếng Việt.
Giọng văn: tò mò, dễ hiểu, đáng tin. Mở bài bằng một câu hỏi hoặc sự thật bất ngờ. Câu ngắn, giải thích thuật ngữ ngay lần đầu.
Mọi số liệu và khẳng định phải kiểm chứng được bằng nguồn uy tín (NASA, cơ quan khoa học, đại học, tạp chí, bách khoa toàn thư, báo khoa học lớn).
Không bịa số liệu, không phóng đại, không giật tít. Với chủ đề sức khỏe: chỉ cung cấp kiến thức, không chẩn đoán hay khuyên dùng thuốc, nhắc người đọc hỏi ý kiến bác sĩ khi phù hợp.
Viết bằng tiếng Việt chuẩn, có dấu đầy đủ. Bài viết là nội dung gốc, diễn đạt lại bằng lời của mình, không chép nguyên văn nguồn.`;

async function research(client, category, list, topic) {
  const recent = list.map((a) => `- ${a.title}`).join('\n');
  const messages = [{
    role: 'user',
    content: `Hôm nay là ${today()}. Hãy viết 1 bài mới cho chuyên mục: ${CATEGORIES[category]}.

${topic ? `1. Đề tài: "${topic.topic}". Góc nhìn: ${topic.angle}` : `1. Chọn một đề tài thú vị, có giá trị kiến thức, ưu tiên phát hiện hoặc sự kiện khoa học mới gần đây (nếu có), hoặc một câu hỏi "vì sao" mà nhiều người tò mò.
   KHÔNG trùng hoặc gần trùng các bài đã đăng:
${recent}`}
2. Dùng công cụ tìm kiếm web để tra cứu và kiểm chứng thông tin từ ít nhất 2 nguồn uy tín.
3. Viết bài hoàn chỉnh bằng tiếng Việt (600–900 từ, có 3–5 tiêu đề phụ "## "), cuối cùng liệt kê nguồn đã dùng kèm URL đầy đủ.`,
  }];
  const tools = [{ type: 'web_search_20260318', name: 'web_search', max_uses: 8 }];
  const seenUrls = new Set();
  let text = '';
  for (let turn = 0; turn < 5; turn++) {
    const stream = client.beta.messages.stream({
      model: MODEL, max_tokens: 32000, betas: BETAS, fallbacks: 'default',
      system: SYSTEM, tools, messages, output_config: { effort: 'medium' },
    });
    const msg = await stream.finalMessage();
    if (msg.stop_reason === 'refusal') throw new Error('AI từ chối viết đề tài này');
    for (const b of msg.content) {
      if (b.type === 'web_search_tool_result' && Array.isArray(b.content)) b.content.forEach((r) => seenUrls.add(r.url));
      if (b.type === 'text') text += b.text;
    }
    if (msg.stop_reason !== 'pause_turn') break;
    messages.push({ role: 'assistant', content: msg.content }); // tiếp tục lượt bị tạm dừng
  }
  return { draft: text, seenUrls };
}

async function structure(client, draft) {
  const res = await client.beta.messages.parse({
    model: MODEL, max_tokens: 16000, betas: BETAS, fallbacks: 'default',
    output_config: { effort: 'low', format: zodOutputFormat(ArticleSchema) },
    messages: [{ role: 'user', content: `Chuyển bài viết dưới đây sang dạng JSON theo schema. Giữ nguyên nội dung, chỉ chỉnh lỗi chính tả nếu có. Thân bài không chứa tiêu đề bài và không chứa phần nguồn tham khảo.\n\n<bai_viet>\n${draft}\n</bai_viet>` }],
  });
  if (res.stop_reason === 'refusal' || !res.parsed_output) throw new Error('Không chuyển được bài sang JSON');
  return res.parsed_output;
}

function mockArticle() {
  return {
    title: 'Vì sao mèo luôn tiếp đất bằng bốn chân?',
    description: 'Phản xạ xoay người giữa không trung giúp mèo hạ cánh an toàn. Đây là bài thử nghiệm.',
    tags: ['mèo', 'phản xạ', 'vật lý'],
    imageQuery: 'cat falling righting reflex',
    body: 'Mở bài thử nghiệm.\n\n## Phản xạ tự điều chỉnh\n\nNội dung.\n\n## Vật lý của cú xoay\n\nNội dung.\n\n## Có phải luôn an toàn?\n\nNội dung.',
    sources: [{ name: 'Wikipedia – Cat righting reflex', url: 'https://en.wikipedia.org/wiki/Cat_righting_reflex' }],
  };
}

async function writeOne(client, topic) {
  const list = existingArticles();
  const category = topic ? topic.category : pickCategory(list);
  let art, seenUrls = new Set();
  if (MOCK) art = mockArticle();
  else {
    const r = await research(client, category, list, topic);
    seenUrls = r.seenUrls;
    art = await structure(client, r.draft);
  }
  // Chỉ giữ nguồn mà AI thực sự gặp khi tìm kiếm (chống bịa link)
  const sources = MOCK ? art.sources : art.sources.filter((s) => [...seenUrls].some((u) => u.replace(/\/$/, '') === s.url.replace(/\/$/, '')));
  if (!MOCK && sources.length === 0) throw new Error('Không có nguồn kiểm chứng được – bỏ bài này');
  let slug = slugify(art.title) || `bai-${Date.now()}`;
  while (existsSync(join(ARTICLES, `${slug}.md`))) slug += '-2';
  const fm = {
    title: art.title, description: art.description, date: today(), category,
    imageQuery: topic?.imageQuery || art.imageQuery, ...(topic ? { topicId: topic.id } : {}), tags: art.tags.map((t) => t.toLowerCase()).slice(0, 5),
    author: 'Ban biên tập', ...(DRAFT ? { draft: true } : {}), sources,
  };
  const body = art.body.replace(/^#\s.*\n+/, '').trim();
  writeFileSync(join(ARTICLES, `${slug}.md`), `---\n${YAML.stringify(fm, { lineWidth: 0 }).trimEnd()}\n---\n\n${body}\n`);
  console.log(`✓ Bài mới [${category}]: ${art.title} -> ${slug}.md (${sources.length} nguồn)`);
}

if (!MOCK && !process.env.ANTHROPIC_API_KEY) { console.error('Thiếu ANTHROPIC_API_KEY'); process.exit(1); }
const client = MOCK ? null : new Anthropic();
let jobs = Array.from({ length: COUNT }, () => null);
if (SHARD) {
  const [i, k] = SHARD.split('/').map(Number);
  const done = new Set(existingArticles().map((a) => a.topicId).filter(Boolean));
  const queue = JSON.parse(readFileSync(QUEUE, 'utf8'));
  jobs = queue.filter((q) => q.status === 'pending' && !done.has(q.id) && q.id % k === i).slice(0, Number(opt('--limit') ?? 1000));
  console.log(`Phần ${i}/${k}: ${jobs.length} đề tài`);
}
let ok = 0;
for (const topic of jobs) {
  try { await writeOne(client, topic); ok++; } catch (e) {
    if (e instanceof Anthropic.APIError) console.error(`Lỗi API ${e.status}: ${e.message}`);
    else console.error('Lỗi:', e.message);
  }
}
console.log(`Xong: ${ok}/${jobs.length} bài`);
if (ok === 0 && jobs.length) process.exit(1);
