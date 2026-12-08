# Apuntes de Preparación Docente: Integrales desde 0 (2.º Bachillerato Ciencias)

> **Propósito:** Guía rápida de estudio y preparación para el profesor antes de impartir una clase de **2 horas desde cero** en **2.º de Bachillerato de Ciencias (PAU / EvAU)**, incluyendo el mapa completo del tema para anticipar dudas y continuar en sesiones posteriores.

---

## 1. Mapa del Tema en 2.º Bachillerato Ciencias (Qué entra y qué NO)

En 2.º de Bachillerato de Ciencias (Matemáticas II), el cálculo integral se divide en dos grandes bloques. En una **primera clase de 2 horas desde 0**, el objetivo realista y óptimo es cubrir al 100 % el **Nivel 1** y el **Nivel 2**, dejando el resto para las sesiones siguientes:

| Bloque | Contenidos exigibles en PAU / EvAU | ¿Cuándo se da? |
| :--- | :--- | :--- |
| **Nivel 1: Fundamentos e Inmediatas** | Primitiva, $+C$, linealidad, prohibiciones, tabla básica, trucos algebraicos previos, cálculo de $C$ con condición inicial. | **Clase 1 (Hora 1)** |
| **Nivel 2: Casi Inmediatas** | Regla de la cadena inversa por ajuste de constantes ($u^n u'$, $u'/u$, $e^u u'$, trigonométricas compuestas, $\arctan$ y $\arcsin$ camuflados). | **Clase 1 (Hora 2)** |
| **Nivel 3: Métodos de Integración** | Cambio de variable (lineal, raíz, exponencial), integración por partes (ALPES y cíclicas), integrales racionales (división + fracciones simples). | **Clases 2 y 3** |
| **Nivel 4: Integral Definida y Aplicaciones** | Regla de Barrow, cálculo de áreas bajo curva y entre dos curvas, volumen de revolución ($\pi\int_a^b [f(x)]^2\,dx$), Teorema Fundamental del Cálculo (derivar integrales). | **Clase 4** |

> **Qué NO entra en 2.º Bachillerato (no pierdas tiempo aquí):** integrales impropias ($+\infty$ o discontinuidades asintóticas), funciones hiperbólicas ($\sinh, \cosh$), sustituciones trigonométricas complejas tipo Weierstrass ($\tan(x/2)$), ni integrales múltiples.

---

## 2. Prerrequisito del Minuto 0: Derivadas que hay que tener frescas

Si el alumno duda derivando, no puede integrar. Conviene comprobar al inicio estas **5 derivadas críticas** (son las que más fallan al ir marcha atrás):

1. $(x^n)' = n x^{n-1}$ — especialmente con exponentes negativos y fraccionarios: $\left(\frac{1}{x}\right)' = -\frac{1}{x^2}$ y $(\sqrt{x})' = \frac{1}{2\sqrt{x}}$.
2. $(\ln x)' = \frac{1}{x}$ y $(\ln u)' = \frac{u'}{u}$.
3. $(e^u)' = e^u \cdot u'$ y $(a^u)' = a^u \cdot \ln a \cdot u'$.
4. $(\sin u)' = \cos u \cdot u'$ y $(\cos u)' = -\sin u \cdot u'$ *(el signo menos al derivar el coseno es la fuente número 1 de errores de signo al integrar)*.
5. $(\arctan u)' = \frac{u'}{1+u^2}$ y $(\arcsin u)' = \frac{u'}{\sqrt{1-u^2}}$.

---

## 3. Hora 1: Primitiva, Propiedades e Integrales Inmediatas

### 3.1. Concepto de primitiva, $+C$ y notación

* **Definición:** $F(x)$ es una **primitiva** (o antiderivada) de $f(x)$ si se cumple $F'(x) = f(x)$.
* **Cómo explicarlo en 30 segundos:** Integrar es la operación inversa de derivar. Si conocemos la velocidad instantánea $v(t)$ de un móvil, integrar nos devuelve la posición $x(t)$.
* **¿Por qué siempre sumamos $+C$?** Porque la derivada de cualquier constante $C \in \mathbb{R}$ es $0$. Si $F(x) = x^2$ deriva a $2x$, entonces $x^2 + 3$, $x^2 - 7$ o $x^2 + \pi$ también derivan a $2x$. Geométricamente, $+C$ representa **la misma curva desplazada verticalmente** (una familia infinita de primitivas):
  $$\int f(x)\,dx = F(x) + C, \qquad C \in \mathbb{R}$$
