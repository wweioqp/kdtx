import requests
from config import *
# 封装合同模块信息
class ContractAPI:
    # 合同上传
    def upload_contract(self,token,file_path):
        return requests.post(f"{base_url}/api/common/upload",
                             headers={"Authorization":token,"User-Agent": "Mozilla/5.0"},
                             files={"file":open(file_path,"rb")})

    # 新增合同
    def add_contract(self,token,add_contract_data):
        return requests.post(f"{base_url}/api/contract",
                             headers={"Content-Type":"application/json","Authorization":token,"User-Agent": "Mozilla/5.0"},
                             json=add_contract_data)


    # 查询合同列表
    def query_contract_list(self,token,phone):
        return requests.get(f"{base_url}/api/contract/list",
                            headers={"Authorization":token,"User-Agent": "Mozilla/5.0"},
                            params={"phone":phone})

    # 删除合同
    def delete_contract(self,token,contract_id):
        return requests.post(f"{base_url}/api/contract/remove",
                             headers={"Authorization":token,"User-Agent": "Mozilla/5.0","Content-Type":"application/x-www-form-urlencoded"},
                             data={"id": contract_id})