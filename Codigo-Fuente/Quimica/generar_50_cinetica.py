import os
import math
import random
import subprocess

OUTPUT_DIR = r"C:\Users\migue\Antigravity\Clases\Apuntes-y-Ejercicios\Quimica\Cinetica-Quimica"
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def frac(num, den):
    return f'<span class="frac"><span class="num">{num}</span><span class="den">{den}</span></span>'


def svg_conc_time():
    return '''<svg viewBox="0 0 300 142" width="265" height="126" style="display:block; margin:6pt auto 4pt auto;">
  <line x1="38" y1="120" x2="285" y2="120" stroke="#000" stroke-width="1.2"/>
  <line x1="38" y1="120" x2="38" y2="12" stroke="#000" stroke-width="1.2"/>
  <polygon points="285,120 278,117 278,123" fill="#000"/>
  <polygon points="38,12 35,19 41,19" fill="#000"/>
  <text x="162" y="136" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle">t (s)</text>
  <text x="14" y="66" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle" transform="rotate(-90 14,66)">[A] (mol/L)</text>
  <path d="M 38,24 Q 105,86 270,110" fill="none" stroke="#000" stroke-width="1.6"/>
  <line x1="38" y1="24" x2="106" y2="120" stroke="#000" stroke-width="1.0" stroke-dasharray="3,2"/>
  <line x1="88" y1="62" x2="210" y2="103" stroke="#000" stroke-width="1.1"/>
  <circle cx="88" cy="62" r="2.3" fill="#000"/>
  <circle cx="210" cy="103" r="2.3" fill="#000"/>
  <line x1="88" y1="120" x2="88" y2="62" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="210" y1="120" x2="210" y2="103" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="38" y1="62" x2="88" y2="62" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="38" y1="103" x2="210" y2="103" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <text x="34" y="27" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">0,80</text>
  <text x="34" y="65" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">0,45</text>
  <text x="34" y="106" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">0,15</text>
  <text x="88" y="130" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">20</text>
  <text x="210" y="130" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">80</text>
  <text x="112" y="114" font-family="Calibri, Arial" font-size="8.5">Tangente en t=0</text>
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
    # E1: N2 + 3 H2 -> 2 NH3, V=2.0 L, n(H2): 0.80 -> 0.20 in 40 s
    assert abs((0.40 - 0.10) / 40.0 - 7.5e-3) < 1e-12
    assert abs(7.5e-3 / 3.0 - 2.5e-3) < 1e-12

    # E6: 2 NO + O2 -> 2 NO2 (2, 1, k=70)
    assert abs(7.0e-5 / (0.010**2 * 0.010) - 70.0) < 1e-9

    # E7: A + 2 B -> C (1, 2, k=4.0)
    assert abs(0.004 / (0.10 * 0.10**2) - 4.0) < 1e-9

    # E8: 2 HI -> H2 + I2 (alpha=2, k=5.0e-3)
    assert abs(1.25e-3 / (0.50**2) - 5.0e-3) < 1e-9

    # E9: A + B + C (0, 1, 2, k=2.0)
    assert abs(1.6e-2 / (0.20 * 0.20**2) - 2.0) < 1e-9

    # E10: fractional (1, 0.5, k=0.050)
    assert abs(1.0e-3 / (0.10 * 0.04**0.5) - 0.05) < 1e-9

    # E11: noisy table (2, 1, k~7000)
    assert round(math.log(0.057 / 0.028) / math.log(2)) == 1
    assert round(math.log(0.224 / 0.057) / math.log(2)) == 2

    # E13: partial pressures in atm: 2 NO + Cl2 -> 2 NOCl (2, 1, k=2.5 atm^-2 s^-1)
    assert abs(2.5e-3 / (0.10**2 * 0.10) - 2.5) < 1e-9
    assert abs(1.0e-2 / (0.20**2 * 0.10) - 2.5) < 1e-9
    assert abs(5.0e-3 / (0.10**2 * 0.20) - 2.5) < 1e-9

    # E14: table gives v_des(A) for 2A + B -> C: alpha=1, beta=2, k_A = 0.020/(0.1*0.1^2)=20, k_global=10
    assert abs(0.020 / (0.10 * 0.10**2) - 20.0) < 1e-9

    # E15: non-integer concentration step: [0.15, 0.20] -> 3.6e-3, [0.25, 0.20] -> 1.0e-2 (alpha=2, beta=1)
    # exact k = 0.80: 0.8*0.15^2*0.20 = 3.6e-3; 0.8*0.25^2*0.20 = 1.0e-2; 0.8*0.15^2*0.35 = 6.3e-3
    assert abs(0.80 * (0.15**2) * 0.20 - 3.6e-3) < 1e-12
    assert abs(0.80 * (0.25**2) * 0.20 - 1.0e-2) < 1e-12
    assert abs(0.80 * (0.15**2) * 0.35 - 6.3e-3) < 1e-12
    assert abs(math.log(1.0e-2 / 3.6e-3) / math.log(0.25 / 0.15) - 2.0) < 1e-9

    # E16: A + 2B -> C (0, 2, k=1.5): [0.1, 0.2] -> 0.060; [0.3, 0.2] -> 0.060; [0.2, 0.4] -> 0.240
    assert abs(1.5 * 0.20**2 - 0.060) < 1e-12
    assert abs(1.5 * 0.40**2 - 0.240) < 1e-12

    # E17: 2A + B -> 2C (1, 1, k=0.40) -> [0.2, 0.3] -> 0.024, v_des(A)=0.048
    assert abs(0.40 * 0.20 * 0.30 - 0.024) < 1e-12

    # E25: 2A + B -> C, v=k[A]^2[B], k=3.0, [0.1, 0.2] -> 0.006; double A & halve B -> 0.012
    assert abs(3.0 * (0.10**2) * 0.20 - 0.006) < 1e-12
    assert abs(3.0 * (0.20**2) * 0.10 - 0.012) < 1e-12

    # Arrhenius checks:
    # A1 (Ea from 300 K and 350 K)
    ea1 = R * math.log(40.0) / (1.0/300.0 - 1.0/350.0)
    assert abs(ea1 / 1000.0 - 64.4056) < 0.05

    # A2 (k2 at 320 K from k1=1.2e-3 at 298 K, Ea=55 kJ)
    k2_a2 = 1.2e-3 * math.exp((55000.0 / R) * (1.0/298.0 - 1.0/320.0))
    assert abs(k2_a2 - 5.51e-3) < 5e-5

    # A3 (double rate from 298 K, Ea=60 kJ -> 306.8 K)
    t2_a3 = 1.0 / (1.0/298.0 - (R / 60000.0) * math.log(2.0))
    assert abs(t2_a3 - 306.8) < 0.1

    # A4 (k from A=4e10, Ea=80 kJ, T=400 K -> 1.41 s^-1)
    assert abs(4.0e10 * math.exp(-80000.0 / (R * 400.0)) - 1.41) < 0.05

    # A5 (find A from k=2.5e-3 at 310 K, Ea=52 kJ -> A = 1.45e6)
    a5 = 2.5e-3 * math.exp(52000.0 / (R * 310.0))
    assert abs(a5 / 1e6 - 1.45) < 0.05

    # A6 (catalyst factor at 300 K: Ea=75 -> 50 kJ)
    assert abs(math.exp(25000.0 / (R * 300.0)) - 22536.0) < 50.0

    # A7 (linearized ln k = 22.5 - 6500/T -> Ea = 54.0 kJ/mol, A = 5.9e9)
    assert abs(6500.0 * R / 1000.0 - 54.04) < 0.02

    # A8 (SVG plot: slope = (-10.5 - 4.5) / (3.0e-3 - 1.0e-3) = -15 / 2e-3 = -7500 K -> Ea = 62.4 kJ/mol, A = e^12)
    assert abs(7500.0 * R / 1000.0 - 62.355) < 0.02
    assert abs(math.exp(12.0) - 162754.79) < 5.0

    # A9 (triple speed from 20 C=293 K to 40 C=313 K -> Ea = 41.9 kJ/mol)
    ea_a9 = R * math.log(3.0) / (1.0/293.0 - 1.0/313.0)
    assert abs(ea_a9 / 1000.0 - 41.87) < 0.05

    # A10 (compare Ea1=40 kJ vs Ea2=90 kJ from 300 K to 310 K)
    f1 = math.exp((40000.0 / R) * (1.0/300.0 - 1.0/310.0))
    f2 = math.exp((90000.0 / R) * (1.0/300.0 - 1.0/310.0))
    assert abs(f1 - 1.677) < 0.01 and abs(f2 - 3.20) < 0.02


# ==============================================================================
# 50 EJERCICIOS PUROS DE CINÉTICA QUÍMICA (SIN TERMO/EQUILIBRIO, SIN LEYES INTEGRADAS/t1/2,
# SIN MECANISMOS DE REACCIÓN Y SIN ENERGÍAS DE ACTIVACIÓN FUERA DE ARRHENIUS)
# ==============================================================================
exercises = [
    # --- BLOQUE 1: VELOCIDAD MEDIA, INSTANTÁNEA, ESTEQUIOMETRÍA Y GRÁFICAS (10) ---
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
        "prompt": """En la reacción 4 NH<sub>3</sub>(g) + 5 O<sub>2</sub>(g) &rarr; 4 NO(g) + 6 H<sub>2</sub>O(g), en un instante determinado el amoniaco se consume a 0,080 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>. Determine en ese instante:<br>
        a) La velocidad de la reacción.<br>
        b) La velocidad de desaparición del O<sub>2</sub>.<br>
        c) Las velocidades de formación del NO y del H<sub>2</sub>O.""",
        "solution": f"""a) v = {frac("0,080","4")} = <b>0,020 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v<sub>des</sub>(O<sub>2</sub>) = 5 &middot; 0,020 = <b>0,10 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) v<sub>form</sub>(NO) = 4 &middot; 0,020 = <b>0,080 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>; &nbsp; v<sub>form</sub>(H<sub>2</sub>O) = 6 &middot; 0,020 = <b>0,12 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Para la combustión C<sub>3</sub>H<sub>8</sub>(g) + 5 O<sub>2</sub>(g) &rarr; 3 CO<sub>2</sub>(g) + 4 H<sub>2</sub>O(g) en un reactor de 5,0 L, la velocidad media global durante los primeros 20 s vale 4,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>. Calcule:<br>
        a) Los moles de O<sub>2</sub> consumidos en esos 20 s.<br>
        b) La masa de CO<sub>2</sub> formada en ese tiempo. <i>(Dato: M(CO<sub>2</sub>) = 44 g/mol).</i>""",
        "solution": """a) v<sub>des</sub>(O<sub>2</sub>) = 5 &middot; 4,0 &middot; 10<sup>&minus;3</sup> = 0,020 M&middot;s<sup>&minus;1</sup> &rArr; &Delta;[O<sub>2</sub>]<sub>cons</sub> = 0,020 &middot; 20 = 0,40 M &rArr; n(O<sub>2</sub>) = 0,40 &middot; 5,0 = <b>2,0 mol</b>.<br>
        b) v<sub>form</sub>(CO<sub>2</sub>) = 3 &middot; 4,0 &middot; 10<sup>&minus;3</sup> = 0,012 M&middot;s<sup>&minus;1</sup> &rArr; n(CO<sub>2</sub>) = (0,012 &middot; 20) &middot; 5,0 = 1,2 mol &rArr; m = 1,2 &middot; 44 = <b>52,8 g</b>."""
    },
    {
        "prompt": f"""La gráfica representa [A] frente al tiempo para la reacción 2 A(g) &rarr; B(g).{svg_conc_time()}
        a) Calcule la velocidad media de desaparición de A y la velocidad media de reacción entre t = 20 s y t = 80 s.<br>
        b) Explique cómo se halla gráficamente la velocidad instantánea en t = 0 s y por qué la velocidad disminuye con el tiempo.""",
        "solution": f"""a) v<sub>des</sub>(A) = &minus;{frac("0,15 &minus; 0,45","80 &minus; 20")} = <b>5,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>; &nbsp; v&#772; = {frac("5,0 &middot; 10<sup>&minus;3</sup>","2")} = <b>2,5 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) Es el valor absoluto de la pendiente de la recta <b>tangente</b> a la curva en t = 0 (dividida por 2 para la global). Disminuye al avanzar el tiempo porque baja [A] y con ella el número de choques eficaces por segundo."""
    },
    {
        "prompt": f"""En la reacción 2 N<sub>2</sub>O<sub>5</sub>(g) &rarr; 4 NO<sub>2</sub>(g) + O<sub>2</sub>(g), un alumno escribe: &laquo;v = {frac("&Delta;[N<sub>2</sub>O<sub>5</sub>]","&Delta;t")} = &minus;0,020 mol/s&raquo;. Indique los tres errores cometidos y escriba la expresión correcta.""",
        "solution": """<b>Errores:</b> (1) Falta el signo menos delante del reactivo porque la velocidad es siempre positiva; (2) falta dividir por el coeficiente <b>2</b> para obtener la velocidad global; (3) las unidades deben ser <b>mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>, no mol/s.<br>
        <b>Correcta:</b> v = &minus;&frac12; (&Delta;[N<sub>2</sub>O<sub>5</sub>]/&Delta;t) = +0,010 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>."""
    },
    {
        "prompt": f"""Para la descomposición A &rarr; 2 B se mide [A] en función del tiempo:{table_html(["t (s)", "0", "20", "40", "60"], ["[A] (mol&middot;L<sup>&minus;1</sup>)", "1,00", "0,60", "0,36", "0,22"])}
        a) Calcule la velocidad media de reacción en el intervalo [0, 20] s y en el intervalo [40, 60] s.<br>
        b) Calcule la velocidad media de formación de B en los primeros 40 s.""",
        "solution": f"""a) En [0, 20] s: v&#772; = &minus;{frac("0,60 &minus; 1,00","20 &minus; 0")} = <b>0,020 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>. En [40, 60] s: v&#772; = &minus;{frac("0,22 &minus; 0,36","60 &minus; 40")} = <b>7,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b> (disminuye al bajar [A]).<br>
        b) v<sub>des</sub>(A) = &minus;{frac("0,36 &minus; 1,00","40")} = 0,016 M&middot;s<sup>&minus;1</sup> &rArr; v<sub>form</sub>(B) = 2 &middot; 0,016 = <b>0,032 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """En la reacción 2 SO<sub>2</sub>(g) + O<sub>2</sub>(g) &rarr; 2 SO<sub>3</sub>(g), el SO<sub>2</sub> desaparece a razón de 1,92 g&middot;L<sup>&minus;1</sup>&middot;min<sup>&minus;1</sup>. Exprese en mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>:<br>
        a) La velocidad de desaparición del SO<sub>2</sub>.<br>
        b) La velocidad de la reacción y la de desaparición del O<sub>2</sub>. <i>(Datos: S = 32; O = 16).</i>""",
        "solution": f"""M(SO<sub>2</sub>) = 32 + 32 = 64 g/mol.<br>
        a) v<sub>des</sub>(SO<sub>2</sub>) = {frac("1,92 g","64 g/mol")} &middot; {frac("1","L &middot; 60 s")} = <b>5,0 &middot; 10<sup>&minus;4</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v = {frac("5,0 &middot; 10<sup>&minus;4</sup>","2")} = <b>2,5 &middot; 10<sup>&minus;4</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>; &nbsp; v<sub>des</sub>(O<sub>2</sub>) = v = <b>2,5 &middot; 10<sup>&minus;4</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Para 2 NO(g) + Br<sub>2</sub>(g) &rarr; 2 NOBr(g), en un recipiente de 4,0 L se introducen 0,80 mol de NO y 0,50 mol de Br<sub>2</sub>. Tras 25 s quedan 0,30 mol de Br<sub>2</sub>. Calcule:<br>
        a) La velocidad media global de la reacción.<br>
        b) La concentración molar de NO que queda a los 25 s.""",
        "solution": f"""a) &Delta;n(Br<sub>2</sub>) = 0,30 &minus; 0,50 = &minus;0,20 mol &rArr; &Delta;[Br<sub>2</sub>] = {frac("&minus;0,20","4,0")} = &minus;0,050 M. Luego v&#772; = &minus;{frac("&minus;0,050","25")} = <b>2,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) Por estequiometría (2 NO : 1 Br<sub>2</sub>), se consumen 0,40 mol de NO &rArr; quedan 0,80 &minus; 0,40 = 0,40 mol &rArr; [NO] = {frac("0,40","4,0")} = <b>0,10 M</b>."""
    },
    {
        "prompt": """Escriba la relación entre las velocidades de desaparición de reactivos y aparición de productos para las reacciones:<br>
        a) 2 H<sub>2</sub>S(g) + 3 O<sub>2</sub>(g) &rarr; 2 SO<sub>2</sub>(g) + 2 H<sub>2</sub>O(g)<br>
        b) Fe<sub>2</sub>O<sub>3</sub>(s) + 3 CO(g) &rarr; 2 Fe(s) + 3 CO<sub>2</sub>(g) <i>(expresando solo las especies en fase gas)</i>.""",
        "solution": f"""a) v = &minus;{frac("1","2")}{frac("&Delta;[H<sub>2</sub>S]","&Delta;t")} = &minus;{frac("1","3")}{frac("&Delta;[O<sub>2</sub>]","&Delta;t")} = +{frac("1","2")}{frac("&Delta;[SO<sub>2</sub>]","&Delta;t")} = +{frac("1","2")}{frac("&Delta;[H<sub>2</sub>O]","&Delta;t")}.<br>
        b) v = &minus;{frac("1","3")}{frac("&Delta;[CO]","&Delta;t")} = +{frac("1","3")}{frac("&Delta;[CO<sub>2</sub>]","&Delta;t")}."""
    },
    {
        "prompt": """Explique la diferencia entre velocidad media y velocidad instantánea de una reacción química. ¿Por qué en los estudios experimentales suele medirse la velocidad inicial (en t &approx; 0)?""",
        "solution": """La <b>velocidad media</b> mide la variación de concentración dividida por un intervalo finito &Delta;t = t<sub>2</sub> &minus; t<sub>1</sub> (pendiente de la secante). La <b>velocidad instantánea</b> es el valor en un instante concreto t (pendiente de la tangente cuando &Delta;t &rarr; 0).<br>
        Se mide en <b>t &approx; 0</b> porque en ese momento conocemos con exactitud las concentraciones iniciales introducidas antes de que se consuman."""
    },

    # --- BLOQUE 2: ECUACIÓN DE VELOCIDAD, ÓRDENES, UNIDADES DE k, TABLAS, V/P (22) ---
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
        "prompt": f"""Para la reacción A + 2 B &rarr; C a una temperatura dada se miden las velocidades iniciales:{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,10","0,004"],["2","0,20","0,10","0,008"],["3","0,10","0,20","0,016"]])}
        a) Halle la ecuación de velocidad y el orden global.<br>
        b) Calcule la constante cinética k con sus unidades.<br>
        c) Calcule v cuando [A] = 0,30 M y [B] = 0,25 M.""",
        "solution": f"""a) Exp. 2/1: {frac("0,008","0,004")} = 2 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 1</b>. Exp. 3/1: {frac("0,016","0,004")} = 4 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 2</b>. Orden total = <b>3</b>; <b>v = k[A][B]<sup>2</sup></b>.<br>
        b) k = {frac("0,004","0,10 &middot; (0,10)<sup>2</sup>")} = <b>4,0 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) v = 4,0 &middot; 0,30 &middot; (0,25)<sup>2</sup> = <b>0,075 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""La descomposición 2 HI(g) &rarr; H<sub>2</sub>(g) + I<sub>2</sub>(g) presenta los datos siguientes a cierta temperatura:{table_html(["Exp.", "[HI]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,50","1,25 &middot; 10<sup>&minus;3</sup>"],["2","1,00","5,00 &middot; 10<sup>&minus;3</sup>"],["3","1,50","1,125 &middot; 10<sup>&minus;2</sup>"]])}
        Determine el orden de reacción, la ley de velocidad y el valor de k con sus unidades.""",
        "solution": f"""Exp. 2/1: {frac("5,00&middot;10<sup>&minus;3</sup>","1,25&middot;10<sup>&minus;3</sup>")} = 4 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 2</b> (Exp. 3/1: 9 = 3<sup>2</sup>).<br>
        Ley: <b>v = k[HI]<sup>2</sup></b>. Constante: k = {frac("1,25&middot;10<sup>&minus;3</sup>","0,50<sup>2</sup>")} = <b>5,0 &middot; 10<sup>&minus;3</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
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
        "prompt": f"""Para 2 A(g) + B(g) &rarr; C(g) a temperatura constante se miden estos datos:{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,020","0,010","0,028"],["2","0,020","0,020","0,057"],["3","0,040","0,020","0,224"]])}
        Determine los órdenes parciales, la ecuación de velocidad y el valor medio aproximado de k con sus unidades.""",
        "solution": f"""Exp. 2/1: {frac("0,057","0,028")} = 2,036 &approx; 2 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>. Exp. 3/2: {frac("0,224","0,057")} = 3,93 &approx; 4 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 2</b>.<br>
        Ley: <b>v = k[A]<sup>2</sup>[B]</b>. De los tres experimentos: k<sub>1</sub> = 7000, k<sub>2</sub> = 7125, k<sub>3</sub> = 7000 &rArr; k &approx; <b>7,0 &middot; 10<sup>3</sup> L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": f"""Para 2 NO(g) + Cl<sub>2</sub>(g) &rarr; 2 NOCl(g) a T constante se miden presiones parciales iniciales:{table_html(["Exp.", "p<sub>0</sub>(NO) (atm)", "p<sub>0</sub>(Cl<sub>2</sub>) (atm)", "v<sub>0</sub> (atm&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,10","2,5 &middot; 10<sup>&minus;3</sup>"],["2","0,20","0,10","1,0 &middot; 10<sup>&minus;2</sup>"],["3","0,10","0,20","5,0 &middot; 10<sup>&minus;3</sup>"]])}
        Determine los órdenes parciales, la ley de velocidad en función de las presiones parciales y el valor de k con sus unidades.""",
        "solution": f"""Exp. 2/1: {frac("1,0&middot;10<sup>&minus;2</sup>","2,5&middot;10<sup>&minus;3</sup>")} = 4 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 2</b>. Exp. 3/1: {frac("5,0&middot;10<sup>&minus;3</sup>","2,5&middot;10<sup>&minus;3</sup>")} = 2 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>.<br>
        Ley: <b>v = k &middot; p(NO)<sup>2</sup> &middot; p(Cl<sub>2</sub>)</b>. Constante: k = {frac("2,5&middot;10<sup>&minus;3</sup>","(0,10)<sup>2</sup>(0,10)")} = <b>2,5 atm<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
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
        "prompt": f"""Para A + 2 B &rarr; C se obtienen los datos siguientes:{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,20","0,060"],["2","0,30","0,20","0,060"],["3","0,20","0,40","0,240"]])}
        Determine los órdenes parciales, la ecuación de velocidad y el valor de k con sus unidades.""",
        "solution": f"""Exp. 2/1 ([B] cte): {frac("0,060","0,060")} = 1 = 3<sup>&alpha;</sup> &rArr; <b>&alpha; = 0</b>. Exp. 3/1: {frac("0,240","0,060")} = 4 = 2<sup>0</sup> &middot; 2<sup>&beta;</sup> &rArr; <b>&beta; = 2</b>.<br>
        Ley: <b>v = k[B]<sup>2</sup></b> (A no interviene); &nbsp; k = {frac("0,060","0,20<sup>2</sup>")} = <b>1,5 L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """La reacción 2 A(g) + B(g) &rarr; 2 C(g) tiene por ley experimental v = k[A][B] con k = 0,40 L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>. Cuando [A] = 0,20 M y [B] = 0,30 M, calcule:<br>
        a) La velocidad de la reacción.<br>
        b) La velocidad de desaparición de A y la de formación de C en ese instante.""",
        "solution": """a) v = 0,40 &middot; 0,20 &middot; 0,30 = <b>0,024 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v<sub>des</sub>(A) = 2 &middot; v = <b>0,048 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>; &nbsp; v<sub>form</sub>(C) = 2 &middot; v = <b>0,048 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Indique el orden total de cada reacción a partir únicamente de las unidades de k:<br>
        a) k<sub>1</sub> = 3,4 &middot; 10<sup>&minus;2</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup> &nbsp;&nbsp;
        b) k<sub>2</sub> = 1,8 &middot; 10<sup>&minus;4</sup> s<sup>&minus;1</sup> &nbsp;&nbsp;
        c) k<sub>3</sub> = 6,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup> &nbsp;&nbsp;
        d) k<sub>4</sub> = 2,5 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;min<sup>&minus;1</sup>.""",
        "solution": """Con [k] = mol<sup>1&minus;n</sup>&middot;L<sup>n&minus;1</sup>&middot;t<sup>&minus;1</sup>:<br>
        a) <b>Orden 2</b>. &nbsp; b) <b>Orden 1</b>. &nbsp; c) <b>Orden 0</b>. &nbsp; d) <b>Orden 3</b>."""
    },
    {
        "prompt": """Deduzca paso a paso las unidades de la constante de velocidad k para:<br>
        a) v = k[A]<sup>3/2</sup> &nbsp;&nbsp; b) v = k[A]<sup>2</sup>[B]<sup>2</sup> &nbsp;&nbsp; c) v = k[A]<sup>0</sup>.""",
        "solution": f"""a) [k] = {frac("mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>","(mol&middot;L<sup>&minus;1</sup>)<sup>3/2</sup>")} = <b>L<sup>1/2</sup>&middot;mol<sup>&minus;1/2</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) [k] = {frac("mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>","(mol&middot;L<sup>&minus;1</sup>)<sup>4</sup>")} = <b>L<sup>3</sup>&middot;mol<sup>&minus;3</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) [k] = <b>mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Para la reacción en fase gas A(g) + B(g) &rarr; C(g) cuya ley de velocidad es v = k[A]<sup>2</sup>[B], justifique qué ocurre con k y con v si a temperatura constante:<br>
        a) Se duplica el volumen del recipiente manteniendo los moles.<br>
        b) Se introduce argón (gas inerte) manteniendo constantes V y T.""",
        "solution": """a) k <b>no varía</b> (solo depende de T y del catalizador). Al duplicar V, las concentraciones caen a la mitad ([A]' = [A]/2, [B]' = [B]/2), luego v' = k([A]/2)<sup>2</sup>([B]/2) = <b>v/8</b>.<br>
        b) Al añadir gas inerte a V y T constantes, no cambian ni [A], ni [B], ni k, por lo que <b>v tampoco varía</b>."""
    },
    {
        "prompt": """Para 2 A(g) + B(g) &rarr; C(g), se conoce que v = k[A][B] con k = 0,25 L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>. En un matraz de 2,0 L se introducen 0,40 mol de A y 0,60 mol de B.<br>
        a) Calcule la velocidad inicial.<br>
        b) Calcule la velocidad cuando se hayan consumido 0,10 mol de B.""",
        "solution": """a) [A]<sub>0</sub> = 0,40/2,0 = 0,20 M; [B]<sub>0</sub> = 0,60/2,0 = 0,30 M &rArr; v<sub>0</sub> = 0,25 &middot; 0,20 &middot; 0,30 = <b>0,015 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) Si reaccionan 0,10 mol de B, reaccionan 0,20 mol de A. Quedan 0,20 mol de A ([A] = 0,10 M) y 0,50 mol de B ([B] = 0,25 M). Luego v = 0,25 &middot; 0,10 &middot; 0,25 = <b>6,25 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Dada una reacción A + B &rarr; P de orden 2 respecto a A y orden 0 respecto a B:<br>
        a) Escriba la ecuación de velocidad y las unidades de k.<br>
        b) ¿Cómo varía la velocidad si se triplica [A] y se reduce a la mitad [B]?""",
        "solution": """a) <b>v = k[A]<sup>2</sup></b>; orden total = 2 &rArr; k en <b>L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v' = k(3[A])<sup>2</sup> = <b>9v</b> (se multiplica por 9; [B] no influye porque su orden es 0)."""
    },
    {
        "prompt": f"""Para CO(g) + NO<sub>2</sub>(g) &rarr; CO<sub>2</sub>(g) + NO(g) a 400 &deg;C, se miden estas velocidades iniciales:{table_html(["Exp.", "[CO]<sub>0</sub> (M)", "[NO<sub>2</sub>]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,10","5,0 &middot; 10<sup>&minus;4</sup>"],["2","0,20","0,10","1,0 &middot; 10<sup>&minus;3</sup>"],["3","0,20","0,20","2,0 &middot; 10<sup>&minus;3</sup>"]])}
        a) Determine los órdenes parciales, el orden total y k con sus unidades.<br>
        b) ¿Qué velocidad inicial se obtendría con [CO]<sub>0</sub> = 0,40 M y [NO<sub>2</sub>]<sub>0</sub> = 0,05 M?""",
        "solution": f"""a) Exp. 2/1: {frac("1,0&middot;10<sup>&minus;3</sup>","5,0&middot;10<sup>&minus;4</sup>")} = 2 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 1</b>. Exp. 3/2: {frac("2,0&middot;10<sup>&minus;3</sup>","1,0&middot;10<sup>&minus;3</sup>")} = 2 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>. Orden total = <b>2</b>; <b>v = k[CO][NO<sub>2</sub>]</b>.<br>
        k = {frac("5,0&middot;10<sup>&minus;4</sup>","0,10 &middot; 0,10")} = <b>0,050 L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v = 0,050 &middot; 0,40 &middot; 0,05 = <b>1,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Para la reacción 2 A + B &rarr; C, la ley de velocidad es v = k[A]<sup>2</sup>[B] con k = 3,0 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup>.<br>
        a) Calcule v cuando [A] = 0,10 M y [B] = 0,20 M.<br>
        b) Calcule la nueva velocidad si se duplica [A] y se reduce a la mitad [B].""",
        "solution": """a) v = 3,0 &middot; (0,10)<sup>2</sup> &middot; 0,20 = <b>6,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v' = k(2[A])<sup>2</sup>([B]/2) = 4 &middot; &frac12; &middot; v = 2v = <b>0,012 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """En la reacción 2 NO(g) + 2 H<sub>2</sub>(g) &rarr; N<sub>2</sub>(g) + 2 H<sub>2</sub>O(g), la ecuación de velocidad experimental es v = k[NO]<sup>2</sup>[H<sub>2</sub>].<br>
        a) ¿Por qué el orden respecto al H<sub>2</sub> es 1 y no 2 como indica la ecuación ajustada?<br>
        b) Indique el orden parcial respecto a cada reactivo, el orden total y las unidades de k.""",
        "solution": """a) Porque los órdenes parciales <b>no se deducen de la estequiometría global</b>, sino que se determinan <b>experimentalmente</b> (la reacción global no ocurre tal cual en un solo choque).<br>
        b) Orden respecto a NO = <b>2</b>; respecto a H<sub>2</sub> = <b>1</b>; orden total = <b>3</b>; unidades de k: <b>L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Una reacción gaseosa A(g) &rarr; B(g) + C(g) sigue la ley v = k[A]<sup>2</sup> a T constante. Si en un reactor de pistón móvil se triplica la presión comprimiendo el gas a T constante, ¿en qué factor cambia la velocidad? ¿Cambia la constante k?""",
        "solution": """Al triplicar P comprimiendo el gas a T constante (V' = V/3), la concentración se triplica ([A]' = 3[A]). Como <b>k no cambia</b> (solo depende de T y catalizador), v' = k(3[A])<sup>2</sup> = <b>9v</b> (la velocidad aumenta 9 veces)."""
    },
    {
        "prompt": """Se tienen dos reacciones: R1 (v = k<sub>1</sub>[A]) y R2 (v = k<sub>2</sub>[A]<sup>0</sup>). Explique qué ocurre con la velocidad de cada una al:<br>
        a) Duplicar la concentración de A.<br>
        b) Reducir la concentración de A prácticamente hasta agotarla.""",
        "solution": """a) En R1 (orden 1), al duplicar [A] la velocidad se <b>duplica</b>. En R2 (orden 0), v = k<sub>2</sub> es constante, luego <b>no cambia</b> al duplicar [A].<br>
        b) En R1 va disminuyendo de forma continua hasta hacerse 0; en R2 mantiene velocidad constante mientras quede A y cae bruscamente a 0 cuando A se agota por completo."""
    },
    {
        "prompt": """Para una reacción 2 A(g) + B(g) &rarr; D(g) con v = k[A][B]<sup>2</sup>, indique qué le ocurre a la velocidad si el volumen del recipiente se reduce a la tercera parte a temperatura constante.""",
        "solution": """Al reducirse V a V/3 con los mismos moles y T constante, todas las concentraciones se triplican ([A]' = 3[A], [B]' = 3[B]) y k permanece constante:<br>
        v' = k(3[A])(3[B])<sup>2</sup> = 3 &middot; 9 &middot; k[A][B]<sup>2</sup> = <b>27v</b> (aumenta 27 veces)."""
    },

    # --- BLOQUE 3: FACTORES DE VELOCIDAD, COLISIONES (SIN PERFILES) Y CATALIZADORES (8) ---
    {
        "prompt": """Enumere los 6 factores que modifican la velocidad de una reacción química y explique brevemente el efecto de cada uno sobre la velocidad y sobre la constante cinética k.""",
        "solution": """1) <b>Naturaleza de los reactivos:</b> enlaces más débiles/iónicos &rArr; mayor k y mayor v.<br>
        2) <b>Estado físico / superficie de contacto:</b> gases/disoluciones y sólidos pulverizados aumentan los choques por segundo &rArr; mayor v (no cambia k).<br>
        3) <b>Concentración:</b> más partículas por volumen &rArr; más choques por segundo &rArr; mayor v si orden &gt; 0 (<b>no cambia k</b>).<br>
        4) <b>Presión (en gases a T cte):</b> subir P reduciendo V aumenta [X] = P/(RT) &rArr; mayor v (<b>no cambia k</b>).<br>
        5) <b>Temperatura:</b> sube exponencialmente la fracción de choques eficaces &rArr; <b>aumenta k</b> y v.<br>
        6) <b>Catalizadores:</b> modifican el proceso sin consumirse &rArr; <b>cambian k</b> y v."""
    },
    {
        "prompt": """Explique por qué una pastilla efervescente reacciona mucho más rápido si se introduce triturada en polvo en agua que si se introduce entera, e indique qué factor cinético actúa y si varía k.""",
        "solution": """Al triturarla aumenta enormemente la <b>superficie de contacto</b> entre el sólido y el agua. Al haber más área expuesta, se multiplican los choques por unidad de tiempo en la interfase y <b>aumenta la velocidad</b>. La constante cinética <b>k no varía</b> (misma T, mismos reactivos)."""
    },
    {
        "prompt": """Explique qué significa «naturaleza de los reactivos» como factor cinético y justifique por qué la precipitación Ag<sup>+</sup>(ac) + Cl<sup>&minus;</sup>(ac) &rarr; AgCl(s) es casi instantánea mientras que la oxidación del hierro a temperatura ambiente es muy lenta.""",
        "solution": """Hace referencia al tipo de sustancias y a la fortaleza de los enlaces químicos que deben romperse y reorganizarse.<br>
        En disolución acuosa, los iones Ag<sup>+</sup> y Cl<sup>&minus;</sup> ya están disociados y basta la atracción electrostática al encontrarse (reacción casi instantánea). En el hierro sólido hay que romper enlaces metálicos y covalentes del O<sub>2</sub> en la interfase, haciendo el proceso mucho más lento."""
    },
    {
        "prompt": """Justifique usando la Teoría de Colisiones por qué:<br>
        a) Un aumento de la concentración de reactivos aumenta la velocidad de reacción.<br>
        b) No todos los choques entre moléculas de reactivos producen reacción química.""",
        "solution": """a) Al aumentar la concentración hay más partículas por unidad de volumen, lo que incrementa la <b>frecuencia total de choques</b> por segundo y, por tanto, el número de choques eficaces por segundo.<br>
        b) Para que un choque sea <b>eficaz</b> debe cumplir dos condiciones simultáneas: tener <b>energía suficiente</b> para romper los enlaces iniciales y producirse con la <b>orientación espacial adecuada</b>."""
    },
    {
        "prompt": """Explique qué es un catalizador positivo, qué es un inhibidor y distinga con un ejemplo entre catálisis homogénea, heterogénea y enzimática.""",
        "solution": """Un <b>catalizador positivo</b> acelera una reacción y se recupera químicamente inalterado al final; un <b>inhibidor</b> la frena.<br>
        &bull; <b>Homogénea:</b> misma fase que los reactivos (ej. I<sup>&minus;</sup>(ac) con H<sub>2</sub>O<sub>2</sub>(ac)).<br>
        &bull; <b>Heterogénea:</b> distinta fase, por adsorción superficial sobre un sólido (ej. Pt en tubos de escape o Fe en la síntesis de NH<sub>3</sub>).<br>
        &bull; <b>Enzimática:</b> biocatalizadores proteicos muy específicos (ej. catalasa en sangre sobre H<sub>2</sub>O<sub>2</sub>)."""
    },
    {
        "prompt": """¿Por qué una mezcla de H<sub>2</sub>(g) y Cl<sub>2</sub>(g) permanece inalterada en la oscuridad, pero reacciona violentamente al iluminarla con luz ultravioleta? ¿Qué factor cinético interviene?""",
        "solution": """Interviene la <b>radiación electromagnética / luz</b> (reacción fotoquímica). Los fotones UV aportan energía para romper el enlace Cl&minus;Cl formando átomos/radicales muy reactivos que desencadenan la reacción a gran velocidad sin necesidad de calentar el recipiente."""
    },
    {
        "prompt": """Indique qué le ocurre a la velocidad de la reacción CaCO<sub>3</sub>(s) + 2 HCl(ac) &rarr; CaCl<sub>2</sub>(ac) + CO<sub>2</sub>(g) + H<sub>2</sub>O(l) si:<br>
        a) Se sustituyen los trozos de mármol por mármol pulverizado.<br>
        b) Se utiliza HCl 2 M en lugar de HCl 0,5 M.<br>
        c) Se realiza en un baño de hielo a 0 &deg;C en lugar de a 25 &deg;C.""",
        "solution": """a) <b>Aumenta</b> (mayor superficie de contacto del sólido).<br>
        b) <b>Aumenta</b> (mayor concentración de HCl &rArr; más choques por segundo).<br>
        c) <b>Disminuye</b> (al bajar T disminuye k según Arrhenius)."""
    },
    {
        "prompt": """Se introducen reactivos gaseosos en un recipiente rígido de volumen fijo. Razone si aumentará la velocidad de reacción al:<br>
        a) Introducir más cantidad de uno de los reactivos gaseosos (con orden &gt; 0).<br>
        b) Introducir nitrógeno gas (inerte en esa reacción) a temperatura constante.""",
        "solution": """a) <b>Aumenta</b>, porque al añadir moles en el mismo volumen V sube la concentración molar (n/V) de ese reactivo.<br>
        b) <b>No cambia</b>, porque al añadir un gas inerte a V y T constantes sube la presión total, pero no cambian las concentraciones molares (ni las presiones parciales) de los reactivos."""
    },

    # --- BLOQUE 4: ECUACIÓN DE ARRHENIUS Y TEMPERATURA (10) ---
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
        "prompt": """Para cierta reacción de primer orden se conoce que A = 4,0 &middot; 10<sup>10</sup> s<sup>&minus;1</sup> y E<sub>a</sub> = 80,0 kJ&middot;mol<sup>&minus;1</sup>. Calcule k a 400 K con sus unidades. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": """E<sub>a</sub> = 80 000 J/mol.<br>
        k = A &middot; e<sup>&minus;E<sub>a</sub>/(RT)</sup> = 4,0 &middot; 10<sup>10</sup> &middot; e<sup>&minus;80 000 / (8,314 &middot; 400)</sup> = 4,0 &middot; 10<sup>10</sup> &middot; e<sup>&minus;24,056</sup> = <b>1,41 s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Una reacción de primer orden tiene k = 2,5 &middot; 10<sup>&minus;3</sup> s<sup>&minus;1</sup> a 310 K y E<sub>a</sub> = 52,0 kJ&middot;mol<sup>&minus;1</sup>. Calcule el factor preexponencial A de la ecuación de Arrhenius con sus unidades. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": """De k = A &middot; e<sup>&minus;E<sub>a</sub>/(RT)</sup> despejamos A = k &middot; e<sup>+E<sub>a</sub>/(RT)</sup> con E<sub>a</sub> = 52 000 J/mol:<br>
        {frac("E<sub>a</sub>","RT")} = {frac("52 000","8,314 &middot; 310")} = 20,176 &rArr; A = 2,5 &middot; 10<sup>&minus;3</sup> &middot; e<sup>20,176</sup> = <b>1,45 &middot; 10<sup>6</sup> s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """A 300 K, una reacción sin catalizar tiene E<sub>a</sub> = 75,0 kJ&middot;mol<sup>&minus;1</sup>. Al añadir un catalizador que no altera A, el parámetro E<sub>a</sub> en la ecuación de Arrhenius baja a 50,0 kJ&middot;mol<sup>&minus;1</sup>. ¿Cuántas veces aumenta la velocidad? <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""{frac("k<sub>cat</sub>","k<sub>no cat</sub>")} = {frac("A&middot;e<sup>&minus;E'<sub>a</sub>/(RT)</sup>","A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>")} = e<sup>(E<sub>a</sub> &minus; E'<sub>a</sub>)/(RT)</sup> = e<sup>25 000 / (8,314 &middot; 300)</sup> = e<sup>10,023</sup> &approx; <b>2,25 &middot; 10<sup>4</sup> veces</b>."""
    },
    {
        "prompt": """Al representar ln k frente a 1/T (en K<sup>&minus;1</sup>) para una reacción, se obtiene la recta ln k = 22,5 &minus; 6500 &middot; (1/T). Calcule E<sub>a</sub> (en kJ/mol) y el factor de frecuencia A. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": """De ln k = ln A &minus; (E<sub>a</sub>/R)(1/T):<br>
        Pendiente = &minus;E<sub>a</sub>/R = &minus;6500 K &rArr; E<sub>a</sub> = 6500 &middot; 8,314 = 54 041 J/mol = <b>54,0 kJ&middot;mol<sup>&minus;1</sup></b>.<br>
        Ordenada en el origen: ln A = 22,5 &rArr; A = e<sup>22,5</sup> &approx; <b>5,9 &middot; 10<sup>9</sup></b> (mismas unidades que k)."""
    },
    {
        "prompt": f"""La gráfica muestra la representación lineal de Arrhenius (ln k frente a 1/T) para una reacción de orden 1.{svg_arrhenius_plot()}
        a) Calcule la pendiente de la recta y obtenga E<sub>a</sub> en kJ&middot;mol<sup>&minus;1</sup>.<br>
        b) Determine el factor preexponencial A en s<sup>&minus;1</sup>. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""a) Pendiente = {frac("&minus;10,5 &minus; 4,5","3,0&middot;10<sup>&minus;3</sup> &minus; 1,0&middot;10<sup>&minus;3</sup>")} = {frac("&minus;15,0","2,0&middot;10<sup>&minus;3</sup>")} = &minus;7500 K = &minus;{frac("E<sub>a</sub>","R")} &rArr; E<sub>a</sub> = 7500 &middot; 8,314 = 62 355 J/mol = <b>62,4 kJ&middot;mol<sup>&minus;1</sup></b>.<br>
        b) Ordenada en el origen (en 1/T = 0): ln A = 12,0 &rArr; A = e<sup>12,0</sup> &approx; <b>1,63 &middot; 10<sup>5</sup> s<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Para una reacción química, al elevar la temperatura de 20 &deg;C a 40 &deg;C manteniendo las concentraciones iniciales iguales, la velocidad se triplica. Calcule E<sub>a</sub> en kJ&middot;mol<sup>&minus;1</sup>. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>; T(K) = t + 273).</i>""",
        "solution": f"""T<sub>1</sub> = 293 K, T<sub>2</sub> = 313 K, k<sub>2</sub>/k<sub>1</sub> = v<sub>2</sub>/v<sub>1</sub> = 3.<br>
        ln 3 = {frac("E<sub>a</sub>","8,314")}({frac("1","293")} &minus; {frac("1","313")}) &rArr; 1,0986 = {frac("E<sub>a</sub>","8,314")} &middot; 2,1809 &middot; 10<sup>&minus;4</sup> &rArr; E<sub>a</sub> = 41 870 J/mol = <b>41,9 kJ&middot;mol<sup>&minus;1</sup></b>."""
    },
    {
        "prompt": """Se comparan dos reacciones: R1 (con E<sub>a,1</sub> = 40,0 kJ&middot;mol<sup>&minus;1</sup>) y R2 (con E<sub>a,2</sub> = 90,0 kJ&middot;mol<sup>&minus;1</sup>). Si ambas pasan de 300 K a 310 K, ¿en qué factor aumenta la constante k de cada una? ¿Cuál es más sensible a un cambio de temperatura? <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""{frac("k<sub>310</sub>","k<sub>300</sub>")} = e<sup>(E<sub>a</sub>/R)(1/300 &minus; 1/310)</sup>, donde {frac("1","300")} &minus; {frac("1","310")} = 1,0753 &middot; 10<sup>&minus;4</sup> K<sup>&minus;1</sup>.<br>
        &bull; R1: e<sup>(40 000/8,314)&middot;1,0753&middot;10<sup>&minus;4</sup></sup> = e<sup>0,5173</sup> = <b>1,68 veces</b>.<br>
        &bull; R2: e<sup>(90 000/8,314)&middot;1,0753&middot;10<sup>&minus;4</sup></sup> = e<sup>1,1640</sup> = <b>3,20 veces</b>.<br>
        Es más sensible a la temperatura la reacción de <b>mayor E<sub>a</sub> (R2)</b>."""
    },

    # --- BLOQUE 5: JUSTIFICACIONES ARRHENIUS + V/F PUROS DE CINÉTICA (8) ---
    {
        "prompt": """Justifique de forma rigurosa (combinando la distribución de Maxwell-Boltzmann y la ecuación de Arrhenius) por qué un pequeño aumento de temperatura acelera notablemente una reacción química.""",
        "solution": """1) <b>Maxwell-Boltzmann:</b> al subir T, la curva de energías cinéticas se aplana y se desplaza hacia energías mayores, multiplicando exponencialmente la fracción de moléculas con energía cinética suficiente (no basta con que choquen ligeramente más rápido).<br>
        2) <b>Arrhenius (k = A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>):</b> si T&uarr; &rArr; E<sub>a</sub>/(RT)&darr; &rArr; &minus;E<sub>a</sub>/(RT) se hace menos negativo &rArr; e<sup>&minus;E<sub>a</sub>/(RT)</sup>&uarr; &rArr; k&uarr; &rArr; v&uarr;."""
    },
    {
        "prompt": """Justifique mediante la ecuación de Arrhenius qué le ocurre a la constante cinética k y a la velocidad v de una reacción si la temperatura desciende de 50 &deg;C a 10 &deg;C.""",
        "solution": """En k = A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>, al bajar T, aumenta E<sub>a</sub>/(RT), por lo que el exponente negativo &minus;E<sub>a</sub>/(RT) se hace <b>más negativo</b>. Disminuye e<sup>&minus;E<sub>a</sub>/(RT)</sup>, <b>disminuye k</b> y, al ser v = k[A]<sup>&alpha;</sup>[B]<sup>&beta;</sup>, <b>disminuye v</b> (fundamento de refrigerar alimentos)."""
    },
    {
        "prompt": """¿Qué representa el parámetro A en la ecuación de Arrhenius k = A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>? ¿Qué unidades tiene y de qué magnitudes físicas depende en la teoría de colisiones?""",
        "solution": """A es el <b>factor preexponencial</b> o <b>factor de frecuencia</b>. Como la exponencial es adimensional, A tiene <b>exactamente las mismas unidades que k</b>. Según la teoría de colisiones (A = p&middot;Z), engloba la frecuencia total de colisiones (Z) y el factor estérico u orientación adecuada (p)."""
    },
    {
        "prompt": """Explique brevemente qué mide el cociente E<sub>a</sub>/(RT) en el exponente de Arrhenius y qué representa el factor e<sup>&minus;E<sub>a</sub>/(RT)</sup> respecto a la energía cinética de las moléculas.""",
        "solution": """Como la energía cinética térmica media molar es proporcional a RT, el cociente E<sub>a</sub>/(RT) compara la barrera de la reacción frente a la energía cinética térmica disponible. El factor e<sup>&minus;E<sub>a</sub>/(RT)</sup> representa la <b>fracción de moléculas (o de choques)</b> que poseen energía cinética suficiente para superar dicha barrera."""
    },
    {
        "prompt": """Un alumno calcula E<sub>a</sub> con la ecuación de Arrhenius introduciendo T<sub>1</sub> = 25 &deg;C, T<sub>2</sub> = 50 &deg;C y R = 0,082 atm&middot;L&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>. Señale los dos errores graves cometidos y cómo deben introducirse correctamente T y R.""",
        "solution": """<b>Errores:</b> (1) La temperatura debe ir siempre en <b>Kelvin</b> (T<sub>1</sub> = 298 K, T<sub>2</sub> = 323 K), nunca en &deg;C; (2) la constante R debe ir en unidades de energía del SI: <b>R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup></b> (obteniendo E<sub>a</sub> en J&middot;mol<sup>&minus;1</sup>, que luego puede pasarse a kJ&middot;mol<sup>&minus;1</sup>)."""
    },
    {
        "prompt": """Razone si las siguientes afirmaciones son verdaderas o falsas:<br>
        a) En una reacción a A + b B &rarr; Productos, los órdenes parciales coinciden siempre con a y b.<br>
        b) Las unidades de la constante cinética k son siempre s<sup>&minus;1</sup>.<br>
        c) Al añadir un catalizador, las unidades de k cambian.""",
        "solution": """a) <b>Falso:</b> los órdenes parciales son experimentales y no tienen por qué coincidir con los coeficientes estequiométricos a y b.<br>
        b) <b>Falso:</b> sus unidades dependen del orden total n según mol<sup>1&minus;n</sup>&middot;L<sup>n&minus;1</sup>&middot;s<sup>&minus;1</sup>; solo son s<sup>&minus;1</sup> cuando n = 1.<br>
        c) <b>Falso:</b> las unidades de k dependen del orden total de la ley de velocidad (normalmente el catalizador aumenta el valor numérico de k, pero sus unidades siguen fijadas por la ley de velocidad)."""
    },
    {
        "prompt": """Indique si son verdaderas o falsas las siguientes afirmaciones, justificando brevemente:<br>
        a) Al duplicar la concentración de un reactivo, la velocidad siempre se duplica.<br>
        b) Al aumentar la concentración de los reactivos, aumenta el valor de k.<br>
        c) Si en una reacción A + B &rarr; C la velocidad es v = k[A]<sup>2</sup>, la constante k depende de [A].""",
        "solution": """a) <b>Falso:</b> solo se duplica si el orden parcial respecto a ese reactivo es 1; si es 0 no cambia, y si es 2 se cuadruplica.<br>
        b) <b>Falso:</b> aumentar la concentración aumenta v (si el orden &gt; 0), pero k solo depende de T y de los catalizadores.<br>
        c) <b>Falso:</b> k es independiente de las concentraciones."""
    },
    {
        "prompt": """Razone si son verdaderas o falsas:<br>
        a) Si se reduce a la mitad la concentración de A en v = k[A]<sup>2</sup>, la velocidad se reduce a la cuarta parte.<br>
        b) En la ecuación de velocidad pueden aparecer los productos de la reacción.<br>
        c) Al elevar la temperatura de una reacción, aumenta la constante de velocidad k.""",
        "solution": """a) <b>Verdadero:</b> v' = k([A]/2)<sup>2</sup> = &frac14; k[A]<sup>2</sup> = v/4.<br>
        b) <b>Falso:</b> en la ley de velocidad de 2.º Bachillerato intervienen únicamente los reactivos (y en su caso un catalizador), nunca los productos.<br>
        c) <b>Verdadero:</b> según Arrhenius, si T&uarr;, el exponente &minus;E<sub>a</sub>/(RT) se hace menos negativo y k aumenta."""
    },
]

assert len(exercises) == 50, f"Se esperaban 50 ejercicios y hay {len(exercises)}"
verify_all()

# Verificar que no haya ningún '{' sin interpolar
for i, ex in enumerate(exercises, 1):
    for k in ("prompt", "solution"):
        assert "{" not in ex[k] and "}" not in ex[k], f"Llave sin interpolar en ejercicio {i} ({k})"

# Mezclar "como sacados de una bolsa" manteniendo reproducibilidad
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
    margin-bottom: {"11pt" if not is_solved else "12.5pt"};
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
html_student = os.path.join(OUTPUT_DIR, "ejercicios_50_cinetica_quimica.temp.html")
html_solved = os.path.join(OUTPUT_DIR, "ejercicios_50_cinetica_quimica_resueltos.temp.html")
pdf_student = os.path.join(OUTPUT_DIR, "ejercicios_50_cinetica_quimica.pdf")
pdf_solved = os.path.join(OUTPUT_DIR, "ejercicios_50_cinetica_quimica_resueltos.pdf")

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
