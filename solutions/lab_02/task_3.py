import sys

data = [1, 2, 3]
print("После создания:", sys.getrefcount(data))
alias = data
print("После создания alias:", sys.getrefcount(data))
container = [data]
print("После помещения в контейнер:", sys.getrefcount(data))
del alias
print("После del alias:", sys.getrefcount(data))
container.clear()
print("После очистки контейнера:", sys.getrefcount(data))

print("==========================Эксперимент со слабой ссылкой==============")
import weakref


class Record:
    pass


record = Record()
weak_record = weakref.ref(record)

print(weak_record())
del record
print(weak_record())
print("========================ПРАКТИЧЕСКАЯ ЗАДАЧА=================")

reestr = weakref.WeakValueDictionary()
first = Record()
second = Record()
third = Record()

reestr["first"] = first
reestr["second"] = second
reestr["third"] = third
print("После создания реестра:", list(reestr.keys()))
del third
print("После удаления third:", list(reestr.keys()))
del second
print("После удаления second:", list(reestr.keys()))
assert list(reestr.keys()) == ["first"]
print("Первый объект остался в реестре")