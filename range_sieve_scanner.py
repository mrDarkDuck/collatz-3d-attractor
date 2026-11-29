import time


def scan_collatz_range(
    start_n: int, end_n: int, early_stop: bool = False, filter_12m11: bool = False
) -> dict:
    """Сканирует диапазон [start_n, end_n].

    v3.2, честная терминология:
    * filter_12m11=True — исследовательский фильтр семейства коридоров подъёма
      12m + 11 (Addendum VIII §6). Это НЕ решето рекордов: класс 12m+11 не содержит
      ни одного рекордсмена остановочного времени ниже 2e6
      (3, 7, 27, 703, 10087, 35655, 270271, 362343, 381727, 626331, 1027431, 1126015).
    * filter_12m11=False (по умолчанию) — перебор всех нечётных чисел.
    * early_stop=True останавливает спуск при curr < n — это проверка падения
      ниже стартового уровня (tau), а НЕ полная проверка до 1.
    """
    t0 = time.time()

    if filter_12m11:
        # Выравниваем старт на первое число вида 12m + 11 >= start_n
        rem = start_n % 12
        first = start_n + ((11 - rem) % 12)
        step = 12
    else:
        first = start_n if start_n % 2 == 1 else start_n + 1
        step = 2

    checked_count = 0
    max_steps = 0
    max_steps_n = 0
    max_gain = 0.0
    max_gain_n = 0
    max_peak_val = 0

    for n in range(first, end_n + 1, step):
        checked_count += 1
        curr = n
        peak = n
        steps = 0

        while curr > 1:
            # Сжатый шаг (3n + 1) / 2^v
            curr = (3 * curr + 1) >> 1
            while not (curr & 1):
                curr >>= 1
            steps += 1

            if curr > peak:
                peak = curr

            # В режиме сплошной проверки выходим сразу при пробитии уровня старта
            if early_stop and curr < n:
                break

        if steps > max_steps:
            max_steps = steps
            max_steps_n = n

        gain = peak / n
        if gain > max_gain:
            max_gain = gain
            max_gain_n = n
            max_peak_val = peak

    elapsed = round(time.time() - t0, 3)
    total_span = max(0, end_n - start_n + 1)

    return {
        "range": f"[{start_n:,} .. {end_n:,}]",
        "mode": (
            "Ранний выход при curr < n (проверка падения ниже старта, НЕ полная проверка до 1)"
            if early_stop
            else "Полный прогон (до 1)"
        ),
        "filter": (
            "12m+11 (коридоры подъёма, НЕ решето рекордов)" if filter_12m11 else "все нечётные"
        ),
        "total_integers": total_span,
        "tested": checked_count,
        "skipped_percent": round(100 * (1 - checked_count / max(1, total_span)), 2),
        "elapsed_sec": elapsed,
        "record_steps_n": max_steps_n,
        "max_compressed_steps": max_steps,
        "record_gain_n": max_gain_n,
        "max_gain_ratio": round(max_gain, 2),
        "odd_peak": max_peak_val,
    }


if __name__ == "__main__":
    # 1. Полный прогон по ВСЕМ нечётным до 1 000 000 с поиском рекордов.
    #    v3.2: раньше по умолчанию сканировался только класс 12m+11, через который
    #    не проходит ни один рекордсмен остановочного времени (3, 7, 27, 703, ...).
    res_1m = scan_collatz_range(1, 1_000_000, early_stop=False)
    print("Скан всех нечётных 1 .. 1 000 000:", res_1m)

    # 2. Исследовательский срез семейства коридоров 12m+11 (Addendum VIII §6).
    res_11 = scan_collatz_range(1, 1_000_000, early_stop=False, filter_12m11=True)
    print("Коридоры 12m+11 (исследование семейства):", res_11)

    # 3. Быстрая проверка падения ниже старта для всех нечётных до 10 000 000
    #    (это НЕ полная верификация до 1).
    res_10m = scan_collatz_range(1, 10_000_000, early_stop=True)
    print("Ранний выход (curr < n), 1 .. 10 000 000:", res_10m)

    # 4. Оконный срез в районе 10^15 (квадриллион)
    base = 10**15
    res_quad = scan_collatz_range(base, base + 1_000_000, early_stop=False)
    print("Окно в квадриллионе:", res_quad)
