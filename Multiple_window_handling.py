import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:


    browser = p.chromium.launch(headless=False, args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://www.fb.com")
    time.sleep(5)
    print("Parent title = ", page.title())
    page.locator("//*[text()='Create new account']").click()
    time.sleep(5)

    with page.expect_popup() as popup:
        page.click("//a[text()='Cookies Policy']")
        time.sleep(5)
        new_page = popup.value
        new_page.wait_for_load_state()
        print("Child window title =", new_page.title())

        childWin_text = new_page.locator("//span[contains(text(),'cookies and what ')]").text_content()
        print("Child window text =", childWin_text)
        # new_page.close()
        page.bring_to_front()
        time.sleep(5)
        page.get_by_label("First name").fill("Priya")
        time.sleep(5)