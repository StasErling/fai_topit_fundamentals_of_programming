students = {
    "Анна": [78, 91, 84, 88],
    "Борис": [60, 72, 68],
    "Дарья": [95, 93, 97, 90],
    "Илья": [55, 61],
}
def mean(values):
    if not values:
        raise ValueError("Список результатов пуст")
    total = 0
    for value in values:
        total += value
    return total / len(values)

def minimum(values):
    if not values:
        raise ValueError("Список результатов пуст")
    result = values[0]
    for value in values:
        if value < result:
            result = value
    return result

def maximum(values):
    if not values:
        raise ValueError("Список результатов пуст")
    result = values[0]
    for value in values:
        if value > result:
            result = value
    return result
# Проверка
for name, results in students.items():
    print(name)
    print("Средний результат:", mean(results))
    print("Минимальный результат:", minimum(results))
    print("Максимальный результат:", maximum(results))
    print()

def classify(score):
    if score < 0 or score > 100:
        raise ValueError("Результат должен быть от 0 до 100")
    if score >= 90:
        return "отличный"
    elif score >= 75:
        return "хороший"
    elif score >= 60:
        return "удовлетворительный"
    else:
        return "недостаточный"
assert classify(95) == "отличный"
assert classify(80) == "хороший"
assert classify(65) == "удовлетворительный"
assert classify(40) == "недостаточный"

def student_summary(name, results):
    if not results:
        return {
            "name": name,
            "mean": None,
            "minimum": None,
            "maximum": None,
            "category": "нет результатов"
        }
    average = mean(results)
    return {
        "name": name,
        "mean": average,
        "minimum": minimum(results),
        "maximum": maximum(results),
        "category": classify(average)
    }
assert student_summary("Анна", [78, 91, 84, 88])["mean"] == 85.25
assert student_summary("Борис", [60, 72, 68])["category"] == "удовлетворительный"
assert student_summary("Иван", [])["mean"] is None
print("Статистика студентов:")
for name, results in students.items():
    print(student_summary(name, results))

def group_summary(students):
    category_counts = {
        "отличный": 0,
        "хороший": 0,
        "удовлетворительный": 0,
        "недостаточный": 0,
        "нет результатов": 0
    }
    total = 0
    count = 0
    for name, results in students.items():
        summary = student_summary(name, results)
        category = summary["category"]
        category_counts[category] += 1
        for score in results:
            total += score
            count += 1
    if count > 0:
        average = total / count
    else:
        average = None
    return {
        "student_count": len(students),
        "results_count": count,
        "group_mean": average,
        "categories": category_counts
    }
# Проверки
summary = group_summary(students)
print("Статистика группы:", summary)
assert summary["student_count"] == 4
assert summary["results_count"] == 13
assert round(summary["group_mean"], 2) == 79.38
assert group_summary({})["group_mean"] is None
assert group_summary({"Иван": []})["categories"]["нет результатов"] == 1

def find_top_students(students):
    top_students = []
    best_average = None
    for name, results in students.items():
        if not results:
            continue
        average = mean(results)
        if best_average is None or average > best_average:
            best_average = average
            top_students = [name]
        elif average == best_average:
            top_students.append(name)
    return top_students
# Проверки
print("Лидеры группы:", find_top_students(students))
assert find_top_students(students) == ["Дарья"]
assert find_top_students({"Анна": [90], "Борис": [90]}) == ["Анна", "Борис"]
assert find_top_students({}) == []
assert find_top_students({"Иван": [], "Анна": [80]}) == ["Анна"]

def format_report(student_data, group_data):
    lines = ["===== Анализ учебных результатов ====="]
    lines.append("Рейтинг студентов:")
    position = 0
    for student in student_data:
        if student["mean"] is None:
            lines.append(f"{student['name']}: нет результатов")
            continue
        position += 1
        lines.append(
            f"{position}. {student['name']} - "
            f"средний: {student['mean']:.2f}, "
            f"мин: {student['minimum']}, "
            f"макс: {student['maximum']}, "
            f"категория: {student['category']}"
        )
    lines.append("Статистика группы:")
    lines.append(f"Количество студентов: {group_data['student_count']}")
    if group_data["group_mean"] is None:
        lines.append("Средний результат группы: нет данных")
    else:
        lines.append(f"Средний результат группы: {group_data['group_mean']:.2f}")
    for category, count in group_data["categories"].items():
        lines.append(f"{category}: {count}")
    leaders = group_data["leaders"]
    lines.append(f"Лидеры: {', '.join(leaders) if leaders else 'нет'}")
    return "\n".join(lines)
# Формирование итогового отчёта
student_data = [
    student_summary(name, results)
    for name, results in students.items()
]
ranking = sorted(
    student_data,
    key=lambda item: item["mean"] if item["mean"] is not None else -1,
    reverse=True
)
group_data = group_summary(students)
group_data["leaders"] = find_top_students(students)
print(format_report(ranking, group_data))
# Тестовые сценарии
def run_scenario(data):
    individual = [
        student_summary(name, results)
        for name, results in data.items()
    ]
    ranking = sorted(
        individual,
        key=lambda item: item["mean"] if item["mean"] is not None else -1,
        reverse=True
    )
    group = group_summary(data)
    group["leaders"] = find_top_students(data)
    report = format_report(ranking, group)
    return ranking, group, report
# Обычный набор данных
ranking, group, report = run_scenario(students)
assert group["student_count"] == 4
assert ranking[0]["name"] == "Дарья"
assert group["leaders"] == ["Дарья"]
print("Сценарий 1: OK")
# Один студент
ranking, group, report = run_scenario({"Анна": [80, 90]})
assert group["student_count"] == 1
assert group["group_mean"] == 85
assert group["leaders"] == ["Анна"]
print("Сценарий 2: OK")
# Несколько лидеров
ranking, group, report = run_scenario({
    "Анна": [90],
    "Борис": [80, 100],
    "Илья": [70]
})
assert group["leaders"] == ["Анна", "Борис"]
print("Сценарий 3: OK")
# Пустая группа
ranking, group, report = run_scenario({})
assert group["student_count"] == 0
assert group["group_mean"] is None
assert group["leaders"] == []
print("Сценарий 4: OK")
# Студент без результатов
ranking, group, report = run_scenario({
    "Иван": [],
    "Анна": [80]
})
assert group["categories"]["нет результатов"] == 1
assert ranking[-1]["name"] == "Иван"
assert "Иван: нет результатов" in report
print("Сценарий 5: OK")
# Граничные значения категорий
boundaries = {
    "0": [0],
    "59": [59],
    "60": [60],
    "74": [74],
    "75": [75],
    "89": [89],
    "90": [90],
    "100": [100]
}
expected = {
    "0": "недостаточный",
    "59": "недостаточный",
    "60": "удовлетворительный",
    "74": "удовлетворительный",
    "75": "хороший",
    "89": "хороший",
    "90": "отличный",
    "100": "отличный"
}

ranking, group, report = run_scenario(boundaries)
for student in ranking:
    assert student["category"] == expected[student["name"]]
print("Сценарий 6: OK")
