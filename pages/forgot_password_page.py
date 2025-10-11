from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class ForgotPasswordPage(BasePage):
    
    # Локаторы
    RESET_BUTTON = (By.XPATH,  "//button[text()='Восстановить']")
    
    @allure.step("Кликаем кнопку - Восстановить")
    def click_reset(self):
        self.click(self.RESET_BUTTON)
    