from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MenuPage:

    # Selectores
    menu_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "View menu"
    )

    open_login_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "Login Menu Item"
    )

    logout_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "Logout Menu Item"
    )

    # Interacciones
    def __init__(self, driver):
        self.driver = driver

    def open_menu(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.menu_button)
        ).click()

    def open_login_form(self):
        self.open_menu()

        # Desplazarse en menú hasta encontrar botón Log In
        self.driver.execute_script(
            "mobile: scroll",
            {
                "strategy": "accessibility id",
                "selector": "Login Menu Item",
                "maxSwipes": 10
            }
        )
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.open_login_button)
        ).click()

    def is_logout_option_visible(self):
        self.open_menu()

        # Desplazarse en menú hasta encontrar botón Log Out
        self.driver.execute_script(
            "mobile: scroll",
            {
                "strategy": "accessibility id",
                "selector": "Logout Menu Item",
                "maxSwipes": 10
            }
        )

        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.logout_button)
        ).is_displayed()


