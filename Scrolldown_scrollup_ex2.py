import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://www.rediff.com")
    time.sleep(3)
    page.mouse.wheel(0,2000)
    time.sleep(3)
    page.mouse.wheel(0,-2000)
    time.sleep(3)