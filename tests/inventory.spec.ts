import { test, expect } from './fixtures';
test('каталог містить шість товарів', async ({inventoryPage}) => {
  await expect(inventoryPage.cards).toHaveCount(6);
});
for (const option of ['lohi', 'hilo'] as const) {
  test(`сортування цін ${option}`, async ({inventoryPage}) => {
    await inventoryPage.sortBy(option);
    await expect.poll(async () => {
      const prices = await inventoryPage.prices();
      return prices.length === 6 && JSON.stringify(prices) === JSON.stringify(
        [...prices].sort((a,b) => option === 'lohi' ? a-b : b-a));
    }).toBe(true);
  });
}
test('сортування назв Z до A', async ({inventoryPage}) => {
  await inventoryPage.sortBy('za');
  await expect(inventoryPage.names).toHaveCount(6);
  await expect.poll(async () => {
    const names = await inventoryPage.names.allTextContents();
    return JSON.stringify(names) === JSON.stringify([...names].sort((a,b)=>b.localeCompare(a,'en')));
  }).toBe(true);
});
test('додавання товару оновлює лічильник', async ({inventoryPage}) => {
  await inventoryPage.product('Sauce Labs Backpack').addToCart();
  await expect(inventoryPage.header.cartBadge).toHaveText('1');
});
test('видалення товару очищає кошик', async ({inventoryPage}) => {
  const card = inventoryPage.product('Sauce Labs Bike Light');
  await card.addToCart();
  await expect(inventoryPage.header.cartBadge).toHaveText('1');
  await card.remove();
  await expect(inventoryPage.header.cartBadge).toHaveCount(0);
});
