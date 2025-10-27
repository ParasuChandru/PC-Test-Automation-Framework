import httpx

class AuthClient:
    def __init__(self, base_url: str):
        self.client = httpx.Client(base_url=base_url, timeout=10.0)
        self.token = None

    def login(self, email: str, password: str):
        r = self.client.post("/auth/login", json={"email": email, "password": password})
        r.raise_for_status()
        self.token = r.json()["access_token"]
        self.client.headers["Authorization"] = f"Bearer {self.token}"
        return r
