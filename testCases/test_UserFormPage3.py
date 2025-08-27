import time

import pytest
from pageObjects.userFormPage3 import UserFormPage3
from testData.testData import TestData_Paramaterize
from utilities.BaseTest import Basic


class TestUserFormPage3(Basic):

    @pytest.mark.smoke
    def test_UserFormPage3(self, getData):
        self.openPages()
        page3 = UserFormPage3(self.driver)
        self.explicitWaitTime(page3.getAutomationPart3(), 10)
        page3.getAutomationPart3().click()
        page3.getName().send_keys(getData['name'])
        page3.enterEmail().send_keys(getData['email'])
        page3.enterPassword().send_keys('Test@123')
        # page3.selectCheckBox().click()

        self.selectByVisibleText(page3.getSelectGender(), 'Female')
        page3.getEmploymentStatus().click()
        self.pageScroll()
        page3.getDOB().click()
        time.sleep(5)
        page3.getSubmitForm().click()
        message = page3.getSuccessMessage().text
        print("message", message)
        assert "Success" in message

    @pytest.fixture(params=TestData_Paramaterize.fixtureData)
    def getData(self, request):
        return request.param
