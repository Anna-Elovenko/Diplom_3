from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.timeout = timeout

        
    def open_url(self, url: str):
        self.driver.get(url)
    
    def wait_for_element(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            raise AssertionError(f"Элемент {locator} не найден на странице")
        
    def wait_for_element_to_be_clickable(self, locator, timeout=None):
        try:
            return WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            raise AssertionError(f"Элемент {locator} не кликабелен")

    def click(self, locator, timeout=None):
        element = self.wait_for_element_to_be_clickable(locator, timeout)
        browser_name = self.driver.capabilities.get("browserName", "").lower()

        if browser_name == "firefox":
            self.driver.execute_script("arguments[0].click();", element)
        else:
            element.click()

    def get_text(self, locator, timeout=None):
        element = self.wait_for_element(locator, timeout)
        return element.text

    def is_visible(self, locator, timeout=None):
        try:
            element = WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return element.is_displayed()
        except TimeoutException:
            return False
    
    def is_on_page(self, path_fragment: str, timeout=5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: path_fragment in d.current_url
            )
            return True
        except:
            return False
        
    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        
    def hover(self, locator):
        element = self.wait_for_element(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        
    def wait_for_invisibility(self, locator, timeout=None):
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.invisibility_of_element_located(locator)
            )
        except TimeoutException:
            raise AssertionError(f"Элемент {locator} не исчез со страницы")

    def wait_for_url_contains(self, substring, timeout=None):
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.url_contains(substring)
            )
        except TimeoutException:
            raise AssertionError(f"URL не содержит {substring}")
        
        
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
        
    def wait_for_elements(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(locator)
            )
        except TimeoutException:
            raise AssertionError(f"Элементы {locator} не найдены на странице")

    def set_local_storage_item(self, key, value):
        self.driver.execute_script(f"window.localStorage.setItem('{key}', '{value}');")

    def refresh_page(self):
        self.driver.refresh()

    def get_current_url(self):
        return self.driver.current_url
    
    def wait_until(self, condition_function, timeout=10, message="Условие не выполнено"):
        try:
            WebDriverWait(self.driver, timeout).until(condition_function, message=message)
        except TimeoutException:
            raise AssertionError(message)
