import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class MainPage(BasePage):

    # Локаторы
    ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    CONSTRUCTOR_TAB = (By.XPATH, "//a[@href='/' and .//p[text()='Конструктор']]")
    ORDER_FEED_TAB = (By.XPATH, "//a[@href='/feed' and .//p[text()='Лента Заказов']]")

    def open(self, url):
        self.driver.get(url)
    
    @allure.step("Переходим в личный кабинет")
    def go_to_account(self):
        self.click(self.ACCOUNT_BUTTON)

    @allure.step("Переходим в конструктор")
    def go_to_constructor(self):
        self.click(self.CONSTRUCTOR_TAB)

    @allure.step("Переходим в ленту заказов")
    def go_to_order_feed(self):
        self.click(self.ORDER_FEED_TAB)

    def _wait_url_contains(self, substring, timeout):
        try:
            WebDriverWait(self.driver, timeout).until(EC.url_contains(substring))
            return True
        except TimeoutException:
            return False