import { test, expect } from './fixtures';
import { makeCustomer } from './data/factories';
test('оформлення замовлення завершується подякою', async ({inventoryPage, cartPage, checkoutPage}, info) => {
  await inventoryPage.product('Sauce Labs Bike Light').addToCart();
  await inventoryPage.header.openCart();
  await expect(cartPage.items).toHaveCount(1);
  await cartPage.checkout();
  const customer = makeCustomer();
  await info.attach('customer', {body: JSON.stringify(customer), contentType: 'application/json'});
  await checkoutPage.fillCustomer(customer);
  await checkoutPage.finish();
  await expect(checkoutPage.completeHeader).toHaveText('Thank you for your order!');
});
test('порожнє прізвище блокує оформлення', async ({inventoryPage, cartPage, checkoutPage}) => {
  await inventoryPage.product('Sauce Labs Onesie').addToCart();
  await inventoryPage.header.openCart();
  await cartPage.checkout();
  await checkoutPage.fillCustomer(makeCustomer({lastName: ''}));
  await expect(checkoutPage.error).toContainText('Last Name is required');
});
