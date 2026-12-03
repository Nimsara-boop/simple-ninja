import { chromium } from 'playwright';

(async () => {
  const browser = await chromium.launch({
    headless: true,
    slowMo: 3000
  });
  const context = await browser.newContext();
  const page = await context.newPage();

  await page.goto('https://www.wikipedia.org/');
  await page.getByRole('link', { name: 'English 7,267,000+ articles' }).click();
  await page.getByRole('link', { name: 'Tabitha Byron', exact: true }).click();
  await page.goto('https://www.google.com/');
  await page.getByRole('button', { name: 'I\'m Feeling Lucky' }).click();
  await page.locator('#glue-drawer-2465973').getByRole('link', { name: 'Library' }).click();
  await page.getByRole('button', { name: 'Style' }).click();
  await page.locator('.search-doodle__tag-item-border').first().click();
  await page.locator('.search-doodle__tag-item-border').first().check();
  await page.locator('label:nth-child(4) > .search-doodle__tag-item-border').first().click();
  await page.locator('label:nth-child(4) > .search-doodle__tag-item-border').first().check();
  await page.locator('.search-doodle__tag-item.as-input > .search-doodle__tag-item-icon > .glue-icon.close').first().click();
  await page.locator('.search-doodle__tag-item.as-input > .search-doodle__tag-item-icon > .glue-icon.close').first().uncheck();
  await page.getByRole('button', { name: 'Search' }).click();

  // ---------------------
  await context.close();
  await browser.close();
})();