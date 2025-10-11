import allure
from pages.main_page import MainPage
from pages.constructor_page import ConstructorPage
from data.urls import Urls

class TestConstructor:
    @allure.title("Конструктор")
    def test_add_ingredient_and_order(self, auth_user, driver):
        access_token = auth_user["access_token"]
        refresh_token = auth_user["refresh_token"]
    
        main = MainPage(driver)
        constructor = ConstructorPage(driver)
        
        main.open(Urls.MAIN_URL)
        main.set_local_storage_item("accessToken", access_token)
        main.set_local_storage_item("refreshToken", refresh_token)
        main.refresh_page()

        ingredient_name = "Краторная булка N-200i"

        with allure.step("Открываем главную страницу"):
            main.open(Urls.MAIN_URL)

        with allure.step("Переходим в ленту заказов"):
            main.go_to_order_feed()

        with allure.step("Переходим в конструктор"):
            main.go_to_constructor()
            assert main.wait_for_element(main.ORDER_FEED_TAB)

        with allure.step("Кликаем на ингредиент и затем закрываем модальное окно"):
            constructor.click_ingredient()
            assert constructor.wait_for_element(constructor.MODAL)
            constructor.close_modal()

        with allure.step(f"Добавляем ингредиент '{ingredient_name}' в заказ"):
            count_before = constructor.get_counter_for_ingredient(ingredient_name)
            constructor.add_ingredient_by_name(ingredient_name)
            constructor.wait_until(
                lambda d: constructor.get_counter_for_ingredient(ingredient_name) > count_before,
                timeout=5,
                message=f"Счётчик ингредиента '{ingredient_name}' не увеличился после добавления"
            )
