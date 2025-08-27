from selenium.webdriver.common.by import By


class DragDrop:
    def __init__(self, driver):
        self.driver = driver

    drag_and_drop = (By.XPATH, "//a[@ends-with(href,'drag_and_drop')]")

    def dragDrop(self):
        return self.driver.find_element(*DragDrop.drag_and_drop)