* **Qué significa $dx$:** En una primera clase basta con explicar que $\int$ y $dx$ funcionan como un «paréntesis de apertura y cierre» que indica **respecto a qué variable estamos integrando**. (Si preguntan más: representa el ancho infinitesimal de los rectángulos bajo la curva al sumar áreas).

### 3.2. Linealidad y los 4 errores prohibidos

* **Lo que SÍ se puede hacer (linealidad):**
  * Separar sumas y restas: $\displaystyle \int [f(x) \pm g(x)]\,dx = \int f(x)\,dx \pm \int g(x)\,dx$.
  * Sacar constantes multiplicando: $\displaystyle \int k\cdot f(x)\,dx = k\int f(x)\,dx \quad (k \in \mathbb{R})$.
* **Las 4 prohibiciones absolutas (córtalas de raíz el primer día):**
  1. ❌ **No existe regla del producto:** $\int f(x)\cdot g(x)\,dx \neq \int f(x)\,dx \cdot \int g(x)\,dx$.
  2. ❌ **No existe regla del cociente:** $\int \frac{f(x)}{g(x)}\,dx \neq \frac{\int f(x)\,dx}{\int g(x)\,dx}$.
  3. ❌ **Nunca saques una $x$ fuera de la integral:** solo entran y salen **números**.
  4. ❌ **No olvides el valor absoluto en el logaritmo:** $\int \frac{1}{x}\,dx = \ln|x| + C$, porque $\frac{1}{x}$ existe para $x < 0$ y $(\ln|x|)' = \frac{1}{x}$ en todo $\mathbb{R}\setminus\{0\}$.

### 3.3. Tabla Maestra de Integrales Inmediatas (2.º Bachillerato Ciencias)

