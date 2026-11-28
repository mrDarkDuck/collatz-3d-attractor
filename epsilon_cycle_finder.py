import math


def find_primitive_cycles(
    epsilon: int, max_start: int = 5000, max_steps: int = 2000
) -> list:
    """Находит все примитивные нечётные циклы в обобщённой системе (3n + epsilon) / 2^v

    в положительных числах (n > 0), где НОД(n, |epsilon|) == 1.
    """
    if epsilon % 2 == 0:
        raise ValueError("Параметр epsilon должен быть нечётным числом.")

    abs_eps = abs(epsilon)
    visited_global = set()
    found_cycles = []

    for start in range(1, max_start + 1, 2):
        # Отсеиваем масштабированные копии тривиальных циклов
        if math.gcd(start, abs_eps) != 1 or start in visited_global:
            continue

        path = []
        path_index = {}
        curr = start

        for _ in range(max_steps):
            if curr <= 0 or curr in visited_global:
                break

            if curr in path_index:
                # Цикл замкнулся
                cycle_start_idx = path_index[curr]
                raw_cycle = path[cycle_start_idx:]

                # Нормализуем цикл (начинаем с минимального элемента) и проверяем примитивность
                min_val = min(raw_cycle)
                min_idx = raw_cycle.index(min_val)
                norm_cycle = raw_cycle[min_idx:] + raw_cycle[:min_idx]

                if math.gcd(min_val, abs_eps) == 1:
                    found_cycles.append(norm_cycle)
                break

            path_index[curr] = len(path)
            path.append(curr)

            # Сжатый шаг: (3n + epsilon) / 2^v
            nxt = 3 * curr + epsilon
            if nxt == 0:
                break
            while nxt % 2 == 0:
                nxt //= 2
            curr = nxt

        visited_global.update(path)

    # Сортируем по минимальному элементу цикла
    found_cycles.sort(key=lambda c: c[0])
    return found_cycles


def verify_cycle_algebra(cycle: list, epsilon: int) -> str:
    """Проверяет найденный цикл по алгебраической формуле n0 = (eps * C_t(1)) / (2^S - 3^t)."""
    t = len(cycle)
    s_powers = [0]
    for x in cycle:
        val = 3 * x + epsilon
        v = 0
        while val % 2 == 0:
            val //= 2
            v += 1
        s_powers.append(s_powers[-1] + v)

    S_total = s_powers[-1]
    denom = (1 << S_total) - (3**t)
    c_t_1 = sum((3 ** (t - 1 - j)) * (1 << s_powers[j]) for j in range(t))
    n0_calc = (epsilon * c_t_1) // denom

    return f"t={t}, S={S_total} | 2^S - 3^t = {denom} | C_t(1) = {c_t_1} -> n0 = {n0_calc}"


if __name__ == "__main__":
    test_epsilons = [1, 3, 5, 7, 11, 13, 19, 23, -1, -5, -7]

    for eps in test_epsilons:
        cycles = find_primitive_cycles(eps, max_start=2000)
        print(f"=== Система 3n + ({eps}) | Примитивных циклов: {len(cycles)} ===")
        if not cycles:
            print("  Нет нетривиальных примитивных циклов в положительных числах.")
        for cyc in cycles:
            preview = " -> ".join(map(str, cyc[:8]))
            if len(cyc) > 8:
                preview += f" -> ... ({len(cyc)} шагов) ..."
            preview += f" -> {cyc[0]}"
            algebra = verify_cycle_algebra(cyc, eps)
            print(f"  Орбита: [{preview}]")
            print(f"  Формула: {algebra}")
        print()
