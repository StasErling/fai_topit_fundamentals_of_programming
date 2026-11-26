sc = int(input())
work = input()
skips = int(input())
# Часть 1
if sc > 100 or sc < 0:
    print("Значение результата некорректно")
    raise SystemExit
elif skips > 5 or skips < 0: 
    print("Значение количества пропусков некорректно")
    raise SystemExit
# Часть 2
else:
    if sc >= 90:
        level = 'отличный'
    elif sc >= 75:
        level = 'хороший'
    elif sc >= 60:
        level = 'удовлетворительный'
    else:
        level = 'недостаточный'
    if skips > 3:
        if level == 'отличный':
            level = 'хороший'
        elif level == 'хороший':
            level = 'удовлетворительный'
        elif level == 'удовлетворительный':
            level = 'недостаточный'
    print(level)
    # Часть 3
    match work:
        case "exam":
            description = "экзаменационная работа"
        case "project":
            description = "проектная работа"
        case "practice":
            description = "практическая работа"
        case _:
            description = "неизвестный тип работы"
    print(description)

# ПРАКТИЧЕСКОЕ РАСШИРЕНИЕ

def determine_level(sc, skips):
    if sc >= 90:
        level = "отличный"
    elif sc >= 75:
        level = "хороший"
    elif sc >= 60:
        level = "удовлетворительный"
    else:
        level = "недостаточный"
    if skips > 3:
        if level == "отличный":
            level = "хороший"
        elif level == "хороший":
            level = "удовлетворительный"
        elif level == "удовлетворительный":
            level = "недостаточный"
    return level

students = [
    (95, "exam", 0),
    (90, "project", 4),
    (76, "practice", 1),
    (80, "exam", 5),
    (60, "practice", 0),
    (74, "project", 4),
    (59, "exam", 2),
    (100, "project", 5),
    (88, "practice", 3),
    (50, "exam", 5),
]
counts = {
    "отличный": 0,
    "хороший": 0,
    "удовлетворительный": 0,
    "недостаточный": 0,
}
results = []
for sc, work, skips in students:
    level = determine_level(sc, skips)
    match work:
        case "exam":
            description = "экзаменационная работа"
        case "project":
            description = "проектная работа"
        case "practice":
            description = "практическая работа"
        case _:
            description = "неизвестный тип работы"
    result = f"{sc} баллов, {description}, {skips} пропусков - {level}"
    results.append(result)
    counts[level] += 1
print("Результаты студентов:")
for result in results:
    print(result)
print("Итоговая сводка:")
for level, count in counts.items():
    print(f"{level}: {count}")
