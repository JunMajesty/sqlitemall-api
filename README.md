# sqlitemall-api

基于真实开源项目 [`gordthompson/fastapi-tutorial-mssql`](https://github.com/gordthompson/fastapi-tutorial-mssql) 的 fork 改造，用于展示后端工程能力：读懂源码、定位问题、做可验证的改进、编写集成测试、生成文档与压测数据。

- 上游作者：Gord Thompson
- 上游许可证：MIT（见 `LICENSE`）
- 本仓库保留上游 MIT 许可与版权声明
- 上游的架构与接口形态归功于原作者

## 真实改造点

上游用 mssql+pyodbc，需要外部 SQL Server 和 ODBC 驱动，本地无法零配置复现；原教程的 sync 路径对分页没有服务器端限制。

具体改动：改用 SQLite + aiosqlite 使项目本地可运行，加入 created_date 索引、服务端分页和总数端点；原 User/Item 外键设计归功于原作者，本 fork 聚焦 Item 资源的可复现改造。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
