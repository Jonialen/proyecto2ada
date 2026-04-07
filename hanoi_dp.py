#!/usr/bin/env python3
"""
Torres de Hanoi con 4 estacas — Algoritmo de Frame-Stewart
Implementacion con Programacion Dinamica (Bottom-Up) y comparacion con DaC sin memoizacion.

Proyecto 2 — Analisis y Diseno de Algoritmos (UVG, Semestre 7)

Analisis teorico:
    - DP Bottom-Up:
        * Tiempo: O(n^2) — para cada n de 2..N se recorre k de 1..n-1
        * Espacio: O(n) — arreglos dp[] y splits[] de tamano n+1
    - DaC sin memoizacion:
        * Tiempo: exponencial — la recurrencia C(n) = sum_{k=1}^{n-1} C(k) + O(1)
          genera un arbol de llamadas que crece exponencialmente.
          Cada llamada evalua n-1 subproblemas, y cada subproblema tambien
          genera sus propios subproblemas recursivamente sin reutilizar resultados.

Recurrencia DP (Frame-Stewart):
    dp[0] = 0
    dp[1] = 1
    dp[n] = min_{1 <= k <= n-1} { 2 * dp[k] + (2^(n-k) - 1) }

    Donde:
    - 2 * dp[k]: mover los k discos superiores ida y vuelta usando 4 estacas
    - 2^(n-k) - 1: mover los n-k discos restantes usando 3 estacas (Hanoi clasico)
"""

import time
import os

# 1. PROGRAMACION DINAMICA — Bottom-Up


def hanoi_dp(n):
    """
    Calcula el numero minimo de movimientos para n discos con 4 estacas
    usando programacion dinamica bottom-up (Frame-Stewart).

    Parametros:
        n (int): numero de discos

    Retorna:
        dp_val (int): numero minimo de movimientos para n discos
        splits (list): splits[i] = k optimo elegido para i discos
        op_count (int): numero de operaciones basicas realizadas
                        (comparaciones + asignaciones en el ciclo interno)
    """
    if n < 0:
        raise ValueError("El numero de discos debe ser no negativo.")

    # Casos base
    dp = [0] * (n + 1)
    splits = [0] * (n + 1)
    op_count = 0

    if n == 0:
        return 0, splits, 0

    dp[1] = 1
    splits[1] = 0  # No hay split para n=1

    # Llenar la tabla bottom-up
    for i in range(2, n + 1):
        dp[i] = float("inf")
        for k in range(1, i):
            # Costo: mover k discos (4 estacas) + mover i-k discos (3 estacas) + mover k discos de vuelta
            costo = 2 * dp[k] + (2 ** (i - k) - 1)

            # Contamos operaciones:
            # 1 comparacion (costo < dp[i])
            op_count += 1

            if costo < dp[i]:
                dp[i] = costo
                splits[i] = k
                # 2 asignaciones (dp[i] y splits[i])
                op_count += 2

    return dp[n], splits[: n + 1], op_count


# 2. GENERACION DE MOVIMIENTOS — Usando los splits optimos del DP


def _hanoi_3_pegs(n, source, target, aux, moves):
    """
    Hanoi clasico con 3 estacas. Genera la lista de movimientos.

    Parametros:
        n (int): numero de discos
        source (str): estaca origen
        target (str): estaca destino
        aux (str): estaca auxiliar
        moves (list): lista donde se agregan los movimientos
    """
    if n == 0:
        return
    _hanoi_3_pegs(n - 1, source, aux, target, moves)
    moves.append((source, target))
    _hanoi_3_pegs(n - 1, aux, target, source, moves)


