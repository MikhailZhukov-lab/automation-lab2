import { type Page, type Locator } from '@playwright/test';
export class CartPage {
  readonly items: Locator;
  private readonly checkoutButton: Locator;
  constructor(page: Page) {
    this.items = page.locator('.cart_item');
    this.checkoutButton = page.getByRole('button', {name: 'Checkout', exact: true});
  }
  async checkout() { await this.checkoutButton.click(); }
}
