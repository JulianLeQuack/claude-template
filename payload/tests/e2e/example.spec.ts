import { test, expect } from '@playwright/test';

test('REQ-001: Startseite lädt mit Titel', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveTitle(/.+/);
});
