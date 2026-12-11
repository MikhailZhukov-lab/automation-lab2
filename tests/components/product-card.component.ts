import { type Locator } from '@playwright/test';
export class ProductCard {
  readonly name: Locator;
  readonly price: Locator;
  readonly description: Locator;
  readonly addButton: Locator;
  readonly removeButton: Locator;
  constructor(private readonly root: Locator) {
    this.name = root.locator('.inventory_item_name');
    this.price = root.locator('.inventory_item_price');
    this.description = root.locator('.inventory_item_desc');
    this.addButton = root.getByRole('button', { name: 'Add to cart', exact: true });
    this.removeButton = root.getByRole('button', { name: 'Remove', exact: true });
  }
  async addToCart() { await this.addButton.click(); }
  async remove() { await this.removeButton.click(); }
  async openDetails() { await this.name.click(); }
}
