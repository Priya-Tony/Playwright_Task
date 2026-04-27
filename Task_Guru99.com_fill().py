#Task Guru99.com - fetch input field and fill the details using fill(),then clear()
import time
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,args=['--start-maximized'])
    page = browser.new_page()
    page.goto("https://demo.guru99.com/test/newtours/register.php")
    #fill()
    page.locator("//input[@name='firstName']").fill("Priya")
    time.sleep(2)
    page.locator("//input[@name='lastName']").fill("Santhosh")
    time.sleep(2)
    page.locator("//input[@name='phone']").fill("9999999999")

    time.sleep(2)
    page.locator("//input[@id='userName']").fill("abc@gmail.com")
    time.sleep(2)
    page.locator("//input[@name='address1']").fill("bk pudur")
    time.sleep(2)
    page.locator("//input[@name='city']").fill("Coimbatore")
    time.sleep(2)
    page.locator("//input[@name='state']").fill("Tamilnadu")
    time.sleep(2)
    page.locator("//input[@name='postalCode']").fill("123456")
    time.sleep(2)
    page.locator("//input[@id='email']").fill("abc@gmail.com")
    time.sleep(2)
    page.locator("//input[@name='password']").fill("12345")
    time.sleep(2)
    page.locator("//input[@name='confirmPassword']").fill("12345")

    #clear()
    page.locator("//input[@name='firstName']").clear()
    page.locator("//input[@name='lastName']").clear()
    page.locator("//input[@name='phone']").clear()
    page.locator("//input[@id='userName']").clear()
    page.locator("//input[@name='address1']").clear()
    page.locator("//input[@name='city']").clear()
    page.locator("//input[@name='state']").clear()
    page.locator("//input[@name='postalCode']").clear()
    page.locator("//input[@id='email']").clear()
    page.locator("//input[@name='password']").clear()
    page.locator("//input[@name='confirmPassword']").clear()


    s1 = page.locator("/html/body/div[2]/table/tbody/tr/td[2]/table/tbody/tr[2]/td/table/tbody/tr/td[1]/a").text_content()
    print(s1)

    time.sleep(3)
    page.close()
    browser.close()


