import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.main_page import MainPage
from pages.constructor_page import ConstructorPage
from data.urls import Urls

class TestConstructor:
    @allure.title("Конструктор")
    def test_add_ingredient_and_order(self, auth_user, driver):
        access_token = auth_user["access_token"]
        driver.get("https://stellarburgers.nomoreparties.site")
        driver.execute_script(f"window.localStorage.setItem('accessToken', '{access_token}');")
        driver.refresh()
    
        main = MainPage(driver)
        constructor = ConstructorPage(driver)

        ingredient_name = "Краторная булка N-200i"

        with allure.step("Открываем главную страницу"):
            main.open(Urls.MAIN_URL)

        with allure.step("Переходим в ленту заказов"):
            main.go_to_order_feed()
            assert "/feed" in driver.current_url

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
            WebDriverWait(driver, 5).until(
                lambda d: constructor.get_counter_for_ingredient(ingredient_name) > count_before,
                message=f"Счётчик ингредиента '{ingredient_name}' не увеличился после добавления"
            )
