
def find_min_max(arr):
    """
    Знаходить мінімальний та максимальний елементи в масиві,
    використовуючи рекурсивний підхід "розділяй і володарюй".

    Args:
        arr: Вхідний масив чисел.

    Returns:
        Кортеж (мінімум, максимум) або (None, None) для пустого масиву.
    """
    # Перевірка, чи масив не пустий
    if not arr:
        return None, None
    
    return find_min_max_recursive(arr, 0, len(arr) - 1)


def find_min_max_recursive(arr, low, high):
    """
    Допоміжна рекурсивна функція.

    Args:
        arr: Вхідний масив.
        low: Початковий індекс підмасиву.
        high: Кінцевий індекс підмасиву.

    Returns:
        Кортеж (мінімум, максимум) для поточного підмасиву.
    """
    # --- Базові випадки ---

    # 1. Якщо в масиві лише один елемент
    if low == high:
        return arr[low], arr[low]

    # 2. Якщо в масиві два елементи
    if high == low + 1:
        if arr[low] > arr[high]:
            return arr[high], arr[low]  # Повертаємо (min, max)
        else:
            return arr[low], arr[high]  # Повертаємо (min, max)

    # --- Крок рекурсії (Розділяй і володарюй) ---

    # 1. Розділяємо масив на дві половини
    mid = (low + high) // 2

    # 2. Рекурсивно знаходимо min/max для лівої частини
    min_left, max_left = find_min_max_recursive(arr, low, mid)

    # 3. Рекурсивно знаходимо min/max для правої частини
    min_right, max_right = find_min_max_recursive(arr, mid + 1, high)

    # 4. Об'єднуємо результати: порівнюємо мінімуми та максимуми з обох половин
    # Змінні для збереження фінального мінімуму та максимуму
    final_min = min(min_left, min_right)
    final_max = max(max_left, max_right)

    return final_min, final_max


# --- Приклади використання та тести ---

# Приклад 1: Звичайний масив
my_array = [7, 4, 6, 3, 9, 1, -1, -11, 15, 2]
min_val, max_val = find_min_max(my_array)
print(f"Для масиву: {my_array}")
print(f"Мінімальний елемент: {min_val}")
print(f"Максимальний елемент: {max_val}")
print("-" * 20)

# Приклад 2: Масив з двох елементів
my_array_2 = [100, 20]
min_val_2, max_val_2 = find_min_max(my_array_2)
print(f"Для масиву: {my_array_2}")
print(f"Мінімальний елемент: {min_val_2}")
print(f"Максимальний елемент: {max_val_2}")
print("-" * 20)

# Приклад 3: Пустий масив
my_array_3 = []
min_val_3, max_val_3 = find_min_max(my_array_3)
print(f"Для масиву: {my_array_3}")
print(f"Мінімальний елемент: {min_val_3}")
print(f"Максимальний елемент: {max_val_3}")
print("-" * 20)