| Familia | Forma Simple (con $x$) | Forma Compuesta (con $u = u(x)$) |
| :--- | :--- | :--- |
| **Constante** | $\int k\,dx = kx + C$ | — |
| **Potencia ($n \neq -1$)** | $\int x^n\,dx = \frac{x^{n+1}}{n+1} + C$ | $\int u^n \cdot u'\,dx = \frac{u^{n+1}}{n+1} + C$ |
| **Logaritmo ($n = -1$)** | $\int \frac{1}{x}\,dx = \ln\lvert x\rvert + C$ | $\int \frac{u'}{u}\,dx = \ln\lvert u\rvert + C$ |
| **Exponencial base $e$** | $\int e^x\,dx = e^x + C$ | $\int e^u \cdot u'\,dx = e^u + C$ |
| **Exponencial base $a$** | $\int a^x\,dx = \frac{a^x}{\ln a} + C \;\;(a>0, a\neq 1)$ | $\int a^u \cdot u'\,dx = \frac{a^u}{\ln a} + C$ |
| **Seno** | $\int \sin x\,dx = -\cos x + C$ | $\int \sin(u)\cdot u'\,dx = -\cos(u) + C$ |
| **Coseno** | $\int \cos x\,dx = \sin x + C$ | $\int \cos(u)\cdot u'\,dx = \sin(u) + C$ |
| **Secante cuadrado** | $\int \frac{dx}{\cos^2 x} = \int (1+\tan^2 x)\,dx = \tan x + C$ | $\int \frac{u'}{\cos^2 u}\,dx = \tan u + C$ |
| **Cosecante cuadrado** | $\int \frac{dx}{\sin^2 x} = \int (1+\cot^2 x)\,dx = -\cot x + C$ | $\int \frac{u'}{\sin^2 u}\,dx = -\cot u + C$ |
| **Arcotangente** | $\int \frac{dx}{1+x^2} = \arctan x + C$ | $\int \frac{u'}{a^2 + u^2}\,dx = \frac{1}{a}\arctan\left(\frac{u}{a}\right) + C$ |
| **Arcoseno** | $\int \frac{dx}{\sqrt{1-x^2}} = \arcsin x + C$ | $\int \frac{u'}{\sqrt{a^2 - u^2}}\,dx = \arcsin\left(\frac{u}{a}\right) + C$ |

> **Regla de oro para el alumno:** *«Si dudas de una integral, **deriva tu respuesta**; tienes la solución del examen delante de ti».*

### 3.4. Los 5 trucos algebraicos previos (antes de integrar)

Muchísimas integrales de examen parecen difíciles, pero son inmediatas tras **arreglar el integrando con álgebra de 4.º ESO**:

1. **Pasar raíces y denominadores a exponente** ($\sqrt[n]{x^m} = x^{m/n}$ y $\frac{1}{x^k} = x^{-k}$):
   $$\int \left(4x^3 - 6x + \frac{5}{x^2} - \sqrt{x}\right)\,dx = \int \left(4x^3 - 6x + 5x^{-2} - x^{1/2}\right)\,dx = x^4 - 3x^2 - \frac{5}{x} - \frac{2}{3}\sqrt{x^3} + C$$
2. **Desarrollar productos o potencias de binomios:**
   $$\int (x-1)(2x+3)\,dx = \int (2x^2 + x - 3)\,dx = \frac{2}{3}x^3 + \frac{1}{2}x^2 - 3x + C$$
3. **Separar una fracción cuando abajo hay un solo término (monomio):**
   $$\int \frac{2x^3 - 5x + \sqrt{x}}{x^2}\,dx = \int \left(\frac{2x^3}{x^2} - \frac{5x}{x^2} + \frac{x^{1/2}}{x^2}\right)\,dx = \int \left(2x - \frac{5}{x} + x^{-3/2}\right)\,dx = x^2 - 5\ln|x| - \frac{2}{\sqrt{x}} + C$$
4. **Agrupar exponenciales con el mismo exponente:**
   $$\int 2^x \cdot 3^x\,dx = \int (2\cdot 3)^x\,dx = \int 6^x\,dx = \frac{6^x}{\ln 6} + C$$
5. **Sumar y restar en el numerador (truco estrella cuando grado arriba = grado abajo):**
   $$\int \frac{x}{x+1}\,dx = \int \frac{x+1-1}{x+1}\,dx = \int \left(1 - \frac{1}{x+1}\right)\,dx = x - \ln|x+1| + C$$
   $$\int \frac{x^2}{x^2+1}\,dx = \int \frac{x^2+1-1}{x^2+1}\,dx = \int \left(1 - \frac{1}{1+x^2}\right)\,dx = x - \arctan x + C$$

### 3.5. Problema de valor inicial (calcular $C$)

**Enunciado típico de examen:** *«Halla la primitiva $F(x)$ de $f(x) = 3x^2 - \frac{2}{x} + e^x$ cuya gráfica pasa por el punto $P(1, e)$».*
1. Integramos: $F(x) = x^3 - 2\ln|x| + e^x + C$.
2. Imponemos $F(1) = e$: $1^3 - 2\ln 1 + e^1 + C = e \implies 1 - 0 + e + C = e \implies C = -1$.
3. Solución única: $F(x) = x^3 - 2\ln|x| + e^x - 1$.

---

## 4. Hora 2: Integrales Casi Inmediatas (Regla de la Cadena Inversa)

### 4.1. Cómo introducir el concepto sin bloquear al alumno

Empieza preguntando al revés:
> *«Deriva $y = (x^3 + 5)^8$»* $\longrightarrow$ $y' = 8(x^3+5)^7 \cdot \mathbf{3x^2}$.

Señala el factor $\mathbf{3x^2}$: al derivar una función compuesta, la regla de la cadena «escupe» fuera la derivada de lo de dentro ($u'$). Por tanto, al integrar marcha atrás, **$u'$ tiene que estar multiplicando dentro de la integral para poder recogerlo**.

**Algoritmo en 3 pasos (ajuste de constantes):**
1. **Identifica** la función interna $u(x)$ y calcula mentalmente su derivada $u'(x)$.
2. **Compara** $u'(x)$ con lo que acompaña en la integral:
   * Si coincide exactamente $\to$ aplica la tabla compuesta directamente.
   * Si solo falta (o sobra) un **número constante** $k \neq 0$ $\to$ multiplica dentro por $k$ y compensa fuera dividiendo por $\frac{1}{k}$.
   * Si falta una expresión con $x$ $\to$ **PROHIBIDO inventar $x$**; entonces no es casi inmediata y requiere otro método (cambio de variable o partes).

### 4.2. Los 4 subtipos clave (con ejemplos resueltos de nivel examen)

#### Subtipo A: Potencias y raíces compuestas $\int u^n \cdot u'\,dx = \frac{u^{n+1}}{n+1} + C$
* $\displaystyle \int (2x+1)^4\,dx = \frac{1}{2}\int 2(2x+1)^4\,dx = \frac{1}{2}\cdot\frac{(2x+1)^5}{5} + C = \mathbf{\frac{(2x+1)^5}{10} + C}$
* $\displaystyle \int x\sqrt{1-x^2}\,dx = -\frac{1}{2}\int (-2x)(1-x^2)^{1/2}\,dx = -\frac{1}{2}\cdot\frac{(1-x^2)^{3/2}}{3/2} + C = \mathbf{-\frac{1}{3}\sqrt{(1-x^2)^3} + C}$
* $\displaystyle \int \frac{\ln x}{x}\,dx = \int (\ln x)^1 \cdot \frac{1}{x}\,dx = \mathbf{\frac{(\ln x)^2}{2} + C}$ *(clásico de examen: $u = \ln x$, $u' = 1/x$)*
* $\displaystyle \int \sin^3 x \cdot \cos x\,dx = \int (\sin x)^3 \cdot \cos x\,dx = \mathbf{\frac{\sin^4 x}{4} + C}$

#### Subtipo B: Logaritmo neperiano $\int \frac{u'}{u}\,dx = \ln|u| + C$
* $\displaystyle \int \frac{1}{3-2x}\,dx = -\frac{1}{2}\int \frac{-2}{3-2x}\,dx = \mathbf{-\frac{1}{2}\ln|3-2x| + C}$
* $\displaystyle \int \frac{x}{x^2+4}\,dx = \frac{1}{2}\int \frac{2x}{x^2+4}\,dx = \mathbf{\frac{1}{2}\ln(x^2+4) + C}$ *(aquí $|x^2+4| = x^2+4 > 0$ siempre)*
* $\displaystyle \int \tan x\,dx = \int \frac{\sin x}{\cos x}\,dx = -\int \frac{-\sin x}{\cos x}\,dx = \mathbf{-\ln|\cos x| + C}$
* $\displaystyle \int \frac{\sin x - \cos x}{\sin x + \cos x}\,dx = -\int \frac{\cos x - \sin x}{\sin x + \cos x}\,dx = \mathbf{-\ln|\sin x + \cos x| + C}$
* $\displaystyle \int \frac{1}{x\ln x}\,dx = \int \frac{1/x}{\ln x}\,dx = \mathbf{\ln|\ln x| + C}$ *(otro clásico de examen: reescribir $\frac{1}{x}$ en el numerador)*

#### Subtipo C: Exponenciales y trigonométricas compuestas
* $\displaystyle \int e^{5x}\,dx = \frac{1}{5}\int 5e^{5x}\,dx = \mathbf{\frac{1}{5}e^{5x} + C}$
* $\displaystyle \int x^3 \cos(x^4 - 3)\,dx = \frac{1}{4}\int 4x^3 \cos(x^4 - 3)\,dx = \mathbf{\frac{1}{4}\sin(x^4 - 3) + C}$
* $\displaystyle \int \frac{\sin(\sqrt{x})}{\sqrt{x}}\,dx = 2\int \sin(\sqrt{x})\cdot \frac{1}{2\sqrt{x}}\,dx = \mathbf{-2\cos(\sqrt{x}) + C}$
* $\displaystyle \int \frac{e^{\arctan x}}{1+x^2}\,dx = \int e^{\arctan x} \cdot \frac{1}{1+x^2}\,dx = \mathbf{e^{\arctan x} + C}$

#### Subtipo D: Arcotangente y arcoseno camuflados
> **Fórmulas cómodas para 2.º Bachillerato:**
> $$\int \frac{u'}{a^2 + u^2}\,dx = \frac{1}{a}\arctan\left(\frac{u}{a}\right) + C \qquad \text{y} \qquad \int \frac{u'}{\sqrt{a^2 - u^2}}\,dx = \arcsin\left(\frac{u}{a}\right) + C$$
*(Si el profesor de su instituto exige convertirlo a $1+u^2$ sacando $a^2$ factor común, el resultado es idéntico).*

* $\displaystyle \int \frac{e^x}{1 + e^{2x}}\,dx = \int \frac{e^x}{1 + (e^x)^2}\,dx = \mathbf{\arctan(e^x) + C}$ *(ojo: $e^{2x} = (e^x)^2$)*
* $\displaystyle \int \frac{x}{1 + x^4}\,dx = \frac{1}{2}\int \frac{2x}{1 + (x^2)^2}\,dx = \mathbf{\frac{1}{2}\arctan(x^2) + C}$
* $\displaystyle \int \frac{1}{9 + 4x^2}\,dx = \frac{1}{2}\int \frac{2}{3^2 + (2x)^2}\,dx = \frac{1}{2}\cdot\frac{1}{3}\arctan\left(\frac{2x}{3}\right) + C = \mathbf{\frac{1}{6}\arctan\left(\frac{2x}{3}\right) + C}$
* $\displaystyle \int \frac{1}{\sqrt{9 - 4x^2}}\,dx = \frac{1}{2}\int \frac{2}{\sqrt{3^2 - (2x)^2}}\,dx = \mathbf{\frac{1}{2}\arcsin\left(\frac{2x}{3}\right) + C}$

---

## 5. Visión Completa de 2.º Bachillerato Ciencias (Para tus clases siguientes)

Resumen ejecutivo para que tengas todo el tema en la cabeza por si el alumno pregunta hacia dónde va la asignatura:

### 5.1. Cambio de Variable (Sustitución)
Se usa cuando **no es casi inmediata** porque falta o sobra una $x$, o hay raíces molestas:
* **Lineal o raíz:** $\int x\sqrt{x+1}\,dx$. Cambio $t = \sqrt{x+1} \implies t^2 = x+1 \implies x = t^2 - 1,\; dx = 2t\,dt$:
  $$\int (t^2-1)\cdot t \cdot 2t\,dt = 2\int (t^4 - t^2)\,dt = \frac{2}{5}(x+1)^{5/2} - \frac{2}{3}(x+1)^{3/2} + C$$
* **Exponencial sin derivada arriba:** $\int \frac{1}{e^x + 1}\,dx$. Cambio $t = e^x \implies dt = e^x\,dx \implies dx = \frac{dt}{t}$.

### 5.2. Integración por Partes
Fórmula: $\displaystyle \int u\,dv = u\cdot v - \int v\,du$. Regla mnemotécnica para elegir $u$: **ALPES** (**A**rcos, **L**ogaritmos, **P**olinomios, **E**xponenciales, **S**enos/cosenos).
* **Producto polinomio $\times$ exponencial/trigonométrica:** $\int x e^x\,dx$ ($u=x$, $dv=e^x\,dx$) $\implies \mathbf{x e^x - e^x + C}$.
* **Logaritmo o arco suelto (truco $dv = 1\,dx$):** $\int \ln x\,dx$ ($u = \ln x$, $dv = dx$) $\implies \mathbf{x\ln x - x + C}$.
* **Cíclica (exponencial $\times$ seno/coseno):** en $\int e^x\cos(2x)\,dx$ se aplica partes dos veces en el mismo sentido hasta que reaparece la integral original $I$, se pasa al primer miembro y se despeja: $\mathbf{\frac{e^x}{5}(\cos 2x + 2\sin 2x) + C}$.

### 5.3. Integrales Racionales $\int \frac{P(x)}{Q(x)}\,dx$
1. **Si $\deg P \ge \deg Q$:** dividir los polinomios primero: $\frac{P(x)}{Q(x)} = C(x) + \frac{R(x)}{Q(x)}$.
2. **Factorizar $Q(x)$** (Ruffini / fórmula cuadrática) y descomponer en fracciones simples:
   * Raíces reales simples: $\frac{A}{x-r_1} + \frac{B}{x-r_2} \to$ logaritmos.
   * Raíz real múltiple $(x-r)^k$: $\frac{A_1}{x-r} + \frac{A_2}{(x-r)^2} + \dots \to$ logaritmo + potencias.
   * Factor cuadrático irreducible $(x^2+px+q)$: $\frac{Mx+N}{x^2+px+q} \to$ completar cuadrado para separar en $\ln$ + $\arctan$.
* *Ejemplo rápido:* $\int \frac{3x+1}{x^2-x-2}\,dx = \int \left(\frac{7/3}{x-2} + \frac{2/3}{x+1}\right)\,dx = \frac{7}{3}\ln|x-2| + \frac{2}{3}\ln|x+1| + C$.

### 5.4. Integral Definida, Regla de Barrow, Áreas y Teorema Fundamental
* **Regla de Barrow:** $\displaystyle \int_a^b f(x)\,dx = \big[F(x)\big]_a^b = F(b) - F(a)$ *(sin $+C$, porque se cancela al restar)*.
* **Área entre curvas $f(x)$ y $g(x)$:**
  1. Resolver $f(x) = g(x)$ para hallar los puntos de corte $a < b$ (si hay corte intermedio $c \in (a,b)$, **partir la integral**).
  2. Calcular $\text{Área} = \int_a^b |f(x) - g(x)|\,dx$.
* **Teorema Fundamental del Cálculo (muy preguntado en PAU):** si $F(x) = \int_a^{g(x)} f(t)\,dt$, con $f$ continua, entonces:
  $$F'(x) = f(g(x))\cdot g'(x) \qquad \text{(Ejemplo: } F(x)=\int_0^{x^2}\cos t\,dt \implies F'(x) = \cos(x^2)\cdot 2x\text{)}$$

---

## 6. Guion de Pizarra y Respuestas a Dudas Típicas

### Preguntas frecuentes que te hará el alumno (respuestas rápidas)
* **«¿Por qué desaparece el $dx$ al integrar?»** → Porque $\int$ y $dx$ son la orden «integra respecto a $x$»; cuando ejecutas la operación, los símbolos de la orden desaparecen (igual que desaparece el símbolo $\sqrt{\phantom{x}}$ al hacer $\sqrt{9} = 3$).
* **«¿Da igual si pongo $+C$ aunque haya multiplicado por $1/2$?»** → Sí; $\frac{1}{2}$ por una constante arbitraria sigue siendo una constante arbitraria cualquiera $C \in \mathbb{R}$.
* **«¿Cuándo puedo quitar las barras de valor absoluto en $\ln|\cdot|$?»** → Solo cuando lo de dentro sea estrictamente positivo siempre (por ejemplo $x^2 + 1$ o $e^x + 3$). Si puede ser negativo, déjalas siempre.
* **«¿Y si dentro de $\int x(x^2+1)^3\,dx$ en vez de $x$ hubiera $x^2$?»** → No es casi inmediata, porque solo podemos ajustar **números** multiplicando/dividiendo, nunca variables con $x$.

### Batería de 10 ejercicios graduados para ir sacando en las 2 horas

| N.º | Integral propuesta | Tipo / Truco | Solución final |
| :---: | :--- | :--- | :--- |
| 1 | $\int \left(5x^4 - 3\sqrt{x} + \frac{2}{x^3}\right)\,dx$ | Inmediata (potencias) | $x^5 - 2\sqrt{x^3} - \frac{1}{x^2} + C$ |
| 2 | $\int \frac{x^3 - 4x + 1}{x^2}\,dx$ | Partir fracción | $\frac{x^2}{2} - 4\ln|x| - \frac{1}{x} + C$ |
| 3 | $\int \frac{x}{x-2}\,dx$ | Sumar y restar $2$ | $x + 2\ln|x-2| + C$ |
| 4 | $\int (3x - 2)^5\,dx$ | Casi inmediata (potencia) | $\frac{(3x-2)^6}{18} + C$ |
| 5 | $\int x^2\sqrt{x^3 + 1}\,dx$ | Casi inmediata (raíz) | $\frac{2}{9}\sqrt{(x^3+1)^3} + C$ |
| 6 | $\int \frac{x}{2x^2 + 5}\,dx$ | Casi inmediata ($\ln$) | $\frac{1}{4}\ln(2x^2+5) + C$ |
| 7 | $\int \frac{\sin x}{\cos^3 x}\,dx$ | Potencia $(\cos x)^{-3}\sin x$ | $\frac{1}{2\cos^2 x} + C$ |
| 8 | $\int x e^{-x^2}\,dx$ | Casi inmediata ($e^u$) | $-\frac{1}{2}e^{-x^2} + C$ |
| 9 | $\int \frac{1}{4 + x^2}\,dx$ | Arcotangente ($a=2$) | $\frac{1}{2}\arctan\left(\frac{x}{2}\right) + C$ |
| 10 | Halla $F(x)$ de $f(x)=2x-\frac{1}{x}$ si $F(1)=3$ | Valor inicial ($+C$) | $F(x) = x^2 - \ln|x| + 2$ |
