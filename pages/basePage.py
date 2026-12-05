from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:    
    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self, by, value, timeout=25):
        self.wait = WebDriverWait(self.driver, timeout)
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def click_element(self, by, value):
        element = self.wait_for_element(by, value)
        element.click()

    def send_keys_to_element(self, by, value, keys):
        self.wait = WebDriverWait(self.driver, 20)

        element = self.wait.until(
            EC.visibility_of_element_located((by, value))
        )

        element.send_keys(keys)