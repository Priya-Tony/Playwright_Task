import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(channel="msedge", headless=False, args=['--start-maximized'])
    page = browser.new_page(no_viewport=True)
    page.goto("https://seleniumbase.io/demo_page")
    page.locator("//input[@id='myTextInput']").fill("Priya")
    time.sleep(5)
    page.locator("//input[@id='myTextInput']").clear()
    time.sleep(5)
    page.close()
    browser.close()

