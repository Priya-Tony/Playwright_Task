import time

from playwright.sync_api import sync_playwright

# headless mode
with sync_playwright() as p:

    browser  = p.chromium.launch(channel= "msedge", headless=False)
    page = browser.new_page()
    page.goto("https://www.flipkart.com")
    print(page.title())
    time.sleep(5)
    browser.close()                                                                                                                                                                                                                       