# CSGClaw UI 自动化测试

基于 pytest + playwright 构建的 csgclaw UI 自动化测试框架

## 目录结构

```
ui-tests/
├── tests/
│   ├── __init__.py
│   ├── test_home.py         # 首页测试
│   ├── test_chat.py         # 聊天功能测试
│   ├── test_agents.py       # 智能体测试
│   └── test_settings.py     # 设置页面测试
├── pages/
│   ├── __init__.py
│   ├── base_page.py         # 基础页面对象
│   ├── home_page.py         # 首页页面对象
│   ├── chat_page.py         # 聊天页面对象
│   └── settings_page.py     # 设置页面对象
├── conftest.py              # pytest 配置和 fixtures
├── config.py                # 测试配置
└── README.md
```

## 安装

```bash
pip install -r ../requirements.txt
playwright install
```

## 运行测试

```bash
# 运行所有测试
pytest tests/ -v

# 在 headed 模式下运行（可以看到浏览器）
pytest tests/ -v --headed

# 运行特定测试文件
pytest tests/test_home.py -v

# 生成 HTML 报告
pytest tests/ -v --html=report.html
```
