import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MainPage(BasePage):

    # Локаторы
    ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    CONSTRUCTOR_TAB = (By.XPATH, "//a[@href='/' and .//p[text()='Конструктор']]")
    ORDER_FEED_TAB = (By.XPATH, "//a[@href='/feed' and .//p[text()='Лента Заказов']]")

    def open(self, url):
        self.open_url(url)
    
    @allure.step("Переходим в личный кабинет")
    def go_to_account(self):
        self.click(self.ACCOUNT_BUTTON)

    @allure.step("Переходим в конструктор")
    def go_to_constructor(self):
        self.click(self.CONSTRUCTOR_TAB)

    @allure.step("Переходим в ленту заказов")
    def go_to_order_feed(self):
        self.click(self.ORDER_FEED_TAB)

    @allure.step("Проверяем, что URL содержит '{substring}'")
    def is_url_contains(self, substring: str, timeout: int = 5) -> bool:
        return self.wait_for_url_contains(substring, timeout)