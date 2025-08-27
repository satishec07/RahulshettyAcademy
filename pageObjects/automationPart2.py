from selenium.webdriver.common.by import By


class AutomationPart2:
    def __init__(self, driver):
        self.driver = driver

    automationPart2 = (By.XPATH, "//a[text()='Automation Practise - 2']")
    your_name = (By.ID, 'name')
    your_email = (By.ID, 'email')
    termAgree = (By.ID, 'agreeTerms')
    submitForm = (By.ID, 'form-submit')
    radioButton = (By.XPATH, "//div[@id='radio-btn-example']//input")
    dropDown = (By.ID, 'dropdown-class-example')
    checkBoxs = (By.XPATH, "//div[@id='checkbox-example']//input")
    newWindow = (By.ID, 'openwindow')
    newTab = (By.ID, 'opentab')
    alert = (By.ID, 'name')
    popup = (By.ID, 'confirmbtn')
    amount = (By.XPATH, "//table[@id='product']//tr/td[4]")
    cities = (By.XPATH, "//div[@class='tableFixHead']//tr/td[3]")
    mouseHover = (By.ID, "mousehover")
    frame = (By.XPATH, "//")

    def getAutomationPart2(self):
        return self.driver.find_element(*AutomationPart2.automationPart2)

    def getName(self):
        return self.driver.find_element(*AutomationPart2.your_name)

    def getEmail(self):
        return self.driver.find_element(*AutomationPart2.your_email)

    def getTermAgree(self):
        return self.driver.find_element(*AutomationPart2.termAgree)

    def getSubmitForm(self):
        return self.driver.find_element(*AutomationPart2.submitForm)

    def getRadioButton(self):
        return self.driver.find_elements(*AutomationPart2.radioButton)

    def getDropDown(self):
        return self.driver.find_element(*AutomationPart2.dropDown)

    def getCheckBoxs(self):
        return self.driver.find_elements(*AutomationPart2.checkBoxs)

    def getNewWindow(self):
        return self.driver.find_element(*AutomationPart2.newWindow)

    def getNewTab(self):
        return self.driver.find_element(*AutomationPart2.newTab)

    def getAlert(self):
        return self.driver.find_element(*AutomationPart2.alert)

    def getPopupAlert(self):
        return self.driver.find_element(*AutomationPart2.popup)

    def getAmount(self):
        return self.driver.find_elements(*AutomationPart2.amount)

    def getCities(self):
        return self.driver.find_elements(*AutomationPart2.cities)

    def getMouseHover(self):
        return self.driver.find_element(*AutomationPart2.mouseHover)
