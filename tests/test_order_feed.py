import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


class TestOrder:
    @allure.title("Лента заказов")
    def test_order_feed_full(self, driver, auth_user, create_order):
        token = auth_user["access_token"]
        refresh_token = auth_user["refresh_token"]
        
        driver.get("https://stellarburgers.nomoreparties.site")
        driver.execute_script(f"window.localStorage.setItem('accessToken', '{token}');")
        driver.execute_script(f"window.localStorage.setItem('refreshToken', '{refresh_token}');")
        driver.refresh()

        main = MainPage(driver)
        order_feed = OrderFeedPage(driver)
        
        with allure.step("Открываем ленту заказов и получаем текущие значения счетчиков"):
            main.go_to_order_feed()
            total_before = order_feed.get_completed_total()
            today_before = order_feed.get_completed_today()
            
        with allure.step("Создаем новый заказ через API"):
            order_number = create_order()
            
        with allure.step("Проверяем, что счетчики увеличились"):
            driver.refresh()
            total_after = order_feed.get_completed_total()
            today_after = order_feed.get_completed_today()
            assert total_after == total_before + 1, "Счётчик 'Выполнено за всё время' не увеличился"
            assert today_after == today_before + 1, "Счётчик 'Выполнено за сегодня' не увеличился"

            assert order_feed.is_order_in_progress(order_number), f"Заказ {order_number} не найден в разделе 'В работе'"

        with allure.step("Кликаем на заказ и проверяем модалку"):
            order_feed.click_order(order_number)
            assert order_feed.wait_for_element(order_feed.MODAL_CONTAINER)
            
        with allure.step("Закрываем модалку"):
            order_feed.close_order_modal()
            assert not order_feed.is_visible(order_feed.MODAL_CONTAINER)
            