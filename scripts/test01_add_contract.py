# 导包

import requests
from api.login import LoginAPI
from api.course import CourseAPI
from api.contract import ContractAPI
from config import *
from tools import *
from random import *


# 创建测试类
class TestContractAPI:
    # 这里的 course_id 就是类属性，被整个 TestContractAPI 类及其所有实例共享
    course_id=None
    # 合同文件
    fileName=None
    # 合同id
    contract_id = None

    # 前置处理
    def setup_class(self):
        # 实例化登录接口类
        self.login_api=LoginAPI()
        # 实例化课程管理接口类
        self.course_api = CourseAPI()
        # 实例化合同管理接口
        self.contract_api=ContractAPI()

        # 0.登录成功
        # 获取验证码
        # response=requests.get(f"{base_url}/api/captchaImage",
        #                       headers={"User-Agent": "Mozilla/5.0"})
        response=self.login_api.get_captcha()
        assert_common(response)
        # 登录
        login_data={
            "username":"admin",
            "password":"HM_2023_test",
            "code":"2",
            "uuid":response.json().get("uuid")
        }
        # 把登录成功后的响应存进了self.response.
        # 目的：为了让后面的测试用例（比如 test01_add_course）能够直接使用这个登录返回结果（比如通过 self.response.json().get("token") 拿到 Token）
        self.response=self.login_api.login(login_data)
        print(self.response.json())
        assert_common(self.response)



    # 1.新增课程成功
    def test01_add_course(self):
        add_course_data = {
            "name": "jack641-测试课程751",
            "subject": "6",
            "price": 899,
            "applicablePerson": "2",
            "info": "测试开发提升课"
        }
        response=self.course_api.add_course(add_course_data=add_course_data,
                                             token=self.response.json().get("token"))
        print(response.json())
        assert_common(response)

    # 2.查询课程列表成功
    def test02_query_course_list(self):
        response=self.course_api.query_course_list(token=self.response.json().get("token"),
                                                    query_data={"name":"jack641-测试课程751"})
        print(response.json())
        assert_common(response)
        # 获取课程id
        # 赋值（写操作）：在test02中，写成TestContractAPI.course_id = ...
        # 是直接修改整个类绑定的静态变量。无论后面谁来读取，拿到的都是最新修改的值。
        TestContractAPI.course_id=response.json().get("rows")[0].get("id")
        # print(TestContractAPI.course_id)

    # 3按课程id查询课程
    def test03_query_course(self):
        response=self.course_api.query_course(token=self.response.json().get("token"),
                                             course_id=TestContractAPI.course_id)
        print(response.json())
        assert_common(response)

    # 4按课程id修改课程
    def test04_edit_course(self):
        edit_course_data={
            "id": TestContractAPI.course_id,
            "name": "接口测试001",
            "subject": "6",
            "price": 998,
            "applicablePerson": "2",
            "info": "课程介绍001"
        }
        response=self.course_api.edit_course(token=self.response.json().get("token"),
                                             edit_course_data=edit_course_data)
        print(response.json())
        assert_common(response)

    # 5按课程id删除课程
    def test05_delete_course(self):
        response=self.course_api.delete_course(token=self.response.json().get("token"),
                                               course_id=TestContractAPI.course_id)

        print(response.json())
        assert_common(response)


    # 6.上传合同成功
    def test06_upload_contract(self):
        response=self.contract_api.upload_contract(token=self.response.json().get("token"),
                                                        file_path=f"{project_path}/data/testfile.png")
        print(response.json())
        assert_common(response)
        TestContractAPI.fileName=response.json().get("fileName")

    # 7.新增合同成功
    def test07_add_contract(self):
        add_contract_data = {
            "name": "测试888",
            "phone": "13651141888",
            "contractNo": f"HT10514{randint(100,999)}",
            "subject": "6",
            # 读取（读操作）：在test04中，courseId: TestContractAPI.course_id
            # 就能直接从类身上把刚才赋的值拿出来用。
            "courseId": TestContractAPI.course_id,
            "channel": "0",
            "activityId": 77,
            "fileName": TestContractAPI.fileName
        }
        response=self.contract_api.add_contract(token=self.response.json().get("token"),
                                                add_contract_data=add_contract_data)
        print(response.json())
        assert_common(response)

    # 8.查询合同列表成功(获取合同ID)
    def test08_query_contract_list(self):
        response=self.contract_api.query_contract_list(token=self.response.json().get("token"),
                                                       phone=13651141888)
        print(response.json())
        assert_common(response)
        # 获取刚创建的合同 ID，供后面删除用
        rows = response.json().get("rows")
        if rows:
            TestContractAPI.contract_id = rows[0].get("id")

    # 9.删除合同
    def test09_delete_contract(self):
        response=self.contract_api.delete_contract(token=self.response.json().get("token"),
                                                       contract_id=TestContractAPI.contract_id)
        print(response.text)
        assert response.status_code == 200


