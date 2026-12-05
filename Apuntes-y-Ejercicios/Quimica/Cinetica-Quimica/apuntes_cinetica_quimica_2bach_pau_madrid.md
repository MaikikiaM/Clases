# Guía Docente Completa: Cinética Química (2.º Bachillerato — PAU Madrid / CEU)

> **Propósito de este documento:** Manual de referencia exhaustivo para preparar e impartir **Cinética Química** a un alumno de **2.º de Bachillerato en la Comunidad de Madrid (LOMLOE / PAU, con enfoque en colegios CEU)**. Traduce todos los conceptos desde la perspectiva del cálculo universitario hacia la **metodología algebraica, experimental y razonada** exigida en 2.º de Bachillerato, evitando explícitamente el uso de integrales, derivadas analíticas o aproximaciones universitarias que no se enseñan ni se aceptan sin justificación elemental en este nivel.

---

## 0. Mapa Mental del Profesor: Universidad vs. 2.º Bachillerato (PAU Madrid / CEU)

El mayor riesgo cuando un profesor domina la cinética universitaria es **automatizar pasos que el alumno no ha visto** (integrar $\int d[A]/[A]^n$, usar estado estacionario o derivar Arrhenius).

### 0.1. Qué SÍ entra, qué NO entra y qué puede aparecer como ampliación en el CEU

| Bloque / Contenido | PAU Madrid (LOMLOE) | Colegios CEU Madrid | Prohibido usar en clase (nivel universitario) |
| :--- | :--- | :--- | :--- |
| Velocidad media ($\Delta[X]/\Delta t$) e instantánea (concepto) | **Obligatorio** | **Obligatorio** | Derivar funciones $[A](t)$ analíticamente |
| Relación estequiométrica entre velocidades | **Obligatorio** | **Obligatorio** | Grados de avance ($\xi$) termodinámicos |
| Ley diferencial $v = k[A]^\alpha[B]^\beta$ y unidades de $k$ | **Obligatorio (estrella)** | **Obligatorio (estrella)** | Leyes cinéticas con inhibición compleja en el denominador |
| Método de las velocidades iniciales (tablas) | **Obligatorio (estrella)** | **Obligatorio (estrella)** | Regresiones no lineales por mínimos cuadrados |
| Teoría de colisiones, complejo activado y perfiles $E_p$ | **Obligatorio** | **Obligatorio** | Teoría de Eyring ($\Delta G^\ddagger, \Delta H^\ddagger, \Delta S^\ddagger$) |
| Factores que afectan a $v$ (concentración, $T$, superficie, catálisis) | **Obligatorio** | **Obligatorio** | — |
| Ecuación de Arrhenius ($k = A e^{-E_a/RT}$ y dos $T$) | **Obligatorio** | **Obligatorio** | Deducirla integrando $d(\ln k)/dT = E_a/(RT^2)$ |
| Catalizadores vs. Equilibrio ($k$ vs. $K_c$, $\Delta H$) | **Obligatorio (muy frecuente)** | **Obligatorio** | — |
| Mecanismos: etapa lenta, intermedio, catalizador | **Básico / conceptual** | **Frecuente** (a veces con equilibrio previo) | Aproximación del estado estacionario (Bodenstein) |
| Leyes integradas (orden 0, 1, 2) y $t_{1/2}$ | **No prioritario / casi inexistente** | **Posible ampliación interna** | **Deducirlas integrando $\int \frac{d[A]}{[A]^n}$** |

### 0.2. Tabla de traducción rápida para tus explicaciones

- **Cuando pienses:** *"Integramos $d[A]/dt = -k[A]$..."* $\longrightarrow$ **Di en clase:** *"En 2.º Bachillerato no integramos. Si te dan una tabla con concentraciones y velocidades iniciales, usas el método de los cocientes; si tu colegio da las leyes integradas, usas la fórmula cerrada correspondiente directamente."*
- **Cuando pienses:** *"Por la derivada $d[A]/dt$..."* $\longrightarrow$ **Di en clase:** *"Escribimos $d[A]/dt$ solo como definición simbólica de la velocidad en un instante (pendiente de la tangente), pero en los cálculos numéricos trabajamos con variaciones $\Delta[A]/\Delta t$ o sustituyendo concentraciones en $v = k[A]^\alpha[B]^\beta$."*
- **Cuando pienses:** *"Aplicamos estado estacionario al intermedio $I$..."* $\longrightarrow$ **Di en clase:** *"En 2.º Bachillerato manda la etapa más lenta (etapa determinante). Si el intermedio aparece en la etapa lenta y viene de un equilibrio rápido previo (solo en ejercicios avanzados de colegio), lo sustituimos usando la $K_c$ de ese equilibrio."*

---

## 1. Introducción de Apertura: ¿Qué es la Cinética Química?

> **Cómo abrir la clase en los primeros 5 minutos (guion oral para el alumno):**
> *"Hasta ahora, con la Termoquímica sabías si una reacción **puede** ocurrir ($\Delta G < 0$) y con el Equilibrio sabrás **hasta dónde** llega ($K_c$). Pero ninguna de esas dos cosas te dice **cuánto tarda**. Ahí entra la **Cinética Química**: es la parte de la química que estudia la **velocidad** de las reacciones químicas, los **factores** que la aceleran o frenan y el **mecanismo** (los pasos intermedios) por el que los reactivos se transforman en productos."*

### 1.1. Termodinámica vs. Cinética (La idea que engancha al alumno)

| Pregunta que responde | Termodinámica ($\Delta H, \Delta S, \Delta G$) | Cinética Química ($v, k, E_a$) |
| :--- | :--- | :--- |
| **¿Qué pregunta contesta?** | *¿Es posible / espontánea la reacción?* | *¿Con qué rapidez ocurre y por qué camino?* |
| **¿De qué depende?** | Solo del estado inicial y final (**función de estado**) | Del **camino / mecanismo** (barrera $E_a$, choques, $T$, catalizador) |
| **Ejemplo estrella en clase** | $2\,\text{H}_2(g) + \text{O}_2(g) \to 2\,\text{H}_2\text{O}(l)$: $\Delta G^\circ < 0$, $\Delta H^\circ \approx -571{,}6\text{ kJ}$ (**muy espontánea**) | A $25\,^\circ\text{C}$ sin chispa ni catalizador tarda **miles de millones de años** (**cinéticamente bloqueada** por una $E_a$ muy alta) |

