# CSGHub Lite API 自动化测试

基于 pytest + requests 构建的 csghub-lite API 自动化测试框架

## 目录结构

```
api-tests/
├── tests/
│   ├── __init__.py
│   ├── test_health.py      # 健康检查测试
│   ├── test_models.py      # 模型相关 API 测试
│   ├── test_chat.py        # 聊天 API 测试
│   └── test_datasets.py    # 数据集 API 测试
├── conftest.py             # pytest 配置和 fixtures
├── config.py               # 测试配置
└── README.md
```

## 运行测试

```bash
# 运行所有测试
pytest tests/ -v

# 运行特定测试文件
pytest tests/test_health.py -v

# 生成 HTML 报告
pytest tests/ -v --html=report.html
```
