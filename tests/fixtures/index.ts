import { test as base, expect } from '@playwright/test';
import { faker } from '@faker-js/faker';
import { hash } from '../data/factories';
import { LoginPage } from '../pages/login.page';
import { InventoryPage } from '../pages/inventory.page';
import { CartPage } from '../pages/cart.page';
import { CheckoutPage } from '../pages/checkout.page';
import { ProductDetailsPage } from '../pages/product-details.page';
type Fixtures = { loginPage: LoginPage; inventoryPage: InventoryPage; cartPage: CartPage;
  checkoutPage: CheckoutPage; productDetailsPage: ProductDetailsPage; seedFaker: void };
export const test = base.extend<Fixtures>({
  loginPage: async ({page}, use) => { await use(new LoginPage(page)); },
  inventoryPage: async ({page}, use) => {
    const inventory = new InventoryPage(page);
    await inventory.open();
    await use(inventory);
  },
  cartPage: async ({page}, use) => { await use(new CartPage(page)); },
  checkoutPage: async ({page}, use) => { await use(new CheckoutPage(page)); },
  productDetailsPage: async ({page}, use) => { await use(new ProductDetailsPage(page)); },
  seedFaker: [async ({}, use, info) => {
    const seed = hash(info.titlePath.join(' > '));
    faker.seed(seed);
    info.annotations.push({type: 'faker-seed', description: String(seed)});
    await use();
  }, {auto: true}],
});
export { expect };
