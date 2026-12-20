import { test, expect } from '@playwright/test';

test('Napredna pretraga – lokalni HTML', async ({ request }) => {
  const response = await request.get('http://127.0.0.1:8791/forma.html', {
    maxRedirects: 0, timeout: 5000
  });
  expect(response.status()).toBe(200);
  const html = await response.text();
  for (const field of ['title_query', 'creator_query', 'description_query']) {
    expect(html).toContain('name="' + field + '"');
  }
  await new Promise(resolve => setTimeout(resolve, 500));
});
