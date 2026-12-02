import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()
@pytest.mark.parametrize("option", ["Option 1", "Option 2"])
def test_dropdown_select(driver, option):
    driver.get("https://the-internet.herokuapp.com/dropdown")
    heading= driver.find_element(By.TAG_NAME,"h3").text
    assert heading=="Dropdown List", f"Unexpected heading:{heading}"
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_visible_text(option)
    
    assert dropdown.first_selected_option.text ==option
    assert len(dropdown.all_selected_options)==1



