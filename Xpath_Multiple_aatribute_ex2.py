import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(channel="msedge", headless=False, args=['--start-maximized'])
    page = browser.new_page(no_viewport=True)
    page.goto("https://www.demoblaze.com/")
    time.sleep(3)
    page.locator("//a[@id='login2']").click()
    time.sleep(3)
    page.locator("//input[@class='form-control'][@id='loginpassword']").fill("12345")
    time.sleep(3)
