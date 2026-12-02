from selenium import webdriver
from encapsulation import LoginPage
from selenium.webdriver.common.by import By
import time
from logging_decorator import log_test,time_calculator

@log_test
@time_calculator
def test_login_success():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()

    login_page = LoginPage(driver)

    login_page.login("Admin", "admin123")

    time.sleep(3)

    # ✅ Assertion (check dashboard loaded)
    assert "dashboard" in driver.current_url.lower()

    driver.quit()