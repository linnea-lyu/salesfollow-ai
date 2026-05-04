# SalesFollow AI

SalesFollow AI 是一个面向企业销售团队的销售拜访纪要与跟进 Agent 系统。

## 当前阶段

阶段 1：FastAPI 项目初始化与基础骨架搭建。

## 技术栈

- Python 3.10
- FastAPI
- Uvicorn
- SQLAlchemy
- MySQL
- JWT
- APScheduler
- pytest

## 本地运行

```bash
conda activate salesfollow-ai
pip install -r requirements.txt
uvicorn app.main:app --reload