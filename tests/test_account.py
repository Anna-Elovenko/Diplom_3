import allure
from pages.main_page import MainPage
from pages.account_page import AccountPage
from pages.login_page import LoginPage


class TestAccount:
    @allure.title("Тест: переход в Личный кабинет, Историю заказов и выход с логином через API")
    def test_personal_account_flow_api_login(self, auth_user, driver):
        
        token = auth_user["access_token"]
        refresh_token = auth_user["refresh_token"]
        driver.get("https://stellarburgers.nomoreparties.site")
        driver.execute_script(f"window.localStorage.setItem('accessToken', '{token}');")
        driver.execute_script(f"window.localStorage.setItem('refreshToken', '{refresh_token}');")
        driver.refresh()

        main_page = MainPage(driver)
        account_page = AccountPage(driver)
        login_page = LoginPage(driver)

        with allure.step("Переходим в личный кабинет"):
            main_page.go_to_account()
            assert "/account" in driver.current_url

        with allure.step("Переходим в историю заказов"):
            account_page.go_to_order_history()
            assert "/account/order-history" in driver.current_url

        with allure.step("Выходим из аккаунта"):
            account_page.logout()
            assert login_page.is_open()