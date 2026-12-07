import rss from '@astrojs/rss';
import type { APIContext } from 'astro';
import { getArticles } from '../lib';
import { SITE } from '../data/site';

export async function GET(context: APIContext) {
  const items = await getArticles();
  return rss({
    title: SITE.name,
    description: SITE.description,
    site: context.site!,
    items: items.slice(0, 50).map((a) => ({
      title: a.data.title,
      description: a.data.description,
      pubDate: a.data.date,
      link: `bai-viet/${a.id}/`,
      categories: [a.data.category, ...a.data.tags],
    })),
  });
}
