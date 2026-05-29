# CSGHub 自动化测试项目

这是一个包含两个项目自动化测试的仓库：
- API 自动化测试：针对 [csghub-lite](https://github.com/OpenCSGs/csghub-lite)
- UI 自动化测试：针对 [csgclaw](https://github.com/OpenCSGs/csgclaw)

## 项目结构

```
automated-tests/
├── api-tests/          # csghub-lite API 自动化测试
├── ui-tests/           # csgclaw UI 自动化测试
├── requirements.txt    # Python 依赖
└── README.md
```

## 安装

### API 测试
```bash
cd api-tests
pip install -r ../requirements.txt
```

### UI 测试
```bash
cd ui-tests
pip install -r ../requirements.txt
playwright install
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

## 技术栈

- API 测试：pytest + requests
- UI 测试：pytest + playwright
