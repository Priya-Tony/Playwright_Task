import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.firefox.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com")
    print(page.title())
    time.sleep(5)
    browser.close()