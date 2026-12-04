import json
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.logger import get_logger

logger = get_logger("test_login")


def _load_users():
    with open("data/ui_users.json", encoding="utf-8") as f:
        return json.load(f)


def test_login_exitoso(driver):
    users = _load_users()
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(users["valid_user"]["username"], users["valid_user"]["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.get_title() == "Products"
    logger.info("Test de login exitoso aprobado")


def test_login_invalido(driver):
    users = _load_users()
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(users["invalid_user"]["username"], users["invalid_user"]["password"])

    error_text = login_page.get_error_message()
    assert "Username and password do not match" in error_text
    logger.info("Test de login invalido aprobado")
