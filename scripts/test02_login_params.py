import requests
from api.login import LoginAPI
from tools import *
import pytest
from config import *



class TestLoginAPI:
    # 前置操作
    def setup_method(self):
        # 实例化登录接口类
        self.login_api=LoginAPI()
        # 获取验证码
        self.response=self.login_api.get_captcha()
        assert_common(self.response)

    # 登录
    @pytest.mark.parametrize("username,password,code,uuid_type,status,code2,msg",read_json(f"{project_path}/data/login.json"))
    def test_login(self,username,password,code,uuid_type,status,code2,msg):
        if uuid_type == "auto":
            # 正常情况：提取上一步返回的正确 uuid
            actual_uuid = self.response.json().get("uuid")
        elif uuid_type == "empty":
            # 用例：唯一标识为空
            actual_uuid = ""
        elif uuid_type == "wrong":
            # 用例：唯一标识错误
            actual_uuid = "wrong_uuid_12345"
        else:
            actual_uuid = uuid_type
        login_data = {
            "username": username,
            "password": password,
            "code": code,
            "uuid": actual_uuid

        }
        response=self.login_api.login(login_data=login_data)
        print(response.json())
        assert_common(response,status,code2,msg)






