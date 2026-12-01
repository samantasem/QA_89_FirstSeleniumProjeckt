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

def test_login_button_is_displayed():
    driver = webdriver.Chrome()

    try:
        driver.get(URL)

        button_login = driver.find_element(By.XPATH,"//button[text()='Login']")
        assert button_login.is_displayed()

    finally:driver.quit()

def test_registration_button_is_displayed():
    driver = webdriver.Chrome()

    try:
        driver.get(URL)
        button_reg = driver.find_element(By.XPATH,"//button[text()='Registration']")
        assert button_reg.is_displayed()

    finally:driver.quit()

def test_login_button_is_enabled():
    driver = webdriver.Chrome()

    try:
        driver.get(URL)

        button_login = driver.find_element(By.XPATH,"//button[text()='Login']")
        assert button_login.is_enabled()

    finally:driver.quit()


def test_login(driver_browser):
    driver_browser.find_element(By.CSS_SELECTOR,"[name='email']").send_keys("manuel@gmail.com")
    driver_browser.find_element(By.CSS_SELECTOR,"[name='password']").send_keys("Manuel12345$")
    driver_browser.find_element(By.CSS_SELECTOR,"[name='login']").click()



def test_login_page(driver_browser):
        element = driver_browser.find_element(By.NAME, 'email')
        assert element.is_displayed()


