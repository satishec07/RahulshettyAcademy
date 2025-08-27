from selenium.webdriver.common.by import By


class AutomationPage1:
    def __init__(self, driver):
        self.driver = driver

    automationPart1 = (By.XPATH, "//a[text()='Automation Practise - 1']")
    searchField = (By.XPATH, "//input[@type='search']")
    searchButton = (By.XPATH, "//input[@type='search']/following-sibling::button")
    products = (By.XPATH, "//div[@class='product']")
    addProducts = (By.XPATH, "//div[@class='product-action']/button")
    itemCard = (By.XPATH, "//a[@class='cart-icon']/img")
    checkout = (By.XPATH, "//button[text()='PROCEED TO CHECKOUT']")
    promoCode = (By.XPATH, "//input[@class='promoCode']")
    applyButton = (By.XPATH, "//input[@class='promoCode']/following-sibling::button")
    placeOrder = (By.XPATH, "//button[text()='Place Order']")
    selectCountry = (By.XPATH, "//div[@class='wrapperTwo']//select")
    checkBox = (By.XPATH, "//input[@type='checkbox']")
    finalSubmit = (By.XPATH, "//button[text()='Proceed']")

    def getAutomationPage1(self):
        return self.driver.find_element(*AutomationPage1.automationPart1)

    def getSearchField(self):
        return self.driver.find_element(*AutomationPage1.searchField)

    def getSearchButton(self):
        return self.driver.find_element(*AutomationPage1.searchButton)

    def getProducts(self):
        return self.driver.find_elements(*AutomationPage1.products)

    def getAddProducts(self):
        return self.driver.find_elements(*AutomationPage1.addProducts)

    def getItemCard(self):
        return self.driver.find_element(*AutomationPage1.itemCard)

    def getCheckout(self):
        return self.driver.find_element(*AutomationPage1.checkout)

    def getPromoCode(self):
        return self.driver.find_element(*AutomationPage1.promoCode)

    def getApplyButton(self):
        return self.driver.find_element(*AutomationPage1.applyButton)

    def getPaceOrder(self):
        return self.driver.find_element(*AutomationPage1.placeOrder)

    def getSelectCountry(self):
        return self.driver.find_element(*AutomationPage1.selectCountry)

    def getCheckBox(self):
        return self.driver.find_element(*AutomationPage1.checkBox)

    def getFinalSubmit(self):
        return self.driver.find_element(*AutomationPage1.finalSubmit)

