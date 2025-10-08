import requests

BASE_URL = "https://stellarburgers.nomoreparties.site/api"


class UserClient:
    def __init__(self):
        self.session = requests.Session()
        self.access_token = None
        self.refresh_token = None

    def register(self, email, password, name):
        data = {"email": email, "password": password, "name": name}
        r = self.session.post(f"{BASE_URL}/auth/register", json=data)
        r.raise_for_status()
        result = r.json()
        self.access_token = result["accessToken"]
        self.refresh_token = result["refreshToken"]
        return result

    def login(self, email, password):
        data = {"email": email, "password": password}
        r = self.session.post(f"{BASE_URL}/auth/login", json=data)
        r.raise_for_status()
        result = r.json()
        self.access_token = result["accessToken"]
        self.refresh_token = result["refreshToken"]
        return result

    def delete(self):
        headers = {
            "Authorization": self.access_token
        }
        r = self.session.delete(f"{BASE_URL}/auth/user", headers=headers)
        r.raise_for_status()
        return r.json()

    def get_ingredients(self):
        r = self.session.get(f"{BASE_URL}/ingredients")
        r.raise_for_status()
        return r.json()["data"]

    def create_order(self, ingredient_ids):
        headers = {
            "Authorization": self.access_token
        }
        payload = {"ingredients": ingredient_ids}
        r = self.session.post(f"{BASE_URL}/orders", json=payload, headers=headers)
        r.raise_for_status()
        return r.json()

    def get_user_orders(self):
        headers = {
            "Authorization": self.access_token
        }
        r = self.session.get(f"{BASE_URL}/orders", headers=headers)
        r.raise_for_status()
        return r.json()
