from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

browser= webdriver.Chrome()
# browser.get("https://the-internet.herokuapp.com/")
# headings= browser.find_element(By.CLASS_NAME, "heading")
# print(headings.text)


browser.get("https://the-internet.herokuapp.com/login")
browser.find_element(By.ID,"username").send_keys("tomsmith")
browser.find_element(By.ID,"password").send_keys("SuperSecretPassword!")
browser.find_element(By.CSS_SELECTOR,"button").click()


wait= WebDriverWait(browser,10)
element = wait.until(EC.visibility_of_element_located((By.ID,"flash")))
time.sleep(5)
assert "You logged into a secure area!" in element.text, \
        f"Unexpected message: {element.text}"
assert browser.current_url.endswith("/secure"), \
        f"Unexpected URL: {browser.current_url}"
print("Login test passed")
browser.quit()