### 1.2. Ejemplos cotidianos para conectar con el tema
- **Reacciones rapidísimas:** neutralización ácido-base fuerte, precipitación de $\text{AgCl}$, combustión tras chispa.
- **Reacciones muy lentas (pero espontáneas):** oxidación del hierro a la intemperie, mezcla $\text{H}_2 + \text{O}_2$ en frío, conversión de diamante en grafito.
- **Cómo manipulamos la velocidad en la vida diaria:** metemos comida en la nevera ($T\downarrow \Rightarrow v\downarrow$ para frenar la descomposición), cocinamos en olla a presión ($T\uparrow \Rightarrow v\uparrow$), usamos convertidores catalíticos en coches o enzimas en la digestión (catalizadores).

### 1.3. Qué 4 preguntas vamos a saber resolver al terminar el tema
1. **Medir y relacionar velocidades** entre reactivos y productos con la estequiometría.
2. **Hallar la ecuación de velocidad y el orden** a partir de tablas experimentales (sin integrales).
3. **Explicar qué controla la velocidad** (teoría de colisiones, perfiles energéticos $E_a$, Arrhenius y catalizadores).
4. **Identificar el mecanismo** (etapa lenta, intermedios y catalizador) y, si tu colegio lo amplía, usar las **leyes integradas** como fórmula cerrada.

---

## 2. Velocidad de Reacción: Definición, Estequiometría y Gráficas

### 2.1. Definición física y unidades

La **velocidad de reacción** mide la rapidez con la que desaparecen los reactivos o aparecen los productos por unidad de tiempo. En disoluciones o gases se expresa en variación de **concentración molar** ($\text{mol}\cdot\text{L}^{-1}$ o $\text{M}$) frente al tiempo:

$$\text{Unidades de } v = \frac{\text{mol}\cdot\text{L}^{-1}}{\text{s}} = \text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1} \quad (\text{también }\text{M}\cdot\text{s}^{-1}\text{ o }\text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1})$$

> **Regla de convenio:** La velocidad de reacción es **siempre positiva** ($v > 0$). Como la concentración de un reactivo disminuye con el tiempo ($\Delta[R] < 0$), siempre se antepone un **signo menos** delante de la variación de los reactivos.

### 2.2. Velocidad media ($\bar{v}$) frente a velocidad instantánea ($v$)

Para una reacción general ajustada:
$$a\,A + b\,B \longrightarrow c\,C + d\,D$$

1. **Velocidad media** en un intervalo $\Delta t = t_2 - t_1$:
   $$\bar{v} = -\frac{1}{a}\frac{\Delta[A]}{\Delta t} = -\frac{1}{b}\frac{\Delta[B]}{\Delta t} = +\frac{1}{c}\frac{\Delta[C]}{\Delta t} = +\frac{1}{d}\frac{\Delta[D]}{\Delta t}$$
   Geométricamente, corresponde a la **pendiente de la recta secante** (cambiada de signo en reactivos) entre $t_1$ y $t_2$.

2. **Velocidad instantánea** en un instante $t$ (cuando $\Delta t \to 0$):
   $$v = -\frac{1}{a}\frac{d[A]}{dt} = -\frac{1}{b}\frac{d[B]}{dt} = +\frac{1}{c}\frac{d[C]}{dt} = +\frac{1}{d}\frac{d[D]}{dt}$$
   Geométricamente, es el valor absoluto de la **pendiente de la recta tangente** a la curva $[X](t)$ en el instante $t$ (dividida por el coeficiente estequiométrico).
   - **Qué debe notar el alumno en las curvas $[X](t)$:** Al principio la pendiente es máxima (máxima concentración de reactivos $\implies$ máxima velocidad). Conforme avanza la reacción, los reactivos se consumen y la curva se va aplanando hasta hacerse horizontal cuando se agota el reactivo limitante (o al alcanzar el equilibrio).

### 2.3. Distinción CRÍTICA en PAU Madrid: $v_{\text{reacción}}$ vs. $v_{\text{sustancia}}$

Muchos alumnos fallan el apartado (a) por confundir estas dos magnitudes:
- **Velocidad de desaparición de $A$:** $v_{\text{des}}(A) = -\frac{\Delta[A]}{\Delta t} = a\cdot v$
- **Velocidad de formación de $C$:** $v_{\text{form}}(C) = +\frac{\Delta[C]}{\Delta t} = c\cdot v$
- **Velocidad global de la reacción:** $v = \frac{v_{\text{des}}(A)}{a} = \frac{v_{\text{form}}(C)}{c}$

### Ejemplo 1 (Resuelto): Velocidad media con moles, volumen y estequiometría

**Enunciado:** Para la síntesis del amoniaco, $\text{N}_2(g) + 3\,\text{H}_2(g) \rightarrow 2\,\text{NH}_3(g)$, en un recipiente cerrado de $2{,}0\text{ L}$, se observa que entre $t_1 = 10\text{ s}$ y $t_2 = 50\text{ s}$ la cantidad de $\text{H}_2$ pasa de $0{,}80\text{ mol}$ a $0{,}20\text{ mol}$. Calcule: a) la velocidad media de desaparición del $\text{H}_2$; b) la velocidad media global de la reacción; c) la velocidad de formación del $\text{NH}_3$ y los moles de $\text{NH}_3$ generados en ese intervalo.

**Resolución paso a paso:**
1. **¡Paso obligatorio previo!** Convertir moles a concentraciones molares ($M = n/V$):
   $$[\text{H}_2]_1 = \frac{0{,}80\text{ mol}}{2{,}0\text{ L}} = 0{,}40\text{ mol}\cdot\text{L}^{-1}, \qquad [\text{H}_2]_2 = \frac{0{,}20\text{ mol}}{2{,}0\text{ L}} = 0{,}10\text{ mol}\cdot\text{L}^{-1}$$
   $$\Delta t = 50 - 10 = 40\text{ s}$$
