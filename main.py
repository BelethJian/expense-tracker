"""程序入口：命令行交互菜单。"""
from datetime import date

from database import init_db
from expense import Transaction
from tracker import Tracker


def input_transaction():
    """引导用户输入一笔记录。"""
    t_type = input("类型（income 收入 / expense 支出）：").strip()
    category = input("类别（如 餐饮 / 交通 / 工资）：").strip()
    while True:
        try:
            amount = float(input("金额：").strip())
            break
        except ValueError:
            print("金额请输入数字。")
    d = input("日期（YYYY-MM-DD，回车默认为今天）：").strip()
    if not d:
        d = date.today().isoformat()
    note = input("备注（可空）：").strip()
    return Transaction(t_type, category, amount, d, note)


def main():
    init_db()
    tracker = Tracker()

    while True:
        print("\n===== 个人记账本 =====")
        print("1. 记一笔")
        print("2. 查看记录")
        print("3. 删除记录")
        print("4. 月度统计")
        print("5. 退出")
        choice = input("请选择：").strip()

        if choice == "1":
            t = input_transaction()
            tracker.add(t)
            print("已保存 ✅")

        elif choice == "2":
            t_type = input("类型（income / expense，回车看全部）：").strip() or None
            category = input("类别（回车看全部）：").strip() or None
            rows = tracker.list_all(t_type, category)
            if not rows:
                print("暂无记录。")
            for r in rows:
                sign = "+" if r["type"] == "income" else "-"
                print(f"[{r['id']}] {r['date']} {sign}{r['amount']:.2f} "
                      f"{r['category']} {r['note']}")

        elif choice == "3":
            try:
                rid = int(input("要删除的记录 ID：").strip())
            except ValueError:
                print("ID 请输入数字。")
                continue
            tracker.delete(rid)
            print("已删除 ✅")

        elif choice == "4":
            month = input("统计月份（YYYY-MM）：").strip()
            rows = tracker.monthly_stats(month)
            income = sum(r["total"] for r in rows if r["type"] == "income")
            expense = sum(r["total"] for r in rows if r["type"] == "expense")
            print(f"\n{month}  收入 {income:.2f}  支出 {expense:.2f}  "
                  f"结余 {income - expense:.2f}")
            print("支出按类别：")
            for r in rows:
                if r["type"] == "expense":
                    print(f"  {r['category']}: {r['total']:.2f}")

        elif choice == "5":
            print("再见！")
            break

        else:
            print("无效选项，请重新输入。")


if __name__ == "__main__":
    main()
