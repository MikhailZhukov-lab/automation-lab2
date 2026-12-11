import { test, expect } from '../fixtures/internet';
test('F1: вибір Option 2', async ({dropdownPage}) => {
  await dropdownPage.select('2');
  await expect(dropdownPage.dropdown).toHaveValue('2');
  await expect(dropdownPage.selected).toHaveText('Option 2');
});
test('F2: встановлення стану прапорців', async ({checkboxesPage}) => {
  await expect(checkboxesPage.boxes).toHaveCount(2);
  await checkboxesPage.setStates();
  await expect(checkboxesPage.first).toBeChecked();
  await expect(checkboxesPage.second).not.toBeChecked();
});
test('F3: повзунок 0 до 1.5', async ({sliderPage}) => {
  await sliderPage.setSteps(3);
  await expect(sliderPage.slider).toHaveValue('1.5');
  await expect(sliderPage.value).toHaveText('1.5');
});
