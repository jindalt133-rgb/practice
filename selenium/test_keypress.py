import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()


@pytest.mark.parametrize("key, expected", [
    pytest.param(Keys.ENTER, "You entered: ENTER", id="enter"),
    pytest.param(Keys.SPACE, "You entered: SPACE", id="space"),
    pytest.param("a", "You entered: A", id="letter-a"),
])
def test_key_press(driver, key, expected):
    driver.get("https://the-internet.herokuapp.com/key_presses")

    heading = driver.find_element(By.TAG_NAME, "h3").text
    assert heading == "Key Presses"

    body = driver.find_element(By.TAG_NAME, "body")
    body.click()

    ActionChains(driver).send_keys(key).perform()

    result = driver.find_element(By.ID, "result").text

    assert result == expected, \
        f"Expected '{expected}', but got '{result}'"