2. **a) Velocidad media de desaparición de $\text{H}_2$:**
   $$v_{\text{des}}(\text{H}_2) = -\frac{\Delta[\text{H}_2]}{\Delta t} = -\frac{0{,}10 - 0{,}40}{40} = \frac{0{,}30}{40} = 7{,}5 \times 10^{-3}\text{ mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$$
3. **b) Velocidad media de la reacción:** Dividimos entre el coeficiente estequiométrico del $\text{H}_2$ ($3$):
   $$\bar{v} = -\frac{1}{3}\frac{\Delta[\text{H}_2]}{\Delta t} = \frac{7{,}5 \times 10^{-3}}{3} = 2{,}5 \times 10^{-3}\text{ mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$$
4. **c) Velocidad de formación de $\text{NH}_3$ y moles generados:**
   $$\bar{v} = +\frac{1}{2}\frac{\Delta[\text{NH}_3]}{\Delta t} \implies v_{\text{form}}(\text{NH}_3) = 2\bar{v} = 2 \times 2{,}5\times 10^{-3} = 5{,}0 \times 10^{-3}\text{ mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$$
   $$\Delta[\text{NH}_3] = v_{\text{form}}(\text{NH}_3)\cdot\Delta t = 5{,}0\times 10^{-3}\cdot 40 = 0{,}20\text{ mol}\cdot\text{L}^{-1}$$
   $$\Delta n(\text{NH}_3) = \Delta[\text{NH}_3]\cdot V = 0{,}20\cdot 2{,}0 = 0{,}40\text{ mol}$$

---

## 3. Ecuación de Velocidad, Órdenes de Reacción y Unidades de $k$

### 3.1. La Ley Diferencial de Velocidad

Para una reacción $a\,A + b\,B \rightarrow \text{Productos}$, la **ecuación de velocidad** (o ley cinética) tiene la forma experimental:

$$v = k \cdot [A]^\alpha \cdot [B]^\beta$$

- **$k$:** **Constante de velocidad** (o constante cinética específica).
  - **Depende únicamente de la temperatura ($T$) y de la presencia de un catalizador** (a través de $E_a$ y $A$).
  - **NO depende de las concentraciones ni de la presión/volumen.** Si duplicas $[A]$, cambia $v$, pero $k$ sigue siendo exactamente la misma.
- **$\alpha$ y $\beta$:** **Órdenes parciales** de reacción respecto a $A$ y $B$.
  - Suelen ser enteros sencillos ($0, 1, 2$), aunque pueden ser fraccionarios ($1/2, 3/2$) o incluso negativos en casos especiales.
  - Si $\alpha = 0$, $[A]^0 = 1$: la velocidad es **independiente** de la concentración de $A$ (mientras haya algo de $A$).
- **$n = \alpha + \beta$:** **Orden total** (u orden global) de la reacción.

> **Regla de oro PAU Madrid:** Los órdenes parciales $\alpha, \beta$ **se determinan experimentalmente** y **NO tienen por qué coincidir** con los coeficientes estequiométricos $a, b$. Solo coinciden si el enunciado indica explícitamente que la reacción es **elemental** (ocurre en una única etapa).

### 3.2. Deducción de las unidades de $k$ (¡No memorizar sin entender!)

Siempre se despeja $k$ de la ecuación de velocidad y se aplica análisis dimensional:

$$[k] = \frac{[v]}{[C]^n} = \frac{\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}}{(\text{mol}\cdot\text{L}^{-1})^n} = \text{mol}^{1-n}\cdot\text{L}^{n-1}\cdot\text{s}^{-1}$$

| Orden total ($n$) | Ejemplo de ley | Deducción dimensional | Unidades de $k$ |
| :---: | :--- | :--- | :--- |
| **$n = 0$** | $v = k$ | $\frac{\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}}{1}$ | $\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$ |
| **$n = 1$** | $v = k[A]$ | $\frac{\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}}{\text{mol}\cdot\text{L}^{-1}}$ | $\text{s}^{-1}$ |
| **$n = 2$** | $v = k[A]^2$ o $k[A][B]$ | $\frac{\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}}{\text{mol}^2\cdot\text{L}^{-2}}$ | $\text{L}\cdot\text{mol}^{-1}\cdot\text{s}^{-1}$ |
| **$n = 3$** | $v = k[A]^2[B]$ | $\frac{\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}}{\text{mol}^3\cdot\text{L}^{-3}}$ | $\text{L}^2\cdot\text{mol}^{-2}\cdot\text{s}^{-1}$ |

**Truco de examen:** Si en una cuestión teórica te dan $k = 3{,}4\times 10^{-2}\text{ L}\cdot\text{mol}^{-1}\cdot\text{s}^{-1}$, automáticamente sabes que **el orden total de la reacción es $n = 2$**.

### 3.3. Método de las Velocidades Iniciales (El ejercicio estrella de PAU Madrid)

Este método sustituye completamente a las integrales en 2.º Bachillerato. Protocolo infalible en 5 pasos:

1. **Escribir la ley genérica:** $v = k\,[A]^\alpha\,[B]^\beta$.
2. **Aislar $\alpha$:** Elegir dos experimentos $(i, j)$ en los que $[B]$ sea **constante** y $[A]$ cambie. Dividir $\frac{v_j}{v_i}$ (mejor el mayor arriba para evitar decimales pequeños):
   $$\frac{v_j}{v_i} = \frac{\cancel{k}\,[A]_j^\alpha\,\cancel{[B]_j^\beta}}{\cancel{k}\,[A]_i^\alpha\,\cancel{[B]_i^\beta}} = \left(\frac{[A]_j}{[A]_i}\right)^\alpha$$
   - Si no es una potencia obvia ($4 = 2^\alpha \Rightarrow \alpha = 2$) o hay ligero error experimental ($2{,}03 \approx 2$), siempre se puede despejar exactamente con logaritmos:
     $$\alpha = \frac{\ln(v_j / v_i)}{\ln([A]_j / [A]_i)}$$
3. **Aislar $\beta$:** Repetir buscando dos experimentos con $[A]$ constante.
   - *¿Qué hacer si NO hay dos experimentos con $[A]$ constante?* Elegir dos experimentos cualesquiera $(p, q)$ y sustituir el valor de $\alpha$ ya calculado:
     $$\frac{v_q}{v_p} = \left(\frac{[A]_q}{[A]_p}\right)^\alpha \cdot \left(\frac{[B]_q}{[B]_p}\right)^\beta$$
4. **Calcular $k$ y sus unidades:** Despejar $k$ usando cualquiera de los experimentos (y comprobar mentalmente con otro experimento para asegurarse de que no hay errores aritméticos).
5. **Responder predicciones:** Recordar que cambiar el volumen $V$ a temperatura constante cambia todas las concentraciones ($[X] = n_X/V$), mientras que $k$ no varía.

### Ejemplo 2 (Resuelto): Tablas estándar PAU Madrid + cambio de volumen

**Enunciado:** Para la reacción $2\,\text{NO}(g) + \text{O}_2(g) \rightarrow 2\,\text{NO}_2(g)$ a $25\,^\circ\text{C}$, se obtienen los datos:

| Experimento | $[\text{NO}]_0$ ($\text{mol}\cdot\text{L}^{-1}$) | $[\text{O}_2]_0$ ($\text{mol}\cdot\text{L}^{-1}$) | $v_0$ ($\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$) |
| :---: | :---: | :---: | :---: |
| **1** | $0{,}010$ | $0{,}010$ | $7{,}0 \times 10^{-5}$ |
| **2** | $0{,}020$ | $0{,}010$ | $2{,}8 \times 10^{-4}$ |
| **3** | $0{,}010$ | $0{,}030$ | $2{,}1 \times 10^{-4}$ |

