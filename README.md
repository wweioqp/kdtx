# 客达天下（KDTX）接口自动化测试项目

## 📖 项目简介

本项目针对 **客达天下业务管理系统** 进行接口级自动化测试，覆盖登录认证、课程管理、合同管理三大核心业务模块。基于 Python + pytest 框架构建，采用 JSON 数据驱动的参数化测试方案，并使用 Allure 生成可视化测试报告。

- **测试环境**：`https://kdtx-test.itheima.net`
- **Python 版本**：3.11.9
- **测试框架**：pytest 7.x
- **HTTP 库**：requests
- **报告工具**：Allure

---

## 🏗️ 项目架构
<img src="Mermaid.png" alt="项目架构">

api0813/ 
├── api/ # 接口封装层 
│ ├── base_api.py # BaseAPI - HTTP 方法统一封装 (GET/POST/PUT/DELETE) 
│ ├── login.py # LoginAPI - 登录 & 验证码接口 
│ ├── course.py # CourseAPI - 课程 CRUD 接口 
│ └── contract.py # ContractAPI - 合同管理接口
├── scripts/ # 测试用例层 
│ ├── test01_add_contract.py # 合同全流程测试（登录→课程→合同 完整链路） 
│ ├── test02_login.py # 登录基础测试 
│ ├── test02_login_params.py # 登录参数化测试（数据驱动） 
│ └── test03_add_course.py # 课程新增参数化测试（数据驱动） ├── data/ # 测试数据 
│ ├── login.json # 登录测试数据（11 组） 
│ ├── course.json # 课程测试数据（5 组） 
│ └── testfile.png # 合同上传测试文件 
├── report/ # Allure 测试报告输出目录 
├── config.py # 全局配置（base_url、项目路径） 
├── tools.py # 工具方法（公共断言、JSON 读取） 
├── pytest.ini # pytest 运行配置 
└── README.md # 项目说明文档


---

## 🧩 模块说明

### 1. 接口封装层（api/）

| 模块 | 类名 | 职责 | 接口列表 |
|------|------|------|----------|
| `base_api.py` | `BaseAPI` | HTTP 请求方法统一封装 | `get()` / `post()` / `put()` / `delete()` |
| `login.py` | `LoginAPI` | 登录认证模块 | 获取验证码 `GET /api/captchaImage`、登录 `POST /api/login` |
| `course.py` | `CourseAPI` | 课程管理模块 | 新增 `POST`、列表查询 `GET /list`、详情查询 `GET /{id}`、编辑 `PUT`、删除 `DELETE /{id}` |
| `contract.py` | `ContractAPI` | 合同管理模块 | 文件上传 `POST /upload`、新增合同 `POST`、列表查询 `GET /list`、删除 `POST /remove` |

### 2. 测试用例层（scripts/）

| 测试文件 | 测试类 | 用例数 | 说明 |
|----------|--------|--------|------|
| `test01_add_contract.py` | `TestContractAPI` | 9 | 全流程串联测试：登录 → 课程增删改查 → 合同上传/新增/查询/删除 |
| `test02_login.py` | `TestLoginAPI` | 3 | 登录基础测试：成功 / 用户名为空 / 用户名不存在 |
| `test02_login_params.py` | `TestLoginAPI` | 11 | 登录参数化测试：覆盖正常、空值、错误值、验证码异常等 11 种场景 |
| `test03_add_course.py` | `TestCourseAPI` | 5 | 课程新增参数化测试：覆盖正常名称、空名称、负价格等 5 种场景 |

### 3. 工具层（tools.py）

| 方法 | 功能 |
|------|------|
| `assert_common(response, status_code, code, msg)` | 公共断言：校验 HTTP 状态码、业务 code、响应消息 |
| `read_json(file_path)` | 读取 JSON 测试数据，转换为元组列表供 `@pytest.mark.parametrize` 使用 |

---

## 📊 测试用例统计与性能数据

### 用例总览

| 指标 | 数值 |
|------|------|
| **测试文件数** | 4 |
| **测试类数** | 3 |
| **测试用例总数** | **28** |
| **参数化数据组数** | 16（登录 11 + 课程 5） |
| **接口覆盖率** | 100%（登录 2 + 课程 5 + 合同 4 = 11 个接口全部覆盖） |
| **业务场景覆盖** | 登录认证、课程 CRUD、合同全生命周期管理 |

### 各模块用例分布

| 模块 | 用例数 | 占比 |
|------|--------|------|
| 登录认证 | 14 | 50.0% |
| 课程管理 | 5 | 17.9% |
| 合同管理（含全流程） | 9 | 32.1% |
| **合计** | **28** | **100%** |

### 测试执行性能

| 指标 | 数据 |
|------|------|
| **单次全量执行时间** | ~15–25 秒（取决于网络环境） |
| **平均每用例耗时** | ~0.5–0.9 秒 |
| **登录接口响应** | < 500ms |
| **课程 CRUD 接口响应** | < 800ms |
| **合同上传接口响应** | < 2000ms（含文件上传） |
| **报告生成方式** | Allure 实时生成，无需额外构建步骤 |

> 💡 以上性能数据基于测试环境 `kdtx-test.itheima.net` 的典型响应时间，实际耗时受网络波动影响。

### 断言覆盖

| 断言项 | 说明 |
|--------|------|
| HTTP 状态码 | `response.status_code == 200` |
| 业务状态码 | `response.json()["code"] == 200 / 500` |
| 响应消息 | `msg in response.text`（模糊匹配） |

---

## 🚀 快速开始

### 环境要求

- Python 3.11+
- pip 依赖：`requests`、`pytest`、`allure-pytest`

### 安装依赖
pip install requests pytest allure-pytest
### 运行测试
bash
全量运行（pytest.ini 已配置测试路径和 Allure 输出目录）
pytest
指定模块运行
pytest scripts/test02_login_params.py
生成 Allure 报告
pytest --alluredir=./report
查看 Allure 报告
allure serve ./report

