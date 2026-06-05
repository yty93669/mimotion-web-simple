# mimotion-web-simple

一个极简的 Zepp Life / 小米运动步数提交网页。

页面只需要输入：

- 手机号或邮箱
- Zepp Life 密码
- 目标步数

提交后后端会立即调用 mimotion 的 Zepp 接口逻辑执行一次步数提交。

## 安全说明

这个简单版：

- 不保存账号密码
- 不写数据库
- 不保存登录 token
- 只在当前请求里临时使用账号密码

但如果部署到公网，账号密码仍然会经过你的服务器，所以建议：

- 只给自己使用
- 公网部署必须使用 HTTPS
- 后续最好加一个网站访问密码
- 不要把真实账号、密码、日志提交到 GitHub

## 本地运行

```bash
git clone <你的仓库地址>
cd mimotion-web-simple

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

uvicorn app:app --host 0.0.0.0 --port 8000
```

浏览器打开：

```text
http://127.0.0.1:8000
```

如果是在服务器上运行，打开：

```text
http://服务器IP:8000
```

## Railway 部署

先把这个目录提交到 GitHub 仓库，然后：

1. 打开 https://railway.app/ 或 https://railway.com/
2. 登录 GitHub
3. 点击 `New Project`
4. 选择 `Deploy from GitHub repo`
5. 选择你的 `mimotion-web-simple` 仓库
6. Railway 会自动识别 Python/Nixpacks
7. 部署完成后，进入项目的 `Settings` 或 `Deployments`
8. 点击生成公开域名：`Generate Domain`
9. 打开生成的网址即可使用

本项目已经包含 Railway 配置：

```text
railway.json
runtime.txt
```

启动命令是：

```bash
uvicorn app:app --host 0.0.0.0 --port $PORT
```

Railway 会自动提供 `$PORT` 环境变量，不需要你手动设置。

## 测试

```bash
source .venv/bin/activate
pytest -q
```

当前已验证：

```text
5 passed
```

## 文件结构

```text
mimotion-web-simple/
├── app.py                 # FastAPI 后端，包含表单处理和刷步数调用
├── templates/index.html   # 网页表单
├── util/                  # 从 TonyJiangWJ/mimotion 复制的 Zepp 接口辅助代码
├── tests/                 # 基础测试
├── requirements.txt
├── pyproject.toml
└── README.md
```

## 开源前建议

```bash
rm -rf .venv __pycache__ .pytest_cache
find . -name '__pycache__' -type d -prune -exec rm -rf {} +
```

确认不要提交任何真实账号密码。

## 后续可加功能

- 网站访问密码
- Dockerfile
- HTTPS/Nginx 部署说明
- Telegram/企业微信推送
- 多账号批量提交
- 步数提交结果日志，但必须避免记录密码
