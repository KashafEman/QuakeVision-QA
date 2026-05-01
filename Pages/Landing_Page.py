from selenium.webdriver.common.by import By
from Pages.Base_Page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LandingPage(BasePage):

    EMAIL_INPUT = (By.NAME, "email")
    MESSAGE_INPUT = (By.NAME, "message")
    SUBMIT_BTN = (By.XPATH, "//button[contains(text(),'Send Message')]")
    SUCCESS_MSG = (By.XPATH, "//div[contains(@class,'green') and contains(.,'Message')]")    
    ERROR_MSG = (By.NAME, "errorMessage")

    def enter_email(self, email):
        self.type(*self.EMAIL_INPUT, text=email)

    def enter_message(self, message):
        self.type(*self.MESSAGE_INPUT, text=message)

    def click_submit(self):
        self.click(*self.SUBMIT_BTN)

    def get_success_message(self):
        
        element = WebDriverWait(self.driver, 20).until(
        EC.visibility_of_element_located(self.SUCCESS_MSG)
    )
        return element.text

    def get_error_message(self):
        return self.get_text(*self.ERROR_MSG)