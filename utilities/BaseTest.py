import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

from pageObjects.automationPart2 import AutomationPart2


@pytest.mark.usefixtures("setup_teardown")
class Basic:

    def explicitWaitTime(self, element, waitingTime=10):
        wait = WebDriverWait(self.driver, timeout=waitingTime)
        wait.until(expected_conditions.element_to_be_clickable(element))

    def pageScroll(self):
        self.driver.execute_script("window.scrollBy(0, 800);")

    def selectByValue(self, element, value):
        option = Select(element)
        option.select_by_value(value)

    def selectByVisibleText(self, element, value):
        option = Select(element)
        option.select_by_visible_text(value)

    def openPages(self):
        autoPart2 = AutomationPart2(self.driver)
        autoPart2.getName().send_keys("satish")
        autoPart2.getEmail().send_keys("satishec2017@gmail.com")
        autoPart2.getTermAgree().click()
        autoPart2.getSubmitForm().click()
        self.pageScroll()
