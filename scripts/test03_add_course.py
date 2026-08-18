import requests

from api.course import CourseAPI
from api.login import LoginAPI
from tools import *
import pytest
from config import *


class TestCourseAPI:
    # 前置操作
    def setup_method(self):
        # 1. 实例化接口对象
        self.login_api = LoginAPI()
        self.course_api = CourseAPI()

        # 1. 获取验证码
        self.response = self.login_api.get_captcha()
        assert_common(self.response)

        # 2. 登录拿 token
        login_data = {
            "username": "admin",
            "password": "HM_2023_test",
            "code": "2",
            "uuid": self.response.json().get("uuid")
        }
        res = self.login_api.login(login_data=login_data)
        self.token = res.json().get("token")

    # 新增课程参数化
    @pytest.mark.parametrize("name,subject,price,applicablePerson,info,status,code2,msg",
                             read_json(f"{project_path}/data/course.json"))
    def test_add_course(self, name, subject, price, applicablePerson, info, status, code2, msg):
        course_data = {
            "name": name,
            "subject": subject,
            "price": price,
            "applicablePerson": applicablePerson,
            "info": info
        }
        response = self.course_api.add_course(add_course_data=course_data, token=self.token)

        print(response.json())
        assert_common(response, status, code2, msg)






