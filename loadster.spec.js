import { test, expect } from '@playwright/test';

test('Internet Archive - TC09', async ({ page }) => {
  const fields = ['title_query', 'creator_query', 'description_query'];
  const values = ['Čaj & more', 'Šimić', 'Atlas'];
  const inputs = fields.map(name => '<input class="form-control input-sm" type="text" name="' + name + '" size="50" />');
  await page.setContent('<form>' + inputs.join('<br>') + '</form>');
  for (let i = 0; i < 3; i++) {
    await page.locator('input').nth(i).fill(values[i]);
  }
  await page.keyboard.press('Tab');
  for (let i = 0; i < 3; i++) {
    await expect(page.locator('[name="' + fields[i] + '"]')).toHaveValue(values[i]);
  }
  await page.waitForTimeout(500);
});
