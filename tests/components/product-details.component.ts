import { type Locator } from '@playwright/test';
export class ProductDetails {
  readonly name: Locator;
  readonly price: Locator;
  readonly description: Locator;
  readonly addButton: Locator;
  readonly removeButton: Locator;
  constructor(root: Locator) {
    this.name = root.locator('.inventory_details_name');
    this.price = root.locator('.inventory_details_price');
    this.description = root.locator('.inventory_details_desc');
    this.addButton = root.getByRole('button', { name: 'Add to cart', exact: true });
    this.removeButton = root.getByRole('button', { name: 'Remove', exact: true });
  }
  async addToCart() { await this.addButton.click(); }
  async remove() { await this.removeButton.click(); }
}
