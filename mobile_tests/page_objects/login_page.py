from appium.webdriver.common.appiumby import AppiumBy

class LoginPage:

    # Campo Username
    username_field = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/nameET"
    )

    # Campo Password
    password_field = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordET"
    )

    # Botón Login
    login_button = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/loginBtn"
    )