from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.amazon.com")
    time.sleep(5)
    print(page.is_closed())
    print(page.title())
    time.sleep(5)
    browser.close()