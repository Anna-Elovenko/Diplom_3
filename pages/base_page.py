from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        
    def wait_for_element(self, locator):
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise AssertionError(f"Элемент {locator} не найден на странице")

    def click(self, locator):
        element = self.wait_for_element(locator)
        browser_name = self.driver.capabilities.get("browserName", "").lower()

        if browser_name == "firefox":
            # JS-клик для Firefox
            self.driver.execute_script("arguments[0].click();", element)
        else:
            element.click()

    def get_text(self, locator):
        element = self.wait_for_element(locator)
        return element.text

    def is_visible(self, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except TimeoutException:
            return False
    
    def is_on_order_feed_page(self, path_fragment: str, timeout=5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: path_fragment in d.current_url
            )
            return True
        except:
            return False
        
    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    