Determine: a) los órdenes parciales y el orden total; b) la constante $k$ con sus unidades; c) en qué factor cambia la velocidad si, partiendo del experimento 1, el volumen del recipiente se reduce a la mitad a $T$ constante.

**Resolución:**
- **a) Ecuación genérica:** $v = k\,[\text{NO}]^\alpha\,[\text{O}_2]^\beta$.
  - Comparamos **Exp. 2 y Exp. 1** ($[\text{O}_2]_0 = 0{,}010\text{ M}$ constante):
    $$\frac{v_2}{v_1} = \frac{2{,}8 \times 10^{-4}}{7{,}0 \times 10^{-5}} = 4 \qquad \text{y} \qquad \left(\frac{0{,}020}{0{,}010}\right)^\alpha = 2^\alpha \implies 2^\alpha = 4 \implies \alpha = 2$$
  - Comparamos **Exp. 3 y Exp. 1** ($[\text{NO}]_0 = 0{,}010\text{ M}$ constante):
    $$\frac{v_3}{v_1} = \frac{2{,}1 \times 10^{-4}}{7{,}0 \times 10^{-5}} = 3 \qquad \text{y} \qquad \left(\frac{0{,}030}{0{,}010}\right)^\beta = 3^\beta \implies 3^\beta = 3 \implies \beta = 1$$
  - **Orden total:** $n = \alpha + \beta = 2 + 1 = 3$. **Ley de velocidad:** $v = k\,[\text{NO}]^2\,[\text{O}_2]$.
- **b) Constante de velocidad $k$:** Usamos el Exp. 1:
  $$k = \frac{v_1}{[\text{NO}]_1^2\,[\text{O}_2]_1} = \frac{7{,}0 \times 10^{-5}}{(0{,}010)^2 \cdot (0{,}010)} = \frac{7{,}0 \times 10^{-5}}{1{,}0 \times 10^{-6}} = 70\text{ L}^2\cdot\text{mol}^{-2}\cdot\text{s}^{-1}$$
