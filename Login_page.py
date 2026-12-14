import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    time.sleep(2)
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    time.sleep(2)
    page.locator("#password").fill("secret_sauce")
    time.sleep(2)
    page.locator("//input[@id='login-button']").click()
    time.sleep(6)