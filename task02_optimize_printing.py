from typing import List, Dict, Optional
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Оптимізує чергу 3D-друку згідно з пріоритетами та обмеженнями принтера
    використовуючи жадібний алгоритм.

    Args:
        print_jobs: Список завдань на друк
        constraints: Обмеження принтера

    Returns:
        Dict з порядком друку та загальним часом
    """
    
    # 1. Конвертація в dataclass та обмежень
    jobs: List[PrintJob] = [PrintJob(**job) for job in print_jobs]
    printer_constraints = PrinterConstraints(**constraints)
    
    # 2. Сортування:
    # Жадібний підхід: Спершу друкуємо завдання з вищим пріоритетом (1 - найвищий)
    # Для однакових пріоритетів — сортування за ID для детермінованості (як у Тесті 1)
    jobs.sort(key=lambda job: (job.priority, job.id))
    
    total_time: int = 0
    print_order: List[str] = []
    
    # 3. Групування та розрахунок часу
    while jobs:
        current_group: List[PrintJob] = []
        current_volume: float = 0.0
        
        # Вибираємо перший елемент у черзі (найвищий пріоритет) як початок групи
        # і додаємо його, щоб гарантувати, що кожна робота буде розглянута.
        first_job = jobs.pop(0)
        current_group.append(first_job)
        current_volume += first_job.volume
        
        i = 0
        while i < len(jobs) and len(current_group) < printer_constraints.max_items:
            job = jobs[i]
            
            # Перевірка обмежень для додавання наступного завдання
            if current_volume + job.volume <= printer_constraints.max_volume and \
               len(current_group) + 1 <= printer_constraints.max_items:
                
                current_group.append(job)
                current_volume += job.volume
                jobs.pop(i)  # Видаляємо завдання з черги для обробки
                # i не збільшується, оскільки ми видалили елемент, і наступний став на це місце
            else:
                i += 1
                
        # Розрахунок часу друку для поточної групи
        # Час групи = максимальний час друку серед елементів групи
        if current_group:
            group_print_time = max(job.print_time for job in current_group)
            total_time += group_print_time
            
            # Додаємо ID завдань у порядку друку (зберігаємо сортування всередині групи)
            print_order.extend(job.id for job in current_group)
            
    return {
        "print_order": print_order,
        "total_time": total_time
    }

# --------------------------------------------------------------------------------
## Тестування

def test_printing_optimization():
    # Тест 1: Моделі однакового пріоритету
    # (Очікується: M1, M2, M3. Загальний час: max(120, 90, 150) = 150) - Якщо групувати всі 3
    # АЛЕ: Обмеження: max_volume: 300, max_items: 2
    # Група 1: M1(100) + M2(150). Volume: 250. Time: max(120, 90) = 120.
    # Група 2: M3(120). Volume: 120. Time: 150.
    # Загальний час: 120 + 150 = 270.
    # Порядок друку: ['M1', 'M2', 'M3'] - (зберігаємо порядок додавання/сортування)
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: Моделі різних пріоритетів
    # Сортування: M2 (P1), M1 (P2), M3 (P3)
    # Група 1: M2(150) + M1(100). Volume: 250. Time: max(90, 120) = 120.
    # Група 2: M3(120). Volume: 120. Time: 150.
    # Загальний час: 120 + 150 = 270.
    # Порядок друку: ['M2', 'M1', 'M3']
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},  # лабораторна
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},  # дипломна
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}  # особистий проєкт
    ]

    # Тест 3: Перевищення обмежень об'єму (великі моделі)
    # Сортування: M1 (P1), M2 (P1), M3 (P2)
    # Обмеження: max_volume: 300, max_items: 2
    # Група 1 (M1): M1(250). Volume: 250. Time: 180. (M2(200) не поміщається: 250+200 > 300)
    # Група 2 (M2): M2(200). Volume: 200. Time: 150. (M3(180) не поміщається: 200+180 > 300)
    # Група 3 (M3): M3(180). Volume: 180. Time: 120.
    # Загальний час: 180 + 150 + 120 = 450.
    # Порядок друку: ['M1', 'M2', 'M3']
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")

if __name__ == "__main__":
    test_printing_optimization()