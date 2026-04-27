import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/javascript_alerts")

        page.on("dialog", lambda d: d.accept("Python"))

        page.locator("//button[text()='Click for JS Prompt']").click()

        print(page.locator("#result").text_content())

        browser.close()