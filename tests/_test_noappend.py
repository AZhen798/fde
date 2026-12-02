import requests
key = open("key.txt", encoding="utf-8").read().strip()
msgs = []

while True:
    q = input("你：")
    if q == "exit":
        break
    msgs.append({"role": "user", "content": q})
    r = requests.post("https://api.deepseek.com/chat/completions",
        headers={"Authorization": "Bearer " + key},
        json={"model": "deepseek-chat", "messages": msgs})
    a = r.json()["choices"][0]["message"]["content"]
    print("AI：" + a)
    # 对照组：故意不把 AI 的回答存回 msgs
