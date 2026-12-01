from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://telranedu.pages.dev/login"

def test_login_page():

    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        element = driver.find_element(By.NAME,'email')
        assert element.is_displayed()

    finally:
        driver.quit()
