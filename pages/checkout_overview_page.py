from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutOverviewPage:
    FINISH_BUTTON = (By.ID, "finish")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_item_name(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.ITEM_NAME)).text

    def finish_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON)).click()
