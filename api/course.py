import  requests
from config import *
# 封装课程管理接口信息
class CourseAPI:
    # 新增课程
    def add_course(self,add_course_data,token):
        return requests.post(f"{base_url}/api/clues/course",
                             json=add_course_data,
                             headers={"Authorization":token,"User-Agent": "Mozilla/5.0"})

    # 查询课程列表
    def query_course_list(self,token,query_data):
        return requests.get(f"{base_url}/api/clues/course/list",
                            # 查询参数
                            params=query_data,
                            headers={"Authorization":f"Bearer {token}","User-Agent": "Mozilla/5.0"})

    # 查询课程
    def query_course(self,token,course_id):
        return  requests.get(f"{base_url}/api/clues/course/{course_id}",
                             headers={"Authorization":f"Bearer {token}","User-Agent": "Mozilla/5.0"}
                             # params=course_id
                             )

    # 修改课程
    def edit_course(self, token, edit_course_data):
        return requests.put(
            f"{base_url}/api/clues/course",
            json=edit_course_data,  # 让 requests 自动处理 JSON 序列化和请求头
            headers={
                "Authorization":f"Bearer {token}",
                "User-Agent": "Mozilla/5.0"
            }
        )

    # 删除课程
    def delete_course(self,token,course_id):
        return  requests.delete(f"{base_url}/api/clues/course/{course_id}",
                                headers={"Authorization":f"Bearer {token}","User-Agent": "Mozilla/5.0"}
                                # params=course_id
                                )