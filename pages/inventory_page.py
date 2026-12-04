from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    TITLE = (By.CLASS_NAME, "title")
    ADD_BACKPACK_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.TITLE)).text

    def add_backpack_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_BACKPACK_BTN)).click()

    def get_cart_count(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.CART_BADGE)).text

    def go_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
