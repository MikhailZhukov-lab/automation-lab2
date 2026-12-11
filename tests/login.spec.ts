import { test, expect } from './fixtures';
test.use({storageState: {cookies: [], origins: []}});
test('коректні дані відкривають каталог', async ({page, loginPage}) => {
  await loginPage.open();
  await loginPage.loginAs('standard_user', 'secret_sauce');
  await expect(page).toHaveURL(/inventory.html/);
  await expect(loginPage.productsTitle).toBeVisible();
});
test('заблокований користувач бачить помилку', async ({page, loginPage}) => {
  await loginPage.open();
  await loginPage.loginAs('locked_out_user', 'secret_sauce');
  await expect(loginPage.error).toBeVisible();
  await expect(loginPage.error).toContainText(/locked out/i);
  await expect(page).not.toHaveURL(/inventory/);
});
test('порожня форма не пропускає до каталогу', async ({page, loginPage}) => {
  await loginPage.open();
  await loginPage.loginAs('', '');
  await expect(loginPage.error).toContainText(/Username is required/i);
  await expect(page).not.toHaveURL(/inventory/);
});
test('гість не має доступу до каталогу', async ({page, loginPage}) => {
  await page.goto('/inventory.html');
  await expect(loginPage.error).toContainText(/only access/);
  await expect(page).not.toHaveURL(/inventory/);
});
