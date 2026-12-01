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

def test_registration(driver_browser):
    driver_browser.find_element(By.CSS_SELECTOR,"[name='email']").send_keys("manuel@gmail.com")
    driver_browser.find_element(By.CSS_SELECTOR,"[name='password']").send_keys("Manuel12345$")
    driver_browser.find_element(By.CSS_SELECTOR,"button[name='registration']").click()
