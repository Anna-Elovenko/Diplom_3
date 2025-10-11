import allure
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.reset_password_page import ResetPasswordPage
from data.urls import Urls

class TestPassword:
    @allure.title("Восстановление пароля")
    def test_password_recovery(self, driver):
        forgot_page = ForgotPasswordPage(driver)
        reset_page = ResetPasswordPage(driver)
        login_page = LoginPage(driver)
        
        with allure.step("Открываем страницу логина"):
            login_page.open(Urls.LOGIN_URL)
            assert login_page.is_visible(login_page.LOGIN_BUTTON)
        
        with allure.step("Нажимаем на ссылку - Восстановить пароль, и переходим на страницу восстановления пароля"):
            login_page.click_forgot_password()
            assert forgot_page.is_visible(forgot_page.RESET_BUTTON)
        
        with allure.step("Нажимаем на кнопку - Восстановить"):
            forgot_page.click_reset()
            assert reset_page.is_visible(reset_page.SAVE_BUTTON)
        
        with allure.step("Нажимаем на кнопку - Показать пароль"):
            reset_page.toggle_password_visibility()
            reset_page.is_password_highlighted()
