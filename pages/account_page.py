import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains



class AccountPage(BasePage):

    # Локаторы
    ORDER_HISTORY_LINK = (By.XPATH, "//a[contains(@href, '/account/order-history') and text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")
    
    def wait_for_overlay_to_disappear(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.find_elements(*self.MODAL_OVERLAY)) == 0 or
                    not d.find_element(*self.MODAL_OVERLAY).is_displayed()
        )

    @allure.step("Переходим в историю заказов")
    def go_to_order_history(self):
        self.click(self.ORDER_HISTORY_LINK)
        self.wait_for_overlay_to_disappear()
        

    @allure.step("Проверяем, что открыта страница истории заказов")
    def is_order_history_page_open(self, timeout=5):
        self.wait_for_overlay_to_disappear()
        return self.is_on_order_feed_page("/account/order-history", timeout)

    
    @allure.step("Выходим из аккаунта")
    def logout(self, timeout=5):
    
        self.wait_for_overlay_to_disappear()
        account_button = self.driver.find_element(By.XPATH, "//p[text()='Личный Кабинет']")
        ActionChains(self.driver).move_to_element(account_button).perform()
        logout_btn = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(self.LOGOUT_BUTTON)
        )
        logout_btn.click()
        WebDriverWait(self.driver, timeout).until(EC.url_contains("/login"))

        
    @allure.step("Проверяем, что пользователь вышел и открыт логин")
    def is_logged_out(self, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(EC.url_contains("/login"))
            return True
        except TimeoutException:
            return False