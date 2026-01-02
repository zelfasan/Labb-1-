import requests

class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "accept": "application/json"
        })

    def get_token(self):
        url = f"{self.base_url}/api/token"
        response = self.session.post(url, data={})
        response.raise_for_status()
        data = response.json()
        return data.get("token")
    
    def verify_token(self, token: str):
        url = f"{self.base_url}/api/verify"
        headers = {"Authorization": f"Bearer {token}"}
        response = self.session.post(url, headers = headers)
        response.raise_for_status()
        data = response.json()
        return data.get("secret")
    
    def get_flag (self, token:str, secret:str):
        url = f"{self.base_url}/api/flag"
        body = {"secret": secret}
        headers = {"Authorization": f"Bearer {token}"}
        response = self.session.post(url, json = body, headers = headers)
        response.raise_for_status()
        data = response.json()
        return data.get("flag")

client = APIClient("http://10.3.10.104:3000")

token = client.get_token()
secret = client.verify_token(token)
flag = client.get_flag(token, secret)
print(flag)
