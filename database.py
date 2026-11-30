"""数据库层：负责创建 SQLite 连接和初始化表结构。"""
import sqlite3

DB_FILE = "expenses.db"


def get_connection():
    """返回一个 SQLite 连接，查询结果可按列名访问。"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """建表（如果表不存在）。"""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            type     TEXT    NOT NULL,   -- income 收入 / expense 支出
            category TEXT    NOT NULL,   -- 类别：餐饮、交通、工资等
            amount   REAL    NOT NULL,   -- 金额
            date     TEXT    NOT NULL,   -- 日期，格式 YYYY-MM-DD
            note     TEXT                 -- 备注
        )
        """
    )
    conn.commit()
    conn.close()
