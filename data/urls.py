class Urls:
    BASE_URL = "https://stellarburgers.education-services.ru"

    PATH_LOGIN = "/login"
    PATH_MAIN = "/"
    PATH_REGISTER = "/register"
    PATH_PROFILE = "/account/profile"
    PATH_ORDERS = "/account/order-history"
    PATH_ACCOUNT = "/account"
    PATH_FEED = "/feed"

    LOGIN_URL = f"{BASE_URL}{PATH_LOGIN}"
    MAIN_URL = f"{BASE_URL}{PATH_MAIN}"
    REGISTER_URL = f"{BASE_URL}{PATH_REGISTER}"
    PROFILE_URL = f"{BASE_URL}{PATH_PROFILE}"
    ORDERS_URL = f"{BASE_URL}{PATH_ORDERS}"
