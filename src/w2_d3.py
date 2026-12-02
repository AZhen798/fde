egg = 13
basket = 0
while egg >= 5:
    egg = egg - 5
    basket += 1
    print(f"第 {basket} 篮装满")
    print(f"还剩 {egg} 个")
print(f"剩 {egg} 个要单独处理")