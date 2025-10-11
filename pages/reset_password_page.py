from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


from pages.base_page import BasePage
import allure

class ResetPasswordPage(BasePage):
    
    # Локаторы
    SHOW_PASSWORD_BUTTON = (By.CSS_SELECTOR, "div.input__icon.input__icon-action")
    PASSWORD_CONTAINER = (By.CSS_SELECTOR, "div.input.input_size_default.input_status_active")
    SAVE_BUTTON =  (By.XPATH,  "//button[text()='Сохранить']")
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")

    def wait_for_overlay_to_disappear(self, timeout: int = 10):
        try:
            self.wait.until(
                lambda d: len(d.find_elements(*self.MODAL_OVERLAY)) == 0 or
                          not d.find_element(*self.MODAL_OVERLAY).is_displayed()
            )
        except TimeoutException:
            raise AssertionError("Модальное окно с оверлеем не исчезло за отведенное время")


    @allure.step("Кликаем кнопку - Показать/скрыть пароль")
    def toggle_password_visibility(self):
        self.wait_for_overlay_to_disappear()
        self.click(self.SHOW_PASSWORD_BUTTON)

    @allure.step("Проверяем, что поле пароля подсветилось")
    def is_password_highlighted(self) -> bool:
        container = self.wait_for_element(self.PASSWORD_CONTAINER)
        classes = container.get_attribute("class")
        return "input_status_active" in classes
