from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class LoginPage(BasePage):
    
    # Локаторы
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")

    @allure.step("Открываем страницу логина")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Кликаем ссылку Восстановить пароль")
    def click_forgot_password(self):
        self.click(self.FORGOT_PASSWORD_LINK)
        
    @allure.step("Проверяем, что страница логина открыта (по URL)")
    def is_open(self):
        return "/login" in self.driver.current_url or "/auth/login" in self.driver.current_url
