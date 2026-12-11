import { test, expect } from '../fixtures/internet';
test('L1: динамічна поява Hello World!', async ({dynamicPage}) => {
  await expect(dynamicPage.finish).toHaveCount(0);
  await dynamicPage.start();
  await expect(dynamicPage.finish).toBeVisible({timeout:15000});
  await expect(dynamicPage.finish).toHaveText('Hello World!');
  await expect(dynamicPage.loading).toBeHidden();
});
