"""数据模型：一笔收支记录。"""


class Transaction:
    """一条记账记录，对应数据库里的一行。"""

    def __init__(self, t_type, category, amount, date, note=""):
        self.t_type = t_type      # "income" 收入 / "expense" 支出
        self.category = category  # 类别，如 餐饮、交通、工资
        self.amount = amount      # 金额（浮点数）
        self.date = date          # 日期，格式 YYYY-MM-DD
        self.note = note          # 备注

    def __repr__(self):
        sign = "+" if self.t_type == "income" else "-"
        return f"[{self.date}] {sign}{self.amount:.2f}  {self.category}  {self.note}"
