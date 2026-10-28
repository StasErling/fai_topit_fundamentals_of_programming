import sys
import tracemalloc

def memory_measure(name, func_obj):
    tracemalloc.start()
    obj = func_obj()
    size = sys.getsizeof(obj)
    curr, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return {"name" : name, "count" : len(obj), "size" : size, "current" : curr, "peak" : peak}

results = []
results.append(memory_measure("list(range(100_000))", lambda: list(range(100_000))))
results.append(memory_measure("range(100_000)", lambda: range(100_000)))
print("Пиковая память list:", results[0]["peak"], "байт")
print("Пиковая память range:", results[1]["peak"], "байт")
rel = results[1]["peak"] / results[0]["peak"]

for x in results:
    print("название:", x["name"])
    print("количество элементов:", x["count"])
    print("размер внешнего объекта(в байтах):", x["size"])
    print("текущая память(в кб):", x["current"]/1024)
    print("пиковая память(в кб):", x["peak"]/1024)
    print("=========================================")
print("отношение пиковых объемов (меньшее к большему):", rel)