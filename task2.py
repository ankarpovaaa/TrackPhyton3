# TODO Напишите функцию find_common_participants
def find_common_participants(group1, group2, separator=","):
    """
    Находит общих участников в двух группах.

    Аргументы:
    group1 -- первая строка с участниками
    group2 -- вторая строка с участниками
    separator -- разделитель (по умолчанию запятая)

    Возвращает:
    Список общих участников, отсортированный в алфавитном порядке
    """
    # Разделяем строки на списки участников
    participants1 = group1.split(separator)
    participants2 = group2.split(separator)

    # Находим пересечение множеств (общие участники)
    common = set(participants1) & set(participants2)

    # Возвращаем отсортированный список
    return sorted(common)
participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# TODO Провеьте работу функции с разделителем отличным от запятой
common_participants = find_common_participants(
    participants_first_group,
    participants_second_group,
    separator="|"
)

print(f"Общие участники: {common_participants}")

# Дополнительная проверка с разделителем по умолчанию (запятая)
test_group1 = "Иванов,Петров,Сидоров"
test_group2 = "Петров,Сидоров,Смирнов"
common_with_comma = find_common_participants(test_group1, test_group2)
print(f"Общие участники (с запятой): {common_with_comma}")
