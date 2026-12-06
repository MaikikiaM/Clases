import os
import math
import random
import subprocess

OUTPUT_DIR = r"C:\Users\migue\Antigravity\Clases\Apuntes-y-Ejercicios\Quimica\Cinetica-Quimica"
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def frac(num, den):
    return f'<span class="frac"><span class="num">{num}</span><span class="den">{den}</span></span>'


def svg_conc_time():
    # Curva exacta [A](t) = 0.80 / (1 + 0.05 * t) para t en [0, 80]
    def x_px(t):
        return 42.0 + (t / 80.0) * 230.0

    def y_px(c):
        return 120.0 - (c / 0.80) * 100.0

    pts = " ".join(
        f"{x_px(t):.1f},{y_px(0.80 / (1.0 + 0.05 * t)):.1f}"
        for t in range(0, 81, 2)
    )
    x0, y0 = x_px(0), y_px(0.80)
    xt_end, yt_end = x_px(20), y_px(0.0)
    x1, y1 = x_px(20), y_px(0.40)
    x2, y2 = x_px(60), y_px(0.20)
    return f'''<svg viewBox="0 0 300 144" width="265" height="128" style="display:block; margin:6pt auto 4pt auto;">
  <line x1="42" y1="120" x2="285" y2="120" stroke="#000" stroke-width="1.2"/>
  <line x1="42" y1="120" x2="42" y2="12" stroke="#000" stroke-width="1.2"/>
  <polygon points="285,120 278,117 278,123" fill="#000"/>
  <polygon points="42,12 39,19 45,19" fill="#000"/>
  <text x="164" y="138" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle">t (s)</text>
  <text x="14" y="66" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle" transform="rotate(-90 14,66)">[A] (mol/L)</text>
  <polyline points="{pts}" fill="none" stroke="#000" stroke-width="1.7"/>
  <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{xt_end:.1f}" y2="{yt_end:.1f}" stroke="#000" stroke-width="1.0" stroke-dasharray="3,2"/>
  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="1.15"/>
  <circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.4" fill="#000"/>
  <circle cx="{x2:.1f}" cy="{y2:.1f}" r="2.4" fill="#000"/>
  <line x1="{x1:.1f}" y1="120" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="{x2:.1f}" y1="120" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="42" y1="{y1:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="42" y1="{y2:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <text x="38" y="{y0+3:.1f}" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">0,80</text>
  <text x="38" y="{y1+3:.1f}" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">0,40</text>
  <text x="38" y="{y2+3:.1f}" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">0,20</text>
  <text x="{x1:.1f}" y="130" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">20</text>
  <text x="{x2:.1f}" y="130" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">60</text>
  <text x="{xt_end+4:.1f}" y="114" font-family="Calibri, Arial" font-size="8.5">Tangente en t=0</text>
</svg>'''


def svg_arrhenius_plot():
    return '''<svg viewBox="0 0 290 138" width="255" height="122" style="display:block; margin:6pt auto 4pt auto;">
  <line x1="42" y1="114" x2="274" y2="114" stroke="#000" stroke-width="1.2"/>
  <line x1="42" y1="114" x2="42" y2="12" stroke="#000" stroke-width="1.2"/>
  <polygon points="274,114 267,111 267,117" fill="#000"/>
  <polygon points="42,12 39,19 45,19" fill="#000"/>
  <text x="158" y="131" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle">1 / T (K⁻¹)</text>
  <text x="14" y="62" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle" transform="rotate(-90 14,62)">ln k</text>
  <line x1="42" y1="26" x2="250" y2="104" stroke="#000" stroke-width="1.6"/>
  <circle cx="94" cy="45.5" r="2.4" fill="#000"/>
  <circle cx="198" cy="84.5" r="2.4" fill="#000"/>
  <line x1="94" y1="114" x2="94" y2="45.5" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="198" y1="114" x2="198" y2="84.5" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="42" y1="45.5" x2="94" y2="45.5" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="42" y1="84.5" x2="198" y2="84.5" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <text x="38" y="29" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">12,0</text>
  <text x="38" y="48" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">4,5</text>
  <text x="38" y="87" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">-10,5</text>
  <text x="94" y="124" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">1,0·10⁻³</text>
  <text x="198" y="124" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">3,0·10⁻³</text>
</svg>'''


def table_html(headers, rows):
    ths = "".join(f"<th>{h}</th>" for h in headers)
    trs = []
    for r in rows:
        tds = "".join(f"<td>{c}</td>" for c in r)
        trs.append(f"<tr>{tds}</tr>")
    return f'<table class="data-table"><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table>'


def verify_all():
    R = 8.314
    assert abs((0.40 - 0.10) / 40.0 - 7.5e-3) < 1e-12
    assert abs(7.5e-3 / 3.0 - 2.5e-3) < 1e-12
    assert abs(1.92 / (64.0 * 60.0) - 5.0e-4) < 1e-12
    assert abs(7.0e-5 / (0.010**2 * 0.010) - 70.0) < 1e-9
    assert abs(1.4e-5 / (0.040 * 0.040) - 8.75e-3) < 1e-12
    assert abs(1.6e-2 / (0.20 * 0.20**2) - 2.0) < 1e-9
    assert abs(1.0e-3 / (0.10 * 0.04**0.5) - 0.05) < 1e-9
    assert round(math.log(0.057 / 0.028) / math.log(2)) == 1
    assert round(math.log(0.224 / 0.057) / math.log(2)) == 2
    assert abs(0.020 / (0.10 * 0.10**2) - 20.0) < 1e-9
    assert abs(0.80 * (0.15**2) * 0.20 - 3.6e-3) < 1e-12
    assert abs(0.80 * (0.25**2) * 0.20 - 1.0e-2) < 1e-12
    assert abs(0.80 * (0.15**2) * 0.35 - 6.3e-3) < 1e-12
    assert abs(math.log(1.0e-2 / 3.6e-3) / math.log(0.25 / 0.15) - 2.0) < 1e-9
    ea1 = R * math.log(40.0) / (1.0/300.0 - 1.0/350.0)
    assert abs(ea1 / 1000.0 - 64.4056) < 0.05
    k2_a2 = 1.2e-3 * math.exp((55000.0 / R) * (1.0/298.0 - 1.0/320.0))
    assert abs(k2_a2 - 5.51e-3) < 5e-5
    t2_a3 = 1.0 / (1.0/298.0 - (R / 60000.0) * math.log(2.0))
    assert abs(t2_a3 - 306.8) < 0.1
    assert abs(4.0e10 * math.exp(-80000.0 / (R * 400.0)) - 1.41) < 0.05
    a5 = 2.5e-3 * math.exp(52000.0 / (R * 310.0))
    assert abs(a5 / 1e6 - 1.45) < 0.05
    assert abs(math.exp(25000.0 / (R * 300.0)) - 22536.0) < 50.0
    assert abs(7500.0 * R / 1000.0 - 62.355) < 0.02
    assert abs(math.exp(12.0) - 162754.79) < 5.0
    f1 = math.exp((40000.0 / R) * (1.0/300.0 - 1.0/310.0))
    f2 = math.exp((90000.0 / R) * (1.0/300.0 - 1.0/310.0))
    assert abs(f1 - 1.677) < 0.01 and abs(f2 - 3.20) < 0.02


