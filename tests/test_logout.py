from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

import locators
from constants import TEST_URL


class TestLogout:
    def test_logout(self, driver: WebDriver, test_email, test_password):
        driver.get(TEST_URL)
        driver.find_element(*locators.LOGIN_MAIN_BUTTON).click()
        driver.find_element(*locators.LOGIN_EMAIL_FIELD).send_keys(test_email)
        driver.find_element(*locators.LOGIN_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*locators.LOGIN_BUTTON).click()
        driver.find_element(*locators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.url_to_be(f"{TEST_URL}/account/profile"))
        driver.find_element(*locators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.url_to_be(f"{TEST_URL}/login"))
        assert f"{TEST_URL}/login" == driver.current_url
