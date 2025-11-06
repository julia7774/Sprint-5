from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

import locators
from constants import TEST_URL


class TestConstructor:
    def test_go_to_buns(self, driver: WebDriver):
        driver.get(TEST_URL)
        driver.find_element(*locators.SECTION_SAUCES).click()
        driver.find_element(*locators.SECTION_BUNS).click()
        WebDriverWait(driver, 20).until(expected_conditions.text_to_be_present_in_element(locators.SECTION_ACTIVE, "Булки"))
        assert driver.find_element(*locators.SECTION_ACTIVE).text == "Булки"

    def test_go_to_sauces(self, driver: WebDriver):
        driver.get(TEST_URL)
        driver.find_element(*locators.SECTION_SAUCES).click()
        WebDriverWait(driver, 20).until(expected_conditions.text_to_be_present_in_element(locators.SECTION_ACTIVE, "Соусы"))
        assert driver.find_element(*locators.SECTION_ACTIVE).text == "Соусы"

    def test_go_to_fillings(self, driver: WebDriver):
        driver.get(TEST_URL)
        driver.find_element(*locators.SECTION_FILLINGS).click()
        WebDriverWait(driver, 20).until(expected_conditions.text_to_be_present_in_element(locators.SECTION_ACTIVE, "Начинки"))
        assert driver.find_element(*locators.SECTION_ACTIVE).text == "Начинки"
