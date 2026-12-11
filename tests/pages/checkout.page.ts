import { type Page, type Locator } from '@playwright/test';
import { type Customer } from '../data/factories';
export class CheckoutPage {
  readonly error: Locator;
  readonly completeHeader: Locator;
  private readonly firstName: Locator;
  private readonly lastName: Locator;
  private readonly postalCode: Locator;
  private readonly continueButton: Locator;
  private readonly finishButton: Locator;
  constructor(page: Page) {
    this.error = page.locator('[data-test="error"]');
    this.completeHeader = page.locator('.complete-header');
    this.firstName = page.getByPlaceholder('First Name');
    this.lastName = page.getByPlaceholder('Last Name');
    this.postalCode = page.getByPlaceholder('Zip/Postal Code');
    this.continueButton = page.getByRole('button', {name:'Continue', exact:true});
    this.finishButton = page.getByRole('button', {name:'Finish', exact:true});
  }
  async fillCustomer(customer: Customer) {
    await this.firstName.fill(customer.firstName);
    await this.lastName.fill(customer.lastName);
    await this.postalCode.fill(customer.postalCode);
    await this.continueButton.click();
  }
  async finish() { await this.finishButton.click(); }
}
