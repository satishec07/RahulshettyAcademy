import time

import openpyxl
import pytest

from pageObjects.automationPart2 import AutomationPart2
from pageObjects.userFormPage3 import UserFormPage3
from testData.testData import TestData_Paramaterize
from utilities.BaseTest import Basic
from utilities.readExcelData import get_data_from_excel


class TestUserFormPage3(Basic):
    path = 'C:\\Users\\SATISH\\PycharmProjectOne\\HerokuappImple\\excelsFiles\\testData.xlsx'
    sheet_name = 'test2'
    t = get_data_from_excel(path, sheet_name)
    name = t[0][0]
    email = t[0][1]
    password = t[0][2]
    gender = t[0][3]

    @pytest.mark.regression
    def test_UserFormPage3(self):
        try:
            self.openPages()
        except Exception as e:
            print(e)
        page3 = UserFormPage3(self.driver)
        self.explicitWaitTime(page3.getAutomationPart3(), 10)
        page3.getAutomationPart3().click()
        page3.getName().clear()
        page3.getName().send_keys(self.name)
        page3.enterEmail().clear()
        page3.enterEmail().send_keys(self.email)
        page3.enterPassword().clear()
        page3.enterPassword().send_keys(self.password)
        page3.selectCheckBox().click()
        self.selectByVisibleText(page3.getSelectGender(), self.gender)
        page3.getEmploymentStatus().click()
        self.pageScroll()
        page3.getDOB().click()
        time.sleep(5)
        page3.getSubmitForm().click()
        message = page3.getSuccessMessage().text
        print("message", message)
        assert "Success" in message
