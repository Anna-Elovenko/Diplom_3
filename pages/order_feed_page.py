from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure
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
    ORDER_LIST_ITEMS = (By.CSS_SELECTOR, "ul.OrderFeed_orderList__cBvyi li")

    ORDER_BY_NUMBER = staticmethod(lambda number: (
        By.XPATH,
        f"//p[normalize-space(text())='#{int(number):07}']/ancestor::a"
    ))

    @allure.step("Получаем счетчик 'Выполнено за все время'")
    def get_completed_total(self):
        return int(self.get_text(self.COMPLETED_TOTAL))

    @allure.step("Получаем счетчик 'Выполнено за сегодня'")
    def get_completed_today(self):
        return int(self.get_text(self.COMPLETED_TODAY))

    @allure.step("Проверяем, что заказ {order_number} в разделе 'В работе'")
    def is_order_in_progress(self, order_number):
        orders = self.wait_for_elements(self.ORDERS_IN_PROGRESS)
        return any(order.text.lstrip("0") == str(order_number).lstrip("0") for order in orders)

    @allure.step("Получаем все номера заказов на странице")
    def get_all_order_numbers(self):
        order_elements = self.wait_for_elements(self.ORDER_LIST_ITEMS)
        return [element.text.lstrip("0") for element in order_elements]


    @allure.step("Кликаем по заказу {order_number}")
    def click_order(self, order_number):
        try:
            order = self.wait_for_element_to_be_clickable(self.ORDER_BY_NUMBER(order_number))
            self.scroll_into_view(order)
            order.click()
        except TimeoutException:
            raise AssertionError(f"Order #{int(order_number):07} not found or not clickable.")

