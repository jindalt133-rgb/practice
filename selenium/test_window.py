import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()


def test_new_window(driver):
    driver.get("https://the-internet.herokuapp.com/windows")
    wait = WebDriverWait(driver, 10)
    heading= driver.find_element(By.TAG_NAME,"h3").text
    assert heading =="Opening a new window" , f"Unexpected heading :{heading}"
    parent_window= driver.current_window_handle
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    wait.until(EC.number_of_windows_to_be(2))
    for window in driver.window_handles:
        if window != parent_window:
            driver.switch_to.window(window)
            break
    assert driver.current_url.endswith("/windows/new"),\
    f"Unexpected URL :{driver.current_url}"
    new_heading = driver.find_element(By.TAG_NAME, "h3").text
    assert new_heading == "New Window", f"Unexpected new heading: {new_heading}"
    driver.close()
    driver.switch_to.window(parent_window)

    heading = driver.find_element(By.TAG_NAME, "h3").text
    assert heading == "Opening a new window", f"Unexpected heading: {heading}"