def _hanoi_4_pegs(n, source, target, aux1, aux2, splits, moves):
    """
    Hanoi con 4 estacas usando los splits optimos calculados por DP.

    Parametros:
        n (int): numero de discos
        source (str): estaca origen
        target (str): estaca destino
        aux1 (str): primera estaca auxiliar
        aux2 (str): segunda estaca auxiliar
        splits (list): tabla de splits optimos
        moves (list): lista donde se agregan los movimientos
    """
    if n == 0:
        return
    if n == 1:
        moves.append((source, target))
        return

    k = splits[n]

    # Paso 1: Mover los k discos superiores de source a aux1 usando las 4 estacas
    _hanoi_4_pegs(k, source, aux1, aux2, target, splits, moves)

    # Paso 2: Mover los n-k discos restantes de source a target usando 3 estacas
    # (aux1 esta ocupada con los k discos, no se puede usar)
    _hanoi_3_pegs(n - k, source, target, aux2, moves)

    # Paso 3: Mover los k discos de aux1 a target usando las 4 estacas
    _hanoi_4_pegs(k, aux1, target, source, aux2, splits, moves)


def generate_moves_dp(n, source="A", target="D", aux1="B", aux2="C"):
    """
    Genera la secuencia completa de movimientos para n discos con 4 estacas
    usando la solucion optima encontrada por DP.

    Parametros:
        n (int): numero de discos
        source (str): estaca origen (default 'A')
        target (str): estaca destino (default 'D')
        aux1 (str): primera estaca auxiliar (default 'B')
        aux2 (str): segunda estaca auxiliar (default 'C')

    Retorna:
        moves (list): lista de tuplas (origen, destino) representando cada movimiento
    """
    _, splits, _ = hanoi_dp(n)
    moves = []
    _hanoi_4_pegs(n, source, target, aux1, aux2, splits, moves)
    return moves


# 3. DIVIDE AND CONQUER SIN MEMOIZACION (para comparacion)


def hanoi_dac_no_memo(n, _counter=None):
    """
    Algoritmo de Frame-Stewart implementado como DaC PURO (sin memoizacion).
    Recomputa todos los subproblemas recursivamente, lo cual resulta en
    tiempo exponencial.

    Parametros:
        n (int): numero de discos
        _counter (list o None): lista de un elemento [count] para contar operaciones.
                                Si es None, se crea internamente.

    Retorna:
        min_moves (int): numero minimo de movimientos
        op_count (int): numero de operaciones basicas realizadas
    """
    # Inicializar contador si es la llamada raiz
    root_call = _counter is None
    if root_call:
        _counter = [0]

    # Casos base
    if n == 0:
        return 0, _counter[0] if root_call else 0
    if n == 1:
        return 1, _counter[0] if root_call else 1

    min_moves = float("inf")

    for k in range(1, n):
        # Llamada recursiva para dp[k] — SIN memoizacion
        sub_k, _ = hanoi_dac_no_memo(k, _counter)

        # Costo total para este k
        costo = 2 * sub_k + (2 ** (n - k) - 1)

        # Contar operaciones (comparacion)
        _counter[0] += 1

        if costo < min_moves:
            min_moves = costo
            # Contar asignacion
            _counter[0] += 1

    if root_call:
        return min_moves, _counter[0]
    else:
        return min_moves, _counter[0]


# 4. ANALISIS EMPIRICO


