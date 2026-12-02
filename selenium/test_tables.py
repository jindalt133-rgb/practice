import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()


def read_headers(driver):
    return [th.text for th in driver.find_elements(By.CSS_SELECTOR, "#table1 thead th")]


def read_rows(driver):
    headers = read_headers(driver)
    rows = []
    for tr in driver.find_elements(By.CSS_SELECTOR, "#table1 tbody tr"):
        values = [td.text for td in tr.find_elements(By.TAG_NAME, "td")]
        rows.append(dict(zip(headers, values)))
    return rows


def read_due_amounts(driver):
    return [float(r["Due"].replace("$", "").replace(",", "")) for r in read_rows(driver)]


def test_due_column_sorting(driver):
    driver.get("https://the-internet.herokuapp.com/tables")

    heading = driver.find_element(By.TAG_NAME, "h3").text
    assert heading == "Data Tables", f"Unexpected heading: {heading}"

    rows = read_rows(driver)
    assert len(rows) == 4, f"Expected 4 rows, found {len(rows)}"

    original = read_due_amounts(driver)
    due_header = driver.find_element(By.XPATH, "//table[@id='table1']//th[.//span[text()='Due']]")

    due_header.click()
    ascending = read_due_amounts(driver)
    assert ascending == sorted(original), f"Ascending wrong: {ascending} vs {sorted(original)}"

    due_header.click()
    descending = read_due_amounts(driver)
    assert descending == sorted(original, reverse=True), \
        f"Descending wrong: {descending} vs {sorted(original, reverse=True)}"