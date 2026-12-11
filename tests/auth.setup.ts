import { test, expect } from './fixtures';
test('підготовка входу standard_user', async ({page, loginPage}) => {
  await loginPage.open();
  await loginPage.loginAs('standard_user', 'secret_sauce');
  await expect(page).toHaveURL(/inventory.html/);
  await page.context().storageState({path: '.auth/standard.json'});
});
