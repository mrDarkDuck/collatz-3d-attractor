import multiprocessing as mp
import os
import sys
import time
from math import ceil, log2


def _v2(x: int) -> int:
    """2-адическая валюация: показатель максимальной степени двойки, делящей x."""
    return (x & -x).bit_length() - 1


def compressed_step(x: int) -> int:
    """Один сжатый шаг: (3x + 1) / 2^v до следующего нечётного числа."""
    m = 3 * x + 1
    return m >> _v2(m)


def compute_survivor_residues(depth: int) -> tuple[int, list[int]]:
    """Точные вычеты, НЕ гарантирующие падения ниже старта за `depth` сжатых шагов.

    Расписание первых `depth` сжатых шагов полностью определяется младшими
    K = ceil(depth*log2(3)) + 1 битами числа (теневая траектория, Addendum VIII §7):
    пока накопленное число делений S < K, очередная валюация зависит только от
    младших K бит. Для члена класса с огромным "балластом" (hi = 2^300) падение
    ниже старта на шаге t равносильно 3^t < 2^{S_t}. Поэтому каждый класс вычета
    mod 2^K либо гарантированно падает за depth шагов (в режиме поиска рекордов
    его можно пропустить), либо нет — что и проверяется моделированием.

    v4.1: заменяет прежний жёсткий фильтр mod 384 (вычеты 191, 255, 383), который
    пропускал 27, 31, 47, 63, 127 и других рекордсменов остановочного времени.
    Для depth=7: K=13, выживших 452 из 4096 нечётных классов (~5.5% всех чисел).
    """
    K = ceil(depth * log2(3)) + 1
    high = 1 << (K + 300)
    survivors = []
    for r in range(1, 1 << K, 2):
        n = r + high
        curr = n
        dropped = False
        for _ in range(depth):
            curr = compressed_step(curr)
            if curr < n:
                dropped = True
                break
        if not dropped:
            survivors.append(r)
    return K, survivors


def _scan_chunk(args: tuple) -> dict:
    """Обрабатывает один блок [chunk_start, chunk_end] на одном ядре CPU.

    Просматриваются только числа из "выживших" классов вычетов mod 2^K. Числа меньшие
    2^K (первый блок) проверяются НАПРЯМУЮ все подряд: оценка "достаточно большого
    представителя класса" на них не распространяется. Для depth=7 это гарантирует
    полноту: у всех 3644 "классов-дроперов" порог падения (2^{S_t} - 3^t)·n > c_t
    не превосходит 319/13 ≈ 24.5, то есть любой их член с n >= 25 падает ниже старта
    не позднее 7-го сжатого шага.
    ВАЖНО (v4.1, честная терминология): early_stop=True останавливает спуск при
    curr < n — это проверка падения ниже стартового уровня, а НЕ полная
    проверка до 1. Полный спуск (early_stop=False) ведёт счёт до терминала.
    """
    chunk_start, chunk_end, early_stop, K, survivors = args

    block = (chunk_start >> K) << K
    span = chunk_end - chunk_start + 1

    checked = 0
    max_steps = 0
    max_steps_n = 0
    max_gain = 0.0
    max_gain_n = 0
    max_peak = 0

    while block <= chunk_end:
        # первый блок [0, 2^K): сплошная проверка всех нечётных, без решета
        residues = range(1, 1 << K, 2) if block == 0 else survivors
        for r in residues:
            n = block + r
            if n < chunk_start or n > chunk_end:
                continue
            checked += 1
            curr = n
            peak = n
            steps = 0
            while curr > 1:
                curr = compressed_step(curr)
                steps += 1
                if curr > peak:
                    peak = curr
                if early_stop and curr < n:
                    break

            if steps > max_steps:
                max_steps = steps
                max_steps_n = n

            gain = peak / n
            if gain > max_gain:
                max_gain = gain
                max_gain_n = n
                max_peak = peak
        block += 1 << K

    return {
        "span": span,
        "checked": checked,
        "max_steps": max_steps,
        "max_steps_n": max_steps_n,
        "max_gain": max_gain,
        "max_gain_n": max_gain_n,
        "max_peak": max_peak,
    }


