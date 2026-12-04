from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "[data-test='firstName']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "[data-test='lastName']")
    POSTAL_CODE_INPUT = (By.CSS_SELECTOR, "[data-test='postalCode']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-test='continue']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_information(self, first_name: str, last_name: str, postal_code: str):
        first_el = self.wait.until(EC.presence_of_element_located(self.FIRST_NAME_INPUT))
        first_el.clear()
        if first_name:
            first_el.send_keys(first_name)

        last_el = self.wait.until(EC.presence_of_element_located(self.LAST_NAME_INPUT))
        last_el.clear()
        if last_name:
            last_el.send_keys(last_name)

        postal_el = self.wait.until(EC.presence_of_element_located(self.POSTAL_CODE_INPUT))
        postal_el.clear()
        if postal_code:
            postal_el.send_keys(postal_code)

    def continue_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_BUTTON)).click()

    def get_error_message(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text
