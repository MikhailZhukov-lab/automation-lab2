import { test, expect } from '../fixtures/internet';
test.beforeEach(async ({tablesPage}) => { await expect(tablesPage.table.rows).toHaveCount(4); });
test('T1: чотири рядки таблиці', async ({tablesPage}) => { await expect(tablesPage.table.rows).toHaveCount(4); });
test('T2: дані Conway', async ({tablesPage}) => {
  await expect(tablesPage.table.row('Conway')).toHaveCount(1);
  await expect(tablesPage.table.cell('Conway',2)).toHaveText('tconway@earthlink.net');
  await expect(tablesPage.table.cell('Conway',3)).toHaveText('$50.00');
});
test('T3: сортування прізвищ', async ({tablesPage}) => {
  await tablesPage.table.sortByLastName();
  await expect.poll(async () => {
    const names=await tablesPage.table.surnames.allTextContents();
    return names.length===4 && JSON.stringify(names)===JSON.stringify([...names].sort());
  }).toBe(true);
});
test('T4: загальна сума 251 долар', async ({tablesPage}) => {
  await expect.poll(()=>tablesPage.table.totalCents()).toBe(25100);
});
