import { defineConfig } from '@playwright/test';
export default defineConfig({testDir: './baseline', fullyParallel:true, workers:4,
  projects:[{name:'lab6',testDir:'./baseline/lab6',use:{baseURL:'https://www.saucedemo.com'}},
    {name:'lab7',testDir:'./baseline/lab7',use:{baseURL:'https://the-internet.herokuapp.com'}}],
  reporter: [['list'], ['json', {outputFile:'artifacts/baseline-results.json'}]]});
