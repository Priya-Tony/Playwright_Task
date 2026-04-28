import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://www.rediff.com")

    print(page.title())

    page.get_by_title("Already a user? Sign in").click()

    page.on("dialog", lambda dialog: dialog.accept())

    time.sleep(5)

    page.locator(".signin-btn").click()

    time.sleep(5)



    page.click("button")

    time.sleep(5)
