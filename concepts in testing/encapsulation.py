from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    __slots__=["username","password","driver","wait","login_btn","_LoginPage__username","_LoginPage__password"]
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # 🔒 private (encapsulated)
        self.__username = (By.NAME, "username")
        self.__password = (By.NAME, "password")

        # 🌍 public (NOT encapsulated)
        self.login_btn = (By.XPATH, "//button[@type='submit']")

    def enter_username(self, username):
        self.wait.until(EC.visibility_of_element_located(self.__username)).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.__password).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_btn).click()
    #abstraction....
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()