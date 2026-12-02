# 第一步：读出文件里每一行
with open("chengji.csv", "r", encoding="utf-8") as f:
    hang_list = f.readlines()   # 读所有行，返回列表


fenshu_list = []
# with open("chengji.txt", "a", encoding="utf-8") as f:   # 先开一次
for hang in hang_list[1:]:   # [1:] 表示从第2行开始，跳过"姓名,语文..."
    print(type(hang))
    kuai = hang.strip().split(",")  # strip去掉行尾换行，split切开
    mingzi = kuai[0]
    yuwen = int(kuai[1])
    shuxue = int(kuai[2])
    yingyu = int(kuai[3])
    pingjun = round((yuwen + shuxue + yingyu) / 3, 2)
    # f.write(f"{mingzi}的平均分是{pingjun}\n")   # 循环里只管往里写
    fenshu_list.append((mingzi,pingjun))

paiming_list = sorted(fenshu_list, key = lambda x: x[1], reverse=True)

with open("chengji.txt", "w", encoding="utf-8") as f:
    mingci = 1
    for pai in paiming_list:
        mingzi = pai[0]
        chengji = pai[1]
        f.write(f"第{mingci}名:{mingzi},平均分{chengji}\n")
        mingci += 1

# fenshu_list = [
#     ("张三", 85.0),
#     ("李四", 83.33),
#     ("王五", 91.0),
#     ("赵六", 78.5),
# ]


# print(sorted(fenshu_list, key=lambda x: x[1]))           # 不写 reverse
# print(sorted(fenshu_list, key=lambda x: x[1], reverse=True))  # 加 reverse

