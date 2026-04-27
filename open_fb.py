from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=False)
    page = browser.new_page()
    page.goto("https://www.fb.com")
    print(page.title())
    time.sleep(3)
    browser.close()
    close = page.is_closed()
    print("check the page is closed",close)

    