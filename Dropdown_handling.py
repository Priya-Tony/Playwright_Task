import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False, args=['--start-maximized'])
    context  = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://www.rediff.com")
    time.sleep(5)
    print(page.title())
    time.sleep(5)
    print(page.url)
    time.sleep(5)
    page.locator('#signin_info').get_by_title("Create Rediffmail Account").click()
    time.sleep(5)

    # select by value
   # page.locator("[name^='DOB_Month']").select_option("05")
    page.select_option("[name^='DOB_Month']", value="05")
    time.sleep(5)

    #select by visible text
    page.select_option("[name^='DOB_Month']", label="OCT")
    time.sleep(5)

    #select by index
    page.select_option("[name^='DOB_Month']", index=0)
    time.sleep(5)