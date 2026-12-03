import sqlite3

conn = sqlite3.connect("data/xuesheng.db")   # 建一个数据库文件
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS xuesheng (name TEXT, score INTEGER)")
cur.execute("DELETE FROM xuesheng")
cur.execute("INSERT INTO xuesheng VALUES ('张三', 85)")
cur.execute("INSERT INTO xuesheng VALUES ('李四', 70)")
cur.execute("INSERT INTO xuesheng VALUES ('王五', 95)")

conn.commit()

print(cur.execute("SELECT * FROM xuesheng ORDER BY score ASC").fetchall())

print("建好了")
