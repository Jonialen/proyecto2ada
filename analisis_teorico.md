# Análisis Teórico: Torres de Hanoi con 4 Estacas (Algoritmo de Frame-Stewart)

**Curso:** Análisis y Diseño de Algoritmos — Universidad del Valle de Guatemala  
**Proyecto 2** - Semestre 7, 2026

---

## 1. Definición del Problema

### 1.1 Descripción general

Las **Torres de Hanoi** son un problema clásico de la teoría de algoritmos. En su versión original (planteada por Édouard Lucas en 1883), se dispone de 3 estacas y $n$ discos de tamaños distintos apilados en orden decreciente sobre la estaca origen. El objetivo es trasladar todos los discos a la estaca destino, respetando dos reglas:

1. **Solo se puede mover un disco a la vez** (el disco superior de cualquier estaca).
2. **Nunca se puede colocar un disco más grande sobre uno más pequeño.**

Para 3 estacas, la solución óptima requiere exactamente $2^n - 1$ movimientos y se obtiene mediante un algoritmo recursivo directo.

### 1.2 El rompecabezas de Reve (4 estacas)

En 1907, Henry Dudeney planteó una variante conocida como el **Rompecabezas de Reve** (*Reve's puzzle*): las mismas reglas, pero con **4 estacas** en lugar de 3. La pregunta central es:

> **Dados $n$ discos y 4 estacas, ¿cuál es el número mínimo de movimientos para transferir todos los discos de la estaca origen a la estaca destino?**

La disponibilidad de una estaca auxiliar adicional permite reducir drásticamente el número de movimientos respecto al caso clásico de 3 estacas. Por ejemplo, para $n = 15$ discos:

- Con 3 estacas: $2^{15} - 1 = 32{,}767$ movimientos.
- Con 4 estacas: $129$ movimientos (solución Frame-Stewart).

### 1.3 El algoritmo de Frame-Stewart

En 1941, **Frame** y **Stewart** propusieron independientemente un algoritmo para resolver el problema con 4 estacas. La idea es:

1. **Elegir un entero** $k$ con $1 \leq k \leq n - 1$.
2. **Mover los $k$ discos superiores** de la estaca origen a una estaca auxiliar, utilizando las 4 estacas disponibles.
3. **Mover los $n - k$ discos restantes** de la estaca origen a la estaca destino, utilizando **solo 3 estacas** (la estaca auxiliar donde se colocaron los $k$ discos no se puede usar, pues tiene discos encima).
4. **Mover los $k$ discos** de la estaca auxiliar a la estaca destino, utilizando nuevamente las 4 estacas.

El número mínimo de movimientos se obtiene eligiendo el $k$ óptimo:

$$f(n) = \min_{1 \leq k \leq n-1} \left\{ 2 \cdot f(k) + 2^{n-k} - 1 \right\}$$

con $f(0) = 0$ y $f(1) = 1$.

### 1.4 La conjetura de Frame-Stewart

Durante más de 70 años, se conjeturó que el algoritmo de Frame-Stewart produce la solución óptima para 4 estacas, pero no existía una demostración formal. En **2014**, **Thierry Bousch** publicó una prueba rigurosa confirmando que la fórmula de Frame-Stewart efectivamente da el número mínimo de movimientos para 4 estacas. Esto convirtió la conjetura en teorema.

### 1.5 Ejemplo visual para $n = 3$

Configuración inicial (3 discos en la estaca A, estacas B, C, D vacías):

```
    |         |         |         |
   [1]        |         |         |
  [ 2 ]       |         |         |
 [  3  ]      |         |         |
===A=== ===B=== ===C=== ===D===
```

Solución óptima con 4 estacas en **5 movimientos** (con $k^* = 1$):

```
Movimiento 1: A → B      (disco 1 a estaca auxiliar B)
Movimiento 2: A → C      (disco 2 a estaca auxiliar C)
Movimiento 3: A → D      (disco 3 a estaca destino D)
Movimiento 4: C → D      (disco 2 a estaca destino D)
Movimiento 5: B → D      (disco 1 a estaca destino D)
```

Configuración final:

```
    |         |         |         |
    |         |         |        [1]
    |         |         |       [ 2 ]
    |         |         |      [  3  ]
===A=== ===B=== ===C===        ===D===
```

Comparación: con 3 estacas se necesitarían $2^3 - 1 = 7$ movimientos.

### 1.6 Tabla de resultados para valores pequeños

| $n$ | $f(n)$ (4 estacas) | $2^n - 1$ (3 estacas) | $k^*$ (split óptimo) | Ahorro |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 1 | 1 | — | 0 |
| 2 | 3 | 3 | 1 | 0 |
| 3 | 5 | 7 | 1 | 2 |
| 4 | 9 | 15 | 1 | 6 |
| 5 | 13 | 31 | 2 | 18 |
| 6 | 17 | 63 | 3 | 46 |
| 7 | 25 | 127 | 3 | 102 |
| 8 | 33 | 255 | 4 | 222 |
| 9 | 41 | 511 | 5 | 470 |
| 10 | 49 | 1,023 | 6 | 974 |

Como se observa, el ahorro crece exponencialmente: la solución con 4 estacas es dramáticamente más eficiente que la de 3.

---

## 2. Algoritmo Divide and Conquer (DaC)

### 2.a Descripción del algoritmo

La implementación **Divide and Conquer** del algoritmo de Frame-Stewart sigue directamente la definición recursiva, **sin memoización**. Es decir, cada vez que se necesita el valor de $f(k)$ para algún $k$, se recalcula desde cero mediante llamadas recursivas.

#### Estructura del algoritmo

Para calcular $f(n)$ (número mínimo de movimientos para $n$ discos con 4 estacas):

1. **Casos base**: $f(0) = 0$, $f(1) = 1$.
2. **Paso recursivo** (para $n \geq 2$): probar **todos los posibles valores** de $k$ desde $1$ hasta $n-1$:
   - Resolver recursivamente $f(k)$ (mover $k$ discos con 4 estacas).
   - Calcular el costo total: $\text{costo}(k) = 2 \cdot f(k) + 2^{n-k} - 1$.
   - Quedarse con el mínimo sobre todos los $k$.
3. **Retornar** $\min_{k} \text{costo}(k)$.

#### Pseudocódigo

```plaintext
función HANOI_DAC(n):
    si n == 0: retornar 0
    si n == 1: retornar 1

    min_movimientos ← ∞

    para k desde 1 hasta n-1:
        sub_k ← HANOI_DAC(k)                  // Llamada recursiva SIN memoización
        costo ← 2 * sub_k + 2^(n-k) - 1
        si costo < min_movimientos:
            min_movimientos ← costo

    retornar min_movimientos
```

**Observación clave**: cada llamada a `HANOI_DAC(n)` genera $n - 1$ llamadas recursivas para $k = 1, 2, \ldots, n-1$, y cada una de estas a su vez genera sus propias llamadas recursivas. No se almacena ningún resultado previo, por lo que el mismo subproblema se resuelve una cantidad exponencial de veces.

### 2.b Justificación de aplicabilidad del paradigma DaC

El problema de las Torres de Hanoi con 4 estacas se presta naturalmente al paradigma Divide and Conquer por las siguientes razones:

1. **Descomposición natural (Dividir)**: Resolver el problema para $n$ discos se reduce a elegir un punto de corte $k$ que divide los discos en dos grupos: los $k$ superiores y los $n-k$ inferiores. La decisión de dónde cortar constituye la fase de *división*.

2. **Resolución de subproblemas (Conquistar)**: Cada subproblema resultante es una instancia más pequeña del mismo problema:
   - Mover $k$ discos con 4 estacas → instancia del mismo problema con tamaño $k < n$.
   - Mover $n - k$ discos con 3 estacas → problema clásico de Hanoi, resoluble directamente en $2^{n-k} - 1$ movimientos.
   
   Cada llamada recursiva **reduce el tamaño del problema**, garantizando que eventualmente se alcancen los casos base.

3. **Combinación (Combinar)**: Los resultados de los subproblemas se combinan tomando el **mínimo** sobre todos los posibles cortes $k$. La operación de combinación tiene costo $\Theta(n)$ (recorrer $n - 1$ valores de $k$ y realizar comparaciones).

4. **Corrección**: La subestructura del problema garantiza que si las soluciones de los subproblemas son óptimas, la solución combinada también lo es (dado el $k$ elegido). Al probar todos los posibles $k$, se garantiza encontrar el óptimo global.

### 2.c Análisis teórico de complejidad (DaC)

#### Recurrencia para el conteo de operaciones

Definimos $T_{\text{DaC}}(n)$ como el número total de operaciones básicas (comparaciones y asignaciones) realizadas por `HANOI_DAC(n)`. Cada llamada a `HANOI_DAC(n)` con $n \geq 2$:

- Ejecuta un ciclo de $k = 1$ a $k = n - 1$, realizando $\Theta(1)$ trabajo por iteración (una comparación, posiblemente una asignación).
- Para cada valor de $k$, realiza una llamada recursiva `HANOI_DAC(k)` que consume $T_{\text{DaC}}(k)$ operaciones.

Esto nos da la recurrencia:

$$T_{\text{DaC}}(n) = \sum_{k=1}^{n-1} T_{\text{DaC}}(k) + \Theta(n), \quad n \geq 2$$

con $T_{\text{DaC}}(0) = 0$ y $T_{\text{DaC}}(1) = 0$ (los casos base no realizan operaciones en el ciclo).

**Nota:** El término $\Theta(n)$ corresponde al trabajo del ciclo `for` en la llamada actual (las $n - 1$ comparaciones y posibles asignaciones).

#### Demostración de que $T_{\text{DaC}}(n) = \Theta(2^n)$

##### Cota inferior: $T_{\text{DaC}}(n) \geq 2^{n-2}$ para $n \geq 2$

**Prueba por inducción fuerte.**

*Caso base*: Para $n = 2$:

$$T_{\text{DaC}}(2) = T_{\text{DaC}}(1) + \Theta(1) \geq 1 = 2^0 = 2^{2-2} \quad \checkmark$$

Empíricamente, $T_{\text{DaC}}(2) = 2$.

*Hipótesis inductiva*: Supongamos que $T_{\text{DaC}}(j) \geq 2^{j-2}$ para todo $2 \leq j \leq n - 1$.

*Paso inductivo*: Para $n \geq 3$:

$$T_{\text{DaC}}(n) = \sum_{k=1}^{n-1} T_{\text{DaC}}(k) + \Theta(n) \geq \sum_{k=2}^{n-1} T_{\text{DaC}}(k) \geq \sum_{k=2}^{n-1} 2^{k-2}$$

$$= \sum_{j=0}^{n-3} 2^j = 2^{n-2} - 1 \geq 2^{n-3} \quad \text{para } n \geq 3$$

De hecho, podemos obtener una cota más ajustada. Dado que $T_{\text{DaC}}(n) \geq \sum_{k=2}^{n-1} 2^{k-2} = 2^{n-2} - 1$, y el término $\Theta(n)$ adicional solo refuerza la cota:

$$T_{\text{DaC}}(n) \geq 2^{n-2} \quad \text{para todo } n \geq 2 \quad \blacksquare$$

##### Cota superior: $T_{\text{DaC}}(n) \leq c \cdot 2^n$ para alguna constante $c$

**Prueba por sustitución.** Supongamos que $T_{\text{DaC}}(n) \leq c \cdot 2^n - d \cdot n$ para constantes $c, d > 0$ por determinar.

Sustituyendo en la recurrencia:

$$T_{\text{DaC}}(n) = \sum_{k=1}^{n-1} T_{\text{DaC}}(k) + \alpha n$$

donde $\alpha$ es la constante implícita en $\Theta(n)$. Aplicando la hipótesis inductiva:

$$T_{\text{DaC}}(n) \leq \sum_{k=1}^{n-1} (c \cdot 2^k - d \cdot k) + \alpha n$$

$$= c \sum_{k=1}^{n-1} 2^k - d \sum_{k=1}^{n-1} k + \alpha n$$

$$= c(2^n - 2) - d \cdot \frac{(n-1)n}{2} + \alpha n$$

Necesitamos que esto sea $\leq c \cdot 2^n - d \cdot n$:

$$c \cdot 2^n - 2c - \frac{d \cdot n(n-1)}{2} + \alpha n \leq c \cdot 2^n - d \cdot n$$

$$-2c - \frac{d \cdot n(n-1)}{2} + \alpha n \leq -d \cdot n$$

$$-2c + d \cdot n - \frac{d \cdot n(n-1)}{2} + \alpha n \leq 0$$

$$-2c + dn\left(1 - \frac{n-1}{2}\right) + \alpha n \leq 0$$

$$-2c + dn \cdot \frac{3 - n}{2} + \alpha n \leq 0$$

Para $n \geq 3$, el término $\frac{3-n}{2} \leq 0$, por lo que $dn \cdot \frac{3-n}{2} \leq 0$. Basta elegir $d \geq \alpha$ para que $\alpha n - dn \leq 0$ y luego $-2c < 0$ se cumple automáticamente. Verificando los casos base con las constantes elegidas, la cota se sostiene.

Por lo tanto:

$$T_{\text{DaC}}(n) = O(2^n) \quad \blacksquare$$

##### Resultado combinado

$$\boxed{T_{\text{DaC}}(n) = \Theta(2^n)}$$

#### Análisis por árbol de recursión

El árbol de recursión es la segunda técnica aplicada para confirmar el resultado. Para cada llamada a `HANOI_DAC(n)`, se generan $n - 1$ llamadas hijas: `HANOI_DAC(1)`, `HANOI_DAC(2)`, ..., `HANOI_DAC(n-1)`. El árbol para $n = 5$ es:

```
HANOI_DAC(5)                                    ← costo local: Θ(4)
├── HANOI_DAC(1)                                 ← costo local: Θ(0)
├── HANOI_DAC(2)                                 ← costo local: Θ(1)
│   └── HANOI_DAC(1)
├── HANOI_DAC(3)                                 ← costo local: Θ(2)
│   ├── HANOI_DAC(1)
│   └── HANOI_DAC(2)
│       └── HANOI_DAC(1)
└── HANOI_DAC(4)                                 ← costo local: Θ(3)
    ├── HANOI_DAC(1)
    ├── HANOI_DAC(2)
    │   └── HANOI_DAC(1)
    └── HANOI_DAC(3)
        ├── HANOI_DAC(1)
        └── HANOI_DAC(2)
            └── HANOI_DAC(1)
```

**Conteo de nodos por nivel:** `HANOI_DAC(k)` aparece exactamente $2^{n-k-1}$ veces en el árbol para $1 \leq k \leq n - 2$, y una vez para $k = n - 1$. Para $n = 5$:

| Llamada | Apariciones | Costo local | Costo total |
|:---:|:---:|:---:|:---:|
| `HANOI_DAC(1)` | $2^{5-1-1} = 8$ | $\Theta(0)$ | $0$ |
| `HANOI_DAC(2)` | $2^{5-2-1} = 4$ | $\Theta(1)$ | $4$ |
| `HANOI_DAC(3)` | $2^{5-3-1} = 2$ | $\Theta(2)$ | $4$ |
| `HANOI_DAC(4)` | $1$ | $\Theta(3)$ | $3$ |
| `HANOI_DAC(5)` | $1$ | $\Theta(4)$ | $4$ |

**Costo total del árbol para $n = 5$:** $0 + 4 + 4 + 3 + 4 = 15$ operaciones de ciclo (más las constantes de las llamadas base).

**Generalización:** el número total de nodos en el árbol de recursión es:

$$\text{nodos}(n) = 1 + \sum_{k=1}^{n-1} \text{nodos}(k)$$

lo que reproduce exactamente la misma recurrencia $T(n) = \sum_{k=1}^{n-1} T(k) + \Theta(n)$. Dado que cada nivel del árbol duplica aproximadamente el número de nodos respecto al nivel anterior, el árbol tiene altura $n$ y el número total de nodos crece como $\Theta(2^n)$.

**Conclusión del árbol:** la redundancia masiva de subproblemas —`HANOI_DAC(1)` se llama $2^{n-2}$ veces, `HANOI_DAC(2)` se llama $2^{n-3}$ veces, etc.— confirma visualmente que $T_{\text{DaC}}(n) = \Theta(2^n)$.

#### Verificación empírica

Los datos empíricos confirman la predicción teórica. La razón entre operaciones consecutivas converge rápidamente a 2:

| $n$ | Operaciones DaC | Razón $T(n)/T(n-1)$ |
|:---:|:---:|:---:|
| 5 | 24 | 2.18 |
| 10 | 822 | 2.00 |
| 15 | 26,350 | 2.00 |
| 20 | 843,246 | 2.00 |
| 22 | 3,372,989 | 2.00 |

A partir de $n \geq 10$, la razón es esencialmente exactamente 2, confirmando $T_{\text{DaC}}(n) = \Theta(2^n)$.

---

## 3. Algoritmo de Programación Dinámica (Bottom-Up)

### 3.a Descripción del algoritmo

La observación clave para mejorar la eficiencia es que el enfoque DaC recalcula los mismos subproblemas una cantidad exponencial de veces. La **Programación Dinámica** (DP) elimina esta redundancia almacenando los resultados en una tabla.

#### Identificación de la subestructura óptima

La fórmula de Frame-Stewart establece que:

$$f(n) = \min_{1 \leq k \leq n-1} \left\{ 2 \cdot f(k) + 2^{n-k} - 1 \right\}$$

Esto significa que la solución óptima para $n$ discos **depende exclusivamente** de las soluciones óptimas para $1, 2, \ldots, n-1$ discos. No existe dependencia circular: $f(n)$ solo requiere valores $f(k)$ con $k < n$.

#### Identificación de subproblemas traslapados

Cuando se usa DaC sin memoización, los mismos subproblemas se resuelven repetidamente:

- Calcular $f(10)$ requiere evaluar $f(1), f(2), \ldots, f(9)$.
- Calcular $f(9)$ (uno de los subproblemas de $f(10)$) requiere evaluar $f(1), f(2), \ldots, f(8)$.
- Por lo tanto, solo desde $f(10)$, los valores $f(1), \ldots, f(8)$ se computan **al menos dos veces**.
- Pero cada uno de esos cómputos a su vez recalcula *sus* subproblemas, generando una cascada exponencial de recálculos.

Este es el escenario ideal para DP.

#### Enfoque Bottom-Up

En lugar de resolver recursivamente (top-down), calculamos los valores de $f$ en **orden ascendente**: primero $f(1)$, luego $f(2)$, luego $f(3)$, etc. Cuando necesitamos $f(k)$ para calcular $f(n)$, el valor ya está disponible en la tabla.

#### Recurrencia

$$dp[0] = 0, \quad dp[1] = 1$$

$$dp[n] = \min_{1 \leq k \leq n-1} \left\{ 2 \cdot dp[k] + 2^{n-k} - 1 \right\}, \quad n \geq 2$$

Adicionalmente, se almacena $\text{splits}[n] = k^*$, el valor de $k$ que alcanza el mínimo para cada $n$. Esto permite reconstruir la solución (la secuencia de movimientos) posteriormente.

#### Pseudocódigo

```plaintext
función HANOI_DP(n):
    // Inicialización
    crear arreglos dp[0..n] y splits[0..n]
    dp[0] ← 0
    dp[1] ← 1
    splits[1] ← 0

    // Llenar tabla bottom-up
    para i desde 2 hasta n:
        dp[i] ← ∞
        para k desde 1 hasta i-1:
            costo ← 2 * dp[k] + 2^(i-k) - 1
            si costo < dp[i]:
                dp[i] ← costo
                splits[i] ← k

    retornar dp[n], splits
```

**Ejemplo paso a paso para $n = 5$:**

| $i$ | $k$ evaluados | Valores $2 \cdot dp[k] + 2^{i-k} - 1$ | $dp[i]$ | $k^*$ |
|:---:|:---:|:---:|:---:|:---:|
| 2 | 1 | $2(1) + 2^1 - 1 = 3$ | 3 | 1 |
| 3 | 1, 2 | $2(1) + 3 = 5$; $\;2(3) + 1 = 7$ | 5 | 1 |
| 4 | 1, 2, 3 | $2(1) + 7 = 9$; $\;2(3) + 3 = 9$; $\;2(5) + 1 = 11$ | 9 | 1 |
| 5 | 1, 2, 3, 4 | $2(1)+15=17$; $\;2(3)+7=13$; $\;2(5)+3=13$; $\;2(9)+1=19$ | 13 | 2 |

### 3.b Justificación de aplicabilidad de Programación Dinámica

Para que un problema sea resoluble eficientemente mediante DP, debe satisfacer dos propiedades fundamentales:

#### Subestructura óptima

La solución óptima para $n$ discos se construye a partir de soluciones óptimas para subproblemas más pequeños. Específicamente, si $k^*$ es el split óptimo para $n$ discos, entonces:

$$f(n) = 2 \cdot f(k^*) + 2^{n-k^*} - 1$$

El valor $f(k^*)$ **debe** ser la solución óptima para $k^*$ discos. Si existiera una mejor solución $f'(k^*) < f(k^*)$, entonces $2 \cdot f'(k^*) + 2^{n-k^*} - 1 < f(n)$, lo cual contradice la optimalidad de $f(n)$.

Esto es una demostración estándar de subestructura óptima por contradicción: la optimalidad del problema global implica la optimalidad de cada subproblema involucrado.

#### Subproblemas traslapados

Esta es la propiedad que hace que DP sea **dramáticamente superior** a DaC sin memoización. Analicemos la estructura de dependencias:

Para calcular $dp[n]$, necesitamos $dp[1], dp[2], \ldots, dp[n-1]$.

En el enfoque DaC, esto genera un árbol de recursión donde:

- $dp[n]$ genera llamadas para $dp[1], \ldots, dp[n-1]$.
- $dp[n-1]$ genera llamadas para $dp[1], \ldots, dp[n-2]$.
- $dp[n-2]$ genera llamadas para $dp[1], \ldots, dp[n-3]$.
- Y así sucesivamente...

El número total de veces que se computa $dp[k]$ crece exponencialmente:

- $dp[1]$ se computa $2^{n-2}$ veces.
- $dp[2]$ se computa $2^{n-3}$ veces.
- En general, $dp[k]$ se computa $2^{n-k-1}$ veces para $k \leq n - 2$.

Con DP bottom-up, **cada subproblema se resuelve exactamente una vez** y su resultado se almacena en la tabla para uso futuro. La tabla tiene $n + 1$ entradas, y cada una se calcula en tiempo proporcional a su índice.

#### Ejemplo concreto del traslape

Consideremos $n = 6$. El DaC realiza $50$ operaciones. El DP realiza $31$. Para $n = 22$:

| Algoritmo | Operaciones |
|:---:|:---:|
| DaC | 3,372,989 |
| DP | 543 |

El DP es **6,211 veces** más eficiente en conteo de operaciones para $n = 22$, y esta brecha crece exponencialmente con $n$.

### 3.c Análisis teórico de complejidad (DP)

#### Conteo de operaciones

El algoritmo DP tiene dos ciclos anidados:

- **Ciclo externo**: $i$ recorre de $2$ a $n$ → exactamente $n - 1$ iteraciones.
- **Ciclo interno**: para cada $i$, $k$ recorre de $1$ a $i - 1$ → exactamente $i - 1$ iteraciones.

El número total de iteraciones del ciclo interno es:

$$\sum_{i=2}^{n} (i - 1) = \sum_{j=1}^{n-1} j = \frac{(n-1) \cdot n}{2}$$

#### Derivación paso a paso

Expandamos la suma:

$$\sum_{j=1}^{n-1} j = 1 + 2 + 3 + \cdots + (n-1)$$

Aplicando la fórmula de Gauss para la suma de los primeros $m$ enteros positivos, $\sum_{j=1}^{m} j = \frac{m(m+1)}{2}$, con $m = n - 1$:

$$\sum_{j=1}^{n-1} j = \frac{(n-1) \cdot ((n-1) + 1)}{2} = \frac{(n-1) \cdot n}{2} = \frac{n^2 - n}{2}$$

#### Trabajo por iteración

En cada iteración del ciclo interno se realizan las siguientes operaciones:

1. **Cálculo del costo**: $\text{costo} = 2 \cdot dp[k] + 2^{i-k} - 1$ — una multiplicación, una exponenciación, una resta y una suma. La exponenciación $2^{i-k}$ se puede calcular en $O(1)$ mediante operaciones de bits (shift) o usando una tabla precalculada.
2. **Comparación**: $\text{costo} < dp[i]$ — una operación.
3. **Posible asignación**: si la comparación es verdadera, se actualizan $dp[i]$ y $\text{splits}[i]$ — dos operaciones.

Cada iteración realiza $O(1)$ trabajo. Por lo tanto, el número total de operaciones es:

$$T_{\text{DP}}(n) = \Theta\left(\frac{n^2 - n}{2}\right) = \Theta\left(\frac{n^2}{2}\right)$$

Dado que las constantes multiplicativas no afectan la notación asintótica:

$$\boxed{T_{\text{DP}}(n) = \Theta(n^2)}$$

#### Análisis más detallado del conteo de operaciones

En nuestra implementación, contamos operaciones de la siguiente forma:
- Se cuenta **1 operación** por cada comparación (`costo < dp[i]`).
- Se cuentan **2 operaciones adicionales** cuando la comparación es verdadera (asignaciones a `dp[i]` y `splits[i]`).

Sea $A(n)$ el número total de asignaciones que ocurren. En el peor caso, cada comparación resulta en una asignación (el costo siempre es menor que el mínimo actual). En el mejor caso, solo la primera comparación de cada $i$ produce una asignación. En cualquier caso:

$$\frac{n(n-1)}{2} \leq T_{\text{DP}}(n) \leq \frac{3n(n-1)}{2}$$

Ambas cotas son $\Theta(n^2)$, lo que confirma la complejidad cuadrática independientemente de los patrones de actualización.

#### Complejidad espacial

El algoritmo utiliza:

- Un arreglo $dp[0 \ldots n]$ de tamaño $n + 1$.
- Un arreglo $\text{splits}[0 \ldots n]$ de tamaño $n + 1$.

$$\boxed{S_{\text{DP}}(n) = \Theta(n)}$$

No se usa recursión, por lo que no hay costo adicional de pila.

---

## 4. Análisis Empírico

### 4.a Entradas de prueba

Las mediciones empíricas se realizan con las **mismas 30 entradas para ambos algoritmos**:

$$n = 1, 2, 3, \ldots, 30$$

Esto da exactamente **30 instancias de prueba** por algoritmo, evaluadas bajo las mismas condiciones.

Para el algoritmo DaC, los valores grandes de $n$ son costosos por su complejidad exponencial $\Theta(2^n)$:

| Rango de $n$ | Operaciones DaC aproximadas | Tiempo aprox. |
|:---:|:---:|:---:|
| $n \leq 22$ | $\leq 3{,}372{,}989$ | $< 0.2$ s |
| $n = 25$ | $\approx 27 \times 10^6$ | $\sim 2$ s |
| $n = 28$ | $\approx 214 \times 10^6$ | $\sim 15$ s |
| $n = 30$ | $\approx 856 \times 10^6$ | $\sim 60$ s |

A pesar del costo, se mantienen las 30 entradas para cumplir el requerimiento de usar las mismas entradas para ambos algoritmos, lo cual permite una comparación directa y justa del comportamiento de cada técnica de diseño.

Para garantizar mediciones de tiempo precisas, se usan múltiples repeticiones:
- $n < 12$: 1,000 repeticiones para DP y DaC.
- $12 \leq n < 18$: 10 repeticiones para DaC, 1,000 para DP.
- $n \geq 18$: 1 repetición para DaC (tiempo suficientemente medible), 100–1,000 para DP.

### 4.b Descripción de las gráficas

El programa genera 4 gráficas almacenadas en el directorio `plots/`:

1. **`tiempo_ejecucion.png`** — Tiempo de ejecución vs $n$ (escala logarítmica en el eje $y$) para ambos algoritmos con $n = 1, \ldots, 30$. Se observa claramente el crecimiento exponencial del DaC frente al crecimiento cuadrático (casi plano en escala logarítmica) del DP.

2. **`conteo_operaciones.png`** — Conteo de operaciones básicas vs $n$ (escala logarítmica en $y$) para $n = 1, \ldots, 30$. Similar a la gráfica anterior pero midiendo operaciones en lugar de tiempo, lo que elimina variabilidad por factores del sistema.

3. **`validacion_teorica_dp.png`** — Validación del ajuste $\Theta(n^2)$ para el DP. Se grafica el conteo empírico de operaciones junto con la curva $c \cdot n^2$ ajustada por mínimos cuadrados. La coincidencia visual confirma la predicción teórica.

4. **`movimientos_optimos.png`** — Número de movimientos óptimos con 4 estacas vs los $2^n - 1$ movimientos del Hanoi clásico con 3 estacas (escala logarítmica). Ilustra el beneficio de la estaca adicional.

### 4.c Comparación teórico vs empírico

#### Validación del análisis DP

La predicción teórica establece que $T_{\text{DP}}(n) = \Theta(n^2)$. Para validarlo empíricamente, calculamos la constante de ajuste $c$ tal que $T_{\text{DP}}(n) \approx c \cdot n^2$ mediante regresión por mínimos cuadrados:

$$c = \frac{\sum_{i} \text{ops}_i \cdot n_i^2}{\sum_{i} n_i^4} \approx 1.166$$

La tabla siguiente muestra la razón $\text{ops}/n^2$ para valores seleccionados (dentro del rango de prueba $n = 1, \ldots, 30$):

| $n$ | Operaciones | $n^2$ | $\text{ops}/n^2$ |
|:---:|:---:|:---:|:---:|
| 5 | 20 | 25 | 0.800 |
| 10 | 97 | 100 | 0.970 |
| 15 | 237 | 225 | 1.053 |
| 20 | 442 | 400 | 1.105 |
| 25 | 714 | 625 | 1.142 |
| 30 | 1,055 | 900 | 1.172 |

La razón $\text{ops}/n^2$ converge a un valor cercano a $1.2$, confirmando el comportamiento cuadrático. La variación leve para $n$ pequeños se debe a los efectos de los términos de orden inferior que son despreciables asintóticamente.

#### Validación del análisis DaC

La predicción teórica establece que $T_{\text{DaC}}(n) = \Theta(2^n)$. Si esto es correcto, la razón $T(n) / T(n-1)$ debería converger a $2$. Los datos empíricos lo confirman:

| $n$ | Operaciones DaC | $T(n) / T(n-1)$ |
|:---:|:---:|:---:|
| 5 | 24 | 2.182 |
| 8 | 204 | 2.020 |
| 10 | 822 | 2.005 |
| 12 | 3,292 | 2.001 |
| 15 | 26,350 | 2.000 |
| 18 | 210,810 | 2.000 |
| 20 | 843,246 | 2.000 |
| 22 | 3,372,989 | 2.000 |

A partir de $n \geq 15$, la razón es exactamente $2.000$ (hasta la precisión de la medición), lo que es evidencia contundente de que $T_{\text{DaC}}(n) = \Theta(2^n)$.

#### Comparación de tiempos de ejecución

Para $n = 22$ (el valor máximo medido para DaC):

| Métrica | DP | DaC | Factor |
|:---:|:---:|:---:|:---:|
| Operaciones | 543 | 3,372,989 | $\approx 6{,}211\times$ |
| Tiempo | $\sim 10^{-5}$ s | $\sim 0.19$ s | $\approx 19{,}000\times$ |

El factor de aceleración (*speedup*) en tiempo es aún mayor que en operaciones debido al overhead adicional de las llamadas recursivas en DaC (creación de marcos de pila, paso de parámetros). En DP, el algoritmo ejecuta ciclos simples sin recursión, lo cual es más eficiente en la práctica por las optimizaciones de caché y predicción de saltos del procesador.

#### Discusión de factores constantes

La diferencia entre el speedup en operaciones ($\sim 6{,}200\times$) y en tiempo ($\sim 19{,}000\times$) se explica por:

1. **Overhead de recursión**: Cada llamada recursiva en DaC implica push/pop en la pila de llamadas, paso de argumentos, y creación del marco de activación. Esto añade un costo constante por llamada que no se captura en el conteo de operaciones.
2. **Localidad de caché**: DP accede a un arreglo contiguo en memoria, lo que aprovecha la caché del procesador. DaC accede a datos dispersos en los marcos de pila.
3. **Predicción de saltos**: Los ciclos simples del DP son predecibles para el procesador. Las llamadas recursivas del DaC causan más fallos de predicción.

---

## 5. Comparación Final: DaC vs DP

### Tabla comparativa

| Criterio | DaC sin memoización | DP Bottom-Up |
|:---|:---:|:---:|
| **Complejidad temporal** | $\Theta(2^n)$ | $\Theta(n^2)$ |
| **Complejidad espacial** | $O(n)$ (pila de recursión) | $O(n)$ (arreglos) |
| **Tipo de crecimiento** | Exponencial | Polinomial (cuadrático) |
| **Subproblemas redundantes** | Sí — cada $dp[k]$ se resuelve $\sim 2^{n-k}$ veces | No — cada $dp[k]$ se calcula exactamente una vez |
| **Factible para $n = 30$** | Sí, con dificultad ($\sim 856 \times 10^6$ operaciones, ~60 s) | Sí (1,055 operaciones, < 1 ms) |
| **Factible para $n = 100$** | Absolutamente no | Sí (aprox. 11,700 operaciones) |
| **Resultado correcto** | Sí | Sí (idéntico) |
| **Reconstrucción de solución** | No directamente | Sí, mediante tabla $\text{splits}[]$ |
| **Dificultad de implementación** | Baja (recursión directa) | Baja (dos ciclos anidados) |

### ¿Cuándo es apropiado cada enfoque?

**DaC sin memoización** sería aceptable únicamente para:
- Valores muy pequeños de $n$ (digamos $n \leq 10$) donde la diferencia es imperceptible.
- Fines didácticos, para ilustrar cómo la recursión sin memoización genera explosión exponencial.

**DP Bottom-Up** es la elección correcta en todos los demás casos:
- El mismo resultado correcto.
- Complejidad cuadrática en vez de exponencial.
- Permite calcular $f(n)$ para valores arbitrariamente grandes de $n$ (la limitación práctica es el tamaño de los enteros, no el tiempo).
- La tabla de splits permite reconstruir la secuencia completa de movimientos.

### ¿Por qué DP es dramáticamente superior?

La diferencia fundamental radica en el **traslape de subproblemas**. El DaC trata cada llamada recursiva como un problema independiente y fresco, sin recordar que ya resolvió ese mismo subproblema. El DP reconoce que la estructura del problema es un **grafo acíclico dirigido (DAG)** de dependencias, no un árbol:

- **Árbol de recursión (DaC)**: $\Theta(2^n)$ nodos — los mismos subproblemas aparecen repetidamente como hojas y nodos internos.
- **DAG de dependencias (DP)**: $n$ nodos — cada subproblema aparece exactamente una vez, y se resuelve en orden topológico.

El paso de exponencial a cuadrático es una de las ganancias más impresionantes que la programación dinámica puede ofrecer. Para $n = 35$, la diferencia es de un factor de $\sim 2 \times 10^7$.

---

## 6. Fuentes

1. **Frame, J. S.** (1941). "Solution to Advanced Problem 3918." *American Mathematical Monthly*, 48(3), 216–217. — Formulación original del algoritmo Frame-Stewart.

2. **Stewart, B. M.** (1941). "Solution to Advanced Problem 3918." *American Mathematical Monthly*, 48(3), 217–219. — Solución independiente al mismo problema.

3. **Bousch, T.** (2014). "La quatrième tour de Hanoï." *Bulletin of the Belgian Mathematical Society - Simon Stevin*, 21(5), 895–912. — Demostración de que el algoritmo de Frame-Stewart es óptimo para 4 estacas.

4. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C.** (2022). *Introduction to Algorithms* (4th ed.). MIT Press. — Referencia general para análisis de algoritmos, recurrencias, Divide and Conquer, y Programación Dinámica (Capítulos 4, 14, 15).

5. **Hinz, A. M., Klavžar, S., & Petr, C.** (2018). *The Tower of Hanoi — Myths and Maths* (2nd ed.). Birkhäuser. — Tratamiento matemático completo de las Torres de Hanoi y sus variantes.

6. **Szegedy, M.** (1999). "In how many steps the k peg version of the Towers of Hanoi game can be solved?" *STACS 1999*, Lecture Notes in Computer Science, 1563, 356–361. — Análisis de la versión general con $k$ estacas.
