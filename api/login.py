import requests
from config import *
# 封装登录模块信息
class LoginAPI:
    # 获取验证码
    def get_captcha(self):
        return requests.get(f"{base_url}/api/captchaImage",
                              headers={"User-Agent": "Mozilla/5.0"})

    # 登录
    def login(self,login_data):
        return requests.post(f"{base_url}/api/login",
                               json=login_data,headers={"User-Agent": "Mozilla/5.0"})

    # 携带异常 / 非法Header的登录测试方法
    def login_with_header(self, login_data, headers):
        return self.post(f"{base_url}/api/login", json=login_data, headers=headers)