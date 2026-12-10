import { defineConfig, devices } from '@playwright/test';

// In Claude cloud sessions Chrome for Testing is preinstalled and CHROME_PATH points to it,
// so no browser download is needed there. In GitHub Actions, `npx playwright install` is used.
const chromePath = process.env.CHROME_PATH;
const launchOptions = chromePath ? { executablePath: chromePath } : {};

export default defineConfig({
  testDir: './tests/e2e',
  retries: process.env.CI ? 1 : 0,
  reporter: [['list'], ['html', { open: 'never' }]],
  use: {
    baseURL: 'http://localhost:5173',
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
    launchOptions,
  },
  projects: [
    { name: 'desktop', use: { ...devices['Desktop Chrome'], launchOptions } },
    { name: 'mobile', use: { ...devices['Pixel 7'], launchOptions } },
  ],
  webServer: {
    command: 'npm run dev',
    url: 'http://localhost:5173',
    reuseExistingServer: !process.env.CI,
  },
});
