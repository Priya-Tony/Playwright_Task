import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False, args=['--start-maximized'])
    context  = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://www.rediff.com")
    page.locator('#signin_info').get_by_title("Create Rediffmail Account").click()
    time.sleep(3)
    fradio = page.locator("//input[@type='radio']").nth(1)

   # is-checked()

    c1 = fradio.is_checked()
    print("Before check female radio button is = ", c1)

    fradio.check()

    c2 = fradio.is_checked()
    print("After check female radio button is = ", c2)

    time.sleep(5)

    #is-Enabled()

    c3 = fradio.is_enabled()
    print("Female radio button is enabled = ", c3)

    c4 =  fradio.is_disabled()
    print("Female radio button is disabled = ", c4)

    #is-hidden is-visible

    c5 = fradio.is_visible()
    print("Female radio button is visible = ", c5)

    c6 = fradio.is_hidden()
    print("Female radio button is hidden = ", c6)

    c7 = fradio.is_editable()
    print("Female radio button is editable = ", c7)