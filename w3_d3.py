with open("jilu.txt", "w", encoding="utf-8") as f:
    f.write("阿臻今天学了函数\n")

with open("jilu.txt", "a", encoding="utf-8") as f:
    f.write("阿臻今天学习收获很大\n")    

with open("jilu.txt", "w", encoding="utf-8") as f:
    f.write("第二行\n")

with open("jilu.txt", "r", encoding="utf-8") as f:
    neirong = f.read()

print(neirong)    