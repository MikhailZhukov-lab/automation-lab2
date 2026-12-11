import { type Page, type Locator } from '@playwright/test';
export class LoginPage {
  private readonly username: Locator;
  private readonly password: Locator;
  private readonly submit: Locator;
  readonly error: Locator;
  readonly productsTitle: Locator;
  constructor(private readonly page: Page) {
    this.username = page.getByPlaceholder('Username');
    this.password = page.getByPlaceholder('Password');
    this.submit = page.getByRole('button', { name: 'Login', exact: true });
    this.error = page.locator('[data-test="error"]');
    this.productsTitle = page.getByText('Products', {exact: true});
  }
  async open() { await this.page.goto('/'); }
  async loginAs(username: string, password: string) {
    await this.username.fill(username);
    await this.password.fill(password);
    await this.submit.click();
  }
}
