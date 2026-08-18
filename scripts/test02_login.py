import requests
from api.login import LoginAPI
from tools import assert_common


class TestLoginAPI:
    # 前置操作
    def setup_method(self):
        # 实例化登录接口类
        self.login_api=LoginAPI()
        # 获取验证码
        self.response=self.login_api.get_captcha()
        assert_common(self.response)

    # 登录成功
    def test_login_success(self):
        login_data = {
            "username": "admin",
            "password": "HM_2023_test",
            "code": "2",
            "uuid": self.response.json().get("uuid")
        }
        response=self.login_api.login(login_data=login_data)
        print(response.json())
        assert_common(response)


    # 用户名为空
    def test_login_username_empty(self):
        login_data = {
            "username": "",
            "password": "HM_2023_test",
            "code": "2",
            "uuid": self.response.json().get("uuid")
        }
        response = self.login_api.login(login_data=login_data)
        print(response.json())
        assert_common(response,200,500,"错误")



    # 用户名不存在
    def test_login_username_not_exist(self):
        login_data = {
            "username": "admin666",
            "password": "HM_2023_test",
            "code": "2",
            "uuid": self.response.json().get("uuid")
        }
        response = self.login_api.login(login_data=login_data)
        print(response.json())
        assert_common(response,200,500,"错误")





