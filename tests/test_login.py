from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

import locators
from constants import TEST_URL


class TestLogin:
    def test_from_main(self, driver: WebDriver, test_email, test_password):
        driver.get(TEST_URL)
        driver.find_element(*locators.LOGIN_MAIN_BUTTON).click()
        driver.find_element(*locators.LOGIN_EMAIL_FIELD).send_keys(test_email)
        driver.find_element(*locators.LOGIN_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.url_to_be(f"{TEST_URL}/"))
        assert f"{TEST_URL}/" == driver.current_url

    def test_from_account(self, driver: WebDriver, test_email, test_password):
        driver.get(TEST_URL)
        driver.find_element(*locators.ACCOUNT_BUTTON).click()
        driver.find_element(*locators.LOGIN_EMAIL_FIELD).send_keys(test_email)
        driver.find_element(*locators.LOGIN_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.url_to_be(f"{TEST_URL}/"))
        assert f"{TEST_URL}/" == driver.current_url

    def test_from_registration(self, driver: WebDriver, test_email, test_password):
        driver.get(f"{TEST_URL}/register")
        driver.find_element(*locators.REGISTRATION_LOGIN_LINK).click()
        driver.find_element(*locators.LOGIN_EMAIL_FIELD).send_keys(test_email)
        driver.find_element(*locators.LOGIN_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.url_to_be(f"{TEST_URL}/"))
        assert f"{TEST_URL}/" == driver.current_url

    def test_from_recovery(self, driver: WebDriver, test_email, test_password):
        driver.get(f"{TEST_URL}/forgot-password")
        driver.find_element(*locators.RECOVERY_LOGIN_LINK).click()
        driver.find_element(*locators.LOGIN_EMAIL_FIELD).send_keys(test_email)
        driver.find_element(*locators.LOGIN_PASSWORD_FIELD).send_keys(test_password)
        driver.find_element(*locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.url_to_be(f"{TEST_URL}/"))
        assert f"{TEST_URL}/" == driver.current_url
