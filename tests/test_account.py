import allure
from pages.main_page import MainPage
from pages.account_page import AccountPage
from pages.login_page import LoginPage
from data.urls import Urls

class TestAccount:
    @allure.title("Тест: переход в Личный кабинет, Историю заказов и выход с логином через API")
    def test_personal_account_flow_api_login(self, auth_user, driver):
        
        token = auth_user["access_token"]
        refresh_token = auth_user["refresh_token"]

        main_page = MainPage(driver)
        account_page = AccountPage(driver)
        login_page = LoginPage(driver)
        
        main_page.open(Urls.MAIN_URL)
        main_page.set_local_storage_item("accessToken", token)
        main_page.set_local_storage_item("refreshToken", refresh_token)
        main_page.refresh_page()

        with allure.step("Переходим в личный кабинет"):
            main_page.go_to_account()
            assert account_page.is_on_page(Urls.PATH_ACCOUNT)

        with allure.step("Переходим в историю заказов"):
            account_page.go_to_order_history()
            assert account_page.is_on_page(Urls.PATH_ORDERS)

        with allure.step("Выходим из аккаунта"):
            account_page.logout()
            assert login_page.is_open()