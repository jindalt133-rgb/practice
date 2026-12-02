import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()


def open_checkboxes(driver):
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    heading = driver.find_element(By.CSS_SELECTOR, "h3").text
    assert heading == "Checkboxes", f"Unexpected heading: {heading}"
    return driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")


def test_check_all_checkboxes(driver):
    checkboxes = open_checkboxes(driver)

    for box in checkboxes:
        if not box.is_selected():
            box.click()

    for box in checkboxes:
        assert box.is_selected(), "A checkbox is not checked"


def test_uncheck_all_checkboxes(driver):
    checkboxes = open_checkboxes(driver)

    for box in checkboxes:
        if box.is_selected():
            box.click()

    for box in checkboxes:
        assert not box.is_selected(), "A checkbox is still checked"