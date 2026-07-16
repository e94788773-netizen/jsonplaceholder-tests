import requests
x = requests.get("https://jsonplaceholder.typicode.com/todos")
f = x.json()
t = len(f)
h = f[0]
assert x.status_code == 200, "Ошибка, статус сайта неисправен!!"
if t == 200:
    print("Колличество задач верно!", t)
else:
    assert False, "Ошибка, колличество задач неверно!!"
if h["id"] == 1:
    print("ID первой задачи верно!", h["id"])
else:
    assert False, "Ошибка, ID неверен!"
if h["title"].startswith("delectus"):
    print("Начало названия задания правильное!!", h["title"].startswith)
else:
    assert False, "Начало названия задания не правильное!!"
