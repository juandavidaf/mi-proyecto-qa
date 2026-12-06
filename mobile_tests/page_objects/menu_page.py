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
        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiScrollable(new UiSelector().scrollable(true))'
            '.scrollIntoView(new UiSelector().description("Login Menu Item"))'
        )
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.open_login_button)
        ).click()

