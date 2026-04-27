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

    # Click()
    page.locator("//input[@type='radio' and @value='f']").click()
    time.sleep(5)

    #Check()
    page.locator("//input[@type='radio' and @value='m']").check()
    time.sleep(5)

    #get_by_label
    page.get_by_label("Female").check()
    time.sleep(5)

    #nth()

    page.locator("//input[@type='radio']").nth(0).check()
    time.sleep(5)

    page.locator("//input[@type='radio']").nth(1).check()
    time.sleep(5)


