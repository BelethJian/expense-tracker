# 个人记账本（Expense Tracker）

一个命令行个人记账小项目，用 **Python 面向对象 + SQLite** 实现，仅依赖 Python 标准库，无需安装第三方包。

## 功能

- **记一笔**：记录收入/支出、金额、类别、日期、备注
- **查看记录**：按类型（收入/支出）和类别筛选
- **删除记录**：按 ID 删除
- **月度统计**：按月份汇总收入、支出、结余，并按类别统计支出

## 技术栈

- Python 3（标准库）
- SQLite（`sqlite3` 模块）
- 面向对象设计：`Transaction`（数据模型）+ `Tracker`（业务逻辑）

## 运行方式

```bash
python3 main.py
```

首次运行会自动创建 `expenses.db` 数据库文件。

## 项目结构

```
expense-tracker/
├── main.py       # 命令行交互入口
├── database.py   # 数据库连接与建表
├── expense.py    # Transaction 数据模型
└── tracker.py    # 增删查与统计逻辑
```

## 简历描述（可直接用）

> **个人记账本（Python + SQLite）** ｜ 个人项目
> - 使用 Python 面向对象设计（`Transaction` 数据模型 + `Tracker` 业务类），实现收支记录的增、删、查与月度统计
> - 基于 SQLite 建表存储数据，编写 INSERT / DELETE / SELECT 及 SUM + GROUP BY 汇总查询
> - 实现命令行交互菜单，支持按类型、类别筛选与按月汇总统计

## 可选的后续扩展方向

- 导出 CSV / 图表可视化（matplotlib）
- 增加预算提醒、类别管理
- 用 Flask 做成网页版
