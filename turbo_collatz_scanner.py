import multiprocessing as mp
import os
import sys
import time


# Вычеты по модулю 384 (3 * 2^7), дающие >= 6 единиц в двоичном хвосте (коридоры L >= 5).
# Все остальные 381 из 384 чисел гарантированно сбрасываются за 0..4 шага.
SURVIVING_RESIDUES_384 = (191, 255, 383)


def _scan_chunk(args: tuple) -> dict:
    """Обрабатывает один блок [chunk_start, chunk_end] на одном ядре CPU."""
    chunk_start, chunk_end, early_stop = args

    base = (chunk_start // 384) * 384
    if base < chunk_start:
        base += 384

    checked = 0
    max_steps = 0
    max_steps_n = 0
    max_gain = 0.0
    max_gain_n = 0
    max_peak = 0

    for n in range(chunk_start, min(base, chunk_end + 1)):
        if n % 384 in SURVIVING_RESIDUES_384 and n > 1:
            checked += 1
            curr = n
            peak = n
            steps = 0
            while curr > 1:
                curr = (3 * curr + 1) >> 1
                while not (curr & 1):
                    curr >>= 1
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

    for block in range(base, chunk_end + 1, 384):
        for r in SURVIVING_RESIDUES_384:
            n = block + r
            if n > chunk_end:
                break
            checked += 1
            curr = n
            peak = n
            steps = 0

            while curr > 1:
                curr = (3 * curr + 1) >> 1
                while not (curr & 1):
                    curr >>= 1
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

    return {
        "span": chunk_end - chunk_start + 1,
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
    chunk_size: int = 10_000_000,
    workers: int | None = None,
) -> dict:
    """Многопроцессорный скан диапазона [start_n, end_n] с живым прогресс-баром и таймером."""
    t0 = time.time()
    workers = workers or os.cpu_count() or 4

    tasks = []
    curr = start_n
    while curr <= end_n:
        nxt = min(curr + chunk_size - 1, end_n)
        tasks.append((curr, nxt, early_stop))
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

            # Живой прогресс-бар и обратный таймер ETA
            elapsed = time.time() - t0
            pct = (idx / total_tasks) * 100
            speed_m = (processed_span / 1_000_000) / max(0.001, elapsed)
            eta = (elapsed / idx) * (total_tasks - idx)

            bar_len = 25
            filled = int(bar_len * idx // total_tasks)
            bar = "█" * filled + "░" * (bar_len - filled)

            sys.stdout.write(
                f"\r[{bar}] {pct:5.1f}% | {processed_span / 1e9:5.2f} млрд | "
                f"Прошло: {elapsed:5.1f}с | Осталось: {eta:4.1f}с | {speed_m:6.1f} млн/с"
            )
            sys.stdout.flush()

    print()  # Перенос строки после завершения прогресс-бара
    total_elapsed = round(time.time() - t0, 3)

    return {
        "range": f"[{start_n:,} .. {end_n:,}]",
        "cpu_cores": workers,
        "mode": (
            "Верификация (curr < n)" if early_stop else "Полный спуск (до 1)"
        ),
        "tested_mod384": total_checked,
        "skipped_percent": round(100 * (1 - total_checked / total_span), 4),
        "elapsed_sec": total_elapsed,
        "throughput_M_per_sec": round(
            (total_span / 1_000_000) / max(0.001, total_elapsed), 2
        ),
        "record_steps_n": best_steps_n,
        "max_compressed_steps": best_steps,
        "record_gain_n": best_gain_n,
        "max_gain_ratio": round(best_gain, 2),
        "odd_peak": best_peak,
    }


if __name__ == "__main__":
    print("Запуск скана 1 .. 1 000 000 000...")
    res_1b = parallel_sieve_scan(1, 1_000_000_000, early_stop=True)
    print("Результат (1 млрд):", res_1b)

    # Раскомментируй для прогона 10 миллиардов (на 8+ ядрах займёт ~15-25 секунд):
    print("\nЗапуск скана 1 .. 10 000 000 000...")
    res_10b = parallel_sieve_scan(1, 10_000_000_000, early_stop=True)
    print("Результат (10 млрд):", res_10b)
