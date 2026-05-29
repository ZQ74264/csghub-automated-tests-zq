#!/bin/bash

echo "=== CSGHub 自动化测试 - Git 初始化脚本"
echo ""

read -p "请输入你的 GitHub 用户名: " GITHUB_USER
read -p "请输入仓库名称: " REPO_NAME

echo ""
echo "正在初始化 Git 仓库..."

git init
git add .
git commit -m "Initial commit: Add API and UI automated tests for CSGHub projects"
git branch -M main

echo ""
echo "仓库已初始化！"
echo ""
echo "请运行以下命令添加远程仓库并推送："
echo ""
echo "git remote add origin https://github.com/${GITHUB_USER}/${REPO_NAME}.git"
echo "git push -u origin main"
echo ""
echo "或者使用 SSH："
echo "git remote add origin git@github.com:${GITHUB_USER}/${REPO_NAME}.git"
echo "git push -u origin main"
