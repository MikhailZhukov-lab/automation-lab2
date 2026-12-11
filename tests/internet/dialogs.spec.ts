import { test, expect } from '../fixtures/internet';
test('D1: прийняття alert', async ({alertsPage}) => {
  const dialog=await alertsPage.respond('Alert');
  expect(dialog).toEqual({type:'alert',message:'I am a JS Alert'});
  await expect(alertsPage.result).toHaveText('You successfully clicked an alert');
});
test('D2: скасування confirm', async ({alertsPage}) => {
  await alertsPage.respond('Confirm',false);
  await expect(alertsPage.result).toHaveText('You clicked: Cancel');
});
test('D3: український текст у prompt', async ({alertsPage}) => {
  await alertsPage.respond('Prompt','Тестове значення');
  await expect(alertsPage.result).toHaveText('You entered: Тестове значення');
});
