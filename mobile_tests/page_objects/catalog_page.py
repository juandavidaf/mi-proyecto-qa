from appium.webdriver.common.appiumby import AppiumBy

class CatalogPage:

    # Imágenes de los productos del catálogo
    product_images = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/productIV"
    )