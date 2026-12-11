import { test, expect } from '../fixtures/internet';
test('W1: нова та вихідна вкладки', async ({windowsPage, context}) => {
  const newPage=await windowsPage.openNew();
  await expect(newPage.heading).toBeVisible();
  await expect(windowsPage.heading).toBeVisible();
  await newPage.close();
  await expect.poll(()=>context.pages().length).toBe(1);
});
test('W2: введення тексту у фреймі', async ({editorPage}) => {
  await expect(editorPage.editor).toBeEditable();
  await editorPage.replaceText('Текст, уведений автотестом');
  await expect(editorPage.editor).toHaveText('Текст, уведений автотестом');
});
