from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    CHECKOUT_BTN = (By.ID, "checkout")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    FINISH_BTN = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def start_checkout(self,first,last,zipcode):
        self.click(self.CHECKOUT_BTN)
        self.type_text(self.FIRST_NAME,first)
        self.type_text(self.LAST_NAME,last)
        self.type_text(self.POSTAL_CODE,zipcode)
        self.click(self.CONTINUE_BTN)

    def finish_checkout(self):
        self.click(self.FINISH_BTN)
        return self.get_text(self.COMPLETE_HEADER)
