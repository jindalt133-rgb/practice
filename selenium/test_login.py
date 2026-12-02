import pytest
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

@pytest.fixture
def setup():
    driver= webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    yield driver 
    driver.quit()

@pytest.mark.parametrize("username, password, message", [
    ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ("invalid", "wrong123", "Your username is invalid!"),
    ("tomsmith", "wrong123", "Your password is invalid!")
])
def test_login(setup, username, password, message):

    driver = setup

    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button").click()

    wait = WebDriverWait(driver, 10)

    element = wait.until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )

    assert message in element.text, \
        f"Unexpected message: {element.text}"