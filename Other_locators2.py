import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.fb.com")

    page.get_by_label("Email address or mobile number").fill("Priya")
    time.sleep(5)

    page.goto("https://www.x.com")
    time.sleep(5)
    t1 = page.get_by_test_id("signupButton").text_content()
    print(t1)
    time.sleep(5)

    page.get_by_role("link").click()
    time.sleep(5)