- **c) Reducción de volumen a la mitad ($V' = V/2$):**
  Al reducirse el volumen a la mitad con los mismos moles, todas las concentraciones se duplican: $[\text{NO}]' = 2[\text{NO}]$, $[\text{O}_2]' = 2[\text{O}_2]$. Como $T$ no cambia, $k$ permanece constante:
  $$v' = k\,(2[\text{NO}])^2\,(2[\text{O}_2]) = 4 \cdot 2 \cdot k\,[\text{NO}]^2\,[\text{O}_2] = 8\,v$$
  La velocidad se multiplica por **$8$** (pasa a valer $5{,}6 \times 10^{-4}\text{ mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$).

### Ejemplo 3 (Resuelto): Orden cero y tabla sin pares repetidos (nivel CEU)

**Enunciado:** Para la reacción $A + B + C \rightarrow P$, se miden las velocidades iniciales:

| Exp. | $[A]_0$ ($\text{M}$) | $[B]_0$ ($\text{M}$) | $[C]_0$ ($\text{M}$) | $v_0$ ($\text{M}\cdot\text{s}^{-1}$) |
| :---: | :---: | :---: | :---: | :---: |
| **1** | $0{,}10$ | $0{,}10$ | $0{,}10$ | $2{,}0 \times 10^{-3}$ |
| **2** | $0{,}20$ | $0{,}10$ | $0{,}10$ | $2{,}0 \times 10^{-3}$ |
| **3** | $0{,}10$ | $0{,}30$ | $0{,}10$ | $6{,}0 \times 10^{-3}$ |
| **4** | $0{,}30$ | $0{,}20$ | $0{,}20$ | $1{,}6 \times 10^{-2}$ |

**Resolución:**
1. **Orden respecto a $A$ (Exp. 2 y 1):**
   $$\frac{v_2}{v_1} = \frac{2{,}0\times 10^{-3}}{2{,}0\times 10^{-3}} = 1 = \left(\frac{0{,}20}{0{,}10}\right)^\alpha = 2^\alpha \implies \alpha = 0$$
   *(Observa: duplicar $[A]$ no altera la velocidad $\Rightarrow$ orden cero respecto a $A$).*
2. **Orden respecto a $B$ (Exp. 3 y 1):**
   $$\frac{v_3}{v_1} = \frac{6{,}0\times 10^{-3}}{2{,}0\times 10^{-3}} = 3 = \left(\frac{0{,}30}{0{,}10}\right)^\beta = 3^\beta \implies \beta = 1$$
3. **Orden respecto a $C$ (Exp. 4 y 1, aunque cambien $A$, $B$ y $C$ a la vez):**
   $$\frac{v_4}{v_1} = \frac{1{,}6\times 10^{-2}}{2{,}0\times 10^{-3}} = 8 = \left(\frac{0{,}30}{0{,}10}\right)^0 \cdot \left(\frac{0{,}20}{0{,}10}\right)^1 \cdot \left(\frac{0{,}20}{0{,}10}\right)^\gamma = 1 \cdot 2 \cdot 2^\gamma \implies 2^\gamma = 4 \implies \gamma = 2$$
4. **Ley de velocidad y constante $k$:**
   $$v = k\,[B]\,[C]^2 \quad (\text{orden total } = 3)$$
   $$k = \frac{2{,}0\times 10^{-3}}{0{,}10 \cdot (0{,}10)^2} = 2{,}0\text{ L}^2\cdot\text{mol}^{-2}\cdot\text{s}^{-1}$$

---

## 4. Teorías de la Reacción Química y Perfiles Energéticos

### 4.1. Teoría de Colisiones

Para que dos moléculas reaccionen no basta con que estén en el mismo recipiente; deben chocar. Pero solo una pequeña fracción de los choques produce reacción (**choque eficaz**). Un choque es eficaz si cumple **dos requisitos simultáneos**:
1. **Energía cinética mínima suficiente:** igual o superior a la **energía de activación ($E_a$)** para poder debilitar y romper los enlaces iniciales.
2. **Orientación espacial adecuada:** las moléculas deben colisionar con la geometría correcta para que puedan formarse los nuevos enlaces (factor estérico).

### 4.2. Teoría del Estado de Transición (Complejo Activado)

Cuando ocurre un choque eficaz, las moléculas reactivas forman transitoriamente una agrupación atómica de máxima energía e inestabilidad llamada **complejo activado** (o estado de transición, $\ddagger$), en la que los enlaces antiguos están semirrotos y los nuevos semiformados. Desde ese pico energético puede evolucionar hacia los productos (o volver a reactivos).

### 4.3. Perfiles Energéticos ($E_p$ frente a Coordenada de Reacción)

En los diagramas energéticos de PAU Madrid hay que dominar **cinco elementos y dos relaciones**:
1. Nivel energético de **Reactivos ($R$)** y **Productos ($P$)**.
2. **Complejo activado ($\ddagger$):** el máximo de la curva.
3. **Energía de activación directa ($E_{a,\text{dir}}$):** distancia vertical desde $R$ hasta el complejo activado ($E_{a,\text{dir}} = E_{\ddagger} - E_R > 0$).
4. **Energía de activación inversa ($E_{a,\text{inv}}$):** distancia vertical desde $P$ hasta el complejo activado ($E_{a,\text{inv}} = E_{\ddagger} - E_P > 0$).
5. **Variación de entalpía ($\Delta H$):** diferencia entre productos y reactivos:
   $$\Delta H = E_P - E_R = E_{a,\text{dir}} - E_{a,\text{inv}}$$
   - **Reacción exotérmica ($\Delta H < 0$):** $E_P < E_R \implies E_{a,\text{dir}} < E_{a,\text{inv}}$.
   - **Reacción endotérmica ($\Delta H > 0$):** $E_P > E_R \implies E_{a,\text{dir}} > E_{a,\text{inv}}$.

> **Observación clave:** No confundir **termodinámica** ($\Delta H$, $\Delta G$) con **cinética** ($E_a$). Una reacción muy exotérmica ($\Delta H \ll 0$, termodinámicamente favorable) puede ser extremadamente lenta a temperatura ambiente si su $E_a$ es muy alta (por ejemplo, la combustión del diamante o de la madera antes de encenderla).

### Ejemplo 4 (Resuelto): Cálculo con perfil energético y catalizador

**Enunciado:** Una reacción reversible tiene $\Delta H = -45\text{ kJ}\cdot\text{mol}^{-1}$ y $E_{a,\text{dir}} = 80\text{ kJ}\cdot\text{mol}^{-1}$. Al añadir un catalizador, la energía de activación directa pasa a ser $E_{a,\text{dir}}' = 52\text{ kJ}\cdot\text{mol}^{-1}$. Calcule $E_{a,\text{inv}}$ sin catalizador y con catalizador, e indique si varía $\Delta H$.

**Resolución:**
- Como $\Delta H < 0$, la reacción directa es **exotérmica**.
- Sin catalizador: $\Delta H = E_{a,\text{dir}} - E_{a,\text{inv}} \implies -45 = 80 - E_{a,\text{inv}} \implies E_{a,\text{inv}} = 80 + 45 = 125\text{ kJ}\cdot\text{mol}^{-1}$.
- El catalizador reduce la barrera energética en $\Delta E_a = 80 - 52 = 28\text{ kJ}\cdot\text{mol}^{-1}$, y como **no modifica** la energía de reactivos ni de productos ($\Delta H$ permanece constante en $-45\text{ kJ}\cdot\text{mol}^{-1}$):
  $$E_{a,\text{inv}}' = E_{a,\text{dir}}' - \Delta H = 52 - (-45) = 97\text{ kJ}\cdot\text{mol}^{-1}$$
  *(Comprobación: $125 - 28 = 97\text{ kJ}\cdot\text{mol}^{-1}$).*

---

## 5. Factores que Influyen en la Velocidad de Reacción y Ecuación de Arrhenius

En cuestiones teóricas de PAU Madrid, el alumno debe justificar **cada factor** conectándolo con la **teoría de colisiones** y/o **Arrhenius** y aclarando explícitamente si modifica **$k$** o solo las concentraciones. *(En los manuales clásicos de 2.º Bachillerato suelen listarse como **6 factores** separando Presión en gases de Concentración, o incluso 7 añadiendo Luz/Radiación fotoquímica)*:

1. **Naturaleza de los reactivos:** Se refiere al tipo y fortaleza de los enlaces que deben romperse y reorganizarse, lo que fija la $E_a$ intrínseca de la reacción. Las reacciones iónicas en disolución acuosa ($\text{Ag}^+ + \text{Cl}^- \to \text{AgCl}$, neutralizaciones) son casi instantáneas ($E_a \approx 0$); las que rompen enlaces covalentes fuertes ($\text{H}_2 + \text{O}_2$, $\text{N}_2$) tienen $E_a$ alta y son lentas a $T$ ambiente; igualmente, $\text{Na}$ reacciona violentamente con agua mientras $\text{Fe}$ se oxida muy despacio.
2. **Estado de agregación y superficie de contacto (grado de división):** Las reacciones en fase gaseosa o disolución son más rápidas que con sólidos compactos por la movilidad de partículas. En sistemas heterogéneos, pulverizar un sólido aumenta la superficie expuesta $\implies$ aumenta la frecuencia de choques en la interfase $\implies$ aumenta $v$ (sin cambiar $k$).
3. **Concentración de los reactivos:** Al aumentar $[A]$, hay más moléculas por unidad de volumen $\implies$ mayor frecuencia de choques eficaces $\implies$ aumenta $v$ (si $\alpha > 0$). **$k$ NO cambia.**
4. **Presión (en sistemas gaseosos a $T$ constante):** Aumentar $P$ reduciendo el volumen $V$ comprime el gas y eleva la concentración molar ($[A] = n_A/V = P_A/(RT)$), aumentando los choques por segundo y $v$ (sin cambiar $k$). Añadir un gas inerte a $V$ constante **no cambia** las concentraciones ni $v$.
5. **Temperatura (Ecuación de Arrhenius y Maxwell-Boltzmann):** al subir $T$, aumenta exponencialmente la fracción de moléculas con $E \ge E_a$, disparando $k$ y $v$ (desarrollado a continuación).
6. **Catalizadores:** abren un mecanismo alternativo con menor $E_a$ y se recuperan químicamente inalterados; aumentan $k$ y $v$ sin alterar $\Delta H$ ni $K_c$ (desarrollado en el punto 6 inferior).

### Desarrollo del factor 5: Temperatura (Maxwell-Boltzmann y Arrhenius)
   - **¿Por qué un pequeño aumento de $T$ dispara tanto la velocidad?** (No basta decir *"las moléculas se mueven más rápido"*): Al aumentar $T$, la curva de distribución de energías cinéticas de **Maxwell-Boltzmann** se ensancha y se desplaza hacia energías mayores, haciendo que **aumente exponencialmente la fracción de moléculas con energía igual o superior a $E_a$**, lo que multiplica drásticamente los choques eficaces.
   - **Ecuación de Arrhenius:**
     $$k = A \cdot e^{-\frac{E_a}{R\cdot T}}$$
     - $A$: factor de frecuencia o preexponencial (mismas unidades que $k$; engloba la frecuencia total de colisiones y la probabilidad de orientación adecuada).
     - $E_a$: energía de activación **en $\text{J}\cdot\text{mol}^{-1}$** (¡siempre pasar de $\text{kJ}$ a $\text{J}$!).
     - $R = 8{,}314\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$ (o el valor dado en el examen, a veces $8{,}31$).
     - $T$: temperatura absoluta **en Kelvin** ($T(\text{K}) = t(^\circ\text{C}) + 273{,}15$ o $+273$ según criterio del centro).
   - **Cadena lógica obligatoria para justificaciones PAU ($T\uparrow$):**
     $$\text{Si } T\uparrow \implies \frac{E_a}{RT}\downarrow \implies -\frac{E_a}{RT}\text{ se hace menos negativo (aumenta)} \implies e^{-\frac{E_a}{RT}}\uparrow \implies k\uparrow \implies v\uparrow$$
     *(Si $T$ baja, invertir exactamente cada flecha).*
   - **Forma linealizada y ecuación a dos temperaturas (sin integrales):**
     $$\ln k = \ln A - \frac{E_a}{R}\cdot\frac{1}{T} \qquad\Longrightarrow\qquad \ln\left(\frac{k_2}{k_1}\right) = \frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right) = \frac{E_a}{R}\cdot\frac{T_2 - T_1}{T_1\,T_2}$$
     *(Nota útil en problemas: si se comparan dos temperaturas a iguales concentraciones, $\frac{v_2}{v_1} = \frac{k_2}{k_1}$).*

### Ejemplo 5 (Resuelto): Ecuación de Arrhenius a dos temperaturas

**Enunciado:** La constante de velocidad de una reacción de primer orden vale $k_1 = 1{,}5 \times 10^{-4}\text{ s}^{-1}$ a $27\,^\circ\text{C}$ y $k_2 = 6{,}0 \times 10^{-3}\text{ s}^{-1}$ a $77\,^\circ\text{C}$. Calcule: a) la energía de activación en $\text{kJ}\cdot\text{mol}^{-1}$; b) el factor preexponencial $A$ con sus unidades. *(Dato: $R = 8{,}314\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$; tome $T(\text{K}) = t(^\circ\text{C}) + 273$).*

