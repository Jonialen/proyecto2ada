# Proyecto 2 — Análisis y Diseño de Algoritmos

**Curso:** Análisis y Diseño de Algoritmos — Universidad del Valle de Guatemala  
**Sección:** 10 — Gabriel Brolo  
**Año:** 2026
**Video:** https://youtu.be/8q4A6HZlTEQ
**Repo:** https://github.com/Jonialen/proyecto2ada
---

## 1. Problema elegido: Torres de Hanoi con 4 estacas (Rompecabezas de Reve)

### Descripción

El **Rompecabezas de Reve** (*Reve's Puzzle*), planteado por Henry Dudeney en 1907, es una generalización del clásico problema de las Torres de Hanoi. Dado un conjunto de $n$ discos de tamaños distintos apilados en orden decreciente sobre una estaca origen, y **4 estacas** disponibles (en lugar de 3), el objetivo es trasladar todos los discos a la estaca destino respetando las siguientes reglas:

1. Solo se puede mover un disco a la vez (el disco superior de cualquier estaca).
2. Nunca se puede colocar un disco más grande sobre uno más pequeño.

La pregunta central es: **¿cuál es el número mínimo de movimientos para $n$ discos con 4 estacas?**

### El algoritmo de Frame-Stewart

En 1941, **Frame** y **Stewart** propusieron independientemente el siguiente algoritmo para resolver el problema con 4 estacas:

1. Elegir un entero $k$ con $1 \leq k \leq n - 1$.
2. Mover los $k$ discos superiores de la estaca origen a una estaca auxiliar, usando las 4 estacas.
3. Mover los $n - k$ discos restantes al destino usando **solo 3 estacas** ($2^{n-k} - 1$ movimientos).
4. Mover los $k$ discos de la auxiliar al destino, usando las 4 estacas.

El número mínimo de movimientos se obtiene eligiendo el $k$ óptimo:

$$f(n) = \min_{1 \leq k \leq n-1} \left\{ 2 \cdot f(k) + 2^{n-k} - 1 \right\}, \quad f(0) = 0,\ f(1) = 1$$

### Ejemplo visual para $n = 3$

```
Configuración inicial:
    |         |         |         |
   [1]        |         |         |
  [ 2 ]       |         |         |
 [  3  ]      |         |         |
===A=== ===B=== ===C=== ===D===

Solución óptima (5 movimientos, k*=1):
  Mov 1: A → B   (disco 1)
  Mov 2: A → C   (disco 2)
  Mov 3: A → D   (disco 3)
  Mov 4: C → D   (disco 2)
  Mov 5: B → D   (disco 1)

Configuración final:
    |         |         |         |
    |         |         |        [1]
    |         |         |       [ 2 ]
    |         |         |      [  3  ]
===A=== ===B=== ===C=== ===D===
```

Comparación: con 3 estacas se necesitarían $2^3 - 1 = 7$ movimientos.

### Tabla de resultados

| $n$ | Movimientos (4 estacas) | $2^n - 1$ (3 estacas) | $k^*$ | Ahorro |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 1 | 1 | — | 0 |
| 2 | 3 | 3 | 1 | 0 |
| 3 | 5 | 7 | 1 | 2 |
| 5 | 13 | 31 | 2 | 18 |
| 10 | 49 | 1,023 | 6 | 974 |
| 15 | 129 | 32,767 | 10 | 32,638 |

---

## 2. Algoritmos de solución

### 2a. Divide and Conquer (DaC) — `hanoi_dac.py`

**Descripción:** Implementa el algoritmo de Frame-Stewart de forma recursiva **sin memoización**. Para calcular $f(n)$, prueba todos los posibles valores de $k$ de 1 a $n-1$, llamando recursivamente a $f(k)$ cada vez sin guardar resultados previos.

**Justificación del paradigma DaC:**
- **Dividir:** elegir el punto de corte $k$ que divide los $n$ discos en dos grupos.
- **Conquistar:** resolver $f(k)$ con 4 estacas y $f(n-k)$ con 3 estacas — instancias más pequeñas del mismo problema.
- **Combinar:** tomar el mínimo sobre todos los posibles $k$ — operación $\Theta(n)$.

La recursión sin memoización es la esencia del paradigma DaC puro: cada subproblema se resuelve de forma independiente.

**Funciones principales:**
- `hanoi_dac_count(n)` — calcula $f(n)$ y cuenta operaciones básicas.
- `generate_moves_dac(n)` — genera la secuencia completa de movimientos.

### 2b. Programación Dinámica Bottom-Up — `hanoi_dp.py`

**Descripción:** Implementa el mismo algoritmo de Frame-Stewart pero calculando los valores de $f$ en **orden ascendente** ($f(1), f(2), \ldots, f(n)$), almacenando cada resultado en una tabla `dp[]`. Cuando se necesita $f(k)$ para calcular $f(n)$, el valor ya está disponible.

**Justificación del paradigma DP:**
- **Subestructura óptima:** $f(n)$ se construye a partir de $f(k^*)$; si $f(k^*)$ no fuera óptimo, se podría mejorar $f(n)$, contradicción.
- **Subproblemas traslapados:** en DaC, $f(k)$ se recalcula $2^{n-k-1}$ veces. DP lo calcula exactamente una vez.

**Funciones principales:**
- `hanoi_dp(n)` — calcula $f(n)$, los splits óptimos y el conteo de operaciones.
- `generate_moves_dp(n)` — genera la secuencia completa de movimientos usando la tabla de splits.
- `empirical_analysis()` — ejecuta ambos algoritmos para $n = 1, \ldots, 30$ y mide tiempos y operaciones.
- `plot_results()` — genera las 4 gráficas de comparación.

---

## 3. Análisis teórico

### DaC — Recurrencia y resolución

La recurrencia del número de operaciones es:

$$T_{\text{DaC}}(n) = \sum_{k=1}^{n-1} T_{\text{DaC}}(k) + \Theta(n), \quad T_{\text{DaC}}(0) = T_{\text{DaC}}(1) = 0$$

**Resultado:** $T_{\text{DaC}}(n) = \Theta(2^n)$  
**Técnica aplicada:** Sustitución (prueba por inducción fuerte) — ver `analisis_teorico.md` sección 2.c.

### DP — Conteo directo

$$T_{\text{DP}}(n) = \sum_{i=2}^{n} (i-1) = \frac{n(n-1)}{2} = \Theta(n^2)$$

**Resultado:** $T_{\text{DP}}(n) = \Theta(n^2)$

---

## 4. Análisis empírico

### Entradas de prueba

Se usan las **mismas 30 entradas** para ambos algoritmos:

$$n \in \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30\}$$

