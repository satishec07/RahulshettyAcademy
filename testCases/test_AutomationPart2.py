import time

import pytest
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

from pageObjects.automationPart2 import AutomationPart2
from utilities.BaseTest import Basic


class TestAutomationPart2(Basic):
    def test_AutomationPart2(self):
        autoPart2 = AutomationPart2(self.driver)
        autoPart2.getName().send_keys("Satish")
        autoPart2.getEmail().send_keys("satishec2017@gmail.com")
        autoPart2.getTermAgree().click()
        autoPart2.getSubmitForm().click()

        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(expected_conditions.element_to_be_clickable((By.XPATH, "//a[text()='Automation Practise - 2']")))
        # self.driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")
        self.driver.execute_script("window.scrollBy(0, 300);")
        autoPart2.getAutomationPart2().click()
        buttons = autoPart2.getRadioButton()
        for button in buttons:
            if button.get_attribute('value') == 'radio1':
                button.click()
        # time.sleep(5)
        # dropdown---------------------------
        options = Select(autoPart2.getDropDown())
        options.select_by_value('option2')

        # check Box------------------
        checkBoxes = autoPart2.getCheckBoxs()
        for checkbox in checkBoxes:
            if checkbox.get_attribute('value') in ['option1', 'option3']:
                checkbox.click()

        # time.sleep(5)
        # new window
        autoPart2.getNewWindow().click()
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[1])
        titles = self.driver.title
        print(titles)
        self.driver.close()
        self.driver.switch_to.window(windows[0])

        # New tab--------------------------------------------------------------
        autoPart2.getNewTab().click()
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[1])
        titles = self.driver.title
        print("New Tab Titles Message ", titles)
        self.driver.close()
        self.driver.switch_to.window(windows[0])

        # Javascript alert-----------------------------------------------------------
        autoPart2.getAlert().send_keys("Satish")
        autoPart2.getPopupAlert().click()
        alt = self.driver.switch_to.alert
        print(alt.text)
        alt.accept()

        # Table data -----------------------------------------------

        value = 0
        amounts = autoPart2.getAmount()
        for amount in amounts:
            val = amount.text
            value += int(val)
        print("Amount : ", value)

        cities = autoPart2.getCities()
        d = {}
        for c in range(len(cities)):
            print(cities[c].text)
            for a in range(len(amounts)):
                if c == a:
                    d[cities[c].text] = amounts[a].text
        print(d)

        actions = ActionChains(self.driver)
        self.driver.execute_script("window.scrollBy(0, 1200);")
        # self.driver.execute_script("window.scrollBy(0, 300);")
        actions.move_to_element(autoPart2.getMouseHover()).key_down(Keys.DOWN).click().perform()
        time.sleep(6)

        ## frame____________________________________
        self.driver.switch_to.frame('courses-iframe')
        self.driver.execute_script("window.scrollBy(0, 300);")
        tx = self.driver.find_element(By.XPATH, "//div[@class='col-md-6 text-left']//h3").text
        print(tx)
        self.driver.switch_to.default_content()
        self.driver.find_element(By.ID, "displayed-text").send_keys("text")
        #######################################
