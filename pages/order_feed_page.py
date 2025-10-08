from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException


class OrderFeedPage(BasePage):
    
    # Локаторы
    COMPLETED_TOTAL = (
        By.XPATH,
        "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number')]"
    )
    COMPLETED_TODAY = (
        By.XPATH,
        "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number')]"
    )
    MODAL_CONTAINER = (By.CSS_SELECTOR, "div.Modal_modal__container__Wo2l_")
    ORDER_LIST_LINK = (By.CSS_SELECTOR, "a.OrderHistory_link__1iNby")
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, "button.Modal_modal__close_modified__3V5XS")
    ORDERS_IN_PROGRESS = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul/li")
    ORDERS_READY = (By.XPATH, "//p[text()='Готовы:']/following-sibling::ul/li")

    @allure.step("Получаем счетчик 'Выполнено за все время'")
    def get_completed_total(self):
        return int(self.get_text(self.COMPLETED_TOTAL))

    @allure.step("Получаем счетчик 'Выполнено за сегодня'")
    def get_completed_today(self):
        return int(self.get_text(self.COMPLETED_TODAY))

    @allure.step("Проверяем, что заказ {order_number} в разделе 'В работе'")
    def is_order_in_progress(self, order_number):
        orders = self.driver.find_elements(*self.ORDERS_IN_PROGRESS)
        return any(order.text.lstrip("0") == str(order_number).lstrip("0") for order in orders)

    @allure.step("Получаем все номера заказов на странице")
    def get_all_order_numbers(self):
        order_elements = self.driver.find_elements(By.CSS_SELECTOR, "ul.OrderFeed_orderList__cBvyi li")
        return [o.text.lstrip("0") for o in order_elements]


    @allure.step("Кликаем по заказу {order_number}")
    def click_order(self, order_number):
        formatted_number = f"#{int(order_number):07}"

        try:
            order = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(
                    (By.XPATH, f"//p[normalize-space(text())='{formatted_number}']/ancestor::a")
                )
            )
            self.scroll_into_view(order)
            order.click()
        except TimeoutException:
            raise AssertionError(f"Order {formatted_number} not found on the page")


    @allure.step("Закрываем модальное окно заказа")
    def close_order_modal(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.MODAL_CLOSE_BUTTON)
            ).click()
        except TimeoutException:
            print("Не удалось найти кнопку закрытия модального окна")
