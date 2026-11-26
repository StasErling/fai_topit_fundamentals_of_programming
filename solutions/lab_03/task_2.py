measurements = [12, 15, 11, 18, 18, 9, 21, 15, 7, 18]
total = 0
minimum = measurements[0]
maximum = measurements[0]
even_count = 0

for number in measurements:
    total += number
    if number < minimum:
        minimum = number
    if number > maximum:
        maximum = number
    if number % 2 == 0:
        even_count += 1 
average = total/len(measurements)

above_average = 0
for number in measurements:
    if number > average:
        above_average += 1

print("Сумма:", total)
print("Минимум:", minimum)
print("Максимум:", maximum)
print("Чётных чисел:", even_count)
print("Среднее арифметическое:", average)
print("Чисел больше среднего:", above_average)

target = int(input("Введите число для поиска: "))
found_index = -1
for i in range(len(measurements)):
    if measurements[i] == target:
        found_index = i
        break
print("Индекс первого вхождения:", found_index)

n = int(input("Введите положительное целое число: "))
is_prime = True
if n <= 1:
    is_prime = False
else:
    div = 2
    while div * div <= n:
        if n % div == 0:
            is_prime = False
            break
        div += 1
if is_prime:
    print(f"Число {n} простое")
else:
    print(f"Число {n} не является простым")

#Практическое расширение
def selection_sort(v):
    result = v.copy()
    for i in range(len(result)-1):
        min_index = i
        for j in range(i+1,len(result)):
            if result[j]<result[min_index]:
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]
    return result
sorted_measurements = selection_sort(measurements)
print("Исходный список:", measurements)
print("Отсортированный список:", sorted_measurements)

def binary_search(v, t):
    l = 0
    r = len(v)-1
    comps = 0
    while l <= r:
        m = (l+r) // 2
        comps += 1
        if v[m] == t:
            return m, comps
        comps += 1
        if v[m] < t:
            l = m+1
        else:
            r = m-1
    return -1, comps
t = int(input("Введите число для бинарного поиска: "))
ind, comps = binary_search(sorted_measurements, t)
print("Индекс найденного элемента:", ind)
print("Количество сравнений:", comps)

def linear_search(v, t):
    comps = 0
    for i in range(len(v)):
        comps += 1
        if v[i] == t:
            return i, comps
    return -1, comps

#сравнение
print("=======Сравнение линейного и бинарного поиска=======")
print(f"{'Размер':<10} {'Сценарий':<15} {'Линейный':<12} {'Бинарный':<12}")
for size in (10, 100, 1000):
    vs = list(range(size))
    for sc, t in (("Последний", size-1),("Отсутствует", size)):
        linear_index, linear_comps = linear_search(vs, t)
        binary_index, binary_comps = binary_search(vs, t)
        print(f"{size:<10} {sc:<15} {linear_comps:<12} {binary_comps:<12}")