**Resolución:**
- **a) Conversión a Kelvin (paso obligado):**
  $$T_1 = 27 + 273 = 300\text{ K}, \qquad T_2 = 77 + 273 = 350\text{ K}$$
  Aplicamos la fórmula de Arrhenius a dos temperaturas:
  $$\ln\left(\frac{6{,}0\times 10^{-3}}{1{,}5\times 10^{-4}}\right) = \frac{E_a}{8{,}314}\left(\frac{1}{300} - \frac{1}{350}\right)$$
  $$\ln(40) = \frac{E_a}{8{,}314} \cdot \frac{350 - 300}{300 \cdot 350} \implies 3{,}6889 = \frac{E_a}{8{,}314} \cdot (4{,}7619 \times 10^{-4})$$
  $$E_a = \frac{3{,}6889 \times 8{,}314}{4{,}7619 \times 10^{-4}} \approx 64\,406\text{ J}\cdot\text{mol}^{-1} = 64{,}4\text{ kJ}\cdot\text{mol}^{-1}$$
- **b) Factor preexponencial $A$:**
  Despejamos $A$ de $k_1 = A\,e^{-E_a/(RT_1)}$ (¡recordar usar $E_a$ en **Julios**!):
  $$\frac{E_a}{R\,T_1} = \frac{64\,406}{8{,}314 \times 300} = 25{,}822 \implies A = k_1\,e^{25{,}822} = 1{,}5\times 10^{-4} \cdot (1{,}639 \times 10^{11}) \approx 2{,}46 \times 10^7\text{ s}^{-1}$$
  *(Observa que $A$ tiene exactamente las mismas unidades que $k$: $\text{s}^{-1}$).*

### Desarrollo del factor 6: Catalizadores (y su relación con el Equilibrio Químico)

