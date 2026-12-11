import { type Page } from '@playwright/test';
import { DataTable } from '../components/data-table.component';
export class TablesPage {
  readonly table: DataTable;
  constructor(private readonly page: Page) { this.table=new DataTable(page.locator('#table1')); }
  async open() { await this.page.goto('/tables'); }
}
