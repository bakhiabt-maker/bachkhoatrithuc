import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Địa chỉ website. Khi có tên miền riêng, đổi thành 'https://ten-mien-cua-anh.vn/'
const SITE = process.env.SITE_URL ?? 'https://bakhiabt-maker.github.io/bachkhoatrithuc/';
const ORIGIN = new URL(SITE).origin + '/';

export default defineConfig({
  site: SITE,
  integrations: [
    sitemap({
      serialize(item) {
        if (!item.url.startsWith(SITE)) item.url = SITE + item.url.slice(ORIGIN.length);
        return item;
      },
    }),
  ],
});
