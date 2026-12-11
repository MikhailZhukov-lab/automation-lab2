import { type Page, type Locator } from '@playwright/test';
import { Header } from '../components/header.component';
import { ProductCard } from '../components/product-card.component';
export class InventoryPage {
  readonly header: Header;
  readonly cards: Locator;
  readonly names: Locator;
  private readonly sort: Locator;
  constructor(private readonly page: Page) {
    this.header = new Header(page.locator('.primary_header'));
    this.cards = page.locator('.inventory_item');
    this.names = this.cards.locator('.inventory_item_name');
    this.sort = page.locator('[data-test="product-sort-container"]');
  }
  async open() { await this.page.goto('/inventory.html'); }
  product(name: string) {
    return new ProductCard(this.cards.filter({has: this.page.getByText(name, {exact:true})}));
  }
  async sortBy(option: 'az' | 'za' | 'lohi' | 'hilo') { await this.sort.selectOption(option); }
  async prices() {
    const texts = await this.cards.locator('.inventory_item_price').allTextContents();
    return texts.map(t => Number(t.replace('$', '')));
  }
}
