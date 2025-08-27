from selenium.webdriver.common.by import By


class UserFormPage3:
    def __init__(self, driver):
        self.driver = driver

    automationPart3 = (By.XPATH, "//a[text()='Automation Practise - 3']")
    name = (By.NAME, 'name')
    email = (By.NAME, 'email')
    password = (By.ID, 'exampleInputPassword1')
    checkBox = (By.ID, 'exampleCheck1')
    selectGender = (By.ID, 'exampleFormControlSelect1')
    employmentStatus = (By.ID, 'inlineRadio1')
    chooseDOB = (By.NAME, 'bday')
    submitForm = (By.XPATH, "//input[@type='submit']")
    successMessage = (By.CSS_SELECTOR, "div[class*='alert-success']")

    def getAutomationPart3(self):
        return self.driver.find_element(*UserFormPage3.automationPart3)

    def getName(self):
        return self.driver.find_element(*UserFormPage3.name)

    def enterEmail(self):
        return self.driver.find_element(*UserFormPage3.email)

    def enterPassword(self):
        return self.driver.find_element(*UserFormPage3.password)

    def selectCheckBox(self):
        return self.driver.find_element(*UserFormPage3.checkBox)

    def getSelectGender(self):
        return self.driver.find_element(*UserFormPage3.selectGender)

    def getEmploymentStatus(self):
        return self.driver.find_element(*UserFormPage3.employmentStatus)

    def getDOB(self):
        return self.driver.find_element(*UserFormPage3.chooseDOB)


    def getSubmitForm(self):
        return self.driver.find_element(*UserFormPage3.submitForm)

    def getSuccessMessage(self):
        return self.driver.find_element(*UserFormPage3.successMessage)