def parallel_sieve_scan(
    start_n: int,
    end_n: int,
    early_stop: bool = True,
    depth: int = 7,
    chunk_size: int = 50_000_000,
    workers: int | None = None,
) -> dict:
    """Многопроцессорный скан диапазона [start_n, end_n] с точным решетом.

    Тестируются только числа, НЕ гарантирующие падения за `depth` сжатых шагов,
    поэтому ни одно число с остановочным временем > depth не пропущено.
    Пропущенные числа гарантированно падают ниже старта за <= depth шагов.
    """
    t0 = time.time()
    workers = workers or os.cpu_count() or 4

    K, survivors = compute_survivor_residues(depth)

    tasks = []
    curr = start_n
    while curr <= end_n:
        nxt = min(curr + chunk_size - 1, end_n)
        tasks.append((curr, nxt, early_stop, K, survivors))
        curr = nxt + 1

    total_tasks = len(tasks)
    total_span = max(1, end_n - start_n + 1)
    processed_span = 0
    total_checked = 0
    best_steps = 0
    best_steps_n = 0
    best_gain = 0.0
    best_gain_n = 0
    best_peak = 0

    with mp.Pool(processes=workers) as pool:
        for idx, res in enumerate(pool.imap_unordered(_scan_chunk, tasks), 1):
            processed_span += res["span"]
            total_checked += res["checked"]

            if res["max_steps"] > best_steps:
                best_steps = res["max_steps"]
                best_steps_n = res["max_steps_n"]
            if res["max_gain"] > best_gain:
                best_gain = res["max_gain"]
                best_gain_n = res["max_gain_n"]
                best_peak = res["max_peak"]

            # Живой прогресс-бар: честная скорость — по ПРОВЕРЕННЫМ числам
            elapsed = time.time() - t0
            pct = (idx / total_tasks) * 100
            tested_m = (total_checked / 1_000_000) / max(0.001, elapsed)

            bar_len = 25
            filled = int(bar_len * idx // total_tasks)
            bar = "█" * filled + "░" * (bar_len - filled)

            sys.stdout.write(
                f"\r[{bar}] {pct:5.1f}% | проверено {total_checked:,} из {total_span:,} | "
                f"Прошло: {elapsed:5.1f}с | {tested_m:6.1f} млн ПРОВЕРЕННЫХ/с"
            )
            sys.stdout.flush()

    print()  # Перенос строки после завершения прогресс-бара
    total_elapsed = round(time.time() - t0, 3)

    mode = (
        "Ранний выход при curr < n (проверка падения ниже старта, НЕ полная проверка до 1)"
        if early_stop
        else "Полный спуск (до 1)"
    )
    return {
        "range": f"[{start_n:,} .. {end_n:,}]",
        "cpu_cores": workers,
        "mode": mode,
        "sieve": (
            f"точное решето: depth={depth}, вычеты mod 2^{K} "
            f"(выживших {len(survivors)} из {1 << (K - 1)} нечётных классов)"
        ),
        "tested": total_checked,
        "skipped_percent": round(100 * (1 - total_checked / total_span), 4),
        "elapsed_sec": total_elapsed,
        "throughput_tested_M_per_sec": round(
            (total_checked / 1_000_000) / max(0.001, total_elapsed), 2
        ),
        "record_steps_n": best_steps_n,
        "max_compressed_steps": best_steps,
        "record_gain_n": best_gain_n,
        "max_gain_ratio": round(best_gain, 2),
        "odd_peak": best_peak,
    }


if __name__ == "__main__":
    print("Вычисление точного решета (depth=7)...")
    K, survivors = compute_survivor_residues(7)
    print(f"  K={K}, выживших классов: {len(survivors)} mod 2^{K}")
    print("  Контроль (v4.1): 27, 31, 47, 63, 127 должны ПОПАДАТЬ в решето ->",
          [((n % (1 << K)) in survivors) for n in (27, 31, 47, 63, 127)])

    print("\nЗапуск скана 1 .. 1 000 000 000 (ранний выход при curr < n, depth=7)...")
    res_1b = parallel_sieve_scan(1, 1_000_000_000, early_stop=True, depth=7)
    print("Результат (1 млрд):", res_1b)

    # Раскомментируй для прогона 10 миллиардов (на 8+ ядрах займёт минуты):
    # print("\nЗапуск скана 1 .. 10 000 000 000...")
    # res_10b = parallel_sieve_scan(1, 10_000_000_000, early_stop=True, depth=7)
    # print("Результат (10 млрд):", res_10b)
