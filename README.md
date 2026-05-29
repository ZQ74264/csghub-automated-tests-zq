# CSGHub 自动化测试项目

包含 API 和 UI 自动化测试框架。

## 项目结构

```
automated-tests/
├── api-tests/              # csghub-lite API 自动化测试
│   ├── tests/
│   │   ├── test_health.py
│   │   ├── test_models.py
│   │   ├── test_chat.py
│   │   └── test_datasets.py
│   ├── config.py
│   ├── conftest.py
│   └── README.md
├── ui-tests/               # csgclaw UI 自动化测试
│   ├── pages/
│   │   ├── base_page.py
│   │   └── home_page.py
│   ├── tests/
│   │   └── test_home.py
│   ├── config.py
│   ├── conftest.py
│   └── README.md
├── .github/
│   └── workflows/
│       └── tests.yml       # GitHub CI 配置
├── .env.example
├── .gitignore
├── Makefile
├── pytest.ini
└── requirements.txt
```

## 安装依赖

```bash
pip install -r requirements.txt
playwright install
```

## 配置

复制 `.env.example` 为 `.env`，修改配置：

```bash
cp .env.example .env
```

## 运行测试

### API 测试

```bash
cd api-tests
pytest tests/ -v
```

### UI 测试

```bash
cd ui-tests
pytest tests/ -v
```

### 使用 Makefile

```bash
make test-api      # 运行 API 测试
make test-ui       # 运行 UI 测试
make test-all      # 运行所有测试
```

## 技术栈

- API 测试: pytest + requests
- UI 测试: pytest + playwright
