from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

@pytest.fixture
def driver():
    d= webdriver.Chrome()
    yield d
    d.quit()

# @pytest.mark.parametrize("Xpath", [("//table[@id='table1']//td[normalize-space()='Conway']/parent::tr//a[normalize-space()='delete']"), ("//table[@id='table1']//td[normalize-space()='Conway']/following-sibling::td//a[normalize-space()='delete']")])
# def test_delete_link(driver, Xpath):
#     driver.get("https://the-internet.herokuapp.com/tables")
#     wait= WebDriverWait(driver,10)
#     delete_link= wait.until(EC.presence_of_element_located((By.XPATH, Xpath)))
#     print(delete_link.text)

#     href = delete_link.get_attribute("href")
    
#     assert href is not None and href.endswith(
#             "#delete"
#         ), f"Unexpected PDF link: {href}"
#     assert len(driver.find_elements(By.XPATH, Xpath)) == 1


@pytest.mark.parametrize("xpath_last_name", [("//table[@id='table1']//td[normalize-space()='Doe']/parent::tr/following-sibling::tr[1]/td[1]"),("//table[@id='table1']//td[normalize-space()='Doe']/following::tr[1]/td[1]")])
def test_last_name(driver, xpath_last_name):
    driver.get("https://the-internet.herokuapp.com/tables")
    wait= WebDriverWait(driver,10)
    last_name= wait.until(EC.presence_of_element_located((By.XPATH, xpath_last_name))).text
    assert last_name=="Conway", f"Actual last name:{last_name}"


@pytest.mark.parametrize("xpath_conway, expected_count", [
    # Prediction: Conway is the last row of table1, so no following sibling row.
    (
        "//table[@id='table1']//td[normalize-space()='Conway']/parent::tr/following-sibling::tr[1]/*[1]",
        0
    ),

    # Prediction: following:: crosses into table2 and selects its first header cell.
    (
        "//table[@id='table1']//td[normalize-space()='Conway']/following::tr[1]/*[1]",
        1
    )
])
def test_conway_following_axes(driver, xpath_conway, expected_count):
    driver.get("https://the-internet.herokuapp.com/tables")

    elements = driver.find_elements(By.XPATH, xpath_conway)

    print(f"\nXPath: {xpath_conway}")
    print("Count:", len(elements))

    for element in elements:
        print("Text:", element.text)

    assert len(elements) == expected_count, (
        f"Expected {expected_count} elements, found {len(elements)}"
    )