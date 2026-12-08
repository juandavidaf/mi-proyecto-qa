from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage:

    # Selectores

    scrollable_container = (
        AppiumBy.CLASS_NAME,
        "android.widget.ScrollView"
    )

    color_options = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/colorIV"
    )

    add_to_cart_button = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/cartBt"
    )

    product_description = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/descTV"
    )

    cart_counter = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/cartTV"
    )

    def __init__(self, driver):
        self.driver = driver

    # Interacciones
    def scroll_down(self):

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(
                self.scrollable_container
            )
        )

        self.driver.execute_script(
            "mobile: scroll",
            {
                "strategy": "id",
                "selector": "com.saucelabs.mydemoapp.android:id/descTV",
                "maxSwipes": 10
            }
        )

    def get_color_options(self):
        return WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(
                self.color_options
            )
        )

    def get_product_description(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                self.product_description
            )
        ).text

    def tap_add_to_cart(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.add_to_cart_button
            )
        ).click()

    def get_cart_counter(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.cart_counter)
        ).text