# ==============================================================================
# 30 EJERCICIOS PUROS DE CINÉTICA QUÍMICA (1 POR CADA CASO/VARIANTE DISTINTA)
# ==============================================================================
exercises = [
    # --- BLOQUE 1: VELOCIDAD MEDIA, INSTANTÁNEA, ESTEQUIOMETRÍA Y GRÁFICAS (5) ---
    {
        "prompt": """Para la síntesis del amoniaco, N<sub>2</sub>(g) + 3 H<sub>2</sub>(g) &rarr; 2 NH<sub>3</sub>(g), en un recipiente cerrado de 2,0 L, entre t<sub>1</sub> = 10 s y t<sub>2</sub> = 50 s la cantidad de H<sub>2</sub> desciende de 0,80 mol a 0,20 mol. Calcule:<br>
        a) La velocidad media de desaparición del H<sub>2</sub>.<br>
        b) La velocidad media global de la reacción.<br>
        c) La velocidad media de formación del NH<sub>3</sub> y los moles de NH<sub>3</sub> producidos en ese intervalo.""",
        "solution": f"""<b>Paso previo (moles a molaridad):</b> [H<sub>2</sub>]<sub>1</sub> = {frac("0,80","2,0")} = 0,40 M; [H<sub>2</sub>]<sub>2</sub> = {frac("0,20","2,0")} = 0,10 M; &Delta;t = 50 &minus; 10 = 40 s.<br>
        a) v<sub>des</sub>(H<sub>2</sub>) = &minus;{frac("0,10 &minus; 0,40","40")} = <b>7,5 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v&#772; = {frac("1","3")} v<sub>des</sub>(H<sub>2</sub>) = <b>2,5 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) v<sub>form</sub>(NH<sub>3</sub>) = 2 &middot; v&#772; = <b>5,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>. &Delta;n(NH<sub>3</sub>) = (5,0 &middot; 10<sup>&minus;3</sup> &middot; 40) &middot; 2,0 = <b>0,40 mol</b>."""
    },
    {
        "prompt": """En la reacción 2 SO<sub>2</sub>(g) + O<sub>2</sub>(g) &rarr; 2 SO<sub>3</sub>(g), el SO<sub>2</sub> desaparece a razón de 1,92 g&middot;L<sup>&minus;1</sup>&middot;min<sup>&minus;1</sup>. Exprese en mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>:<br>
        a) La velocidad de desaparición del SO<sub>2</sub>.<br>
        b) La velocidad global de la reacción, la de desaparición del O<sub>2</sub> y la de formación del SO<sub>3</sub>. <i>(Datos: S = 32; O = 16).</i>""",
        "solution": f"""M(SO<sub>2</sub>) = 32 + 32 = 64 g/mol.<br>
        a) v<sub>des</sub>(SO<sub>2</sub>) = {frac("1,92 g","64 g/mol")} &middot; {frac("1","L &middot; 60 s")} = <b>5,0 &middot; 10<sup>&minus;4</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v = {frac("5,0 &middot; 10<sup>&minus;4</sup>","2")} = <b>2,5 &middot; 10<sup>&minus;4</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>; &nbsp; v<sub>des</sub>(O<sub>2</sub>) = v = <b>2,5 &middot; 10<sup>&minus;4</sup> M&middot;s<sup>&minus;1</sup></b>; &nbsp; v<sub>form</sub>(SO<sub>3</sub>) = 2v = <b>5,0 &middot; 10<sup>&minus;4</sup> M&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""Para la descomposición A &rarr; 2 B se mide [A] en función del tiempo:{table_html(["t (s)", "0", "20", "40", "60"], [["[A] (mol&middot;L<sup>&minus;1</sup>)", "1,00", "0,60", "0,36", "0,22"]])}
        a) Calcule la velocidad media de reacción en el intervalo [0, 20] s y en el intervalo [40, 60] s.<br>
        b) Calcule la velocidad media de formación de B en los primeros 40 s.""",
        "solution": f"""a) En [0, 20] s: v&#772; = &minus;{frac("0,60 &minus; 1,00","20 &minus; 0")} = <b>0,020 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>. En [40, 60] s: v&#772; = &minus;{frac("0,22 &minus; 0,36","60 &minus; 40")} = <b>7,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b> (disminuye al bajar [A]).<br>
        b) v<sub>des</sub>(A) = &minus;{frac("0,36 &minus; 1,00","40")} = 0,016 M&middot;s<sup>&minus;1</sup> &rArr; v<sub>form</sub>(B) = 2 &middot; 0,016 = <b>0,032 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""La gráfica representa [A] frente al tiempo para la reacción 2 A(g) &rarr; B(g).{svg_conc_time()}
        a) Calcule la velocidad media de desaparición de A y la velocidad media de reacción entre t = 20 s y t = 60 s.<br>
        b) Explique cómo se halla gráficamente la velocidad instantánea en t = 0 s y por qué la velocidad disminuye con el tiempo.""",
        "solution": f"""a) v<sub>des</sub>(A) = &minus;{frac("0,20 &minus; 0,40","60 &minus; 20")} = <b>5,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>; &nbsp; v&#772; = {frac("5,0 &middot; 10<sup>&minus;3</sup>","2")} = <b>2,5 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) Es el valor absoluto de la pendiente de la recta <b>tangente</b> a la curva en t = 0 (dividida por 2 para la global; en la gráfica: 0,80/20 = 0,040 M&middot;s<sup>&minus;1</sup> de desaparición, luego v<sub>0</sub> = 0,020 M&middot;s<sup>&minus;1</sup>). Disminuye al avanzar el tiempo porque baja [A] y con ella el número de choques eficaces por segundo."""
    },
    {
        "prompt": f"""En la reacción 2 N<sub>2</sub>O<sub>5</sub>(g) &rarr; 4 NO<sub>2</sub>(g) + O<sub>2</sub>(g), un alumno escribe: &laquo;v = {frac("&Delta;[N<sub>2</sub>O<sub>5</sub>]","&Delta;t")} = &minus;0,020 mol/s&raquo;. Indique los tres errores cometidos y escriba la expresión correcta.""",
        "solution": """<b>Errores:</b> (1) Falta el signo menos delante del reactivo porque la velocidad es siempre positiva; (2) falta dividir por el coeficiente <b>2</b> para obtener la velocidad global; (3) las unidades deben ser <b>mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>, no mol/s.<br>
        <b>Correcta:</b> v = &minus;&frac12; (&Delta;[N<sub>2</sub>O<sub>5</sub>]/&Delta;t) = +0,010 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>."""
    },

    # --- BLOQUE 2: ECUACIÓN DE VELOCIDAD, ÓRDENES, TABLAS, UNIDADES DE k, V/P (11) ---
    {
        "prompt": f"""Para la reacción 2 NO(g) + O<sub>2</sub>(g) &rarr; 2 NO<sub>2</sub>(g) a 25 &deg;C, se obtienen los datos:{table_html(["Exp.", "[NO]<sub>0</sub> (M)", "[O<sub>2</sub>]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,010","0,010","7,0 &middot; 10<sup>&minus;5</sup>"],["2","0,020","0,010","2,8 &middot; 10<sup>&minus;4</sup>"],["3","0,010","0,030","2,1 &middot; 10<sup>&minus;4</sup>"]])}
        a) Determine los órdenes parciales, el orden total y la ley de velocidad.<br>
        b) Calcule k con sus unidades.<br>
        c) Partiendo del Exp. 1, ¿en qué factor cambia la velocidad si el volumen del reactor se reduce a la mitad a T constante?""",
        "solution": f"""a) v = k[NO]<sup>&alpha;</sup>[O<sub>2</sub>]<sup>&beta;</sup>. Exp. 2/1: {frac("2,8&middot;10<sup>&minus;4</sup>","7,0&middot;10<sup>&minus;5</sup>")} = 4 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 2</b>. Exp. 3/1: {frac("2,1&middot;10<sup>&minus;4</sup>","7,0&middot;10<sup>&minus;5</sup>")} = 3 = 3<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>. Orden total = <b>3</b>; <b>v = k[NO]<sup>2</sup>[O<sub>2</sub>]</b>.<br>
        b) k = {frac("7,0&middot;10<sup>&minus;5</sup>","(0,010)<sup>2</sup>(0,010)")} = <b>70 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) Si V' = V/2 a T cte, [NO]' = 2[NO] y [O<sub>2</sub>]' = 2[O<sub>2</sub>] (y k no cambia): v' = k(2[NO])<sup>2</sup>(2[O<sub>2</sub>]) = <b>8v</b> (se multiplica por 8)."""
    },
    {
        "prompt": f"""Para la reacción en disolución acuosa S<sub>2</sub>O<sub>8</sub><sup>2&minus;</sup>(ac) + 3 I<sup>&minus;</sup>(ac) &rarr; 2 SO<sub>4</sub><sup>2&minus;</sup>(ac) + I<sub>3</sub><sup>&minus;</sup>(ac) a 25 &deg;C, se obtienen estos datos:{table_html(["Exp.", "[S<sub>2</sub>O<sub>8</sub><sup>2&minus;</sup>]<sub>0</sub> (M)", "[I<sup>&minus;</sup>]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,040","0,040","1,4 &middot; 10<sup>&minus;5</sup>"],["2","0,080","0,040","2,8 &middot; 10<sup>&minus;5</sup>"],["3","0,080","0,020","1,4 &middot; 10<sup>&minus;5</sup>"]])}
        a) Determine los órdenes parciales, el orden total y la ecuación de velocidad.<br>
        b) Calcule k con sus unidades.<br>
        c) Calcule la velocidad inicial de formación del ion SO<sub>4</sub><sup>2&minus;</sup> en el Experimento 1.""",
        "solution": f"""a) Exp. 2/1 ([I<sup>&minus;</sup>] cte): {frac("2,8&middot;10<sup>&minus;5</sup>","1,4&middot;10<sup>&minus;5</sup>")} = 2 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 1</b>. Exp. 2/3 ([S<sub>2</sub>O<sub>8</sub><sup>2&minus;</sup>] cte): {frac("2,8&middot;10<sup>&minus;5</sup>","1,4&middot;10<sup>&minus;5</sup>")} = 2 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>.<br>
        Orden total = <b>2</b>; ley: <b>v = k[S<sub>2</sub>O<sub>8</sub><sup>2&minus;</sup>][I<sup>&minus;</sup>]</b>.<br>
        b) k = {frac("1,4&middot;10<sup>&minus;5</sup>","0,040 &middot; 0,040")} = <b>8,75 &middot; 10<sup>&minus;3</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) v<sub>form,0</sub>(SO<sub>4</sub><sup>2&minus;</sup>) = 2 &middot; v<sub>0</sub> = 2 &middot; 1,4 &middot; 10<sup>&minus;5</sup> = <b>2,8 &middot; 10<sup>&minus;5</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""Para A + B + C &rarr; Productos, se obtienen estos datos:{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "[C]<sub>0</sub> (M)", "v<sub>0</sub> (M&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,10","0,10","2,0 &middot; 10<sup>&minus;3</sup>"],["2","0,20","0,10","0,10","2,0 &middot; 10<sup>&minus;3</sup>"],["3","0,10","0,30","0,10","6,0 &middot; 10<sup>&minus;3</sup>"],["4","0,30","0,20","0,20","1,6 &middot; 10<sup>&minus;2</sup>"]])}
        a) Calcule los órdenes parciales, el orden total y la ecuación de velocidad.<br>
        b) Calcule k con sus unidades.""",
        "solution": f"""a) Exp. 2/1: {frac("2,0&middot;10<sup>&minus;3</sup>","2,0&middot;10<sup>&minus;3</sup>")} = 1 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 0</b>. Exp. 3/1: {frac("6,0&middot;10<sup>&minus;3</sup>","2,0&middot;10<sup>&minus;3</sup>")} = 3 = 3<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>.<br>
        Exp. 4/1: {frac("1,6&middot;10<sup>&minus;2</sup>","2,0&middot;10<sup>&minus;3</sup>")} = 8 = 3<sup>0</sup> &middot; 2<sup>1</sup> &middot; 2<sup>&gamma;</sup> = 2 &middot; 2<sup>&gamma;</sup> &rArr; 2<sup>&gamma;</sup> = 4 &rArr; <b>&gamma; = 2</b>.<br>
        Orden total = <b>3</b>; ley: <b>v = k[B][C]<sup>2</sup></b>.<br>
        b) k = {frac("2,0&middot;10<sup>&minus;3</sup>","0,10 &middot; (0,10)<sup>2</sup>")} = <b>2,0 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""Para la reacción X + Y &rarr; Z se obtienen las velocidades iniciales:{table_html(["Exp.", "[X]<sub>0</sub> (M)", "[Y]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,04","1,0 &middot; 10<sup>&minus;3</sup>"],["2","0,10","0,16","2,0 &middot; 10<sup>&minus;3</sup>"],["3","0,30","0,04","3,0 &middot; 10<sup>&minus;3</sup>"]])}
        Halle los órdenes parciales, la ley de velocidad y k con sus unidades.""",
        "solution": f"""Exp. 3/1: {frac("3,0&middot;10<sup>&minus;3</sup>","1,0&middot;10<sup>&minus;3</sup>")} = 3 = 3<sup>&alpha;</sup> &rArr; <b>&alpha; = 1</b>. Exp. 2/1: {frac("2,0&middot;10<sup>&minus;3</sup>","1,0&middot;10<sup>&minus;3</sup>")} = 2 = 4<sup>&beta;</sup> &rArr; &beta; = {frac("ln 2","ln 4")} = <b>0,5 (1/2)</b>.<br>
        Ley: <b>v = k[X][Y]<sup>1/2</sup></b> (orden total = 1,5). k = {frac("1,0&middot;10<sup>&minus;3</sup>","0,10 &middot; 0,04<sup>0,5</sup>")} = <b>0,050 L<sup>1/2</sup>&middot;mol<sup>&minus;1/2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""Para 2 A(g) + B(g) &rarr; C(g) a temperatura constante se miden estos datos experimentales:{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,020","0,010","0,028"],["2","0,020","0,020","0,057"],["3","0,040","0,020","0,224"]])}
        Determine los órdenes parciales, la ecuación de velocidad y el valor medio aproximado de k con sus unidades.""",
        "solution": f"""Exp. 2/1: {frac("0,057","0,028")} = 2,036 &approx; 2 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>. Exp. 3/2: {frac("0,224","0,057")} = 3,93 &approx; 4 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 2</b>.<br>
        Ley: <b>v = k[A]<sup>2</sup>[B]</b>. De los tres experimentos: k<sub>1</sub> = 7000, k<sub>2</sub> = 7125, k<sub>3</sub> = 7000 &rArr; k &approx; <b>7,0 &middot; 10<sup>3</sup> L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""Para la reacción 2 A + B &rarr; C, la tabla recoge la <i>velocidad inicial de desaparición de A</i>, v<sub>des,0</sub>(A):{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "v<sub>des,0</sub>(A) (M&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,10","0,020"],["2","0,20","0,10","0,040"],["3","0,10","0,20","0,080"]])}
        a) Halle los órdenes parciales y escriba la ley de velocidad.<br>
        b) Calcule la constante k referida a la <b>velocidad global de reacción</b> (recuerde el coeficiente estequiométrico de A).""",
        "solution": f"""a) Como v<sub>des</sub>(A) = 2v, los cocientes entre experimentos dan directamente los órdenes: Exp. 2/1 = 2 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 1</b>; Exp. 3/1 = 4 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 2</b>. Ley: <b>v = k[A][B]<sup>2</sup></b>.<br>
        b) En el Exp. 1, la velocidad global es v<sub>0</sub> = {frac("v<sub>des,0</sub>(A)","2")} = {frac("0,020","2")} = 0,010 M&middot;s<sup>&minus;1</sup>. Luego k = {frac("0,010","0,10 &middot; 0,10<sup>2</sup>")} = <b>10 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""Para P + Q &rarr; R se miden las velocidades iniciales siguientes:{table_html(["Exp.", "[P]<sub>0</sub> (M)", "[Q]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,15","0,20","3,6 &middot; 10<sup>&minus;3</sup>"],["2","0,25","0,20","1,0 &middot; 10<sup>&minus;2</sup>"],["3","0,15","0,35","6,3 &middot; 10<sup>&minus;3</sup>"]])}
        Determine los órdenes parciales (usando logaritmos si no son potencias evidentes), la ley de velocidad y k con sus unidades.""",
        "solution": f"""Exp. 2/1 ([Q] cte): {frac("1,0&middot;10<sup>&minus;2</sup>","3,6&middot;10<sup>&minus;3</sup>")} = ({frac("0,25","0,15")})<sup>&alpha;</sup> &rArr; &alpha; = {frac("ln(2,778)","ln(1,667)")} = <b>2</b>.<br>
        Exp. 3/1 ([P] cte): {frac("6,3&middot;10<sup>&minus;3</sup>","3,6&middot;10<sup>&minus;3</sup>")} = 1,75 = ({frac("0,35","0,20")})<sup>&beta;</sup> = 1,75<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>.<br>
        Ley: <b>v = k[P]<sup>2</sup>[Q]</b>; &nbsp; k = {frac("3,6&middot;10<sup>&minus;3</sup>","0,15<sup>2</sup> &middot; 0,20")} = <b>0,80 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """a) Indique el orden total de cada reacción a partir de las unidades de k: k<sub>1</sub> = 3,4 &middot; 10<sup>&minus;2</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>; &nbsp; k<sub>2</sub> = 1,8 &middot; 10<sup>&minus;4</sup> s<sup>&minus;1</sup>; &nbsp; k<sub>3</sub> = 6,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>; &nbsp; k<sub>4</sub> = 2,5 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;min<sup>&minus;1</sup>.<br>
        b) Deduzca las unidades de k para v = k[A]<sup>3/2</sup> y para v = k[A]<sup>2</sup>[B]<sup>2</sup>.""",
        "solution": f"""a) Con [k] = mol<sup>1&minus;n</sup>&middot;L<sup>n&minus;1</sup>&middot;t<sup>&minus;1</sup>: k<sub>1</sub> &rarr; <b>orden 2</b>; &nbsp; k<sub>2</sub> &rarr; <b>orden 1</b>; &nbsp; k<sub>3</sub> &rarr; <b>orden 0</b>; &nbsp; k<sub>4</sub> &rarr; <b>orden 3</b>.<br>
        b) Para orden 3/2: {frac("mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>","(mol&middot;L<sup>&minus;1</sup>)<sup>3/2</sup>")} = <b>L<sup>1/2</sup>&middot;mol<sup>&minus;1/2</sup>&middot;s<sup>&minus;1</sup></b>. Para orden 4: <b>L<sup>3</sup>&middot;mol<sup>&minus;3</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Para 2 A(g) + B(g) &rarr; C(g), se conoce que v = k[A][B] con k = 0,25 L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>. En un matraz de 2,0 L se introducen 0,40 mol de A y 0,60 mol de B.<br>
        a) Calcule la velocidad inicial.<br>
        b) Calcule la velocidad cuando se hayan consumido 0,10 mol de B.""",
        "solution": """a) [A]<sub>0</sub> = 0,40/2,0 = 0,20 M; [B]<sub>0</sub> = 0,60/2,0 = 0,30 M &rArr; v<sub>0</sub> = 0,25 &middot; 0,20 &middot; 0,30 = <b>0,015 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) Si reaccionan 0,10 mol de B, reaccionan 0,20 mol de A. Quedan 0,20 mol de A ([A] = 0,10 M) y 0,50 mol de B ([B] = 0,25 M). Luego v = 0,25 &middot; 0,10 &middot; 0,25 = <b>6,25 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Para la reacción en fase gas A(g) + B(g) &rarr; C(g) con v = k[A]<sup>2</sup>[B], justifique qué ocurre con k y con v si a temperatura constante:<br>
        a) Se duplica el volumen del recipiente manteniendo los moles.<br>
        b) Se triplica la presión comprimiendo el gas en un pistón móvil.<br>
        c) Se introduce argón (gas inerte) manteniendo constantes V y T.""",
        "solution": """a) k <b>no varía</b>; al duplicar V, [A] y [B] bajan a la mitad, luego v' = k([A]/2)<sup>2</sup>([B]/2) = <b>v/8</b>.<br>
        b) Al triplicar P (V' = V/3), las concentraciones se triplican y k no cambia: v' = k(3[A])<sup>2</sup>(3[B]) = <b>27v</b>.<br>
        c) Al añadir gas inerte a V y T constantes, no cambian ni [A], ni [B], ni k, luego <b>v no varía</b>."""
    },
    {
        "prompt": """a) En 2 NO(g) + 2 H<sub>2</sub>(g) &rarr; N<sub>2</sub>(g) + 2 H<sub>2</sub>O(g), la ley experimental es v = k[NO]<sup>2</sup>[H<sub>2</sub>]. ¿Por qué el orden respecto al H<sub>2</sub> es 1 y no 2 como indica la ecuación ajustada?<br>
        b) En otra reacción A + B &rarr; P de orden 2 respecto a A y orden 0 respecto a B, ¿cómo varía la velocidad si se triplica [A] y se reduce a la mitad [B]?""",
        "solution": """a) Porque los órdenes parciales <b>no se deducen de la estequiometría global</b>, sino que se determinan <b>experimentalmente</b>.<br>
        b) Su ley es v = k[A]<sup>2</sup>; al triplicar [A] y dividir [B] entre 2, v' = k(3[A])<sup>2</sup> = <b>9v</b> (se multiplica por 9; [B] no influye porque su orden es 0)."""
    },

    # --- BLOQUE 3: 6 FACTORES, COLISIONES Y CATALIZADORES (4) ---
    {
        "prompt": """Enumere los 6 factores que modifican la velocidad de una reacción química y explique brevemente el efecto de cada uno sobre la velocidad y sobre la constante cinética k.""",
        "solution": """1) <b>Naturaleza de los reactivos:</b> enlaces más débiles/iónicos &rArr; mayor k y mayor v.<br>
        2) <b>Estado físico / superficie de contacto:</b> gases/disoluciones y sólidos pulverizados aumentan los choques por segundo &rArr; mayor v (no cambia k).<br>
        3) <b>Concentración:</b> más partículas por volumen &rArr; más choques por segundo &rArr; mayor v si orden &gt; 0 (<b>no cambia k</b>).<br>
        4) <b>Presión (en gases a T cte):</b> subir P reduciendo V aumenta [X] = P/(RT) &rArr; mayor v (<b>no cambia k</b>).<br>
        5) <b>Temperatura:</b> sube exponencialmente la fracción de choques eficaces &rArr; <b>aumenta k</b> y v.<br>
        6) <b>Catalizadores:</b> modifican el proceso sin consumirse &rArr; <b>cambian k</b> y v. <i>(En reacciones fotoquímicas también interviene la luz/radiación UV).</i>"""
    },
    {
        "prompt": """a) Explique por qué una pastilla efervescente reacciona mucho más rápido si se introduce triturada en polvo en agua que si se introduce entera, e indique si varía k.<br>
        b) Explique qué significa «naturaleza de los reactivos» y justifique por qué Ag<sup>+</sup>(ac) + Cl<sup>&minus;</sup>(ac) &rarr; AgCl(s) es casi instantánea mientras que la oxidación del hierro a 25 &deg;C es muy lenta.""",
        "solution": """a) Al triturarla aumenta enormemente la <b>superficie de contacto</b> sólido-líquido, multiplicándose los choques por segundo sin que varíe k.<br>
        b) Se refiere al tipo de enlaces a romper/reorganizar: los iones Ag<sup>+</sup> y Cl<sup>&minus;</sup> ya están disueltos y libres (choque inmediato sin enlaces covalentes que romper), mientras que oxidar hierro sólido exige romper enlaces metálicos y covalentes del O<sub>2</sub> en la superficie."""
    },
    {
        "prompt": """Justifique usando la Teoría de Colisiones por qué (es el nombre formal de la teoría, pero es lo de siempre):<br>
        a) Un aumento de la concentración de reactivos aumenta la velocidad de reacción.<br>
        b) No todos los choques entre moléculas de reactivos producen reacción química.""",
        "solution": """a) Al aumentar la concentración hay más partículas por unidad de volumen, lo que incrementa la <b>frecuencia total de choques</b> por segundo y, por tanto, el número de choques eficaces por segundo.<br>
        b) Para que un choque sea <b>eficaz</b> debe cumplir dos condiciones simultáneas: tener <b>energía suficiente</b> para romper los enlaces iniciales y producirse con la <b>orientación espacial adecuada</b>."""
    },
    {
        "prompt": """a) Explique qué es un catalizador positivo, qué es un inhibidor y distinga con un ejemplo entre catálisis homogénea, heterogénea y enzimática.<br>
        b) Indique qué le ocurre a la velocidad de CaCO<sub>3</sub>(s) + 2 HCl(ac) &rarr; CaCl<sub>2</sub>(ac) + CO<sub>2</sub>(g) + H<sub>2</sub>O(l) si se pulveriza el mármol, si sube [HCl] o si se enfría en hielo a 0 &deg;C.""",
        "solution": """a) Un catalizador positivo acelera la reacción y se recupera inalterado; un inhibidor la frena. Catálisis <b>homogénea</b>: misma fase (I<sup>&minus;</sup>(ac) con H<sub>2</sub>O<sub>2</sub>(ac)); <b>heterogénea</b>: distinta fase por adsorción (Pt en gases); <b>enzimática</b>: enzimas (catalasa).<br>
        b) Pulverizar el mármol: <b>aumenta v</b>; subir [HCl]: <b>aumenta v</b>; enfriar a 0 &deg;C: <b>disminuye v</b> (baja k)."""
    },

    # --- BLOQUE 4: ECUACIÓN DE ARRHENIUS (CÁLCULOS) (6) ---
    {
        "prompt": """La constante cinética de una reacción vale k<sub>1</sub> = 2,0 &middot; 10<sup>&minus;4</sup> s<sup>&minus;1</sup> a 27 &deg;C y k<sub>2</sub> = 8,0 &middot; 10<sup>&minus;3</sup> s<sup>&minus;1</sup> a 77 &deg;C. Calcule la energía de activación E<sub>a</sub> en kJ&middot;mol<sup>&minus;1</sup>. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>; T(K) = t(&deg;C) + 273).</i>""",
        "solution": f"""T<sub>1</sub> = 300 K; T<sub>2</sub> = 350 K. Aplicando ln(k<sub>2</sub>/k<sub>1</sub>) = {frac("E<sub>a</sub>","R")}({frac("1","T<sub>1</sub>")} &minus; {frac("1","T<sub>2</sub>")}):<br>
        ln(40) = {frac("E<sub>a</sub>","8,314")}({frac("1","300")} &minus; {frac("1","350")}) &rArr; 3,6889 = {frac("E<sub>a</sub>","8,314")} &middot; 4,7619 &middot; 10<sup>&minus;4</sup> &rArr; E<sub>a</sub> = 64 406 J/mol = <b>64,4 kJ&middot;mol<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Una reacción de segundo orden tiene k<sub>1</sub> = 1,2 &middot; 10<sup>&minus;3</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup> a 298 K y E<sub>a</sub> = 55,0 kJ&middot;mol<sup>&minus;1</sup>. Calcule k<sub>2</sub> a 320 K con sus unidades. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""E<sub>a</sub> = 55 000 J/mol.<br>
        ln({frac("k<sub>2</sub>","1,2&middot;10<sup>&minus;3</sup>")}) = {frac("55 000","8,314")}({frac("1","298")} &minus; {frac("1","320")}) = 6615,35 &middot; 2,3070 &middot; 10<sup>&minus;4</sup> = 1,526.<br>
        k<sub>2</sub> = 1,2 &middot; 10<sup>&minus;3</sup> &middot; e<sup>1,526</sup> = <b>5,5 &middot; 10<sup>&minus;3</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """La energía de activación de una reacción es E<sub>a</sub> = 60,0 kJ&middot;mol<sup>&minus;1</sup>. ¿A qué temperatura en &deg;C habrá que llevarla para que su velocidad (a iguales concentraciones) sea el doble que a 25 &deg;C? <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>; T(K) = t + 273).</i>""",
        "solution": f"""A concentraciones iguales, v<sub>2</sub>/v<sub>1</sub> = k<sub>2</sub>/k<sub>1</sub> = 2. T<sub>1</sub> = 298 K, E<sub>a</sub> = 60 000 J/mol.<br>
        ln 2 = {frac("60 000","8,314")}({frac("1","298")} &minus; {frac("1","T<sub>2</sub>")}) &rArr; {frac("1","T<sub>2</sub>")} = {frac("1","298")} &minus; {frac("8,314 &middot; ln 2","60 000")} = 3,2597 &middot; 10<sup>&minus;3</sup> K<sup>&minus;1</sup>.<br>
        T<sub>2</sub> = 306,8 K &rArr; t<sub>2</sub> = 306,8 &minus; 273 = <b>33,8 &deg;C</b>."""
    },
    {
        "prompt": """a) Para cierta reacción de primer orden se conoce que A = 4,0 &middot; 10<sup>10</sup> s<sup>&minus;1</sup> y E<sub>a</sub> = 80,0 kJ&middot;mol<sup>&minus;1</sup>. Calcule k a 400 K.<br>
        b) Otra reacción de primer orden tiene k = 2,5 &middot; 10<sup>&minus;3</sup> s<sup>&minus;1</sup> a 310 K y E<sub>a</sub> = 52,0 kJ&middot;mol<sup>&minus;1</sup>. Calcule su factor preexponencial A con sus unidades. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""a) k = 4,0 &middot; 10<sup>10</sup> &middot; e<sup>&minus;80 000 / (8,314 &middot; 400)</sup> = 4,0 &middot; 10<sup>10</sup> &middot; e<sup>&minus;24,056</sup> = <b>1,41 s<sup>&minus;1</sup></b>.<br>
        b) A = k &middot; e<sup>E<sub>a</sub>/(RT)</sup> con {frac("52 000","8,314 &middot; 310")} = 20,176 &rArr; A = 2,5 &middot; 10<sup>&minus;3</sup> &middot; e<sup>20,176</sup> = <b>1,45 &middot; 10<sup>6</sup> s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """a) A 300 K, una reacción sin catalizar tiene E<sub>a</sub> = 75,0 kJ&middot;mol<sup>&minus;1</sup>. Al añadir un catalizador (sin alterar A), el parámetro E<sub>a</sub> en Arrhenius baja a 50,0 kJ&middot;mol<sup>&minus;1</sup>. ¿Cuántas veces aumenta la velocidad?<br>
        b) Se comparan dos reacciones R1 (E<sub>a,1</sub> = 40,0 kJ/mol) y R2 (E<sub>a,2</sub> = 90,0 kJ/mol) al pasar de 300 K a 310 K. ¿Cuál aumenta más proporcionalmente su k? <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""a) {frac("k<sub>cat</sub>","k<sub>no cat</sub>")} = e<sup>(75 000 &minus; 50 000)/(8,314 &middot; 300)</sup> = e<sup>10,023</sup> &approx; <b>2,25 &middot; 10<sup>4</sup> veces</b>.<br>
        b) Con {frac("1","300")} &minus; {frac("1","310")} = 1,0753 &middot; 10<sup>&minus;4</sup> K<sup>&minus;1</sup>: R1 sube un factor <b>1,68</b> y R2 un factor <b>3,20</b>. Es más sensible la de <b>mayor E<sub>a</sub> (R2)</b>."""
    },
    {
        "prompt": f"""La gráfica muestra la representación lineal de Arrhenius (ln k frente a 1/T) para una reacción de orden 1.{svg_arrhenius_plot()}
        a) Calcule la pendiente de la recta y obtenga E<sub>a</sub> en kJ&middot;mol<sup>&minus;1</sup>.<br>
        b) Determine el factor preexponencial A en s<sup>&minus;1</sup>. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""a) Pendiente = {frac("&minus;10,5 &minus; 4,5","3,0&middot;10<sup>&minus;3</sup> &minus; 1,0&middot;10<sup>&minus;3</sup>")} = {frac("&minus;15,0","2,0&middot;10<sup>&minus;3</sup>")} = &minus;7500 K = &minus;{frac("E<sub>a</sub>","R")} &rArr; E<sub>a</sub> = 7500 &middot; 8,314 = 62 355 J/mol = <b>62,4 kJ&middot;mol<sup>&minus;1</sup></b>.<br>
        b) Ordenada en el origen (1/T = 0): ln A = 12,0 &rArr; A = e<sup>12,0</sup> &approx; <b>1,63 &middot; 10<sup>5</sup> s<sup>&minus;1</sup></b>."""
    },

    # --- BLOQUE 5: JUSTIFICACIONES ARRHENIUS Y CUESTIONES V/F PURAS (4) ---
    {
        "prompt": """Justifique de forma rigurosa (combinando la distribución de Maxwell-Boltzmann y la ecuación de Arrhenius) por qué un pequeño aumento de temperatura acelera notablemente una reacción química.""",
        "solution": """1) <b>Maxwell-Boltzmann:</b> al subir T, la curva de energías cinéticas se aplana y se desplaza hacia energías mayores, multiplicando exponencialmente la fracción de moléculas con energía cinética suficiente (no basta con que choquen ligeramente más rápido).<br>
        2) <b>Arrhenius (k = A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>):</b> si T&uarr; &rArr; E<sub>a</sub>/(RT)&darr; &rArr; &minus;E<sub>a</sub>/(RT) se hace menos negativo &rArr; e<sup>&minus;E<sub>a</sub>/(RT)</sup>&uarr; &rArr; k&uarr; &rArr; v&uarr;."""
    },
    {
        "prompt": """a) Justifique mediante la ecuación de Arrhenius qué le ocurre a k y a v si la temperatura desciende de 50 &deg;C a 10 &deg;C.<br>
        b) ¿Qué representa el parámetro A en k = A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>, qué unidades tiene y qué representa el factor exponencial e<sup>&minus;E<sub>a</sub>/(RT)</sup> respecto a la energía cinética?""",
        "solution": """a) Si T&darr; &rArr; E<sub>a</sub>/(RT)&uarr; &rArr; &minus;E<sub>a</sub>/(RT) se hace más negativo &rArr; disminuye e<sup>&minus;E<sub>a</sub>/(RT)</sup> &rArr; <b>disminuye k</b> y <b>disminuye v</b>.<br>
        b) A es el <b>factor de frecuencia</b> (mismas unidades que k; frecuencia de choques con orientación favorable). El término e<sup>&minus;E<sub>a</sub>/(RT)</sup> da la <b>fracción de choques</b> cuya energía cinética supera la barrera (compara E<sub>a</sub> con la escala térmica RT)."""
    },
    {
        "prompt": """a) Un alumno calcula E<sub>a</sub> en Arrhenius metiendo T<sub>1</sub> = 25 &deg;C, T<sub>2</sub> = 50 &deg;C y R = 0,082 atm&middot;L&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>. Señale los dos errores graves y cómo corregirlo.<br>
        b) Razone si son verdaderas o falsas: (i) Las unidades de k son siempre s<sup>&minus;1</sup>; (ii) Al añadir un catalizador, cambian las unidades de k.""",
        "solution": """a) (1) T debe ir en <b>Kelvin</b> (298 K y 323 K); (2) R debe ser <b>8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup></b>.<br>
        b) (i) <b>Falso:</b> dependen del orden total n según mol<sup>1&minus;n</sup>&middot;L<sup>n&minus;1</sup>&middot;s<sup>&minus;1</sup> (solo s<sup>&minus;1</sup> si n = 1). (ii) <b>Falso:</b> cambia el valor numérico de k, no las unidades fijadas por la ley de velocidad."""
    },
    {
        "prompt": """Razone si las siguientes afirmaciones son verdaderas o falsas:<br>
        a) En a A + b B &rarr; Productos, los órdenes parciales coinciden siempre con a y b.<br>
        b) Al duplicar la concentración de un reactivo, la velocidad siempre se duplica.<br>
        c) Si v = k[A]<sup>2</sup> y [A] se reduce a la mitad, la velocidad se reduce a la cuarta parte; además k aumenta si sube [A].""",
        "solution": """a) <b>Falso:</b> los órdenes son experimentales y no tienen por qué coincidir con a y b.<br>
        b) <b>Falso:</b> solo si su orden parcial es 1 (si es 0 no cambia; si es 2 se cuadruplica).<br>
        c) La primera parte es <b>verdadera</b> (v' = k([A]/2)<sup>2</sup> = v/4), pero la segunda es <b>falsa</b>: k no depende de [A], solo de T y de los catalizadores."""
    },
]

