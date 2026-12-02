import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    d= webdriver.Chrome()
    d.get("https://the-internet.herokuapp.com/context_menu")
    yield d
    d.quit()


def test_rightclick(driver):
    heading= driver.find_element(By.TAG_NAME,"h3").text
    assert heading == "Context Menu", f"Unexpected heading: {heading}"
    actions= ActionChains(driver)
    element= driver.find_element(By.CSS_SELECTOR,"#hot-spot")
    actions.context_click(element).perform()
    wait=WebDriverWait(driver,10)
    alert=wait.until(EC.alert_is_present())
    assert alert.text == "You selected a context menu", f"Unexpected alert text: {alert.text}"
    alert.accept()