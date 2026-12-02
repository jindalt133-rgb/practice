import pytest
from factory import DriverFactory

@pytest.fixture(scope= "function")
def driver(request):
    browser= request.config.getoption("--browser")
    driver= DriverFactory.get_driver(browser)
    yield driver
    driver.quit()

def test_google_title(driver):
    driver.get("https://www.google.com")
    assert "google" in driver.title.lower()
