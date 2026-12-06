from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CatalogPage:

    # Selectores
    product_images = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/productIV"
    )

    def __init__(self, driver):
        self.driver = driver

    # Interacciones
    def select_first_product(self):
        products = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(
                self.product_images
            )
        )
        products[0].click()