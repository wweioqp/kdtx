# 封装一个公共断言
import json

from config import project_path


def assert_common(response,status_code=200,code=200,msg="成功"):
    assert response.status_code==status_code
    assert response.json().get("code")==code
    assert msg in response.text


# 封装json文件的读取方法
# 将读到json文件数据由[{},{},{}]→[(),(),()]
def read_json(file_path):
    test_data=[]
    with open(file_path,"r",encoding="utf-8") as f:
        jsonData=json.load(f)
        for data in jsonData:
            test_data.append(tuple(data.values()))
    return test_data

if __name__ == '__main__':
    print(read_json(f"{project_path}/data/login.json"))