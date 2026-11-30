# -*- coding: utf-8 -*-
"""
Проект: collatz-3d-attractor (Аддендум: Функция Ляпунова)
Автор: Кирилл Максимов (GitHub: @mrDarkDuck)
Описание: Скрипт измеряет, для каких чисел 0b выход на зелёный каркас 0a лежит
          ниже точки входа. v3.2, честная отчётность: строгое неравенство верно
          для семейства глубины 1 (8m+2), но НАРУШАЕТСЯ примерно у 9.7% чисел 0b
          (глубина >= 2), то есть V(n) = log2(n) — статистический дрейф, а не
          пошаговая функция Ляпунова.
"""

import math

def verify_lyapunov_energy(max_n):
    print(f"{'n (Старт 0b)':<14} | {'V(n) Вход':<10} | {'n (Выход 0a)':<14} | {'V(n) Выход':<10} | {'Линия Ляпунова V(выход) < V(вход)':<15}")
    print("-" * 80)
    
    count_verified = 0
    total_0b = 0
    fails = []
    
    for n in range(2, max_n + 1, 2):
        if n % 4 != 2:
            continue  # Анализируем только получетные числа оси Y (0b)
            
        total_0b += 1
        v_start = math.log2(n)
        
        # Моделируем полный цикл синего витка до падения на каркас 0a
        current = n
        while True:
            current = current // 2  # 0b -> 1
            current = 3 * current + 1  # 1 -> 0a или следующий виток 0b
            if current % 4 == 0:
                # Нашли точку выхода на зеленый каркас, делим на максимальную степень 4
                while current % 4 == 0:
                    current = current // 4
                break
                
        v_end = math.log2(current) if current > 0 else 0.0
        is_strictly_less = v_end < v_start
        
        if is_strictly_less:
            count_verified += 1
        else:
            fails.append((n, current))
            
        # Выводим первые 15 примеров для визуальной проверки
        if total_0b <= 15:
            status = "ВЕРНО (Сжатие)" if is_strictly_less else "СБОЙ"
            print(f"{n:<14d} | {v_start:<10.4f} | {current:<14d} | {v_end:<10.4f} | {status:<15}")
            
    return total_0b, count_verified, fails

if __name__ == "__main__":
    LIMIT = 100000
    print(f"=== ВЕРИФИКАЦИЯ ФУНКЦИИ ЛЯПУНОВА ДЛЯ СИНЕГО ТОРНАДО (v3.2, честно) ===\n")
    total, verified, fails = verify_lyapunov_energy(LIMIT)
    
    print("\n" + "="*50)
    print(f"Всего проверено синих циклов (0b): {total}")
    print(f"Выход ниже входа (V убывает)      : {verified} ({(verified/total)*100:.2f}%)")
    print(f"Выход ВЫШЕ входа (V растёт)       : {total - verified} ({(total - verified)/total*100:.2f}%)")
    if fails:
        print(f"Первые нарушения (n -> выход)     : {fails[:8]}")
        print(f"Классы нарушений mod 64           : {sorted({n % 64 for n, _ in fails})}")
    print("\nВывод (v3.2): строгое неравенство верно для семейства глубины 1 (8m+2),")
    print("но НЕ для всех чисел 0b: макро-шаги глубины >= 2 могут заканчиваться выше входа.")
    print("log2(n) — статистический дрейф, а не пошаговая функция Ляпунова.")
