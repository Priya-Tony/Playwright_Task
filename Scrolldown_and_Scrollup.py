import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://www.rediff.com")
    time.sleep(5)
    page.evaluate("window.scrollBy(0,3000)")
    time.sleep(5)
    # page.evaluate("window.scrollTo(0,-3000)")
    page.evaluate("window.scrollTo(0,0)")
    time.sleep(5)

    page.evaluate("window.scrollTo(0,document.body.scrollHeight)")
    time.sleep(5)

    page.evaluate("window.scrollTo(0,0)")
    # time.sleep(5)
    # page.mouse_wheel(0,3000)
    # time.sleep(5)
    # page.mouse_wheel(0,-3000)
    time.sleep(5)

    page.locator("//a[text()='On The Vande Bharat After The World Cup Win']").scroll_into_view_if_needed()
    time.sleep(15)
