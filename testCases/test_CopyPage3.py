import time

import pytest

from pageObjects.automationPart2 import AutomationPart2
from pageObjects.userFormPage3 import UserFormPage3
from testData.testData import TestData_Paramaterize
from utilities.BaseTest import Basic


class TestUserFormPage3(Basic):

    @pytest.mark.parametrize('name, email ,password, gender', TestData_Paramaterize.data1)
    def test_UserFormPage3(self, name, email, password, gender):
        try:
            self.openPages()
        except Exception as e:
            print(e)
        page3 = UserFormPage3(self.driver)
        self.explicitWaitTime(page3.getAutomationPart3(), 10)
        page3.getAutomationPart3().click()
        page3.getName().clear()
        page3.getName().send_keys(name)
        page3.enterEmail().clear()
        page3.enterEmail().send_keys(email)
        page3.enterPassword().clear()
        page3.enterPassword().send_keys(password)
        page3.selectCheckBox().click()
        self.selectByVisibleText(page3.getSelectGender(), gender)
        page3.getEmploymentStatus().click()
        self.pageScroll()
        page3.getDOB().click()
        time.sleep(5)
        page3.getSubmitForm().click()
        message = page3.getSuccessMessage().text
        print("message", message)
        assert "Success" in message
