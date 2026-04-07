#!/usr/bin/env python3
"""
Torres de Hanoi con 4 estacas — Algoritmo de Frame-Stewart
Implementacion con Divide and Conquer (DaC) sin memoizacion.
"""

def hanoi_dac_count(n, _counter=None):
    if _counter is None:
        _counter = [0]

    if n == 0:
        return 0, _counter[0]
    if n == 1:
        return 1, _counter[0]

    min_moves = float('inf')
    for k in range(1, n):
        _counter[0] += 1
        sub_k, _ = hanoi_dac_count(k, _counter)
        costo = 2 * sub_k + (2**(n - k) - 1)
        if costo < min_moves:
            min_moves = costo
            _counter[0] += 1
    return min_moves, _counter[0]

def _hanoi_3_pegs(n, source, target, aux, moves):
    if n == 0:
        return
    _hanoi_3_pegs(n - 1, source, aux, target, moves)
    moves.append((source, target))
    _hanoi_3_pegs(n - 1, aux, target, source, moves)

def _hanoi_4_pegs_dac(n, source, target, aux1, aux2, moves):
    if n == 0:
        return
    if n == 1:
        moves.append((source, target))
        return

    # Encontrar el k optimo
    min_moves = float('inf')
    best_k = 1
    for k in range(1, n):
        val, _ = hanoi_dac_count(k)
        costo = 2 * val + (2**(n - k) - 1)
        if costo <= min_moves: # Usar <= para encontrar un k (puede haber varios)
            min_moves = costo
            best_k = k
    
    # print(f"DEBUG: n={n}, best_k={best_k}, moving from {source} to {target}")

    # Paso 1: Mover best_k discos de source a aux1
    _hanoi_4_pegs_dac(best_k, source, aux1, aux2, target, moves)
    
    # Paso 2: Mover n-best_k discos de source a target usando 3 estacas
    _hanoi_3_pegs(n - best_k, source, target, aux2, moves)
    
    # Paso 3: Mover best_k discos de aux1 a target
    _hanoi_4_pegs_dac(best_k, aux1, target, source, aux2, moves)

def generate_moves_dac(n, source="A", target="D", aux1="B", aux2="C"):
    moves = []
    _hanoi_4_pegs_dac(n, source, target, aux1, aux2, moves)
    return moves

if __name__ == "__main__":
    for n in [1, 2, 3, 5]:
        val, _ = hanoi_dac_count(n)
        moves = generate_moves_dac(n)
        print(f"n={n}: Esperado={val}, Generado={len(moves)}")
        if n == 2:
            print(f"Movimientos para n=2: {moves}")
        if n == 5:
            print(f"Primeros 5 movimientos para n=5: {moves[:5]}")
