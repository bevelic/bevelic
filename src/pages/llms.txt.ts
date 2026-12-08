import type { APIRoute } from 'astro';
import { posts, postUrl, archiveDate } from '../lib/posts';
export const GET: APIRoute = async ({site}) => {
  const lines = (await posts()).map(p =>
    `- [${p.data.title}](${new URL(postUrl(p),site)}): ${archiveDate(p)}${p.data.description ? ' · ' + p.data.description.replace(/\s+/g,' ') : ''}`);
  return new Response(['# 北纬海狸 · Bevelic', '',
    '> Bevelic 的个人技术博客，记录 Java 后端、金融文件核对、银行基础平台与 AI 辅助开发。', '',
    '## 站点', '', `- [关于](${new URL('/about/',site)})`, `- [专题](${new URL('/topic/',site)})`, '',
    '## 文章', '', ...lines, ''].join('\n'), {headers:{'Content-Type':'text/plain; charset=utf-8'}});
};
