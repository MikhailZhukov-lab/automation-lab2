import { test, expect } from '../fixtures/internet';
test('V1: додавання п’яти елементів', async ({addRemovePage}) => {
  await expect(addRemovePage.elements).toHaveCount(0);
  for(let count=1;count<=5;count++) {
    await addRemovePage.add(); await expect(addRemovePage.elements).toHaveCount(count);
  }
});
test('V2: видалення двох із п’яти елементів', async ({addRemovePage}) => {
  await expect(addRemovePage.elements).toHaveCount(0);
  for(let count=1;count<=5;count++) {
    await addRemovePage.add(); await expect(addRemovePage.elements).toHaveCount(count);
  }
  for(const remaining of [4,3]) {
    await addRemovePage.removeFirst(); await expect(addRemovePage.elements).toHaveCount(remaining);
  }
});
