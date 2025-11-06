from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

import locators
from constants import TEST_URL
from utils import generate_email, generate_password


class TestRegistration:
    def test_ok(self, driver: WebDriver):
        email = generate_email()
        password = generate_password(8)

        driver.get(f"{TEST_URL}/register")
        driver.find_element(*locators.REGISTRATION_NAME_FIELD).send_keys("user")
        driver.find_element(*locators.REGISTRATION_EMAIL_FIELD).send_keys(email)
        driver.find_element(*locators.REGISTRATION_PASSWORD_FIELD).send_keys(password)
        driver.find_element(*locators.REGISTRATION_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.url_to_be(f"{TEST_URL}/login"))
        assert f"{TEST_URL}/login" == driver.current_url


    def test_invalid(self, driver: WebDriver):
        email = generate_email()
        password = generate_password(5)

        driver.get(f"{TEST_URL}/register")
        driver.find_element(*locators.REGISTRATION_NAME_FIELD).send_keys("user")
        driver.find_element(*locators.REGISTRATION_EMAIL_FIELD).send_keys(email)
        driver.find_element(*locators.REGISTRATION_PASSWORD_FIELD).send_keys(password)
        driver.find_element(*locators.REGISTRATION_BUTTON).click()
        error = driver.find_element(*locators.REGISTRATION_ERROR).text
        assert "Некорректный пароль" in error
