# 上传到 GitHub 仓库

## 步骤 1: 创建 GitHub 仓库

1. 访问 https://github.com/new
2. 填写仓库名称（例如：`csghub-automated-tests`）
3. 选择 Public 或 Private
4. 不要初始化 README、.gitignore 或 LICENSE（我们已经有了）
5. 点击 "Create repository"

## 步骤 2: 初始化 Git 仓库

```bash
cd /Users/bytedance/Desktop/trae/automated-tests

# 初始化 Git
git init

# 添加所有文件
git add .

# 创建首次提交
git commit -m "Initial commit: Add API and UI automated tests"

# 添加远程仓库（替换为你的仓库 URL）
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# 推送到 main 分支
git branch -M main
git push -u origin main
```

## 步骤 3: 后续更新

```bash
# 添加修改的文件
git add .

# 提交修改
git commit -m "Your commit message"

# 推送到 GitHub
git push
```

## 替换说明

请将以下内容替换为你的实际信息：
- `YOUR_USERNAME`: 你的 GitHub 用户名
- `YOUR_REPO_NAME`: 你创建的仓库名称

## 使用 SSH（可选）

如果你使用 SSH 而不是 HTTPS：

```bash
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
```
