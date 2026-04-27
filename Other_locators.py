# get_by_role(), get_by-text(), get_by_label(), get_by_placeholder(), get_by_alt_text(), get_by_title(), get_by_testid()

import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://rediff.com")

    #chained locator
    t1 = page.locator("#signin_info").get_by_title("Already a user? Sign in").text_content()
    print(t1)

    # get_by_text
    s1 = page.get_by_text("Sign in").text_content()
    print(s1)

    #get_by_title()
    s2 = page.get_by_title("Create Rediffmail Account").click()


    #get_by_placeholder
    page.get_by_placeholder("Enter your full name").fill("priya")

    time.sleep(5)

    page.go_back()

    time.sleep(5)

    #get_by_alt_text
    s3 = page.get_by_alt_text("rediff on the net").get_attribute("src")
    print(s3)

    page.go_forward()

    


