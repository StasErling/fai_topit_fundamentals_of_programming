import gc

first = []
second = []

first.append(second)
second.append(first)

print("first ссылается на second:", first[0] is second)
print("second ссылается на first:", second[0] is first)
print(gc.isenabled())
print(gc.get_threshold())
print(gc.get_stats())
idfirst = id(first)
idsecond = id(second)
print("id первого списка:", idfirst)
print("id второго списка:", idsecond)
del first
del second
gccollect = gc.collect()
print(gccollect)

print("Эксперимент с отключением gc")
gc.disable()
print("Включен ли авто gc:", gc.isenabled())
for i in range(5):
    a = []
    b = []
    a.append(b)
    b.append(a)
del a, b
collect = gc.collect()
print("Собрано объектов:", collect)
gc.enable()
print("Включен ли авто gc:", gc.isenabled())


print("============= ПРАКТИЧЕСКАЯ ЗАДАЧА ================")
gc.collect()
before = gc.get_stats()[-1]["collected"]
node1 = {"name": "A", "links": []}
node2 = {"name": "B", "links": []}
node3 = {"name": "C", "links": []}
node4 = {"name": "D", "links": []}
node1["links"].append(node2)
node2["links"].append(node3)
node3["links"].append(node1)
print("Связи графа:")

for node in (node1, node2, node3, node4):
    print(node["name"], "->", [n["name"] for n in node["links"]])
del node1, node2, node3
collected = gc.collect()
after = gc.get_stats()[-1]["collected"]

print("Собрано при ручной сборке:", collected)
print("Собрано до создания графа:", before)
print("Собрано после удаления графа:", after)
assert node4["name"] == "D"
assert node4["links"] == []
print("Независимый узел:", node4)
