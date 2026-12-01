import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://telranedu.pages.dev/login"

@pytest.fixture
def driver_browser():
    driver = webdriver.Chrome()
    driver.get(URL)

    yield driver

    driver.quit()


def test_login_page(driver_browser):
        element = driver_browser.find_element(By.NAME, 'email')
        assert element.is_displayed()