assert len(exercises) == 30, f"Se esperaban 30 ejercicios y hay {len(exercises)}"
verify_all()

for i, ex in enumerate(exercises, 1):
    for k in ("prompt", "solution"):
        assert "{" not in ex[k] and "}" not in ex[k], f"Llave sin interpolar en ejercicio {i} ({k})"

rng = random.Random(20261206)
bag = list(exercises)
rng.shuffle(bag)


def build_html(is_solved=False):
    blocks = []
    for idx, ex in enumerate(bag, start=1):
        sol_html = ""
        if is_solved:
            sol_html = f'<div class="solution"><b>Resolución:</b><br>{ex["solution"]}</div>'
        blocks.append(f'''    <div class="exercise">
      <div class="ex-prompt"><span class="ex-num">{idx}.</span> {ex["prompt"]}</div>
      {sol_html}
    </div>''')

    body = "\n".join(blocks)
    title = "bolsa de ejercicios de cinetica quimica (resueltos)" if is_solved else "bolsa de ejercicios de cinetica quimica"

    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 20mm 20mm 20mm 20mm;
  }}
  * {{
    box-sizing: border-box;
  }}
  html, body {{
    font-family: 'Calibri', 'Carlito', 'Segoe UI', Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.38;
    color: #000000;
    margin: 0 !important;
    padding: 0 !important;
    background: #ffffff;
  }}
  .exercise {{
    margin-bottom: {"11pt" if not is_solved else "13pt"};
    page-break-inside: avoid;
    break-inside: avoid;
    text-align: justify;
  }}
  .ex-num {{
    font-weight: 700;
  }}
  .solution {{
    margin-top: 5pt;
    padding-left: 10pt;
    border-left: 1.5pt solid #888888;
  }}
  .data-table {{
    border-collapse: collapse;
    margin: 5pt auto 5pt auto;
    font-size: 10pt;
  }}
  .data-table th, .data-table td {{
    border: 0.75pt solid #000000;
    padding: 2.5pt 8pt;
    text-align: center;
  }}
  .data-table th {{
    font-weight: 700;
    background: #f5f5f5;
  }}
  .frac {{
    display: inline-flex;
    flex-direction: column;
    vertical-align: middle;
    text-align: center;
    font-size: 0.88em;
    line-height: 1.05;
    margin: 0 2px;
  }}
  .frac .num {{
    border-bottom: 0.75pt solid #000000;
    padding: 0 2px 1px 2px;
  }}
  .frac .den {{
    padding: 1px 2px 0 2px;
  }}
  sub, sup {{
    font-size: 0.74em;
    line-height: 0;
    position: relative;
    vertical-align: baseline;
  }}
  sup {{ top: -0.45em; }}
  sub {{ bottom: -0.22em; }}
