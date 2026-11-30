"""业务逻辑层：记账的核心操作（增、删、查、统计）。"""
from database import get_connection


class Tracker:
    """封装所有对记账数据的操作。"""

    def add(self, t):
        """新增一笔记录。"""
        conn = get_connection()
        conn.execute(
            "INSERT INTO expenses (type, category, amount, date, note) "
            "VALUES (?, ?, ?, ?, ?)",
            (t.t_type, t.category, t.amount, t.date, t.note),
        )
        conn.commit()
        conn.close()

    def delete(self, record_id):
        """按 ID 删除一条记录。"""
        conn = get_connection()
        conn.execute("DELETE FROM expenses WHERE id = ?", (record_id,))
        conn.commit()
        conn.close()

    def list_all(self, t_type=None, category=None):
        """查询记录，可按类型/类别筛选。"""
        sql = "SELECT * FROM expenses"
        conds, args = [], []
        if t_type:
            conds.append("type = ?")
            args.append(t_type)
        if category:
            conds.append("category = ?")
            args.append(category)
        if conds:
            sql += " WHERE " + " AND ".join(conds)
        sql += " ORDER BY date DESC, id DESC"

        conn = get_connection()
        rows = conn.execute(sql, args).fetchall()
        conn.close()
        return rows

    def monthly_stats(self, month):
        """按月份统计：返回该月按类型和类别汇总的结果。month 形如 "2026-11"。"""
        conn = get_connection()
        rows = conn.execute(
            "SELECT type, category, SUM(amount) AS total "
            "FROM expenses WHERE date LIKE ? "
            "GROUP BY type, category",
            (month + "%",),
        ).fetchall()
        conn.close()
        return rows
