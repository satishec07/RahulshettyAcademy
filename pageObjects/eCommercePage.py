from selenium.webdriver.common.by import By


class EcommercePage:
    def __init__(self, driver):
        self.driver = driver

    shopPage = (By.LINK_TEXT, 'Shop')
    phones = (By.XPATH, "//div[@class='card-body']")
    checkOut = (By.CSS_SELECTOR, "div[id='navbarResponsive'] a")
    finalCheckOut = (By.XPATH, "//button[normalize-space(text())='Checkout']")
    country = (By.ID, 'country')
    countryList = (By.XPATH, "//div[@class='suggestions']//a")
    term_Condition_CheckBox = (By.CSS_SELECTOR, "div.checkbox.checkbox-primary label")
    finalSubmit = (By.XPATH, "//input[@value='Purchase']")
    successMessage = (By.CSS_SELECTOR, "div.alert.alert-success.alert-dismissible")

    def getShopPage(self):
        return self.driver.find_element(*EcommercePage.shopPage)

    def getPhones(self):
        return self.driver.find_elements(*EcommercePage.phones)

    def getCheckOut(self):
        return self.driver.find_element(*EcommercePage.checkOut)

    def getFinalCheckOut(self):
        return self.driver.find_element(*EcommercePage.finalCheckOut)

    def getCountry(self):
        return self.driver.find_element(*EcommercePage.country)

    def getCountryList(self):
        return self.driver.find_elements(*EcommercePage.countryList)

    def getTermConditionCheckBox(self):
        return self.driver.find_element(*EcommercePage.term_Condition_CheckBox)

    def getFinalSubmit(self):
        return self.driver.find_element(*EcommercePage.finalSubmit)

    def getSuccessMessage(self):
        return self.driver.find_element(*EcommercePage.successMessage)