Para el DaC, los valores $n > 22$ son costosos (tiempo exponencial) pero ejecutables con 1 repetición. Para DP, todos los valores son prácticamente instantáneos.

### Gráficas generadas (`plots/`)

| Archivo | Contenido |
|---------|-----------|
| `tiempo_ejecucion.png` | Tiempo de ejecución vs $n$ (eje $y$ logarítmico) |
| `conteo_operaciones.png` | Operaciones básicas vs $n$ (eje $y$ logarítmico) |
| `validacion_teorica_dp.png` | Operaciones DP vs ajuste $c \cdot n^2$ por mínimos cuadrados |
| `movimientos_optimos.png` | Movimientos óptimos (4 estacas) vs $2^n - 1$ (3 estacas) |

### Comparación de rendimiento (n = 22)

| Métrica | DP | DaC | Factor |
|:---:|:---:|:---:|:---:|
| Operaciones | 543 | 3,372,989 | ~6,211× |
| Tiempo | ~10⁻⁵ s | ~0.19 s | ~19,000× |

---

## 5. Estructura del repositorio

```
proyecto2/
├── README.md               # Este archivo
├── analisis_teorico.md     # Análisis teórico completo (DaC + DP)
├── hanoi_dac.py            # Implementación Divide and Conquer
├── hanoi_dp.py             # Implementación DP + análisis empírico + gráficas
├── plots/                  # Gráficas generadas
│   ├── tiempo_ejecucion.png
│   ├── conteo_operaciones.png
│   ├── validacion_teorica_dp.png
│   └── movimientos_optimos.png
└── docs/
    └── ADA_2026_Proyecto_2-2.pdf
```

---

## 6. Instrucciones de ejecución

### Opción A — uv (recomendado)

```bash
# Crear el entorno e instalar dependencias en un solo paso
uv sync

# Ejecutar
uv run python hanoi_dp.py
uv run python hanoi_dac.py
```

### Opción B — venv tradicional

```bash
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows

pip install matplotlib
python hanoi_dp.py
```

> **Nota:** La ejecución del DaC para $n > 22$ puede tomar varios minutos por su complejidad exponencial $\Theta(2^n)$. El DP completa los 30 valores en menos de 1 segundo.

### Ejemplo de uso programático

```python
from hanoi_dp import hanoi_dp, generate_moves_dp
from hanoi_dac import hanoi_dac_count, generate_moves_dac

# Calcular número mínimo de movimientos con DP
val, splits, ops = hanoi_dp(10)
print(f"n=10: {val} movimientos, {ops} operaciones")

# Generar la secuencia de movimientos
moves = generate_moves_dp(5)
for i, (src, dst) in enumerate(moves, 1):
    print(f"  {i}. {src} -> {dst}")
```

---

## 7. Fuentes

1. **Frame, J. S.** (1941). "Solution to Advanced Problem 3918." *American Mathematical Monthly*, 48(3), 216–217.
2. **Stewart, B. M.** (1941). "Solution to Advanced Problem 3918." *American Mathematical Monthly*, 48(3), 217–219.
3. **Bousch, T.** (2014). "La quatrième tour de Hanoï." *Bulletin of the Belgian Mathematical Society - Simon Stevin*, 21(5), 895–912.
4. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C.** (2022). *Introduction to Algorithms* (4th ed.). MIT Press.
5. **Hinz, A. M., Klavžar, S., & Petr, C.** (2018). *The Tower of Hanoi — Myths and Maths* (2nd ed.). Birkhäuser.
6. **Szegedy, M.** (1999). "In how many steps the k peg version of the Towers of Hanoi game can be solved?" *STACS 1999*, LNCS 1563, 356–361.
