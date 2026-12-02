import requests
key = open("key.txt", encoding="utf-8").read().strip()
msgs = []

while True:
    q = input("你：")
    if q == "exit":
        break
    msgs.append({"role": "user", "content": q})
    print(msgs)
    r = requests.post("https://api.deepseek.com/chat/completions",
        headers={"Authorization": "Bearer " + key},
        json={"model": "deepseek-chat", "messages": msgs})
    a = r.json()["choices"][0]["message"]["content"]
    print("AI：" + a)
    # 这里空着一行，你补上。我应该补什么东西啊？你能不能说清楚啊，是写代码还是写什么结论，能不能清楚一点，你说话很专业，但是能不能让人明白要干什么
    # 你：我叫阿臻，记住
    # AI：好的，阿臻，我记住你的名字了。有什么我可以帮你的吗？😊
    # 你：我叫什么
    # AI：你叫阿臻。我已经记住啦！有什么需要帮忙的吗？😊
    msgs.append({"role": "assistant", "content": a})
    if len(msgs) > 6:
        # 方括号里的 2: 意思是「从第 2 条往后全要」，前两条就不要了
        msgs = msgs[2:]
