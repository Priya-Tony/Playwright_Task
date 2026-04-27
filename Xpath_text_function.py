import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(channel="msedge", headless=False, args=['--start-maximized'])
    page = browser.new_page(no_viewport=True)
    page.goto("https://seleniumbase.io/demo_page")

    # text()
    t1 = page.locator("//td[text()='Text Input Field:']").text_content()
    print("Text function() = ", t1)

    t2 = page.locator("//td[text()='Textarea:']").inner_text()
    print("Text function() = ",t2)

    # contains text()

    t3 = page.locator("//td[contains(text(),'put Fi')]").text_content()
    print("contains text function() = " ,t3)

    t4 = page.locator("//td[contains(text(),'tarea')]").text_content()
    print("contains text function() = ", t4)

    # Starts-with text()

    t5 = page.locator("//td[starts-with(text(),'Pr')]").text_content()
    print("Starts-with text function() = ", t5)

    time.sleep(5)
    page.close()
    browser.close()