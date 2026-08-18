import requests

class BaseAPI:
    def __init__(self):
        self.headers = {"User-Agent": "Mozilla/5.0"}

    def get(self, url, params=None, headers=None):
        req_headers = {**self.headers, **(headers or {})}
        return requests.get(url, params=params, headers=req_headers)

    def post(self, url, json=None, data=None, files=None, headers=None):
        req_headers = {**self.headers, **(headers or {})}
        return requests.post(url, json=json, data=data, files=files, headers=req_headers)

    def put(self, url, json=None, headers=None):
        req_headers = {**self.headers, **(headers or {})}
        return requests.put(url, json=json, headers=req_headers)

    def delete(self, url, headers=None):
        req_headers = {**self.headers, **(headers or {})}
        return requests.delete(url, headers=req_headers)