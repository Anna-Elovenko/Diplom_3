import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from data.urls import Urls



class AccountPage(BasePage):

    # Локаторы
    ORDER_HISTORY_LINK = (By.XPATH, "//a[contains(@href, '/account/order-history') and text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")
    
    def wait_for_overlay_to_disappear(self):
        self.wait_for_invisibility(self.MODAL_OVERLAY)

    @allure.step("Переходим в историю заказов")
    def go_to_order_history(self):
        self.click(self.ORDER_HISTORY_LINK)
        self.wait_for_overlay_to_disappear()
        

    @allure.step("Проверяем, что открыта страница истории заказов")
    def is_order_history_page_open(self, timeout=5):
        self.wait_for_overlay_to_disappear()
        return self.is_on_page(Urls.PATH_ORDERS, timeout)

    
    @allure.step("Выходим из аккаунта")
    def logout(self, timeout=5):
        self.wait_for_overlay_to_disappear()
        self.hover(self.ACCOUNT_BUTTON)
        self.click(self.LOGOUT_BUTTON, timeout)
        self.wait_for_url_contains(Urls.PATH_LOGIN, timeout)
        
    @allure.step("Проверяем, что пользователь вышел и открыт логин")
    def is_logged_out(self, timeout=5):
        try:
            self.wait_for_url_contains(Urls.PATH_LOGIN, timeout)
            return True
        except:
            return False
        