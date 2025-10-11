import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ConstructorPage(BasePage):
    
    # Локаторы
    INGREDIENT = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__') and .//p[text()='Краторная булка N-200i']]")
    DROP_TARGET = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]")
    COUNTER = (By.XPATH, ".//p[contains(@class, 'counter_counter__num')]")
    COUNTER_FOR_BUN = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__') and .//p[text()='Краторная булка N-200i']]//p[contains(@class, 'counter__num')]")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    @staticmethod
    def INGREDIENT_BY_NAME(name):
        return (
            By.XPATH,
            f"//a[contains(@class, 'BurgerIngredient_ingredient__') and .//p[text()='{name}']]"
        )
        
    @allure.step("Кликаем на ингредиент")
    def click_ingredient(self):
        self.click(self.INGREDIENT)

    @allure.step("Закрываем модальное окно ингредиента")
    def close_modal(self):
        self.is_visible(self.MODAL)
        self.click(self.MODAL_CLOSE_BUTTON)

    @allure.step("Получаем контейнер ингредиента по имени")
    def get_ingredient_by_name(self, name):
        return self.wait_for_element(self.INGREDIENT_BY_NAME(name))

    @allure.step("Получаем счётчик ингредиента по имени")
    def get_counter_for_ingredient(self, name):
        try:
            container = self.get_ingredient_by_name(name)
            counter = container.find_element(*self.COUNTER)
            return int(counter.text)
        except:
            return 0

    @allure.step("Добавляем ингредиент по имени в заказ (через JS drag and drop)")
    def add_ingredient_by_name(self, name):
        ingredient = self.get_ingredient_by_name(name)
        drop_target = self.wait_for_element(self.DROP_TARGET)
        self.drag_and_drop_js(ingredient, drop_target)
