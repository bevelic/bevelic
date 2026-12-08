import type { APIRoute } from 'astro';
import { posts, postUrl, archiveDate } from '../lib/posts';
export const GET: APIRoute = async () => new Response(JSON.stringify((await posts()).map(p => ({
  title: p.data.title, description: p.data.description, url: postUrl(p), date: archiveDate(p),
  text: [p.data.tags.join(' '), p.data.experience, p.body].filter(Boolean).join(' '),
}))), {headers:{'Content-Type':'application/json; charset=utf-8'}});
