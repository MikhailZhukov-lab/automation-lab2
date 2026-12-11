import { type Page, type Locator } from '@playwright/test';
import { Header } from '../components/header.component';
import { ProductDetails } from '../components/product-details.component';
export class ProductDetailsPage {
  readonly header: Header;
  readonly details: ProductDetails;
  private readonly back: Locator;
  constructor(page: Page) {
    this.header = new Header(page.locator('.primary_header'));
    this.details = new ProductDetails(page.locator('#inventory_item_container'));
    this.back = page.getByRole('button', {name:'Back to products'});
  }
  async backToProducts() { await this.back.click(); }
}
