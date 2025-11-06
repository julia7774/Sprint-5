import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def test_email():
    return "juliabryukhanova33555@yandex.ru"


@pytest.fixture
def test_password():
    return "juliabryukhanova33555@yandex.ru"
