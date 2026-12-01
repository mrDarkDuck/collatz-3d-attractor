# -*- coding: utf-8 -*-
"""
Project: collatz-3d-attractor (Addendum: Lyapunov Function)
Author: Kirill Maksimov (GitHub: @mrDarkDuck)
Description: Script measuring for which 0b numbers the first green-framework exit lies
             below the entry point. v4.1, honest reporting: the strict inequality holds
             for the depth-1 family (8m+2) but FAILS for ~9.7% of 0b numbers (depth >= 2),
             so V(n) = log2(n) is a statistical drift, not a per-step Lyapunov function.
"""

import math

def verify_lyapunov_energy(max_n):
    print(f"{'n (Start 0b)':<14} | {'V(n) Input':<10} | {'n (Exit 0a)':<14} | {'V(n) Output':<10} | {'Lyapunov Condition V(out) < V(in)':<15}")
    print("-" * 80)
    
    count_verified = 0
    total_0b = 0
    fails = []
    
    for n in range(2, max_n + 1, 2):
        if n % 4 != 2:
            continue  # Analyze semi-even numbers along Y-axis (0b)
            
        total_0b += 1
        v_start = math.log2(n)
        
        current = n
        while True:
            current = current // 2  # 0b -> 1
            current = 3 * current + 1  # 1 -> 0a or next 0b loop
            if current % 4 == 0:
                while current % 4 == 0:
                    current = current // 4
                break
                
        v_end = math.log2(current) if current > 0 else 0.0
        is_strictly_less = v_end < v_start
        
        if is_strictly_less:
            count_verified += 1
        else:
            fails.append((n, current))

        if total_0b <= 15:
            status = "TRUE (Compressed)" if is_strictly_less else "FAILED"
            print(f"{n:<14d} | {v_start:<10.4f} | {current:<14d} | {v_end:<10.4f} | {status:<15}")
            
    return total_0b, count_verified, fails

if __name__ == "__main__":
    LIMIT = 100000
    print(f"=== LYAPUNOV ENERGY FUNCTION VERIFICATION (v4.1, honest) ===\n")
    total, verified, fails = verify_lyapunov_energy(LIMIT)

    print("\n" + "="*50)
    print(f"Total blue macro-cycles (0b) evaluated: {total}")
    print(f"Exit below entry (V decreases)      : {verified} ({verified/total*100:.2f}%)")
    print(f"Exit ABOVE entry (V increases)      : {total - verified} ({(total - verified)/total*100:.2f}%)")
    if fails:
        print(f"First failures (n -> exit)          : {fails[:8]}")
        print(f"Failing residues mod 64             : {sorted({n % 64 for n, _ in fails})}")
    print("\nConclusion (v4.1): the strict inequality holds for the depth-1 family (8m+2),")
    print("but NOT for all 0b numbers: depth>=2 macro-steps can end above the entry point.")
    print("log2(n) is a statistical drift, not a per-step Lyapunov function.")
