import requests
key = open("key.txt", encoding="utf-8").read().strip()
r = requests.post("https://api.deepseek.com/chat/completions",
    headers={"Authorization": "Bearer " + key},
    json={"model": "deepseek-chat", "messages": [{"role": "user", "content": "你好，一句话介绍你自己"}]})
print(r.json()["choices"][0]["message"]["content"])