*(Nota: algunos temarios añaden un 7.º factor, **Luz / Radiación**, para reacciones fotoquímicas como $\text{H}_2 + \text{Cl}_2$ bajo luz UV, donde los fotones inician radicales sin subir la temperatura).*
- Un **catalizador** es una sustancia que aumenta la velocidad de reacción (**catalizador positivo**; si la disminuye se llama **inhibidor**) al proporcionar un **mecanismo alternativo de reacción con menor energía de activación ($E_a' < E_a$)**, recuperándose químicamente inalterado al final del proceso.
- **Tipos:**
  - *Catálisis homogénea:* catalizador y reactivos en la misma fase (ej. $\text{I}^-(ac)$ con $\text{H}_2\text{O}_2(ac)$).
  - *Catálisis heterogénea:* distinta fase (ej. catalizador sólido metálico sobre gases, actuando por adsorción superficial).
  - *Catálisis enzimática:* catalizadores biológicos (enzimas) altamente específicos.
- **Comparativa Cinética vs. Equilibrio (Pregunta estrella PAU Madrid):**
  - **SÍ modifica:** el mecanismo, $E_{a,\text{dir}}$ y $E_{a,\text{inv}}$ (bajan en igual cuantía), $k_{\text{dir}}$ y $k_{\text{inv}}$ (suben en el mismo factor), $v_{\text{dir}}$ y $v_{\text{inv}}$, y **reduce el tiempo necesario para alcanzar el equilibrio**.
  - **NO modifica:** $\Delta H$, $\Delta S$, $\Delta G$, el carácter exotérmico/endotérmico, la espontaneidad, la **constante de equilibrio ($K_c$ o $K_p$)** ni las concentraciones/rendimiento en el equilibrio. *(Porque $K_c = k_{\text{dir}}/k_{\text{inv}}$, y ambos aumentan en la misma proporción).*

---

## 6. Mecanismos de Reacción (Nivel 2.º Bachillerato / CEU)

Una reacción global ajustada rara vez ocurre en un único choque. Normalmente transcurre mediante una secuencia de **etapas elementales** llamada **mecanismo de reacción**:

- **Reacción elemental:** ocurre en una sola etapa. Su **molecularidad** (número de moléculas que chocan en esa etapa: *unimolecular*, *bimolecular*, *termolecular*) **sí coincide** con el orden de esa etapa elemental.
- **Reacción compleja (no elemental):** ocurre en dos o más etapas cuya suma algebraica reproduce la reacción global.
- **Especies especiales que NO aparecen en la ecuación global:**
  - **Intermedio de reacción:** se **forma** en una etapa y se **consume** en otra etapa posterior.
  - **Catalizador:** está presente al inicio, se **consume** en una etapa temprana y se **regenera** en otra posterior.
- **Etapa determinante de la velocidad:** es la **etapa más lenta** del mecanismo (hace de cuello de botella). La ley de velocidad de la reacción global viene dictada por la velocidad de la etapa lenta.
  - En el **perfil energético** de una reacción en 2 etapas aparecen **2 máximos** (dos complejos activados) y **1 mínimo intermedio** (el intermedio de reacción); el máximo de mayor altura corresponde al estado de transición de la etapa lenta.

### Ejemplo 6 (Resuelto): Mecanismo estándar y variante con equilibrio rápido previo (CEU)

**Parte A (Estándar PAU/CEU):** La descomposición del agua oxigenada en presencia de yoduro sigue el mecanismo:
- Etapa 1 (lenta): $\text{H}_2\text{O}_2 + \text{I}^- \longrightarrow \text{H}_2\text{O} + \text{IO}^-$
- Etapa 2 (rápida): $\text{H}_2\text{O}_2 + \text{IO}^- \longrightarrow \text{H}_2\text{O} + \text{O}_2 + \text{I}^-$

1. *Reacción global:* Sumando ambas etapas y tachando especies repetidas en lados opuestos: $2\,\text{H}_2\text{O}_2 \rightarrow 2\,\text{H}_2\text{O} + \text{O}_2$.
2. *Identificación:* $\text{IO}^-$ es un **intermedio de reacción**; $\text{I}^-$ es un **catalizador**.
3. *Ley de velocidad:* Como cada etapa es elemental y la etapa 1 es la lenta:
   $$v = k_1\,[\text{H}_2\text{O}_2]\,[\text{I}^-] \quad (\text{molecularidad etapa lenta} = 2,\; \text{orden total} = 2)$$

**Parte B (Ampliación CEU sin integrales ni estado estacionario):** Para $2\,\text{NO}(g) + \text{Br}_2(g) \rightarrow 2\,\text{NOBr}(g)$ se propone:
- Etapa 1 (equilibrio rápido): $\text{NO} + \text{Br}_2 \rightleftharpoons \text{NOBr}_2$
- Etapa 2 (lenta): $\text{NOBr}_2 + \text{NO} \longrightarrow 2\,\text{NOBr}$

La ley de la etapa lenta es $v = k_2\,[\text{NOBr}_2]\,[\text{NO}]$, pero **no puede quedar un intermedio ($\text{NOBr}_2$) en la ley experimental**. Usando el equilibrio rápido de la etapa 1:
$$K_c = \frac{[\text{NOBr}_2]}{[\text{NO}][\text{Br}_2]} \implies [\text{NOBr}_2] = K_c\,[\text{NO}][\text{Br}_2]$$
Sustituyendo en la etapa lenta:
$$v = k_2\,K_c\,[\text{NO}]^2\,[\text{Br}_2] = k_{\text{obs}}\,[\text{NO}]^2\,[\text{Br}_2]$$
*(Orden $2$ respecto al $\text{NO}$, orden $1$ respecto al $\text{Br}_2$, exactamente igual que el resultado experimental, sin usar ecuaciones diferenciales).*

---

## 7. Ampliación de Colegio Exigente (CEU): Leyes Integradas y Vida Media ($t_{1/2}$) SIN Integrales

> **Nota para el profesor:** En la PAU de Madrid no suelen exigirse cálculos con ecuaciones integradas, pero algunos profesores de centros privados como **CEU** las incluyen en exámenes de evaluación. **Cómo explicarlas sin integrar:** se presentan como *fórmulas algebraicas cerradas* asociadas a una *recta experimental* y a un *periodo de semirreacción ($t_{1/2}$)* deducido por simple sustitución de $[A] = [A]_0 / 2$.

| Orden | Ley diferencial | Ecuación integrada (fórmula) | Gráfica que da **recta** | Pendiente | Periodo de semirreacción ($t_{1/2}$) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **0** | $v = k$ | $[A]_t = [A]_0 - k\,t$ | $[A]_t$ vs $t$ | $-k$ | $t_{1/2} = \dfrac{[A]_0}{2k}$ *(depende de $[A]_0$)* |
| **1** | $v = k[A]$ | $\ln[A]_t = \ln[A]_0 - k\,t \;\Longleftrightarrow\; [A]_t = [A]_0\,e^{-kt}$ | $\ln[A]_t$ vs $t$ | $-k$ | $t_{1/2} = \dfrac{\ln 2}{k} \approx \dfrac{0{,}693}{k}$ *(**independiente** de $[A]_0$)* |
| **2** | $v = k[A]^2$ | $\dfrac{1}{[A]_t} = \dfrac{1}{[A]_0} + k\,t$ | $\dfrac{1}{[A]_t}$ vs $t$ | $+k$ | $t_{1/2} = \dfrac{1}{k\,[A]_0}$ *(inverso a $[A]_0$)* |

**Deducción algebraica de $t_{1/2}$ para orden 1 (sin integrales):**
En $t = t_{1/2}$, por definición $[A] = [A]_0 / 2$. Sustituimos en $\ln([A]_t/[A]_0) = -k\,t$:
$$\ln\left(\frac{[A]_0/2}{[A]_0}\right) = -k\,t_{1/2} \implies \ln\left(\frac{1}{2}\right) = -k\,t_{1/2} \implies -\ln 2 = -k\,t_{1/2} \implies t_{1/2} = \frac{\ln 2}{k}$$

### Ejemplo 7 (Resuelto): Descomposición de primer orden y $t_{1/2}$

**Enunciado:** La descomposición térmica $2\,\text{N}_2\text{O}_5(g) \rightarrow 4\,\text{NO}_2(g) + \text{O}_2(g)$ a $45\,^\circ\text{C}$ es de primer orden con $k = 5{,}0 \times 10^{-4}\text{ s}^{-1}$. Si $[\text{N}_2\text{O}_5]_0 = 0{,}40\text{ M}$, calcule: a) su vida media $t_{1/2}$; b) la concentración a los $20\text{ min}$; c) el tiempo para que quede el $12{,}5\%$ de la cantidad inicial.

**Resolución:**
- **a) Vida media:** $t_{1/2} = \dfrac{\ln 2}{5{,}0\times 10^{-4}} \approx \dfrac{0{,}6931}{5{,}0\times 10^{-4}} \approx 1386\text{ s}\;(\approx 23{,}1\text{ min})$.
- **b) A los $20\text{ min} = 1200\text{ s}$:**
  $$[\text{N}_2\text{O}_5]_{1200} = 0{,}40 \cdot e^{-5{,}0\times 10^{-4} \cdot 1200} = 0{,}40 \cdot e^{-0{,}60} \approx 0{,}40 \cdot 0{,}5488 = 0{,}220\text{ M}$$
