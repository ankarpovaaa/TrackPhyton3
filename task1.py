def find_first_index(items, target):
    """
    Находит индекс первого вхождения товара в списке.
    Возвращает индекс или None, если товар не найден.
    """
    for i in range(len(items)):
        if items[i] == target:
            return i
    return None

items_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'банан']

for find_item in ['банан', 'груша', 'персик']:
    index_item = find_first_index(items_list, find_item)  # Вызов функции
    if index_item is not None:
        print(f"Первое вхождение товара '{find_item}' имеет индекс {index_item}.")
    else:
        print(f"Товар '{find_item}' не найден в списке.")