def empirical_analysis(max_n_dp=30, max_n_dac=30):
    """
    Ejecuta ambos algoritmos (DP y DaC sin memoizacion) para un rango de valores de n,
    midiendo tiempo de ejecucion y conteo de operaciones.

    Ambos algoritmos se evaluan con las MISMAS entradas n = 1, 2, ..., 30.
    Para n > 22, el DaC se vuelve muy lento (complejidad exponencial Theta(2^n)),
    pero sigue siendo ejecutable hasta n=30 con tiempo de espera razonable (<5 min).
    Se usa una sola repeticion para DaC en esos valores.

    Parametros:
        max_n_dp (int): valor maximo de n para el algoritmo DP (default 30)
        max_n_dac (int): valor maximo de n para DaC sin memo (default 30)

    Retorna:
        data (dict): diccionario con todos los resultados medidos
    """
    print("=" * 70)
    print("ANALISIS EMPIRICO — Torres de Hanoi con 4 estacas")
    print("=" * 70)

    data = {
        "n_values_dp": [],
        "n_values_dac": [],
        "dp_times": [],
        "dp_ops": [],
        "dp_moves": [],
        "dac_times": [],
        "dac_ops": [],
        "dac_moves": [],
    }

    # --- Ejecutar DP ---
    print(f"\n[DP Bottom-Up] Ejecutando para n = 1 a {max_n_dp}...")
    for n in range(1, max_n_dp + 1):
        # Medir tiempo con multiples repeticiones para valores pequenos
        reps = 1000 if n < 20 else 100 if n < 30 else 10
        start = time.perf_counter()
        for _ in range(reps):
            dp_val, splits, op_count = hanoi_dp(n)
        elapsed = (time.perf_counter() - start) / reps

        data["n_values_dp"].append(n)
        data["dp_times"].append(elapsed)
        data["dp_ops"].append(op_count)
        data["dp_moves"].append(dp_val)

        if n <= 10 or n % 5 == 0:
            print(
                f"  n={n:3d} | movimientos={dp_val:>15,d} | ops={op_count:>8,d} | "
                f"tiempo={elapsed:.6e} s | k*={splits[n] if n > 1 else '-'}"
            )

    # --- Ejecutar DaC sin memo ---
    print(f"\n[DaC sin memoizacion] Ejecutando para n = 1 a {max_n_dac}...")
    print("  (Advertencia: crece exponencialmente, puede tardar para n > 22)")
    for n in range(1, max_n_dac + 1):
        reps = (
            1000 if n < 12 else 10 if n < 18 else 1
        )  # 1 rep para n >= 18 por costo exponencial
        start = time.perf_counter()
        for _ in range(reps):
            dac_val, dac_ops = hanoi_dac_no_memo(n)
        elapsed = (time.perf_counter() - start) / reps

        data["n_values_dac"].append(n)
        data["dac_times"].append(elapsed)
        data["dac_ops"].append(dac_ops)
        data["dac_moves"].append(dac_val)

        if n <= 10 or n % 2 == 0:
            print(
                f"  n={n:3d} | movimientos={dac_val:>15,d} | ops={dac_ops:>10,d} | "
                f"tiempo={elapsed:.6e} s"
            )

    return data


# 5. GENERACION DE GRAFICAS


