def arithmetic_mean(values: list[float]) -> float:
    """Возвращает среднее арифметическое непустого списка."""
    if not values:
        raise ValueError("Список не должен быть пустым")
    total = 0
    for value in values:
        total += value
    return total / len(values)

assert arithmetic_mean([2, 4, 6]) == 4
assert arithmetic_mean([10]) == 10
assert arithmetic_mean([1, 2, 3, 4]) == 2.5

def normalize_name(name: str) -> str:
    """Удаляет лишние пробелы и нормализует регистр имени."""
    if not name.strip():
        return ""
    parts = name.split()
    normalized = []
    for part in parts:
        normalized.append(part.capitalize())
    return " ".join(normalized)

assert normalize_name("   иВАН    пеТРОВ   ") == "Иван Петров"
assert normalize_name("АННА") == "Анна"
assert normalize_name("   ") == ""

print("Среднее:", arithmetic_mean([2, 4, 6]))
print("Имя:", normalize_name("   иВАН    пеТРОВ   "))
print("Все проверки assert пройдены")


def build_report(
    student: str,
    results: list[int],
    *,
    precision: int = 2,
    prefix: str = "Результат",
) -> str:
    """Формирует строковый отчет о результатах студента."""
    if not results:
        raise ValueError("Список результатов пуст")
    if precision < 0:
        raise ValueError("Точность не может быть отрицательной")
    name = normalize_name(student)
    average = arithmetic_mean(results)
    return f"{prefix}: {name} - средний балл {average:.{precision}f}"

assert build_report("иван", [80, 90]) == "Результат: Иван - средний балл 85.00"
assert build_report("АННА", [95, 85], precision=1) == "Результат: Анна - средний балл 90.0"
assert build_report("петр", [100], prefix="Итог") == "Итог: Петр - средний балл 100.00"


def collect_tags(*tags: str, lowercase: bool = True) -> tuple[str, ...]:
    """Возвращает очищенные теги без пустых значений и повторов."""
    result = []
    for tag in tags:
        cleaned = tag.strip()
        if lowercase:
            cleaned = cleaned.lower()
        if cleaned and cleaned not in result:
            result.append(cleaned)
    return tuple(result)

assert collect_tags("Python", "SQL", "Python") == ("python", "sql")
assert collect_tags("  AI  ", "", "Data ") == ("ai", "data")
assert collect_tags("Python", "python", lowercase=False) == ("Python", "python")

# Демонстрация распаковки
tags_list = [" Python ", "SQL", "python"]
print("Распаковка списка:", collect_tags(*tags_list))
settings = {
    "precision": 1,
    "prefix": "Итог"
}
print("Распаковка словаря:", build_report("иван", [80, 90], **settings))
print("Все проверки assert пройдены")

# Исследование LEGB
course = "Основы программирования"
def outer():
    topic = "Функции"
    def inner():
        nonlocal topic
        topic = "LEGB"
        message = f"{course}: {topic}"
        print(message)
        print("Длина темы:", len(topic))
    inner()
    print("Тема после inner:", topic)
outer()
print("Курс:", course)
# Ошибка изменяемого значения по умолчанию
# def add_result(value, results=[]):
#     results.append(value)
#     return results
# print("Первый вызов:", add_result(10))
# print("Второй вызов:", add_result(20))
# print("Третий вызов:", add_result(30))
# Исправленная функция
def add_result(value, results=None):
    if results is None:
        results = []
    results.append(value)
    return results
print("Первый вызов:", add_result(10))
print("Второй вызов:", add_result(20))
print("Третий вызов:", add_result(30))
assert add_result(10) == [10]
assert add_result(20) == [20]
assert add_result(30, [5]) == [5, 30]

# Практическое расширение
def apply_to_results(operation, values):
    result = []
    for value in values:
        result.append(operation(value))
    return result
def double(value):
    return value * 2
scores = [60, 75, 90]
print("Именованная функция:", apply_to_results(double, scores))
print("Lambda:", apply_to_results(lambda x: x + 5, scores))
assert apply_to_results(double, [1, 2, 3]) == [2, 4, 6]
assert apply_to_results(lambda x: x + 5, [10, 20]) == [15, 25]

# Фабрика
def make_threshold_checker(threshold):
    def check(score):
        return score >= threshold
    return check
check_60 = make_threshold_checker(60)
check_90 = make_threshold_checker(90)
print("Порог 60, результат 75:", check_60(75))
print("Порог 90, результат 75:", check_90(75))
print("Порог 90, результат 95:", check_90(95))
assert check_60(75) is True
assert check_90(75) is False
assert check_90(95) is True
