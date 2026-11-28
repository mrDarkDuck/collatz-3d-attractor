import time


def scan_collatz_range(
    start_n: int, end_n: int, early_stop: bool = False
) -> dict:
    """Сканирует диапазон [start_n, end_n] по фильтру 12m + 11 (Addendum VIII).

    Если early_stop=True, включает режим сплошной верификации:
    останавливает расчёт сразу при падении curr < n (время остановки tau).
    """
    t0 = time.time()

    # Выравниваем старт на первое число вида 12m + 11 >= start_n
    rem = start_n % 12
    first = start_n + ((11 - rem) % 12)

    checked_count = 0
    max_steps = 0
    max_steps_n = 0
    max_gain = 0.0
    max_gain_n = 0
    max_peak_val = 0

    for n in range(first, end_n + 1, 12):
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
            "Верификация (до curr < n)"
            if early_stop
            else "Полный прогон (до 1)"
        ),
        "total_integers": total_span,
        "tested_12m_11": checked_count,
        "skipped_percent": round(100 * (1 - checked_count / max(1, total_span)), 2),
        "elapsed_sec": elapsed,
        "record_steps_n": max_steps_n,
        "max_compressed_steps": max_steps,
        "record_gain_n": max_gain_n,
        "max_gain_ratio": round(max_gain, 2),
        "odd_peak": max_peak_val,
    }


if __name__ == "__main__":
    # 1. Полный прогон до 1 000 000 с поиском рекордов
    res_1m = scan_collatz_range(1, 1_000_000, early_stop=False)
    print("Скан 1 .. 1 000 000:", res_1m)

    # 2. Сверхбыстрая сплошная верификация 10 000 000 чисел с ранним выходом
    res_10m = scan_collatz_range(1, 10_000_000, early_stop=True)
    print("Верификация 1 .. 10 000 000:", res_10m)

    # 3. Оконный срез в районе 10^15 (квадриллион)
    base = 10**15
    res_quad = scan_collatz_range(base, base + 1_000_000, early_stop=False)
    print("Окно в квадриллионе:", res_quad)
