import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()


def test_iframe_editor(driver):
    driver.get("https://the-internet.herokuapp.com/iframe")
    wait = WebDriverWait(driver, 10)

    heading = driver.find_element(By.CSS_SELECTOR, "h3")
    assert "An iFrame containing the TinyMCE WYSIWYG Editor" in heading.text, \
        f"Unexpected heading: {heading.text}"

    wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "mce_0_ifr")))

    editor = wait.until(EC.visibility_of_element_located((By.ID, "tinymce")))
    editor.click()
    editor.send_keys(Keys.CONTROL, "a")      # select existing text (use Keys.COMMAND on Mac)
    editor.send_keys("Hello from Selenium")  # typing replaces the selection

    # Wait for the text to actually appear instead of asserting instantly.
    wait.until(
        EC.text_to_be_present_in_element((By.ID, "tinymce"), "Hello from Selenium"),
        message=f"Editor never showed the text. Current: {editor.text!r}",
    )

    driver.switch_to.default_content()
    heading = driver.find_element(By.CSS_SELECTOR, "h3")
    assert "An iFrame" in heading.text, f"Heading not readable: {heading.text}"