- **c) Cuando queda el $12{,}5\%$ ($1/8 = (1/2)^3$):**
  - *Por mitades sucesivas (sin calculadora):* $100\% \xrightarrow{1\,t_{1/2}} 50\% \xrightarrow{2\,t_{1/2}} 25\% \xrightarrow{3\,t_{1/2}} 12{,}5\% \implies t = 3 \cdot t_{1/2} \approx 4159\text{ s}$.
  - *Por fórmula:* $\ln(0{,}125) = -5{,}0\times 10^{-4}\,t \implies t = \dfrac{\ln 8}{5{,}0\times 10^{-4}} \approx 4159\text{ s}$.

---

## 8. Los 10 Errores Mortales en PAU Madrid y Cuestiones Modelo

### 8.1. Checklist de errores frecuentes que debes corregir en clase

1. Igualar los órdenes parciales a los coeficientes estequiométricos sin saber si la reacción es elemental.
2. Olvidar dividir por el coeficiente estequiométrico al pasar de velocidad de una especie a velocidad global de la reacción (o poner negativa la velocidad de desaparición).
3. Usar moles en lugar de molaridad ($\text{mol}/\text{L}$) cuando dan el volumen del recipiente.
4. Dejar sin unidades la constante cinética $k$, o poner siempre $\text{s}^{-1}$ aunque el orden no sea $1$.
5. Afirmar que $k$ cambia al variar la concentración de los reactivos o el volumen del recipiente.
6. Sustituir $T$ en ${}^\circ\text{C}$ o $E_a$ en $\text{kJ}\cdot\text{mol}^{-1}$ dentro de la ecuación de Arrhenius (con $R$ en $\text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$).
7. Afirmar que un catalizador modifica $\Delta H$, hace más espontánea la reacción o desplaza el equilibrio aumentando el rendimiento.
8. Decir que al subir la temperatura la reacción va más rápido *«porque las moléculas chocan más veces»* sin mencionar el **aumento exponencial de choques con energía $\ge E_a$**.
9. Incluir productos o intermedios de reacción en la ley de velocidad.
10. Confundir la constante cinética ($k$, minúscula) con la constante de equilibrio ($K_c$, mayúscula).

### 8.2. Ocho cuestiones teórico-prácticas tipo PAU Madrid (con respuesta modelo)

1. **«En una reacción $A + 2B \rightarrow C$, el orden total es siempre 3.»**
   *Falso.* Los órdenes parciales se determinan experimentalmente y solo coinciden con los coeficientes estequiométricos si se trata de una reacción elemental (en una única etapa).
2. **«Si se añade un catalizador positivo a un sistema en equilibrio, aumenta el rendimiento de productos.»**
   *Falso.* El catalizador reduce la $E_a$ tanto de la reacción directa como de la inversa en la misma cuantía, acelerando ambas por igual. Por ello, disminuye el tiempo para alcanzar el equilibrio, pero $K_c$ y las concentraciones en el equilibrio no varían.
3. **«Las unidades de la constante cinética $k$ son siempre $\text{s}^{-1}$.»**
   *Falso.* Sus unidades dependen del orden total $n$ según $\text{mol}^{1-n}\cdot\text{L}^{n-1}\cdot\text{s}^{-1}$; solo son $\text{s}^{-1}$ cuando la reacción es de primer orden ($n=1$).
4. **«Al duplicar la concentración de un reactivo, siempre se duplica la velocidad.»**
   *Falso.* Solo se duplica si el orden parcial respecto a ese reactivo es $1$. Si es de orden $0$, no cambia; si es de orden $2$, se cuadruplica ($2^2 = 4$).
5. **«Un descenso de temperatura disminuye la constante cinética $k$.»**
   *Verdadero.* Según Arrhenius ($k = A e^{-E_a/(RT)}$), al disminuir $T$, aumenta $E_a/(RT)$, el exponente $-E_a/(RT)$ se hace más negativo, disminuye $e^{-E_a/(RT)}$ y, por tanto, disminuye $k$ (y con ella $v$).
6. **«Toda reacción exotérmica es rápida.»**
   *Falso.* Que $\Delta H < 0$ indica que es favorable entálpicamente (termodinámica), pero la velocidad depende de la energía de activación $E_a$ (cinética). Si $E_a$ es muy elevada, la reacción será muy lenta a temperatura ambiente.
7. **«Al reducir a la mitad el volumen de un reactor con gases a $T$ constante, aumenta $k$.»**
   *Falso.* Reducir el volumen aumenta la concentración de los gases ($n/V$), por lo que aumenta $v$, pero $k$ solo depende de $T$ y de los catalizadores, luego $k$ permanece constante.
8. **«Si $v = k[A]^2$ y $[A]$ se reduce a la mitad, la velocidad se reduce a la cuarta parte.»**
   *Verdadero.* $v' = k([A]/2)^2 = \frac{1}{4}k[A]^2 = v/4$.

---

## 9. Guion Sugerido para una Clase de 90 Minutos

| Tramo | Tiempo | Objetivo didáctico | Ejercicios / Actividades |
| :--- | :---: | :--- | :--- |
| **0. Apertura e introducción** | 5 min | Definir Cinética Química, contraste Termodinámica vs. Cinética ($2\,\text{H}_2+\text{O}_2$), ejemplos cotidianos y mapa del tema. | Diálogo inicial + tabla comparativa. |
| **1. Velocidad y estequiometría** | 15 min | Distinguir $v_{\text{reacción}}$ de $v_{\text{especie}}$, unidades y paso moles $\to$ molaridad. | Ejemplo 1 (tablero) + lectura de gráfica $[R](t)$. |
| **2. Ley de velocidad y tablas** | 25 min | Plantear $v = k[A]^\alpha[B]^\beta$, hallar órdenes sin integrales, deducir unidades de $k$ y cambios de volumen. | Ejemplos 2 y 3 (hacer que el alumno resuelva el segundo solo). |
| **3. Colisiones, perfiles y catálisis** | 15 min | Dibujar perfiles exo/endo, relación $\Delta H = E_{a,\text{dir}} - E_{a,\text{inv}}$, efecto del catalizador sobre $E_a$ y no sobre $K_c$. | Ejemplo 4 + 4 cuestiones V/F rápidas orales. |
| **4. Arrhenius y temperatura** | 15 min | Maxwell-Boltzmann cualitativo, cadena lógica de Arrhenius y paso obligado a $\text{K}$ y $\text{J}\cdot\text{mol}^{-1}$. | Ejemplo 5 (cálculo de $E_a$ con calculadora). |
| **5. Mecanismos (+ ampliación CEU)** | 15 min | Etapa lenta, intermedio vs. catalizador; solo si lo da en clase, tabla cerrada de orden 0/1/2 y $t_{1/2}$. | Ejemplo 6 (y Ejemplo 7 si lo ve en su colegio). |
