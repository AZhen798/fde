import sqlite3

conn = sqlite3.connect("data/xuesheng.db")
cur = conn.cursor()

# 建一张「考试记录」表：谁、考了哪科、多少分
cur.execute("CREATE TABLE IF NOT EXISTS kaoshi (name TEXT, kemi TEXT, score INTEGER)")
cur.execute("DELETE FROM kaoshi")

# 造点假数据：张三考了3场，李四2场，王五1场
rows = [
    ("张三", "语文", 80),
    ("张三", "数学", 90),
    ("张三", "英语", 85),
    ("李四", "语文", 70),
    ("李四", "数学", 75),
    ("王五", "语文", 95),
]
cur.executemany("INSERT INTO kaoshi VALUES (?, ?, ?)", rows)
conn.commit()

print("全部记录：")
for r in cur.execute("SELECT * FROM kaoshi").fetchall():
    print(r)

print("\n每人考了几场：")
for r in cur.execute("SELECT name, COUNT(*) FROM kaoshi GROUP BY name").fetchall():
    print(r)

print("\n两张表按姓名拼起来：")
for r in cur.execute("SELECT * FROM xuesheng JOIN kaoshi ON xuesheng.name = kaoshi.name").fetchall():
    print(r)