import { test, expect } from './fixtures';
import { PRODUCT_NAMES } from './data/products';
for (const name of PRODUCT_NAMES) {
  test(`деталі відповідають картці: ${name}`, async ({inventoryPage, productDetailsPage}) => {
    const card = inventoryPage.product(name);
    await expect(card.name).toHaveText(name);
    const price = await card.price.innerText();
    const description = await card.description.innerText();
    expect(price).toMatch(/^\$\d+\.\d{2}$/);
    expect(description.trim()).not.toBe('');
    await card.openDetails();
    await expect(productDetailsPage.details.name).toHaveText(name);
    await expect(productDetailsPage.details.price).toHaveText(price);
    await expect(productDetailsPage.details.description).toHaveText(description);
  });
}
test('додавання з деталей оновлює каталог', async ({inventoryPage, productDetailsPage}) => {
  const card = inventoryPage.product(PRODUCT_NAMES[0]);
  await card.openDetails();
  await productDetailsPage.details.addToCart();
  await expect(productDetailsPage.header.cartBadge).toHaveText('1');
  await expect(productDetailsPage.details.removeButton).toBeVisible();
  await expect(productDetailsPage.details.addButton).toBeHidden();
  await productDetailsPage.backToProducts();
  await expect(card.removeButton).toBeVisible();
});
test('видалення з деталей очищає кошик', async ({inventoryPage, productDetailsPage}) => {
  const card = inventoryPage.product(PRODUCT_NAMES[0]);
  await card.addToCart();
  await card.openDetails();
  await productDetailsPage.details.remove();
  await expect(productDetailsPage.header.cartBadge).toHaveCount(0);
  await expect(productDetailsPage.details.addButton).toBeVisible();
  await productDetailsPage.backToProducts();
  await expect(card.addButton).toBeVisible();
});
