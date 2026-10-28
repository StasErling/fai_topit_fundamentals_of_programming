import copy

original = [
    ["Python", 5],
    ["Algorithms", 4],
]

alias = original
shallow = original.copy()
deep = copy.deepcopy(original)

original.append(["Databases", 5])
print("================== изменение 1 ==============")
print("original:")
print(original)
print(id(original))
print(id(original[0]))
print(id(original[0][0]))
print("alias:")
print(alias)
print(id(alias))
print(id(alias[0]))
print(id(alias[0][0]))
print("shallow:")
print(shallow)
print(id(shallow))
print(id(shallow[0]))
print(id(shallow[0][0]))
print("deep:")
print(deep)
print(id(deep))
print(id(deep[0]))
print(id(deep[0][0]))
original[0][1] = 3
print("================== изменение 2 ==============")
print("original:")
print(original)
print(id(original))
print(id(original[0]))
print(id(original[0][0]))
print("alias:")
print(alias)
print(id(alias))
print(id(alias[0]))
print(id(alias[0][0]))
print("shallow:")
print(shallow)
print(id(shallow))
print(id(shallow[0]))
print(id(shallow[0][0]))
print("deep:")
print(deep)
print(id(deep))
print(id(deep[0]))
print(id(deep[0][0]))

print("==============ошибочное создание матрицы=============")
wrong_matrix = [[0] * 3] * 3
wrong_matrix[0][0] = 1
correct_matrix = [[0] * 3 for _ in range(3)]
correct_matrix[0][0] = 1
print(wrong_matrix)
print(correct_matrix)
print("проверка вложенных списков в неправильной матрице")
print(id(wrong_matrix[0]) == id(wrong_matrix[1]))
print(id(wrong_matrix[1]) == id(wrong_matrix[2]))
print("проверка вложенных списков в правильной матрице")
print(id(correct_matrix[0]) == id(correct_matrix[1]))
print(id(correct_matrix[1]) == id(correct_matrix[2]))
print(id(correct_matrix[0]) == id(correct_matrix[2]))
print("В wrong_matrix все три строки являются одним и тем же объектом, поэтому их id() одинаковые и изменение одной строки влияет на остальные")
print("В correct_matrix каждая строка является отдельным объектом со своим id(), поэтому изменения одной строки не влияют на другие")