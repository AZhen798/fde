count = {"鸡蛋": 2, "牛奶": 1, "面包": 3}
price = {"鸡蛋": 5, "牛奶": 8, "面包": 6}
total = 0
for i in count:
    total += count[i] * price[i]
print(total)