</style>
</head>
<body>
{body}
</body>
</html>'''


os.makedirs(OUTPUT_DIR, exist_ok=True)
html_student = os.path.join(OUTPUT_DIR, "ejercicios_30_cinetica_quimica.temp.html")
html_solved = os.path.join(OUTPUT_DIR, "ejercicios_30_cinetica_quimica_resueltos.temp.html")
pdf_student = os.path.join(OUTPUT_DIR, "ejercicios_30_cinetica_quimica.pdf")
pdf_solved = os.path.join(OUTPUT_DIR, "ejercicios_30_cinetica_quimica_resueltos.pdf")

with open(html_student, "w", encoding="utf-8") as f:
    f.write(build_html(is_solved=False))
with open(html_solved, "w", encoding="utf-8") as f:
    f.write(build_html(is_solved=True))

for temp_h, out_p in [(html_student, pdf_student), (html_solved, pdf_solved)]:
    cmd = [
        EDGE_EXE,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--virtual-time-budget=5000",
        f"--print-to-pdf={out_p}",
        f"file:///{os.path.abspath(temp_h).replace(os.sep, '/')}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(temp_h):
        os.remove(temp_h)
    if os.path.exists(out_p) and os.path.getsize(out_p) > 2000:
        print(f"[OK] {os.path.basename(out_p)}: {os.path.getsize(out_p)} bytes")
    else:
        print(f"[ERROR] {os.path.basename(out_p)}: {res.stderr}")
