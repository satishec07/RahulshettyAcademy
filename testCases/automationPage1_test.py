import time

import pytest
from selenium.webdriver.common.by import By
from pageObjects.automationPage1 import AutomationPage1
from pageObjects.automationPart2 import AutomationPart2
from utilities.BaseTest import Basic


class TestAutomationPage1(Basic):
    @pytest.mark.xfail
    def test_automationPage1(self):
        self.openPages()
        page1 = AutomationPage1(self.driver)
        self.explicitWaitTime(page1.getAutomationPage1(), 10)
        page1.getAutomationPage1().click()
        page1.getSearchField().send_keys("Br")
        time.sleep(3)
        # page1.getSearchButton().click()
        items = page1.getProducts()
        product = []
        actualPrice = 0
        for item in items:
            p = item.find_element(By.XPATH, "h4").text
            product.append(p)
            price = item.find_element(By.XPATH, "p").text
            actualPrice += int(price)

        print(product)
        print(actualPrice)

        addProducts = page1.getAddProducts()
        for addProduct in addProducts:
            addProduct.click()
        page1.getItemCard().click()
        self.explicitWaitTime(page1.getCheckout(), 10)
        page1.getCheckout().click()
        time.sleep(3)
        # self.explicitWaitTime(page1.getPromoCode(), 10)
        page1.getPromoCode().send_keys("Satish")
        page1.getApplyButton().click()
        self.explicitWaitTime(page1.getApplyButton(), 10)
        page1.getPaceOrder().click()
        # time.sleep(3)
        ###########--------------------------------------------------

        self.explicitWaitTime(page1.getSelectCountry(), 10)
        self.selectByValue(page1.getSelectCountry(), "India")
        # time.sleep(3)
        page1.getCheckBox().click()
        page1.getFinalSubmit().click()
