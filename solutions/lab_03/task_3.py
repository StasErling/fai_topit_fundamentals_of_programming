submissions = [
    ("anna", "lab_01", 5),
    ("boris", "lab_01", 4),
    ("anna", "lab_02", 5),
    ("daria", "lab_01", 3),
    ("boris", "lab_02", 5),
    ("anna", "lab_01", 4),
]   
students = set()
laboratories = set()
attempts = {}
for student, lab, score in submissions:
    students.add(student)
    laboratories.add(lab)
    if student not in attempts:
        attempts[student] = []
    attempts[student].append((lab, score))

print("Студенты:", students)
print("Лабораторные:", laboratories)
print("Попытки:", attempts)

best_results = {}
attempt_counts = {}
for student, lab, score in submissions:
    key = (student, lab)
    if key not in best_results or score > best_results[key]:
        best_results[key] = score
    attempt_counts[key] = attempt_counts.get(key, 0) + 1

print("Лучшие результаты:", best_results)
print("Количество попыток:", attempt_counts)

lab_01_students = set()
lab_02_students = set()
for student, lab, score in submissions:
    if lab == "lab_01":
        lab_01_students.add(student)
    elif lab == "lab_02":
        lab_02_students.add(student)
both_labs = lab_01_students & lab_02_students
print("Студенты, сдававшие обе работы:", both_labs)

# Добавление новой записи
new_submission = ("daria", "lab_02", 4)
submissions.append(new_submission)
student, lab, score = new_submission
key = (student, lab)

students.add(student)
laboratories.add(lab)
if lab == "lab_01":
    lab_01_students.add(student)
elif lab == "lab_02":
    lab_02_students.add(student)

if student not in attempts:
    attempts[student] = []
attempts[student].append((lab, score))

if key not in best_results or score > best_results[key]:
    best_results[key] = score

attempt_counts[key] = attempt_counts.get(key, 0) + 1

both_labs = lab_01_students & lab_02_students
print("Попытки Дарьи:", attempts["daria"])
print("Лучший результат:", best_results[key])
print("Количество попыток:", attempt_counts[key])
print("Студенты, сдававшие обе работы:", both_labs)

# Практическое расширение
while True:
    query = input("Введите команду (exit для выхода): ")
    parts = query.split()
    if not parts:
        continue
    command = parts[0]
    if command == "exit" and len(parts) == 1:
        break
    elif command == "student" and len(parts) == 2:
        student = parts[1]
        if student in attempts:
            print("Попытки студента:", attempts[student])
        else:
            print("Студент не найден")
    elif command == "best" and len(parts) == 3:
        key = (parts[1], parts[2])
        if key in best_results:
            print("Лучший результат:", best_results[key])
        else:
            print("Результат не найден")
    elif command == "attempts" and len(parts) == 3:
        key = (parts[1], parts[2])
        if key in attempt_counts:
            print("Количество попыток:", attempt_counts[key])
        else:
            print("Попытки не найдены")
    elif command == "completed" and len(parts) == 2:
        lab = parts[1]
        completed_students = set()
        for student, submitted_lab, score in submissions:
            if submitted_lab == lab:
                completed_students.add(student)
        if completed_students:
            print("Студенты:", completed_students)
        else:
            print("Сдачи этой лабораторной не найдены")
    else:
        print("Неизвестная команда или неверное количество аргументов")