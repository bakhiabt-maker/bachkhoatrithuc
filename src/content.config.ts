import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { CATEGORY_SLUGS } from './data/categories';

const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/articles' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.coerce.date(),
    category: z.enum(CATEGORY_SLUGS as [string, ...string[]]),
    tags: z.array(z.string()).default([]),
    // Từ khóa tiếng Anh để công cụ tự tìm ảnh (Wikimedia Commons / NASA)
    imageQuery: z.string().optional(),
    topicId: z.number().optional(),
    // 1–3 ảnh thật, mỗi ảnh có tác giả, giấy phép, link nguồn
    images: z.array(z.object({
      src: z.string(),
      alt: z.string().default(''),
      author: z.string().default(''),
      license: z.string().default(''),
      licenseUrl: z.string().optional(),
      source: z.string().default('Wikimedia Commons'),
      sourceUrl: z.string(),
    })).max(3).default([]),
    author: z.string().default('Ban biên tập'),
    featured: z.boolean().default(false),
    draft: z.boolean().default(false),
    sources: z.array(z.object({ name: z.string(), url: z.string() })).default([]),
  }),
});

export const collections = { articles };
