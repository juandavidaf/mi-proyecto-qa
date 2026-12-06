from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    # Selectores
    username_field = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/nameET"
    )

    password_field = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordET"
    )

    login_button = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/loginBtn"
    )

    username_error_icon = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/usernameErrorIV"
    )

    username_error_message = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/nameErrorTV"
    )

    password_error_icon = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordErrorIV"
    )

    password_error_message = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordErrorTV"
    )

    def __init__(self, driver):
        self.driver = driver

    # Interacciones
    def enter_username(self, username):
        username_element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username_field)
        )
        username_element.clear()
        username_element.send_keys(username)

    def enter_password(self, password):
        password_element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.password_field)
        )
        password_element.clear()
        password_element.send_keys(password)

    def tap_login(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_button)
        ).click()