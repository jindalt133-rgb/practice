from selenium import webdriver

class DriverFactory:
    @staticmethod
    def get_driver(browser):
        if browser == "chrome":
            option= webdriver.ChromeOptions()
            option.add_argument("--start-maximized")
            return webdriver.Chrome(options= option)
        elif browser== "firebox":
            return webdriver.Firefox()
        else:
            raise ValueError(f"Unsupported browser:{browser}")