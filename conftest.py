import pytest
import string
import random
from api.clients import UserClient
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions

def random_string(length=8):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    else:
        options = FirefoxOptions()
        options.set_preference("signon.rememberSignons", False)
        options.set_preference("credentials_enable_service", False)
        options.set_preference("browser.formfill.enable", False)
        driver = webdriver.Firefox(options=options)

    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

@pytest.fixture
def user_client():
    client = UserClient()
    client.access_token = None 
    yield client
    if client.access_token:
        try:
            client.delete()
        except Exception as e:
            print(f"Failed to delete user: {e}")

@pytest.fixture
def auth_user(user_client):
    email = f"{random_string()}@example.com"
    password = random_string(12)
    name = f"User_{random_string(5)}"

    user_client.register(email, password, name)
    user_client.login(email, password)

    user_client.access_token = user_client.access_token  

    yield {
    "email": email,
    "password": password,
    "access_token": user_client.access_token,
    "refresh_token": user_client.refresh_token, 
    "name": name,
    }

@pytest.fixture
def create_order(auth_user):
    client = UserClient()
    client.access_token = auth_user["access_token"]

    ingredients = client.get_ingredients()
    ingredient_ids = [ingredient["_id"] for ingredient in ingredients[:3]] 

    def _create():
        order = client.create_order(ingredient_ids)
        return order["order"]["number"]  

    return _create
