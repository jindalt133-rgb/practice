import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()


def test_horizontal_slider(driver):
    driver.get("https://the-internet.herokuapp.com/horizontal_slider")

    heading = driver.find_element(By.TAG_NAME, "h3").text
    assert heading == "Horizontal Slider"

    slider = driver.find_element(By.CSS_SELECTOR, "input[type='range']")

    # Focus the slider
    slider.click()

    # Move slider to minimum value
    slider.send_keys(Keys.HOME)

    
    actions = ActionChains(driver)

    for _ in range(8):
        actions.send_keys(Keys.ARROW_RIGHT)

    actions.perform()

    
    value = driver.find_element(By.ID, "range").text

    assert value == "4", f"Expected 4, but got {value}"