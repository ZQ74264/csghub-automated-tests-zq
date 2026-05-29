# 📤 上传到 GitHub - 详细步骤指南

## 前置条件

在开始之前，你需要：
1. 一个 GitHub 账号
2. Git 已安装（Mac 通常自带）
3. 如果看到 Xcode 许可证提示，先运行：
   ```bash
   sudo xcodebuild -license accept
   ```

---

## 第一步：在 GitHub 创建新仓库

1. 访问：https://github.com/new
2. **Repository name（仓库名称）**: 输入 `csghub-automated-tests`（或你喜欢的名字）
3. **Description（描述）**: （可选）"API and UI automated tests for CSGHub projects"
4. **Public/Private**: 选择 Public 或 Private
5. **重要**：**不要**勾选以下任何选项：
   - ✗ Add a README file
   - ✗ Add .gitignore
   - ✗ Choose a license
6. 点击 **Create repository** 按钮

---

## 第二步：在本地终端执行命令

打开你的终端，依次复制粘贴以下命令：

```bash
# 1. 进入项目目录
cd /Users/bytedance/Desktop/trae/automated-tests

# 2. 初始化 Git 仓库
git init

# 3. 添加所有文件
git add .

# 4. 创建首次提交
git commit -m "Initial commit: Add API and UI automated tests"

# 5. 设置分支名为 main
git branch -M main

# 6. 添加远程仓库（重要：替换下面的 YOUR_USERNAME 和 YOUR_REPO_NAME）
# 例如：git remote add origin https://github.com/zhangsan/csghub-automated-tests.git
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# 7. 推送到 GitHub
git push -u origin main
```

---

## 第三步：验证推送成功

完成后，刷新你的 GitHub 仓库页面，你应该能看到：
- 所有项目文件
- README.md
- 提交记录

---

## 💡 常见问题

### Q: 如果提示需要认证怎么办？

A: GitHub 现在推荐使用 Personal Access Token。创建方式：
1. 访问 https://github.com/settings/tokens
2. 点击 "Generate new token" → "Generate new token (classic)"
3. 勾选 `repo` 权限
4. 生成并复制 token
5. 推送时用 token 代替密码

### Q: 我想用 SSH 而不是 HTTPS？

A: 替换第 6 步的命令：
```bash
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
```

### Q: 如何后续提交更新？

A:
```bash
git add .
git commit -m "Your update message"
git push
```

---

## ✅ 检查清单

- [ ] 在 GitHub 创建了空仓库
- [ ] 替换了 `YOUR_USERNAME` 和 `YOUR_REPO_NAME`
- [ ] 所有命令执行成功
- [ ] 在 GitHub 看到了你的代码

---

## 📞 需要帮助？

如果遇到问题，可以：
1. 检查命令中的用户名和仓库名是否正确
2. 确认你有仓库的推送权限
3. 查看 GitHub 官方文档：https://docs.github.com
