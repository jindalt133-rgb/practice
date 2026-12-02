import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()

def test_hover(driver):
    driver.get("https://the-internet.herokuapp.com/hovers")

    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    # Locate first user image
    image = driver.find_element(By.CSS_SELECTOR, ".figure")

    # Hover over image
    actions.move_to_element(image).perform()

    # Verify text appears after hover
    username = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h5[text()='name: user1']")
        )
    )

    assert username.text == "name: user1"