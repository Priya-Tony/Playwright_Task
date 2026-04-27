import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    page.locator("//button[text()='Click for JS Alert']").click()

    page.on("dialog", lambda dialog:dialog.accept())

    time.sleep(5)

    page.click("button")

    print(page.locator("#result").text_content())