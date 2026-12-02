import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")

    yield driver

    driver.quit()


# Test B: JS Confirm - Dismiss
def test_js_confirm_dismiss(setup):
    driver = setup

    driver.find_element(
        By.XPATH, '//button[@onclick="jsConfirm()"]'
    ).click()

    wait = WebDriverWait(driver, 10)
    alert = wait.until(EC.alert_is_present())

    assert alert.text == "I am a JS Confirm"

    alert.dismiss()

    result = driver.find_element(By.ID, "result")

    assert result.text == "You clicked: Cancel"


# Test C: JS Prompt - Accept
def test_js_prompt(setup):
    driver = setup

    driver.find_element(
        By.XPATH, '//button[@onclick="jsPrompt()"]'
    ).click()

    wait = WebDriverWait(driver, 10)
    alert = wait.until(EC.alert_is_present())

    assert alert.text == "I am a JS prompt"

    alert.send_keys("hello")
    alert.accept()

    result = driver.find_element(By.ID, "result")

    assert result.text == "You entered: hello"