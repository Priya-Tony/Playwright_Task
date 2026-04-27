import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://www.rediff.com")
    # taking screenshot full page
    page.screenshot(path=".\\Screenshots\\ss1.png", full_page=True)
    # taking screenshot visible page
    page.screenshot(path=".\\Screenshots\\ss2.png")

    # taking screeshot specific element
    element = page.locator("//a[text()='MOBILE RECHARGE']")
    element.screenshot(path=".\\Screenshots\\ss3.png")
    # taking screenshot with custom size (viewport)
    page.set_viewport_size({"width": 1280, "height": 720})
    page.screenshot(path=".\\Screenshots\\ss4.png")

    time.sleep(5)
    page.close()
    browser.close()