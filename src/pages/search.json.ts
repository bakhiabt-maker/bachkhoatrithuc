import { getArticles } from '../lib';
import { getCategory } from '../data/categories';

export async function GET() {
  const items = (await getArticles()).map((a) => ({
    url: `/bai-viet/${a.id}/`,
    title: a.data.title,
    description: a.data.description,
    category: getCategory(a.data.category).name,
    text: (a.data.tags.join(' ') + ' ' + (a.body ?? '').slice(0, 1500)).replace(/[#*_>\[\]()]/g, ' '),
  }));
  return new Response(JSON.stringify(items), { headers: { 'Content-Type': 'application/json' } });
}