def plot_results(data, output_dir="plots"):
    """
    Genera graficas de comparacion entre DP y DaC.

    Graficas generadas:
        1. Tiempo de ejecucion vs n (ambos algoritmos, escala logaritmica en y)
        2. Conteo de operaciones vs n (ambos algoritmos, escala logaritmica en y)
        3. Validacion teorica del DP: operaciones empiricas vs O(n^2)
        4. Numero de movimientos optimo vs n

    Parametros:
        data (dict): resultados del analisis empirico
        output_dir (str): directorio donde guardar las graficas
    """
    os.makedirs(output_dir, exist_ok=True)

    # Importar matplotlib de forma lazy para que el resto del modulo funcione sin ella
    try:
        import matplotlib

        matplotlib.use("Agg")  # Backend no interactivo para generar imagenes sin GUI
        import matplotlib.pyplot as plt
        import matplotlib.ticker as ticker
    except ImportError:
        print(
            "ERROR: matplotlib no esta instalado. Instalar con: pip install matplotlib"
        )
        print("No se generaran graficas.")
        return

    # Estilo general
    plt.rcParams.update(
        {
            "font.size": 12,
            "axes.titlesize": 14,
            "axes.labelsize": 12,
            "legend.fontsize": 10,
            "figure.figsize": (10, 6),
            "figure.dpi": 150,
        }
    )

    n_dp = data["n_values_dp"]
    n_dac = data["n_values_dac"]

    # --- Grafica 1: Tiempo de ejecucion ---
    fig, ax = plt.subplots()
    ax.semilogy(
        n_dp,
        data["dp_times"],
        "o-",
        color="#2196F3",
        linewidth=2,
        markersize=4,
        label="DP Bottom-Up",
    )
    ax.semilogy(
        n_dac,
        data["dac_times"],
        "s-",
        color="#F44336",
        linewidth=2,
        markersize=4,
        label="DaC sin memoizacion",
    )
    ax.set_xlabel("Numero de discos (n)")
    ax.set_ylabel("Tiempo de ejecucion (segundos)")
    ax.set_title("Tiempo de ejecucion: DP vs DaC sin memoizacion")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    fig.tight_layout()
    fig.savefig(os.path.join(output_dir, "tiempo_ejecucion.png"))
    plt.close(fig)
    print(f"  Grafica guardada: {output_dir}/tiempo_ejecucion.png")

    # --- Grafica 2: Conteo de operaciones ---
    fig, ax = plt.subplots()
    ax.semilogy(
        n_dp,
        data["dp_ops"],
        "o-",
        color="#2196F3",
        linewidth=2,
        markersize=4,
        label="DP Bottom-Up",
    )
    ax.semilogy(
        n_dac,
        data["dac_ops"],
        "s-",
        color="#F44336",
        linewidth=2,
        markersize=4,
        label="DaC sin memoizacion",
    )
    ax.set_xlabel("Numero de discos (n)")
    ax.set_ylabel("Operaciones basicas (comparaciones + asignaciones)")
    ax.set_title("Conteo de operaciones: DP vs DaC sin memoizacion")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    fig.tight_layout()
    fig.savefig(os.path.join(output_dir, "conteo_operaciones.png"))
    plt.close(fig)
    print(f"  Grafica guardada: {output_dir}/conteo_operaciones.png")

    # --- Grafica 3: Validacion teorica del DP — ops vs c*n^2 ---
    fig, ax = plt.subplots()
    ax.plot(
        n_dp,
        data["dp_ops"],
        "o-",
        color="#2196F3",
        linewidth=2,
        markersize=5,
        label="Operaciones empiricas (DP)",
    )

    # Ajustar c*n^2 a los datos empiricos (minimos cuadrados simple)
    # c = sum(ops_i * n_i^2) / sum(n_i^4)
    sum_xy = sum(op * (ni**2) for op, ni in zip(data["dp_ops"], n_dp))
    sum_xx = sum(ni**4 for ni in n_dp)
    c_fit = sum_xy / sum_xx if sum_xx > 0 else 1

    n2_teorico = [c_fit * (ni**2) for ni in n_dp]
    ax.plot(
        n_dp,
        n2_teorico,
        "--",
        color="#FF9800",
        linewidth=2,
        label=f"Ajuste c*n^2 (c={c_fit:.3f})",
    )

    ax.set_xlabel("Numero de discos (n)")
    ax.set_ylabel("Operaciones basicas")
    ax.set_title("Validacion teorica: DP es O(n^2)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    fig.tight_layout()
    fig.savefig(os.path.join(output_dir, "validacion_teorica_dp.png"))
    plt.close(fig)
    print(f"  Grafica guardada: {output_dir}/validacion_teorica_dp.png")

    # --- Grafica 4: Numero de movimientos optimo ---
    fig, ax = plt.subplots()
    ax.semilogy(
        n_dp,
        data["dp_moves"],
        "o-",
        color="#4CAF50",
        linewidth=2,
        markersize=4,
        label="Movimientos optimos (4 estacas)",
    )

    # Comparar con Hanoi clasico 3 estacas: 2^n - 1
    hanoi_3 = [2**ni - 1 for ni in n_dp]
    ax.semilogy(
        n_dp,
        hanoi_3,
        "s--",
        color="#9C27B0",
        linewidth=2,
        markersize=4,
        alpha=0.7,
        label="Hanoi clasico (3 estacas): 2^n - 1",
    )

    ax.set_xlabel("Numero de discos (n)")
    ax.set_ylabel("Numero de movimientos")
    ax.set_title("Movimientos optimos: 4 estacas vs 3 estacas")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    fig.tight_layout()
    fig.savefig(os.path.join(output_dir, "movimientos_optimos.png"))
    plt.close(fig)
    print(f"  Grafica guardada: {output_dir}/movimientos_optimos.png")

    print("\nTodas las graficas generadas exitosamente.")


# 6. TABLA RESUMEN


def print_summary_table(data):
    """
    Imprime una tabla resumen con los resultados del analisis empirico.
    """
    print("\n" + "=" * 90)
    print("TABLA RESUMEN — Comparacion DP vs DaC")
    print("=" * 90)
    print(
        f"{'n':>4} | {'Movimientos':>15} | {'Ops DP':>10} | {'Tiempo DP':>12} | "
        f"{'Ops DaC':>12} | {'Tiempo DaC':>12} | {'Speedup':>8}"
    )
    print("-" * 90)

    # Crear un mapa rapido para DaC
    dac_map = {}
    for i, n in enumerate(data["n_values_dac"]):
        dac_map[n] = (data["dac_ops"][i], data["dac_times"][i])

    for i, n in enumerate(data["n_values_dp"]):
        dp_ops = data["dp_ops"][i]
        dp_time = data["dp_times"][i]
        moves = data["dp_moves"][i]

        if n in dac_map:
            dac_ops, dac_time = dac_map[n]
            speedup = dac_time / dp_time if dp_time > 0 else float("inf")
            print(
                f"{n:4d} | {moves:15,d} | {dp_ops:10,d} | {dp_time:12.6e} | "
                f"{dac_ops:12,d} | {dac_time:12.6e} | {speedup:8.1f}x"
            )
        else:
            print(
                f"{n:4d} | {moves:15,d} | {dp_ops:10,d} | {dp_time:12.6e} | "
                f"{'N/A':>12} | {'N/A':>12} | {'N/A':>8}"
            )

    print("=" * 90)


# 7. BLOQUE PRINCIPAL

if __name__ == "__main__":
    # --- Ejemplo pequeno: mostrar movimientos para n=5 ---
    print("=" * 70)
    print("EJEMPLO: Torres de Hanoi con 4 estacas — n=5 discos")
    print("=" * 70)

    n_ejemplo = 5
    dp_val, splits, ops = hanoi_dp(n_ejemplo)
    print(f"\nResultado DP para n={n_ejemplo}:")
    print(f"  Numero minimo de movimientos: {dp_val}")
    print(f"  Splits optimos: {splits}")
    print(f"  Operaciones basicas: {ops}")

    moves = generate_moves_dp(n_ejemplo)
    print(f"\n  Secuencia de movimientos ({len(moves)} movimientos):")
    for i, (src, dst) in enumerate(moves, 1):
        print(f"    {i:3d}. {src} -> {dst}")

    # Verificacion: el numero de movimientos debe coincidir con dp[n]
    assert len(moves) == dp_val, (
        f"Error: se generaron {len(moves)} movimientos pero dp[{n_ejemplo}]={dp_val}"
    )
    print(
        f"\n  Verificacion OK: {len(moves)} movimientos generados == dp[{n_ejemplo}] = {dp_val}"
    )

    # --- Mostrar tabla de splits y movimientos para n=1..15 ---
    print("\n" + "=" * 70)
    print("TABLA DP: Resultados para n=1 a 15")
    print("=" * 70)
    print(
        f"{'n':>4} | {'dp[n]':>12} | {'k* (split)':>10} | {'3-estacas (2^n-1)':>18} | {'Ahorro':>8}"
    )
    print("-" * 60)

    for n in range(1, 16):
        dp_val, splits, _ = hanoi_dp(n)
        clasico = 2**n - 1
        ahorro = clasico - dp_val
        k_star = splits[n] if n > 1 else "-"
        print(
            f"{n:4d} | {dp_val:12,d} | {str(k_star):>10} | {clasico:18,d} | {ahorro:8,d}"
        )

    # --- Analisis empirico completo ---
    print()
    data = empirical_analysis(max_n_dp=30, max_n_dac=30)

    # --- Tabla resumen ---
    print_summary_table(data)

    # --- Generar graficas ---
    print("\nGenerando graficas...")
    plot_results(data)

    print("\nProceso completado exitosamente.")
