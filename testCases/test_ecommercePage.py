import time

import pytest
from selenium.webdriver.common.by import By

from pageObjects.eCommercePage import EcommercePage
from pageObjects.userFormPage3 import UserFormPage3
from utilities.BaseTest import Basic


class TestEcommercePage(Basic):
    @pytest.mark.skip
    def test_ecommercePage(self):
        self.openPages()
        page3 = UserFormPage3(self.driver)
        self.explicitWaitTime(page3.getAutomationPart3(), 10)
        page3.getAutomationPart3().click()

        shopPage = EcommercePage(self.driver)
        shopPage.getShopPage().click()
        time.sleep(5)

        phones = shopPage.getPhones()
        devices = []
        prices = []
        for phone in phones:
            price = phone.find_element(By.XPATH, "h5").text
            prices.append(price)
            name = phone.find_element(By.XPATH, "h4/a").text
            devices.append(name)
            if name == 'Blackberry':
                # phone.find_element(By.XPATH, "h4/a").click()
                phone.find_element(By.XPATH, "following-sibling::div/button").click()
                # time.sleep(4)

        # print("Devices", devices)
        # print("prices :", prices)

        shopPage.getCheckOut().click()
        shopPage.getFinalCheckOut().click()
        shopPage.getCountry().send_keys("Ind")
        path = (By.XPATH, "//div[@class='suggestions']//a")
        self.explicitWaitTime(path, 10)
        C_List = shopPage.getCountryList()
        for c in C_List:
            if c.text == "India":
                c.click()
                break
        shopPage.getTermConditionCheckBox().click()
        shopPage.getFinalSubmit().click()
        succ_Message = shopPage.getSuccessMessage().text
        assert "Success" in succ_Message



