import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "Pixel_6a"

    # APP INFO
    options.app_package = "com.autopayplus.memberportal"
    options.app_activity = ".MainActivity"

    options.no_reset = True

    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    yield driver
    driver.quit()


def test_autopayplus_app_launches(driver):
    assert driver.current_package == "com.autopayplus.memberportal"

def test_login_text_is_visible(driver):
    page_source = driver.page_source

    assert "Login" in page_source