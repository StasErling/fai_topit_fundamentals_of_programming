#эксперимент A 
a = 10
b = a
print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
print(a, b)
print(id(a), id(b))

a += 1

print(a, b)
print(id(a), id(b))
#эксперимент B
first = [10, 20]
second = first
print("BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB")
print(first, second)
print(id(first), id(second))

second.append(30)

print(first, second)
print(id(first), id(second))
#B дополнение программы
print("B дополнение программы")
second = [10,20,30]
print(first == second)
print(first is second)
second.append(40)
print(first) 

#практическая задача
print("===========================ПРАКТИЧЕСКАЯ ЗАДАЧА===========================")
config_1 = {
    "name": "School Project",
    "members": ["Stas", "Vova", "Anya", "Vanya", "Sanya"],
    "settings": [["running", True], ["date", "13.10.2026"], ["user", "admin"]]
}

config_2 = config_1
print("обычное присваивание: ")
print("до изменений:")
print("config_1:", config_1)
print("config_2:", config_2)
print("после изменений:")
config_2["members"].append("Danya")
config_2["settings"][0][1] = False
print("config_1:", config_1)
print("config_2:", config_2)

assert config_1 is config_2
import copy
config_2 = copy.deepcopy(config_1)
print("глубокое копирование: ")
print("до изменений:")
print("Config 1:", config_1)
print("Config 2:", config_2)
print("после изменений:")
config_2["members"].append("Grisha")
config_2["settings"][0][1] = True
print("Config 1:", config_1)
print("Config 2:", config_2)
assert config_1 is not config_2
assert config_1["members"] is not config_2["members"]
assert config_1["settings"] is not config_2["settings"]
assert config_1["settings"][0] is not config_2["settings"][0]
assert "Grisha" not in config_1["members"]
assert config_1["settings"][0][1] == False

print("итог: ")
print("при присваивании обе конфигурации ссылались на один объект")
print("при deepcopy была создана независимая копия первой конфигурации.")