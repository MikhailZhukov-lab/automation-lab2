import { type Locator } from '@playwright/test';
export class DataTable {
  readonly rows: Locator; readonly surnames: Locator;
  private readonly lastNameHeader: Locator; private readonly amounts: Locator;
  constructor(private readonly root: Locator) {
    this.rows=root.locator('tbody tr'); this.surnames=this.rows.locator('td:first-child');
    this.amounts=this.rows.locator('td:nth-child(4)');
    this.lastNameHeader=root.getByRole('columnheader',{name:'Last Name'});
  }
  row(name: string) { return this.rows.filter({has:this.root.page().getByRole('cell',{name,exact:true})}); }
  cell(name: string, index: number) { return this.row(name).getByRole('cell').nth(index); }
  async sortByLastName() { await this.lastNameHeader.click(); }
  async totalCents() {
    return (await this.amounts.allTextContents()).reduce((sum,t)=>sum+Math.round(Number(t.replace('$',''))*100),0);
  }
}
