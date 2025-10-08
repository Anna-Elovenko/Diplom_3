import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ConstructorPage(BasePage):
    
    # Локаторы
    INGREDIENT = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__') and .//p[text()='Краторная булка N-200i']]")
    DROP_TARGET = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]")
    COUNTER = (By.XPATH, "//p[contains(@class, 'counter__num')]")
    COUNTER_FOR_BUN = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__') and .//p[text()='Краторная булка N-200i']]//p[contains(@class, 'counter__num')]")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    @allure.step("Кликаем на ингредиент")
    def click_ingredient(self):
        self.click(self.INGREDIENT)

    @allure.step("Закрываем модальное окно ингредиента")
    def close_modal(self):
        self.is_visible(self.MODAL)
        self.click(self.MODAL_CLOSE_BUTTON)

    @allure.step("Получаем контейнер ингредиента по имени")
    def get_ingredient_by_name(self, name):
        xpath = f"//a[contains(@class, 'BurgerIngredient_ingredient__') and .//p[text()='{name}']]"
        return self.driver.find_element(By.XPATH, xpath)

    @allure.step("Получаем счётчик ингредиента по имени")
    def get_counter_for_ingredient(self, name):
        try:
            container = self.get_ingredient_by_name(name)
            counter = container.find_element(By.XPATH, ".//p[contains(@class, 'counter__num')]")
            return int(counter.text)
        except:
            return 0

    @allure.step("Добавляем ингредиент по имени в заказ (через JS drag and drop)")
    def add_ingredient_by_name(self, name):
        ingredient = self.get_ingredient_by_name(name)
        drop_target = self.driver.find_element(*self.DROP_TARGET)
        self.drag_and_drop_js(ingredient, drop_target)

    @allure.step("JS drag and drop с корректным событием dataTransfer")
    def drag_and_drop_js(self, source, target):
        js_code = """
        function createEvent(typeOfEvent) {
            var event = document.createEvent("CustomEvent");
            event.initCustomEvent(typeOfEvent, true, true, null);
            event.dataTransfer = {
                data: {},
                setData: function(key, value) {
                    this.data[key] = value;
                },
                getData: function(key) {
                    return this.data[key];
                }
            };
            return event;
        }

        function dispatchEvent(element, event, transferData) {
            if (transferData !== undefined) {
                event.dataTransfer = transferData;
            }
            if (element.dispatchEvent) {
                element.dispatchEvent(event);
            } else if (element.fireEvent) {
                element.fireEvent("on" + event.type, event);
            }
        }

        var source = arguments[0];
        var target = arguments[1];
        var dragStartEvent = createEvent('dragstart');
        dispatchEvent(source, dragStartEvent);
        var dropEvent = createEvent('drop');
        dispatchEvent(target, dropEvent, dragStartEvent.dataTransfer);
        var dragEndEvent = createEvent('dragend');
        dispatchEvent(source, dragEndEvent, dragStartEvent.dataTransfer);
        """
        self.driver.execute_script(js_code, source, target)
