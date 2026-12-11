import { defineConfig, devices } from '@playwright/test';
export default defineConfig({
  testDir: './tests', fullyParallel: true, retries: 0, workers: 4,
  reporter: [['list'], ['html', { open: 'never' }], ['json', { outputFile: process.env.RESULT_JSON || 'artifacts/results.json' }]],
  use: { baseURL: 'https://www.saucedemo.com', trace: 'retain-on-failure', screenshot: 'only-on-failure' },
  projects: [
    { name: 'setup', testMatch: /auth\.setup\.ts/ },
    { name: 'chromium', testIgnore: [/auth\.setup\.ts/, /internet\//], dependencies: ['setup'],
      use: { ...devices['Desktop Chrome'], storageState: '.auth/standard.json' } },
    { name: 'internet', testMatch: /internet\/.*\.spec\.ts/, use: { ...devices['Desktop Chrome'], baseURL: 'https://the-internet.herokuapp.com', storageState: {cookies:[],origins:[]} } },
  ],
});
