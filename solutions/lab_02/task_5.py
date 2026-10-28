import sys

print(":::::::::::Часть 1::::::::::::")
empty_list = []
numbers_list = list(range(10))
numbers_tuple = tuple(range(10))
text = "abcdefghij"
number = 20
print("Пустой список:", sys.getsizeof(empty_list))
print("Список из 10 чисел:", sys.getsizeof(numbers_list))
print("Кортеж из 10 чисел:", sys.getsizeof(numbers_tuple))
print("Строка из 10 символов:", sys.getsizeof(text))
print("Целое число:", sys.getsizeof(number))
print("None:", sys.getsizeof(None))

print(":::::::::::Часть 2::::::::::::")
numbers = []
previous_size = sys.getsizeof(numbers)
print("Длина:", len(numbers), "Размер:", previous_size)
for i in range(100):
    numbers.append(i)
    current_size = sys.getsizeof(numbers)
    if current_size != previous_size:
        print("Длина:", len(numbers), "Размер:", current_size)
        previous_size = current_size

print(":::::::::::Часть 3::::::::::::")
import tracemalloc

print("Для list(range(100_000))")
tracemalloc.start()
numbers = list(range(100_000))
current_list, peak_list = tracemalloc.get_traced_memory()
tracemalloc.stop()
print("Текущая память:", current_list / 1024, "кб")
print("Пиковая память:", peak_list / 1024, "кб")

del numbers

print("Для range(100_000))")
tracemalloc.start()
numbers = range(100_000)
current_range, peak_range = tracemalloc.get_traced_memory()
tracemalloc.stop()

print("Текущая память:", current_range / 1024, "кб")
print("Пиковая память:", peak_range / 1024, "кб")