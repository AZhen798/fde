# def xieru(neirong):
#     with open("jilu.txt", "a", encoding="utf-8") as f:
#         f.write(neirong + "\n")

# xieru("阿臻抽出了一个函数")
# xieru("再写一行试试")

hang = "张三,80,90,85"
kuai = hang.split(",")   # 按英文逗号切开
print(kuai)
print(kuai[1])

fenshu = int(kuai[1])
print(fenshu + 10)