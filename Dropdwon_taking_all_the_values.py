import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False, args=['--start-maximized'])
    context  = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://www.rediff.com")
    time.sleep(5)
    page.locator('#signin_info').get_by_title("Create Rediffmail Account").click()
    time.sleep(5)

    l1 = page.locator(".year").all_text_contents()

    print(len(l1))

    for i in l1:
        print(i)

    time.sleep(5)


    l2 = page.locator("[name^='DOB_Month']").all_text_contents()

    for j in l2:
        print(j)