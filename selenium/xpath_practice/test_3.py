
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException
import time


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()


def xpath_literal(value):
    """Convert a Python string into a valid XPath string literal."""

    if "'" not in value:
        return f"'{value}'"

    if '"' not in value:
        return f'"{value}"'

    parts = value.split("'")

    return "concat(" + ', "\'", '.join(
        f"'{part}'" for part in parts
    ) + ")"


def open_tables_page(driver, retries=3):
    """Retry page loading if a temporary network error occurs."""

    url = "https://the-internet.herokuapp.com/tables"

    for attempt in range(1, retries + 1):
        try:
            driver.get(url)

            wait = WebDriverWait(driver, 10)
            wait.until(
                EC.presence_of_element_located((By.ID, "table1"))
            )

            return

        except WebDriverException:
            if attempt == retries:
                raise

            print(f"Page loading failed. Retrying ({attempt}/{retries})...")
            time.sleep(2)


def get_due(driver, last_name):

    name = xpath_literal(last_name)

    # Step 1: Locate the matching last-name cell.
    name_xpath = (
        f"//table[@id='table1']//td[normalize-space()={name}]"
    )

    # Step 2: Ensure the name belongs to the first column.
    first_cell_xpath = (
        name_xpath + "[not(preceding-sibling::td)]"
    )

    # Step 3: Locate the Due cell using its text content.
    due_xpath = (
        first_cell_xpath +
        "/following-sibling::td[starts-with(normalize-space(), '$')]"
    )

    # Step 4: Find matching Due cells.
    due_cells = driver.find_elements(By.XPATH, due_xpath)

    # Step 5: Assert that exactly one Due cell is found.
    assert len(due_cells) == 1, (
        f"Expected exactly 1 Due cell for last name '{last_name}', "
        f"but found {len(due_cells)}"
    )

    return due_cells[0].text


# Positive test cases
@pytest.mark.parametrize(
    "last_name, expected_due",
    [
        ("Smith", "$50.00"),
        ("Bach", "$51.00"),
        ("Doe", "$100.00"),
        ("Conway", "$50.00"),
    ]
)
def test_get_due(driver, last_name, expected_due):

    open_tables_page(driver)

    actual_due = get_due(driver, last_name)

    print(f"{last_name}: {actual_due}")

    assert actual_due == expected_due


# Negative test cases
@pytest.mark.parametrize(
    "last_name",
    [
        "Unknown",
        "John"
    ]
)
def test_get_due_missing_or_invalid_name(driver, last_name):

    open_tables_page(driver)

    with pytest.raises(
        AssertionError,
        match=f"Expected exactly 1 Due cell for last name '{last_name}'"
    ):
        get_due(driver, last_name)
 