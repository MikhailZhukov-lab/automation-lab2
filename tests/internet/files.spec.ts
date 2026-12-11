import { test, expect } from '../fixtures/internet';
import path from 'node:path';
import fs from 'node:fs/promises';
test('U1: вивантаження текстового файлу', async ({uploadPage}) => {
  await uploadPage.upload(path.join(__dirname,'files','upload-sample.txt'));
  await expect(uploadPage.heading).toBeVisible();
  await expect(uploadPage.fileName).toHaveText('upload-sample.txt');
});
test('U2: збереження непорожнього файлу', async ({downloadPage}, info) => {
  await expect(downloadPage.firstLink).toBeVisible();
  const download=await downloadPage.downloadFirst();
  expect(await download.failure()).toBeNull();
  expect(download.suggestedFilename()).not.toBe('');
  const target=info.outputPath(path.basename(download.suggestedFilename()));
  await download.saveAs(target);
  await expect.poll(async ()=>(await fs.stat(target)).size).toBeGreaterThan(0);
  await info.attach('download',{path:target});
});
