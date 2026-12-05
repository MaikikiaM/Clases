import os
import math
import random
import subprocess

OUTPUT_DIR = r"C:\Users\migue\Antigravity\Clases\Apuntes-y-Ejercicios\Quimica\Cinetica-Quimica"
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def frac(num, den):
    return f'<span class="frac"><span class="num">{num}</span><span class="den">{den}</span></span>'


def chem(s):
    return s


def fmt(val, dec=2):
    return f"{val:.{dec}f}".replace(".", ",")


def sci(val, sig=2):
    if val == 0:
        return "0"
    exp = int(math.floor(math.log10(abs(val))))
    mant = val / (10 ** exp)
    mant_str = f"{mant:.{sig}f}".replace(".", ",")
    if exp == 0:
        return mant_str
    return f"{mant_str} &middot; 10<sup>{exp}</sup>"


def svg_profile_exo_cat():
    return '''<svg viewBox="0 0 320 155" width="285" height="138" style="display:block; margin:6pt auto 4pt auto;">
  <line x1="36" y1="132" x2="305" y2="132" stroke="#000" stroke-width="1.2"/>
  <line x1="36" y1="132" x2="36" y2="12" stroke="#000" stroke-width="1.2"/>
  <polygon points="305,132 298,129 298,135" fill="#000"/>
  <polygon points="36,12 33,19 39,19" fill="#000"/>
  <text x="170" y="148" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle">Coordenada de reacción</text>
  <text x="14" y="75" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle" transform="rotate(-90 14,75)">Energía potencial</text>
  <path d="M 46,68 L 80,68 C 110,68 128,22 158,22 C 188,22 208,108 242,108 L 288,108" fill="none" stroke="#000" stroke-width="1.6"/>
  <path d="M 80,68 C 110,68 128,46 158,46 C 188,46 208,108 242,108" fill="none" stroke="#000" stroke-width="1.3" stroke-dasharray="4,3"/>
  <line x1="80" y1="68" x2="210" y2="68" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="150" y1="108" x2="245" y2="108" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="96" y1="22" x2="215" y2="22" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <line x1="118" y1="46" x2="170" y2="46" stroke="#666" stroke-width="0.8" stroke-dasharray="2,2"/>
  <text x="62" y="62" font-family="Calibri, Arial" font-size="10" font-weight="bold">R</text>
  <text x="266" y="102" font-family="Calibri, Arial" font-size="10" font-weight="bold">P</text>
  <text x="158" y="16" font-family="Calibri, Arial" font-size="9" text-anchor="middle">Curva A (sin cat.)</text>
  <text x="158" y="40" font-family="Calibri, Arial" font-size="9" text-anchor="middle">Curva B (con cat.)</text>
  <text x="103" y="48" font-family="Calibri, Arial" font-size="8.5" text-anchor="end">75 kJ/mol</text>
  <line x1="106" y1="68" x2="106" y2="22" stroke="#000" stroke-width="0.9"/>
  <rect x="142" y="53" width="38" height="11" fill="#fff"/>
  <text x="160" y="61" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">45 kJ/mol</text>
  <line x1="184" y1="68" x2="184" y2="46" stroke="#000" stroke-width="0.9"/>
  <text x="218" y="66" font-family="Calibri, Arial" font-size="8.5">115 kJ/mol</text>
  <line x1="214" y1="108" x2="214" y2="22" stroke="#000" stroke-width="0.9"/>
</svg>'''


def svg_profile_two_step():
    return '''<svg viewBox="0 0 320 150" width="280" height="132" style="display:block; margin:6pt auto 4pt auto;">
  <line x1="36" y1="128" x2="305" y2="128" stroke="#000" stroke-width="1.2"/>
  <line x1="36" y1="128" x2="36" y2="12" stroke="#000" stroke-width="1.2"/>
  <polygon points="305,128 298,125 298,131" fill="#000"/>
  <polygon points="36,12 33,19 39,19" fill="#000"/>
  <text x="170" y="144" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle">Avance de la reacción</text>
  <text x="14" y="70" font-family="Calibri, Arial" font-size="9.5" text-anchor="middle" transform="rotate(-90 14,70)">E<sub>p</sub></text>
  <path d="M 46,82 L 74,82 C 92,82 104,24 124,24 C 144,24 156,68 176,68 C 196,68 208,42 226,42 C 244,42 256,104 276,104 L 296,104" fill="none" stroke="#000" stroke-width="1.6"/>
  <text x="60" y="76" font-family="Calibri, Arial" font-size="9.5" font-weight="bold">R</text>
  <text x="124" y="18" font-family="Calibri, Arial" font-size="9" text-anchor="middle">Pico 1</text>
  <text x="176" y="80" font-family="Calibri, Arial" font-size="9" text-anchor="middle">Valle M</text>
  <text x="226" y="36" font-family="Calibri, Arial" font-size="9" text-anchor="middle">Pico 2</text>
  <text x="285" y="98" font-family="Calibri, Arial" font-size="9.5" font-weight="bold">P</text>
</svg>'''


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


def svg_integrated_plots():
    return '''<svg viewBox="0 0 360 112" width="335" height="104" style="display:block; margin:6pt auto 4pt auto;">
  <g transform="translate(8,6)">
    <line x1="26" y1="84" x2="104" y2="84" stroke="#000" stroke-width="1"/>
    <line x1="26" y1="84" x2="26" y2="10" stroke="#000" stroke-width="1"/>
    <path d="M 28,18 Q 52,64 100,78" fill="none" stroke="#000" stroke-width="1.4"/>
    <text x="64" y="96" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">t</text>
    <text x="14" y="48" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle" transform="rotate(-90 14,48)">[A]</text>
    <text x="64" y="10" font-family="Calibri, Arial" font-size="8.5" font-weight="bold" text-anchor="middle">Gráfica I</text>
  </g>
  <g transform="translate(124,6)">
    <line x1="26" y1="84" x2="104" y2="84" stroke="#000" stroke-width="1"/>
    <line x1="26" y1="84" x2="26" y2="10" stroke="#000" stroke-width="1"/>
    <line x1="28" y1="20" x2="98" y2="78" stroke="#000" stroke-width="1.4"/>
    <text x="64" y="96" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">t</text>
    <text x="14" y="48" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle" transform="rotate(-90 14,48)">ln[A]</text>
    <text x="64" y="10" font-family="Calibri, Arial" font-size="8.5" font-weight="bold" text-anchor="middle">Gráfica II</text>
  </g>
  <g transform="translate(240,6)">
    <line x1="26" y1="84" x2="104" y2="84" stroke="#000" stroke-width="1"/>
    <line x1="26" y1="84" x2="26" y2="10" stroke="#000" stroke-width="1"/>
    <path d="M 28,74 Q 72,64 98,18" fill="none" stroke="#000" stroke-width="1.4"/>
    <text x="64" y="96" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle">t</text>
    <text x="14" y="48" font-family="Calibri, Arial" font-size="8.5" text-anchor="middle" transform="rotate(-90 14,48)">1/[A]</text>
    <text x="64" y="10" font-family="Calibri, Arial" font-size="8.5" font-weight="bold" text-anchor="middle">Gráfica III</text>
  </g>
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
    # E3: 2 NO + O2 -> 2 NO2 (alpha=2, beta=1, k=70)
    assert abs(7.0e-5 / (0.010**2 * 0.010) - 70.0) < 1e-9
    assert abs(2.8e-4 / (0.020**2 * 0.010) - 70.0) < 1e-9
    assert abs(2.1e-4 / (0.010**2 * 0.030) - 70.0) < 1e-9

    # E6: A + 2B -> C (alpha=1, beta=2, k=4.0)
    assert abs(0.004 / (0.10 * 0.10**2) - 4.0) < 1e-9
    assert abs(0.008 / (0.20 * 0.10**2) - 4.0) < 1e-9
    assert abs(0.016 / (0.10 * 0.20**2) - 4.0) < 1e-9

    # E7: 2 HI -> H2 + I2 (alpha=2, k=0.05) -> noisy/clean table
    assert abs(1.25e-3 / (0.50**2) - 5.0e-3) < 1e-9

    # E8: 3 exp with NO constant pair on second step: alpha=0, beta=1, gamma=2, k=2.0
    assert abs(2.0e-3 / (0.10 * 0.10**2) - 2.0) < 1e-9
    assert abs(1.6e-2 / (0.20 * 0.20**2) - 2.0) < 1e-9

    # E9: fractional order 0.5 and 1: v = k [A]^1 [B]^0.5
    # [0.10, 0.04] -> 1.0e-3 => k = 1e-3 / (0.1*0.2) = 0.05
    assert abs(1.0e-3 / (0.10 * 0.04**0.5) - 0.05) < 1e-9
    assert abs(2.0e-3 / (0.10 * 0.16**0.5) - 0.05) < 1e-9
    assert abs(3.0e-3 / (0.30 * 0.04**0.5) - 0.05) < 1e-9

    # E10: noisy experimental PAU table: alpha=2, beta=1
    assert round(math.log(0.057 / 0.028) / math.log(2)) == 1
    assert round(math.log(0.224 / 0.057) / math.log(2)) == 2

    # E18: Arrhenius Ea between 300 K (k1=2.0e-4) and 350 K (k2=8.0e-3)
    ea18 = R * math.log(40.0) / (1.0/300.0 - 1.0/350.0)
    assert abs(ea18 / 1000.0 - 64.4056) < 0.05

    # E19: Arrhenius find k2 at 320 K from k1=1.2e-3 at 298 K, Ea=55000 J/mol
    k2_19 = 1.2e-3 * math.exp((55000.0 / R) * (1.0/298.0 - 1.0/320.0))
    assert abs(k2_19 - 5.51e-3) < 5e-5

    # E20: Arrhenius find T2 where rate doubles from T1=298 K, Ea=60000 J/mol
    inv_t2 = (1.0 / 298.0) - (R / 60000.0) * math.log(2.0)
    t2_20 = 1.0 / inv_t2
    assert abs(t2_20 - 306.8) < 0.1

    # E21: Arrhenius find A and k at 400 K: A = 4.0e10, Ea = 80000 J/mol
    k_21 = 4.0e10 * math.exp(-80000.0 / (R * 400.0))
    assert abs(k_21 - 1.41) < 0.05

    # E22: Arrhenius catalyst factor at 300 K: Ea=75 kJ -> Ea'=50 kJ
    fac_22 = math.exp(25000.0 / (R * 300.0))
    assert abs(fac_22 - 22536.0) < 50.0

    # E23: Linearized ln k vs 1/T: slope = -6500 K -> Ea = 6500 * 8.314 = 54041 J/mol
    assert abs(6500.0 * R / 1000.0 - 54.04) < 0.02

    # E37: Order 1 t1/2 = 20 min, k = ln2 / 1200 = 5.776e-4 s^-1, after 50 min
    k37 = math.log(2.0) / 1200.0
    c37 = 0.60 * math.exp(-k37 * 3000.0)
    assert abs(c37 - 0.106) < 0.002

    # E38: Order 1 successive halves: t1/2 = 15 min -> 12.5% takes 45 min
    assert 3 * 15 == 45

    # E39: Order 0: [A]0 = 0.80 M, k = 2.5e-3 M/s -> t1/2 = 160 s, t_total = 320 s
    assert abs(0.80 / (2 * 2.5e-3) - 160.0) < 1e-9
    assert abs(0.80 / 2.5e-3 - 320.0) < 1e-9

    # E40: Order 2: [A]0 = 0.50 M, k = 0.040 L/(mol*s) -> t1/2 = 50 s, at t=150 s [A]=0.125 M
    assert abs(1.0 / (0.040 * 0.50) - 50.0) < 1e-9
    assert abs(1.0 / (1.0/0.50 + 0.040 * 150.0) - 0.125) < 1e-9


# ==============================================================================
# 50 EJERCICIOS COMPLETOS (TODOS LOS CASOS DE 2º BACHILLERATO PAU MADRID / CEU)
# ==============================================================================
exercises = [
    # --- CASO 1: VELOCIDAD MEDIA, ESTEQUIOMETRÍA Y GRÁFICAS (1-5) ---
    {
        "tag": "vel_esteq_moles",
        "prompt": """Para la síntesis del amoniaco, N<sub>2</sub>(g) + 3 H<sub>2</sub>(g) &rarr; 2 NH<sub>3</sub>(g), en un recipiente cerrado de 2,0 L, entre t<sub>1</sub> = 10 s y t<sub>2</sub> = 50 s la cantidad de H<sub>2</sub> desciende de 0,80 mol a 0,20 mol. Calcule:<br>
        a) La velocidad media de desaparición del H<sub>2</sub>.<br>
        b) La velocidad media global de la reacción.<br>
        c) La velocidad media de formación del NH<sub>3</sub> y los moles de NH<sub>3</sub> producidos en ese intervalo.""",
        "solution": f"""<b>Paso previo (pasar moles a molaridad):</b> [H<sub>2</sub>]<sub>1</sub> = {frac("0,80","2,0")} = 0,40 M; [H<sub>2</sub>]<sub>2</sub> = {frac("0,20","2,0")} = 0,10 M; &Delta;t = 50 &minus; 10 = 40 s.<br>
        a) v<sub>des</sub>(H<sub>2</sub>) = &minus;{frac("&Delta;[H<sub>2</sub>]","&Delta;t")} = &minus;{frac("0,10 &minus; 0,40","40")} = <b>7,5 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v&#772; = {frac("1","3")} v<sub>des</sub>(H<sub>2</sub>) = {frac("7,5 &middot; 10<sup>&minus;3</sup>","3")} = <b>2,5 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) v<sub>form</sub>(NH<sub>3</sub>) = 2 &middot; v&#772; = <b>5,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>. En 40 s: &Delta;[NH<sub>3</sub>] = 5,0 &middot; 10<sup>&minus;3</sup> &middot; 40 = 0,20 M &rArr; &Delta;n(NH<sub>3</sub>) = 0,20 &middot; 2,0 = <b>0,40 mol</b>."""
    },
    {
        "tag": "vel_relacion",
        "prompt": """En la reacción 4 NH<sub>3</sub>(g) + 5 O<sub>2</sub>(g) &rarr; 4 NO(g) + 6 H<sub>2</sub>O(g), en un instante determinado el amoniaco se consume con una velocidad de 0,080 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>. Determine en ese mismo instante:<br>
        a) La velocidad de la reacción.<br>
        b) La velocidad de desaparición del O<sub>2</sub>.<br>
        c) Las velocidades de formación del NO y del H<sub>2</sub>O.""",
        "solution": f"""a) v = {frac("v<sub>des</sub>(NH<sub>3</sub>)","4")} = {frac("0,080","4")} = <b>0,020 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v<sub>des</sub>(O<sub>2</sub>) = 5 &middot; v = 5 &middot; 0,020 = <b>0,10 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) v<sub>form</sub>(NO) = 4 &middot; v = <b>0,080 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>; &nbsp; v<sub>form</sub>(H<sub>2</sub>O) = 6 &middot; v = <b>0,12 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "vel_moles_consumidos",
        "prompt": """Para la combustión del propano C<sub>3</sub>H<sub>8</sub>(g) + 5 O<sub>2</sub>(g) &rarr; 3 CO<sub>2</sub>(g) + 4 H<sub>2</sub>O(g) en un reactor de 5,0 L, la velocidad media global durante los primeros 20 s vale 4,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>. Calcule:<br>
        a) Los moles de O<sub>2</sub> consumidos en esos 20 s.<br>
        b) La masa de CO<sub>2</sub> formada en ese mismo tiempo. <i>(Dato: M(CO<sub>2</sub>) = 44 g/mol).</i>""",
        "solution": f"""a) v<sub>des</sub>(O<sub>2</sub>) = 5 &middot; v&#772; = 5 &middot; 4,0 &middot; 10<sup>&minus;3</sup> = 0,020 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>. En 20 s: &Delta;[O<sub>2</sub>]<sub>consumido</sub> = 0,020 &middot; 20 = 0,40 M &rArr; n(O<sub>2</sub>) = 0,40 &middot; 5,0 = <b>2,0 mol</b>.<br>
        b) v<sub>form</sub>(CO<sub>2</sub>) = 3 &middot; v&#772; = 0,012 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup> &rArr; &Delta;[CO<sub>2</sub>] = 0,012 &middot; 20 = 0,24 M &rArr; n(CO<sub>2</sub>) = 0,24 &middot; 5,0 = 1,2 mol &rArr; m(CO<sub>2</sub>) = 1,2 &middot; 44 = <b>52,8 g</b>."""
    },
    {
        "tag": "vel_grafica",
        "prompt": f"""La gráfica siguiente representa la concentración de un reactivo A frente al tiempo para la reacción 2 A(g) &rarr; B(g).{svg_conc_time()}
        a) Calcule la velocidad media de desaparición de A y la velocidad media de la reacción entre t = 20 s y t = 80 s.<br>
        b) Explique cómo se obtiene gráficamente la velocidad instantánea en t = 0 s y justifique por qué la pendiente disminuye con el tiempo.""",
        "solution": f"""a) v<sub>des</sub>(A) = &minus;{frac("0,15 &minus; 0,45","80 &minus; 20")} = {frac("0,30","60")} = <b>5,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>. Como el coeficiente de A es 2: v&#772; = {frac("5,0 &middot; 10<sup>&minus;3</sup>","2")} = <b>2,5 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) La velocidad instantánea en t = 0 s es el valor absoluto de la pendiente de la recta <b>tangente</b> en t = 0 (dividida por 2 para la global). Disminuye con el tiempo porque, al consumirse A, baja [A] y con ella la frecuencia de choques eficaces."""
    },
    {
        "tag": "vel_signos_unidades",
        "prompt": f"""En la reacción 2 N<sub>2</sub>O<sub>5</sub>(g) &rarr; 4 NO<sub>2</sub>(g) + O<sub>2</sub>(g), un alumno escribe: &laquo;v = {frac("&Delta;[N<sub>2</sub>O<sub>5</sub>]","&Delta;t")} = &minus;0,020 mol/s&raquo;. Indique los tres errores conceptuales o de unidades cometidos y escriba la expresión correcta.""",
        "solution": """<b>Errores:</b> (1) La velocidad de reacción es siempre <b>positiva</b>, por lo que falta el signo menos delante del reactivo; (2) falta dividir por el coeficiente estequiométrico <b>2</b> para obtener la velocidad global de reacción; (3) las unidades correctas son de concentración por tiempo (<b>mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>), no mol/s.<br>
        <b>Expresión correcta:</b> v = &minus;&frac12; (&Delta;[N<sub>2</sub>O<sub>5</sub>]/&Delta;t) = +0,010 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>."""
    },

    # --- CASO 2: LEY DE VELOCIDAD, TABLAS, UNIDADES DE k, VOLUMEN/PRESIÓN (6-17) ---
    {
        "tag": "tabla_pau_2_1",
        "prompt": f"""Para la reacción 2 NO(g) + O<sub>2</sub>(g) &rarr; 2 NO<sub>2</sub>(g) a 25 &deg;C, se obtienen los datos:{table_html(["Exp.", "[NO]<sub>0</sub> (M)", "[O<sub>2</sub>]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,010","0,010","7,0 &middot; 10<sup>&minus;5</sup>"],["2","0,020","0,010","2,8 &middot; 10<sup>&minus;4</sup>"],["3","0,010","0,030","2,1 &middot; 10<sup>&minus;4</sup>"]])}
        a) Determine los órdenes parciales, el orden total y la ley de velocidad.<br>
        b) Calcule k con sus unidades.<br>
        c) Partiendo del Exp. 1, ¿en qué factor cambia la velocidad si el volumen del reactor se reduce a la mitad a T constante?""",
        "solution": f"""a) v = k[NO]<sup>&alpha;</sup>[O<sub>2</sub>]<sup>&beta;</sup>. Exp. 2/1: {frac("2,8&middot;10<sup>&minus;4</sup>","7,0&middot;10<sup>&minus;5</sup>")} = 4 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 2</b>. Exp. 3/1: {frac("2,1&middot;10<sup>&minus;4</sup>","7,0&middot;10<sup>&minus;5</sup>")} = 3 = 3<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>. Orden total = <b>3</b>; <b>v = k[NO]<sup>2</sup>[O<sub>2</sub>]</b>.<br>
        b) k = {frac("7,0&middot;10<sup>&minus;5</sup>","(0,010)<sup>2</sup>(0,010)")} = <b>70 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) Si V' = V/2 a T cte, [NO]' = 2[NO] y [O<sub>2</sub>]' = 2[O<sub>2</sub>] (y k no cambia): v' = k(2[NO])<sup>2</sup>(2[O<sub>2</sub>]) = <b>8v</b> (se multiplica por 8)."""
    },
    {
        "tag": "tabla_1_2",
        "prompt": f"""Para la reacción A + 2 B &rarr; C a una temperatura dada se miden las velocidades iniciales:{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,10","0,004"],["2","0,20","0,10","0,008"],["3","0,10","0,20","0,016"]])}
        a) Halle la ecuación de velocidad y el orden global.<br>
        b) Calcule la constante cinética k con sus unidades.<br>
        c) Calcule v cuando [A] = 0,30 M y [B] = 0,25 M.""",
        "solution": f"""a) Exp. 2/1: {frac("0,008","0,004")} = 2 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 1</b>. Exp. 3/1: {frac("0,016","0,004")} = 4 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 2</b>. Orden total = <b>3</b>; <b>v = k[A][B]<sup>2</sup></b>.<br>
        b) k = {frac("0,004","0,10 &middot; (0,10)<sup>2</sup>")} = <b>4,0 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        c) v = 4,0 &middot; 0,30 &middot; (0,25)<sup>2</sup> = <b>0,075 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "tabla_orden2_1reactivo",
        "prompt": f"""La descomposición 2 HI(g) &rarr; H<sub>2</sub>(g) + I<sub>2</sub>(g) presenta los datos siguientes a cierta temperatura:{table_html(["Exp.", "[HI]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,50","1,25 &middot; 10<sup>&minus;3</sup>"],["2","1,00","5,00 &middot; 10<sup>&minus;3</sup>"],["3","1,50","1,125 &middot; 10<sup>&minus;2</sup>"]])}
        Determine el orden de reacción, la ley de velocidad y el valor de k con sus unidades.""",
        "solution": f"""Exp. 2/1: {frac("5,00&middot;10<sup>&minus;3</sup>","1,25&middot;10<sup>&minus;3</sup>")} = 4 = ({frac("1,00","0,50")})<sup>&alpha;</sup> = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 2</b> (comprobación Exp. 3/1: 9 = 3<sup>2</sup>).<br>
        Ley: <b>v = k[HI]<sup>2</sup></b>. Constante: k = {frac("1,25&middot;10<sup>&minus;3</sup>","0,50<sup>2</sup>")} = <b>5,0 &middot; 10<sup>&minus;3</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "tabla_3react_sinpares_orden0",
        "prompt": f"""Para A + B + C &rarr; Productos, se obtienen estos datos:{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "[C]<sub>0</sub> (M)", "v<sub>0</sub> (M&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,10","0,10","2,0 &middot; 10<sup>&minus;3</sup>"],["2","0,20","0,10","0,10","2,0 &middot; 10<sup>&minus;3</sup>"],["3","0,10","0,30","0,10","6,0 &middot; 10<sup>&minus;3</sup>"],["4","0,30","0,20","0,20","1,6 &middot; 10<sup>&minus;2</sup>"]])}
        a) Calcule los órdenes parciales, el orden total y la ecuación de velocidad.<br>
        b) Calcule k con sus unidades.""",
        "solution": f"""a) Exp. 2/1: {frac("2,0&middot;10<sup>&minus;3</sup>","2,0&middot;10<sup>&minus;3</sup>")} = 1 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 0</b>. Exp. 3/1: {frac("6,0&middot;10<sup>&minus;3</sup>","2,0&middot;10<sup>&minus;3</sup>")} = 3 = 3<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>.<br>
        Exp. 4/1 (cambian los tres): {frac("1,6&middot;10<sup>&minus;2</sup>","2,0&middot;10<sup>&minus;3</sup>")} = 8 = 3<sup>0</sup> &middot; 2<sup>1</sup> &middot; 2<sup>&gamma;</sup> = 2 &middot; 2<sup>&gamma;</sup> &rArr; 2<sup>&gamma;</sup> = 4 &rArr; <b>&gamma; = 2</b>.<br>
        Orden total = <b>3</b>; ley: <b>v = k[B][C]<sup>2</sup></b>.<br>
        b) k = {frac("2,0&middot;10<sup>&minus;3</sup>","0,10 &middot; (0,10)<sup>2</sup>")} = <b>2,0 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "tabla_fraccionario",
        "prompt": f"""Para la reacción X + Y &rarr; Z se obtienen las velocidades iniciales:{table_html(["Exp.", "[X]<sub>0</sub> (M)", "[Y]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,04","1,0 &middot; 10<sup>&minus;3</sup>"],["2","0,10","0,16","2,0 &middot; 10<sup>&minus;3</sup>"],["3","0,30","0,04","3,0 &middot; 10<sup>&minus;3</sup>"]])}
        Halle los órdenes parciales (aunque no sean todos enteros), la ley de velocidad y k con sus unidades.""",
        "solution": f"""Exp. 3/1 ([Y] cte): {frac("3,0&middot;10<sup>&minus;3</sup>","1,0&middot;10<sup>&minus;3</sup>")} = 3 = 3<sup>&alpha;</sup> &rArr; <b>&alpha; = 1</b>.<br>
        Exp. 2/1 ([X] cte): {frac("2,0&middot;10<sup>&minus;3</sup>","1,0&middot;10<sup>&minus;3</sup>")} = 2 = ({frac("0,16","0,04")})<sup>&beta;</sup> = 4<sup>&beta;</sup> &rArr; &beta; = {frac("ln 2","ln 4")} = <b>0,5</b> (o <b>1/2</b>).<br>
        Ley: <b>v = k[X][Y]<sup>1/2</sup></b> (orden total = 1,5). k = {frac("1,0&middot;10<sup>&minus;3</sup>","0,10 &middot; (0,04)<sup>0,5</sup>")} = <b>0,050 L<sup>1/2</sup>&middot;mol<sup>&minus;1/2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "tabla_error_experimental",
        "prompt": f"""Para 2 A(g) + B(g) &rarr; C(g) a temperatura constante se miden experimentalmente estos datos:{table_html(["Exp.", "[A]<sub>0</sub> (M)", "[B]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,020","0,010","0,028"],["2","0,020","0,020","0,057"],["3","0,040","0,020","0,224"]])}
        Determine los órdenes parciales, la ecuación de velocidad y el valor medio aproximado de k con sus unidades.""",
        "solution": f"""Exp. 2/1 ([A] cte): {frac("0,057","0,028")} = 2,036 &approx; 2 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>.<br>
        Exp. 3/2 ([B] cte): {frac("0,224","0,057")} = 3,93 &approx; 4 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 2</b>.<br>
        Ley: <b>v = k[A]<sup>2</sup>[B]</b>. De Exp. 1: k<sub>1</sub> = {frac("0,028","(0,020)<sup>2</sup>(0,010)")} = 7000; Exp. 2: 7125; Exp. 3: 7000 &rArr; k &approx; <b>7,0 &middot; 10<sup>3</sup> L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "elemental_vs_no",
        "prompt": """La reacción global 2 NO(g) + 2 H<sub>2</sub>(g) &rarr; N<sub>2</sub>(g) + 2 H<sub>2</sub>O(g) tiene por ley experimental v = k[NO]<sup>2</sup>[H<sub>2</sub>].<br>
        a) ¿Puede ser esta reacción elemental? Razónelo.<br>
        b) ¿Cuál sería la ley de velocidad si la reacción elemental fuese A + 2 B &rarr; C?""",
        "solution": """a) <b>No puede ser elemental.</b> Si lo fuera, los órdenes parciales coincidirían con los coeficientes estequiométricos (sería orden 2 respecto a H<sub>2</sub>), pero experimentalmente es orden 1 respecto a H<sub>2</sub>.<br>
        b) Al indicar que es <b>elemental</b> (ocurre en una sola etapa), los órdenes sí coinciden con los coeficientes: <b>v = k[A][B]<sup>2</sup></b>."""
    },
    {
        "tag": "unidades_k_deducir_orden",
        "prompt": """Indique el orden total de cada una de las siguientes reacciones a partir únicamente de las unidades de su constante cinética:<br>
        a) k<sub>1</sub> = 3,4 &middot; 10<sup>&minus;2</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup> &nbsp;&nbsp;
        b) k<sub>2</sub> = 1,8 &middot; 10<sup>&minus;4</sup> s<sup>&minus;1</sup> &nbsp;&nbsp;
        c) k<sub>3</sub> = 6,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup> &nbsp;&nbsp;
        d) k<sub>4</sub> = 2,5 L<sup>2</sup>&middot;mol<sup>&minus;2</sup>&middot;min<sup>&minus;1</sup>.""",
        "solution": """Usando [k] = mol<sup>1&minus;n</sup>&middot;L<sup>n&minus;1</sup>&middot;t<sup>&minus;1</sup>:<br>
        a) n &minus; 1 = 1 &rArr; <b>orden total 2</b>. &nbsp; b) n &minus; 1 = 0 &rArr; <b>orden total 1</b>. &nbsp; c) 1 &minus; n = 1 &rArr; <b>orden total 0</b>. &nbsp; d) n &minus; 1 = 2 &rArr; <b>orden total 3</b>."""
    },
    {
        "tag": "cambio_volumen_inerte",
        "prompt": """Para la reacción en fase gas A(g) + B(g) &rarr; C(g) cuya ley de velocidad es v = k[A]<sup>2</sup>[B], justifique qué ocurre tanto con la constante k como con la velocidad v si a temperatura constante:<br>
        a) Se duplica el volumen del recipiente manteniendo los moles.<br>
        b) Se introduce argón (gas inerte) manteniendo constante el volumen y la temperatura.""",
        "solution": """a) Al duplicar V a T constante, k <b>no cambia</b> (solo depende de T y del catalizador). Las concentraciones se reducen a la mitad ([A]' = [A]/2, [B]' = [B]/2), luego v' = k([A]/2)<sup>2</sup>([B]/2) = <b>v/8</b> (disminuye 8 veces).<br>
        b) Al añadir un gas inerte a V y T constantes, no varían ni [A], ni [B], ni k, por lo que <b>v tampoco varía</b>."""
    },
    {
        "tag": "moles_volumen_con_k",
        "prompt": """La reacción 2 A(g) + B(g) &rarr; C(g) sigue la ley v = k[A][B] con k = 0,25 L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup> a 300 K. Se introducen 0,40 mol de A y 0,60 mol de B en un matraz de 2,0 L.<br>
        a) Calcule la velocidad inicial de la reacción.<br>
        b) Calcule la velocidad cuando se hayan consumido 0,10 mol de B.""",
        "solution": """a) [A]<sub>0</sub> = 0,40/2,0 = 0,20 M; [B]<sub>0</sub> = 0,60/2,0 = 0,30 M &rArr; v<sub>0</sub> = 0,25 &middot; 0,20 &middot; 0,30 = <b>0,015 mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) Por estequiometría (2 A : 1 B), si reaccionan 0,10 mol de B, reaccionan 0,20 mol de A. Quedan: n(A) = 0,40 &minus; 0,20 = 0,20 mol ([A] = 0,10 M) y n(B) = 0,60 &minus; 0,10 = 0,50 mol ([B] = 0,25 M). Luego v = 0,25 &middot; 0,10 &middot; 0,25 = <b>6,25 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "duplicar_conc_cambio_factor",
        "prompt": """Dada una reacción A + B &rarr; P de orden 2 respecto a A y orden 0 respecto a B:<br>
        a) Escriba la ecuación de velocidad y las unidades de k.<br>
        b) ¿Cómo varía la velocidad si se triplica [A] y se reduce a la mitad [B]?""",
        "solution": """a) <b>v = k[A]<sup>2</sup></b> (como [B]<sup>0</sup> = 1, B no aparece). Orden total = 2 &rArr; unidades de k: <b>L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v' = k(3[A])<sup>2</sup> = <b>9v</b> (se multiplica por 9; el cambio en [B] no afecta porque su orden parcial es 0)."""
    },
    {
        "tag": "tabla_2_exp_y_prediccion",
        "prompt": f"""Para CO(g) + NO<sub>2</sub>(g) &rarr; CO<sub>2</sub>(g) + NO(g) a 400 &deg;C, se miden estas velocidades iniciales:{table_html(["Exp.", "[CO]<sub>0</sub> (M)", "[NO<sub>2</sub>]<sub>0</sub> (M)", "v<sub>0</sub> (mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>)"], [["1","0,10","0,10","5,0 &middot; 10<sup>&minus;4</sup>"],["2","0,20","0,10","1,0 &middot; 10<sup>&minus;3</sup>"],["3","0,20","0,20","2,0 &middot; 10<sup>&minus;3</sup>"]])}
        a) Determine los órdenes parciales, el orden total y k con sus unidades.<br>
        b) ¿Qué velocidad inicial se obtendría con [CO]<sub>0</sub> = 0,40 M y [NO<sub>2</sub>]<sub>0</sub> = 0,05 M?""",
        "solution": f"""a) Exp. 2/1: {frac("1,0&middot;10<sup>&minus;3</sup>","5,0&middot;10<sup>&minus;4</sup>")} = 2 = 2<sup>&alpha;</sup> &rArr; <b>&alpha; = 1</b>. Exp. 3/2: {frac("2,0&middot;10<sup>&minus;3</sup>","1,0&middot;10<sup>&minus;3</sup>")} = 2 = 2<sup>&beta;</sup> &rArr; <b>&beta; = 1</b>. Orden total = <b>2</b>; <b>v = k[CO][NO<sub>2</sub>]</b>.<br>
        k = {frac("5,0&middot;10<sup>&minus;4</sup>","0,10 &middot; 0,10")} = <b>0,050 L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>.<br>
        b) v = 0,050 &middot; 0,40 &middot; 0,05 = <b>1,0 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },

    # --- CASO 3: PERFILES ENERGÉTICOS, COLISIONES, dH Y CATALIZADORES (18-25) ---
    {
        "tag": "perfil_svg_exo",
        "prompt": f"""Observe el diagrama energético de una reacción reversible:{svg_profile_exo_cat()}
        a) Indique si la reacción directa es exotérmica o endotérmica y calcule &Delta;H.<br>
        b) Determine la energía de activación inversa sin catalizador y con catalizador.<br>
        c) ¿Cambia &Delta;H al pasar de la curva A a la curva B?""",
        "solution": """a) Como E<sub>P</sub> &lt; E<sub>R</sub>, es <b>exotérmica</b>. De la curva A: E<sub>a,dir</sub> = 75 kJ/mol y E<sub>a,inv</sub> = 115 kJ/mol &rArr; &Delta;H = E<sub>a,dir</sub> &minus; E<sub>a,inv</sub> = 75 &minus; 115 = <b>&minus;40 kJ/mol</b>.<br>
        b) Sin catalizador: <b>115 kJ/mol</b>. Con catalizador (baja E<sub>a</sub> en 75 &minus; 45 = 30 kJ/mol): E'<sub>a,inv</sub> = 115 &minus; 30 = <b>85 kJ/mol</b> (o E'<sub>a,dir</sub> &minus; &Delta;H = 45 &minus; (&minus;40) = 85 kJ/mol).<br>
        c) <b>No</b>, &Delta;H solo depende de los niveles de R y P, que no cambian."""
    },
    {
        "tag": "perfil_endo_calculo",
        "prompt": """Una reacción reversible tiene &Delta;H = +35 kJ/mol y su energía de activación directa vale E<sub>a,dir</sub> = 90 kJ/mol. Al añadir un catalizador positivo, la energía de activación directa disminuye en 22 kJ/mol.<br>
        a) ¿Es endotérmica o exotérmica? ¿Cuál es E<sub>a,inv</sub> sin catalizador?<br>
        b) Calcule E'<sub>a,dir</sub>, E'<sub>a,inv</sub> y &Delta;H' en presencia del catalizador.""",
        "solution": """a) Como &Delta;H &gt; 0, es <b>endotérmica</b>. &Delta;H = E<sub>a,dir</sub> &minus; E<sub>a,inv</sub> &rArr; 35 = 90 &minus; E<sub>a,inv</sub> &rArr; E<sub>a,inv</sub> = <b>55 kJ/mol</b>.<br>
        b) E'<sub>a,dir</sub> = 90 &minus; 22 = <b>68 kJ/mol</b>; &nbsp; E'<sub>a,inv</sub> = 55 &minus; 22 = <b>33 kJ/mol</b>; &nbsp; &Delta;H' = 68 &minus; 33 = <b>+35 kJ/mol</b> (inalterada)."""
    },
    {
        "tag": "teoria_colisiones",
        "prompt": """Explique según la Teoría de Colisiones y la Teoría del Estado de Transición:<br>
        a) Por qué no todos los choques entre moléculas de reactivos dan lugar a productos.<br>
        b) Qué son la energía de activación (E<sub>a</sub>) y el complejo activado.""",
        "solution": """a) Para que un choque sea <b>eficaz</b> debe cumplir dos requisitos simultáneos: (1) tener <b>energía cinética suficiente</b> (&ge; E<sub>a</sub>) para debilitar/romper los enlaces iniciales, y (2) producirse con la <b>orientación espacial adecuada</b>.<br>
        b) El <b>complejo activado</b> es una agrupación intermedia de máxima energía e inestabilidad donde los enlaces antiguos están semirrotos y los nuevos semiformados. La <b>energía de activación (E<sub>a</sub>)</b> es la diferencia de energía entre el complejo activado y los reactivos."""
    },
    {
        "tag": "comparar_dos_reacciones",
        "prompt": """Se comparan dos reacciones: Reacción 1 (E<sub>a,dir</sub> = 40 kJ/mol, &Delta;H = &minus;20 kJ/mol) y Reacción 2 (E<sub>a,dir</sub> = 110 kJ/mol, &Delta;H = &minus;90 kJ/mol), con factores preexponenciales similares.<br>
        a) ¿Cuál será más rápida a temperatura ambiente? ¿Por qué?<br>
        b) ¿Cuál desprende más calor por mol y por qué no coincide necesariamente con la más rápida?""",
        "solution": """a) Será más rápida la <b>Reacción 1</b> porque su energía de activación es mucho menor (40 &lt; 110 kJ/mol), luego mayor fracción de moléculas supera la barrera.<br>
        b) Desprende más calor la <b>Reacción 2</b> (&Delta;H = &minus;90 kJ/mol). Que sea más exotérmica es un dato termodinámico (diferencia entre P y R), mientras que la rapidez es cinética y depende de E<sub>a</sub>."""
    },
    {
        "tag": "dibujar_perfil_desde_datos",
        "prompt": """Dibuje esquemáticamente el perfil energético (E<sub>p</sub> frente a coordenada de reacción) de una reacción con &Delta;H = &minus;60 kJ/mol y E<sub>a,dir</sub> = 50 kJ/mol, indicando los niveles de R y P, el complejo activado, E<sub>a,dir</sub>, E<sub>a,inv</sub> (= 110 kJ/mol) y el efecto de un catalizador.""",
        "solution": """Debe dibujarse P por debajo de R (salto vertical de 60 kJ/mol), un máximo superior 50 kJ/mol por encima de R (complejo activado), flecha E<sub>a,dir</sub> = 50 kJ/mol de R al máximo, flecha E<sub>a,inv</sub> = 110 kJ/mol de P al máximo, y una curva discontinua alternativa que parte de R y termina en P con un máximo más bajo."""
    },
    {
        "tag": "cat_homogeneo_heterogeneo_enzima",
        "prompt": """Explique brevemente cómo actúa un catalizador sobre una reacción química y distinga entre catálisis homogénea, catálisis heterogénea y catálisis enzimática poniendo un ejemplo de cada una.""",
        "solution": """Un catalizador proporciona un <b>mecanismo alternativo de menor E<sub>a</sub></b> y se recupera químicamente inalterado al final.<br>
        &bull; <b>Homogénea:</b> misma fase que los reactivos (ej. I<sup>&minus;</sup>(ac) en la descomposición de H<sub>2</sub>O<sub>2</sub>(ac)).<br>
        &bull; <b>Heterogénea:</b> fase distinta, típicamente sólido metálico sobre gases por adsorción superficial (ej. Pt en convertidores catalíticos o Fe en la síntesis del NH<sub>3</sub>).<br>
        &bull; <b>Enzimática:</b> biocatalizadores proteicos (enzimas) muy específicos en seres vivos (ej. catalasa descomponiendo H<sub>2</sub>O<sub>2</sub>)."""
    },
    {
        "tag": "inhibidor_vs_catalizador",
        "prompt": """¿Qué diferencia hay entre un catalizador positivo y un inhibidor (catalizador negativo)? ¿Altera un inhibidor la constante de equilibrio K<sub>c</sub>?""",
        "solution": """El catalizador positivo <b>aumenta</b> la velocidad proporcionando una vía de menor E<sub>a</sub>; el <b>inhibidor</b> la <b>disminuye</b> (bloqueando sitios activos o interrumpiendo cadenas de reacción, elevando la barrera efectiva). Ninguno de los dos altera &Delta;H ni la constante de equilibrio K<sub>c</sub>."""
    },
    {
        "tag": "perfil_inverso_mas_rapido",
        "prompt": """Para un equilibrio reversible A &harr; B, la reacción directa tiene E<sub>a,dir</sub> = 85 kJ/mol y &Delta;H = +30 kJ/mol. Con factores de frecuencia parecidos a igual temperatura, ¿cuál de los dos sentidos (directo o inverso) tendrá mayor constante cinética k?""",
        "solution": """Calculamos E<sub>a,inv</sub> = E<sub>a,dir</sub> &minus; &Delta;H = 85 &minus; 30 = <b>55 kJ/mol</b>. Como E<sub>a,inv</sub> &lt; E<sub>a,dir</sub>, la reacción <b>inversa</b> tiene menor barrera energética y, por Arrhenius (k = A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>), tendrá <b>mayor k</b>."""
    },

    # --- CASO 4: FACTORES DE VELOCIDAD Y ARRHENIUS (26-35) ---
    {
        "tag": "arrhenius_ea_2T",
        "prompt": """La constante cinética de una reacción vale k<sub>1</sub> = 2,0 &middot; 10<sup>&minus;4</sup> s<sup>&minus;1</sup> a 27 &deg;C y k<sub>2</sub> = 8,0 &middot; 10<sup>&minus;3</sup> s<sup>&minus;1</sup> a 77 &deg;C. Calcule la energía de activación en kJ&middot;mol<sup>&minus;1</sup>. <i>(Datos: R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>; T(K) = t(&deg;C) + 273).</i>""",
        "solution": f"""T<sub>1</sub> = 300 K; T<sub>2</sub> = 350 K. Aplicamos ln(k<sub>2</sub>/k<sub>1</sub>) = {frac("E<sub>a</sub>","R")}({frac("1","T<sub>1</sub>")} &minus; {frac("1","T<sub>2</sub>")}):<br>
        ln(40) = {frac("E<sub>a</sub>","8,314")}({frac("1","300")} &minus; {frac("1","350")}) &rArr; 3,6889 = {frac("E<sub>a</sub>","8,314")} &middot; 4,7619 &middot; 10<sup>&minus;4</sup> &rArr; E<sub>a</sub> = 64 406 J/mol = <b>64,4 kJ&middot;mol<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "arrhenius_hallar_k2",
        "prompt": """Una reacción de segundo orden tiene k<sub>1</sub> = 1,2 &middot; 10<sup>&minus;3</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup> a 298 K y E<sub>a</sub> = 55,0 kJ&middot;mol<sup>&minus;1</sup>. Calcule k<sub>2</sub> a 320 K con sus unidades. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""Pasamos E<sub>a</sub> a Julios: E<sub>a</sub> = 55 000 J/mol.<br>
        ln({frac("k<sub>2</sub>","1,2&middot;10<sup>&minus;3</sup>")}) = {frac("55 000","8,314")}({frac("1","298")} &minus; {frac("1","320")}) = 6615,35 &middot; 2,3070 &middot; 10<sup>&minus;4</sup> = 1,526.<br>
        k<sub>2</sub> = 1,2 &middot; 10<sup>&minus;3</sup> &middot; e<sup>1,526</sup> = <b>5,5 &middot; 10<sup>&minus;3</sup> L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "arrhenius_duplicar_v",
        "prompt": """La energía de activación de una reacción es E<sub>a</sub> = 60,0 kJ&middot;mol<sup>&minus;1</sup>. ¿A qué temperatura en &deg;C habrá que llevarla para que su velocidad (a iguales concentraciones) sea el doble que a 25 &deg;C? <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>; T(K) = t + 273).</i>""",
        "solution": f"""A iguales concentraciones, v<sub>2</sub>/v<sub>1</sub> = k<sub>2</sub>/k<sub>1</sub> = 2. T<sub>1</sub> = 298 K, E<sub>a</sub> = 60 000 J/mol.<br>
        ln 2 = {frac("60 000","8,314")}({frac("1","298")} &minus; {frac("1","T<sub>2</sub>")}) &rArr; {frac("1","T<sub>2</sub>")} = {frac("1","298")} &minus; {frac("8,314 &middot; ln 2","60 000")} = 3,2597 &middot; 10<sup>&minus;3</sup> K<sup>&minus;1</sup>.<br>
        T<sub>2</sub> = 306,8 K &rArr; t<sub>2</sub> = 306,8 &minus; 273 = <b>33,8 &deg;C</b>."""
    },
    {
        "tag": "arrhenius_factor_A",
        "prompt": """Para cierta reacción de primer orden se conoce que A = 4,0 &middot; 10<sup>10</sup> s<sup>&minus;1</sup> y E<sub>a</sub> = 80,0 kJ&middot;mol<sup>&minus;1</sup>. Calcule k a 400 K con sus unidades. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""E<sub>a</sub> = 80 000 J/mol.<br>
        k = A &middot; e<sup>&minus;E<sub>a</sub>/(RT)</sup> = 4,0 &middot; 10<sup>10</sup> &middot; e<sup>&minus;80 000 / (8,314 &middot; 400)</sup> = 4,0 &middot; 10<sup>10</sup> &middot; e<sup>&minus;24,056</sup> = <b>1,41 s<sup>&minus;1</sup></b>."""
    },
    {
        "tag": "arrhenius_cat_factor",
        "prompt": """A 300 K, una reacción sin catalizar tiene E<sub>a</sub> = 75,0 kJ&middot;mol<sup>&minus;1</sup>. Al añadir un catalizador que no altera A, la energía de activación baja a E'<sub>a</sub> = 50,0 kJ&middot;mol<sup>&minus;1</sup>. ¿Cuántas veces aumenta la velocidad de la reacción? <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": f"""{frac("k<sub>cat</sub>","k<sub>no cat</sub>")} = {frac("A&middot;e<sup>&minus;E'<sub>a</sub>/(RT)</sup>","A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>")} = e<sup>(E<sub>a</sub> &minus; E'<sub>a</sub>)/(RT)</sup> = e<sup>25 000 / (8,314 &middot; 300)</sup> = e<sup>10,023</sup> &approx; <b>2,25 &middot; 10<sup>4</sup> veces</b>."""
    },
    {
        "tag": "arrhenius_linealizada_grafica",
        "prompt": """Al representar ln k frente a 1/T (en K<sup>&minus;1</sup>) para una reacción, se obtiene una recta de ecuación ln k = 22,5 &minus; 6500 &middot; (1/T). Calcule E<sub>a</sub> (en kJ/mol) y el factor preexponencial A. <i>(R = 8,314 J&middot;mol<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup>).</i>""",
        "solution": """De ln k = ln A &minus; (E<sub>a</sub>/R)(1/T):<br>
        Pendiente = &minus;E<sub>a</sub>/R = &minus;6500 K &rArr; E<sub>a</sub> = 6500 &middot; 8,314 = 54 041 J/mol = <b>54,0 kJ&middot;mol<sup>&minus;1</sup></b>.<br>
        Ordenada en el origen = ln A = 22,5 &rArr; A = e<sup>22,5</sup> &approx; <b>5,9 &middot; 10<sup>9</sup></b> (con las mismas unidades que k)."""
    },
    {
        "tag": "justificar_T_arrhenius_MB",
        "prompt": """Justifique de forma rigurosa (combinando la distribución de Maxwell-Boltzmann y la ecuación de Arrhenius) por qué un pequeño aumento de temperatura acelera notablemente una reacción química.""",
        "solution": """1) <b>Maxwell-Boltzmann:</b> al subir T, la curva de energías cinéticas se aplana y se desplaza hacia energías mayores, multiplicando exponencialmente la fracción de moléculas con E &ge; E<sub>a</sub> (no basta con que choquen ligeramente más rápido).<br>
        2) <b>Arrhenius (k = A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>):</b> si T&uarr; &rArr; E<sub>a</sub>/(RT)&darr; &rArr; &minus;E<sub>a</sub>/(RT) se hace menos negativo &rArr; e<sup>&minus;E<sub>a</sub>/(RT)</sup>&uarr; &rArr; k&uarr; &rArr; v&uarr;."""
    },
    {
        "tag": "6_factores_completo",
        "prompt": """Enumere los 6 factores que influyen en la velocidad de una reacción química y explique qué ocurre con:<br>
        a) La combustión de un tronco de madera frente a serrín de madera.<br>
        b) La mezcla H<sub>2</sub>(g) + Cl<sub>2</sub>(g) en la oscuridad frente a la exposición a luz ultravioleta.""",
        "solution": """Los 6 factores son: (1) naturaleza de los reactivos, (2) estado físico / superficie de contacto, (3) concentración, (4) presión (en gases), (5) temperatura y (6) catalizadores (más radiación/luz en fotoquímicas).<br>
        a) El serrín tiene mucha mayor <b>superficie de contacto</b>, aumentando los choques por segundo con el O<sub>2</sub> y acelerando la combustión.<br>
        b) Es una reacción <b>fotoquímica</b>: los fotones de la luz UV rompen el enlace Cl&minus;Cl formando radicales muy reactivos que disparan la velocidad."""
    },
    {
        "tag": "naturaleza_reactivos",
        "prompt": """Explique qué se entiende por &laquo;naturaleza de los reactivos&raquo; como factor cinético y justifique por qué la precipitación Ag<sup>+</sup>(ac) + Cl<sup>&minus;</sup>(ac) &rarr; AgCl(s) es casi instantánea mientras que N<sub>2</sub>(g) + 3 H<sub>2</sub>(g) &rarr; 2 NH<sub>3</sub>(g) es muy lenta a 25 &deg;C.""",
        "solution": """La <b>naturaleza de los reactivos</b> alude al tipo y fortaleza de los enlaces que deben romperse y reorganizarse, lo que fija la E<sub>a</sub> intrínseca.<br>
        En disolución acuosa los iones Ag<sup>+</sup> y Cl<sup>&minus;</sup> ya están libres y no hay enlaces covalentes fuertes que romper (E<sub>a</sub> &approx; 0, choque instantáneo). En cambio, en N<sub>2</sub> + H<sub>2</sub> hay que romper el fortísimo triple enlace N&equiv;N y enlaces H&minus;H, lo que conlleva una E<sub>a</sub> muy elevada."""
    },
    {
        "tag": "arrhenius_razonar_bajada_T",
        "prompt": """Justifique mediante la ecuación de Arrhenius qué le ocurre a la constante cinética k y a la velocidad de una reacción si la temperatura desciende de 50 &deg;C a 10 &deg;C.""",
        "solution": """En k = A&middot;e<sup>&minus;E<sub>a</sub>/(RT)</sup>, al bajar T, aumenta E<sub>a</sub>/(RT), por lo que el exponente negativo &minus;E<sub>a</sub>/(RT) se hace <b>más negativo</b>. En consecuencia, disminuye e<sup>&minus;E<sub>a</sub>/(RT)</sup>, <b>disminuye k</b> y, al ser v = k[A]<sup>&alpha;</sup>[B]<sup>&beta;</sup>, <b>disminuye v</b> (por eso se refrigeran los alimentos)."""
    },

    # --- CASO 5: MECANISMOS DE REACCIÓN (PAU + AMPLIACIÓN CEU) (36-41) ---
    {
        "tag": "mec_basico_cat_intermedio",
        "prompt": """Para la descomposición del H<sub>2</sub>O<sub>2</sub> en presencia de I<sup>&minus;</sup> se propone el mecanismo:<br>
        Etapa 1 (lenta): H<sub>2</sub>O<sub>2</sub> + I<sup>&minus;</sup> &rarr; H<sub>2</sub>O + IO<sup>&minus;</sup> &nbsp;&nbsp;|&nbsp;&nbsp; Etapa 2 (rápida): H<sub>2</sub>O<sub>2</sub> + IO<sup>&minus;</sup> &rarr; H<sub>2</sub>O + O<sub>2</sub> + I<sup>&minus;</sup><br>
        a) Escriba la reacción global e identifique el intermedio y el catalizador.<br>
        b) Deduzca la ley de velocidad y la molecularidad de la etapa determinante.""",
        "solution": """a) Sumando ambas etapas: <b>2 H<sub>2</sub>O<sub>2</sub> &rarr; 2 H<sub>2</sub>O + O<sub>2</sub></b>. <b>IO<sup>&minus;</sup></b> es el intermedio (se forma en 1 y se consume en 2); <b>I<sup>&minus;</sup></b> es el catalizador (se consume en 1 y se regenera en 2).<br>
        b) Manda la etapa lenta (bimolecular, molecularidad 2): <b>v = k<sub>1</sub>[H<sub>2</sub>O<sub>2</sub>][I<sup>&minus;</sup>]</b>."""
    },
    {
        "tag": "mec_compatibilidad",
        "prompt": """La reacción NO<sub>2</sub>(g) + CO(g) &rarr; NO(g) + CO<sub>2</sub>(g) tiene por ley experimental v = k[NO<sub>2</sub>]<sup>2</sup> a bajas temperaturas. Se propone:<br>
        Etapa 1 (lenta): NO<sub>2</sub> + NO<sub>2</sub> &rarr; NO<sub>3</sub> + NO &nbsp;&nbsp;|&nbsp;&nbsp; Etapa 2 (rápida): NO<sub>3</sub> + CO &rarr; NO<sub>2</sub> + CO<sub>2</sub><br>
        ¿Es compatible este mecanismo con la ecuación global y con la ley experimental? Identifique el intermedio.""",
        "solution": """Sumando las etapas se cancelan NO<sub>3</sub> y un NO<sub>2</sub>, quedando <b>NO<sub>2</sub> + CO &rarr; NO + CO<sub>2</sub></b> (correcto).<br>
        La etapa lenta da v = k<sub>1</sub>[NO<sub>2</sub>]<sup>2</sup>, que <b>coincide exactamente</b> con la ley experimental, luego el mecanismo <b>sí es compatible</b>. El intermedio es <b>NO<sub>3</sub></b>."""
    },
    {
        "tag": "mec_2_etapas_svg",
        "prompt": f"""El siguiente perfil corresponde a una reacción que transcurre en dos etapas elementales:{svg_profile_two_step()}
        a) ¿Cuál es la etapa determinante de la velocidad y por qué?<br>
        b) ¿Qué representa el valle M y por qué la reacción global es exotérmica?""",
        "solution": """a) La <b>primera etapa</b> (Pico 1) es la determinante (la más lenta), porque tiene mayor energía de activación desde R y constituye la barrera energética más alta.<br>
        b) El valle M representa un <b>intermedio de reacción</b> (especie con cierta estabilidad relativa que se forma en la etapa 1 y se consume en la 2). La reacción global es exotérmica porque el nivel final P está por debajo del inicial R (&Delta;H &lt; 0)."""
    },
    {
        "tag": "mec_equilibrio_previo_CEU_1",
        "prompt": """<i>(Ampliación CEU)</i> Para 2 NO(g) + Br<sub>2</sub>(g) &rarr; 2 NOBr(g) se propone el mecanismo:<br>
        Etapa 1 (equilibrio rápido): NO + Br<sub>2</sub> &#8652; NOBr<sub>2</sub> &nbsp;&nbsp;|&nbsp;&nbsp; Etapa 2 (lenta): NOBr<sub>2</sub> + NO &rarr; 2 NOBr<br>
        Deduzca algebraicamente (sin integrales ni estado estacionario) la ley de velocidad global y compruebe que concuerda con la ley experimental v = k<sub>obs</sub>[NO]<sup>2</sup>[Br<sub>2</sub>].""",
        "solution": f"""De la etapa lenta: v = k<sub>2</sub>[NOBr<sub>2</sub>][NO]. Como NOBr<sub>2</sub> es un intermedio, lo despejamos del equilibrio rápido 1:<br>
        K<sub>c</sub> = {frac("[NOBr<sub>2</sub>]","[NO][Br<sub>2</sub>]")} &rArr; [NOBr<sub>2</sub>] = K<sub>c</sub>[NO][Br<sub>2</sub>].<br>
        Sustituyendo: v = k<sub>2</sub>K<sub>c</sub>[NO]<sup>2</sup>[Br<sub>2</sub>] = <b>k<sub>obs</sub>[NO]<sup>2</sup>[Br<sub>2</sub>]</b> (orden 2 respecto a NO y 1 respecto a Br<sub>2</sub>)."""
    },
    {
        "tag": "mec_equilibrio_previo_CEU_2",
        "prompt": """<i>(Ampliación CEU)</i> La reacción 2 NO(g) + O<sub>2</sub>(g) &rarr; 2 NO<sub>2</sub>(g) sigue el mecanismo:<br>
        Etapa 1 (equilibrio rápido): 2 NO &#8652; N<sub>2</sub>O<sub>2</sub> &nbsp;&nbsp;|&nbsp;&nbsp; Etapa 2 (lenta): N<sub>2</sub>O<sub>2</sub> + O<sub>2</sub> &rarr; 2 NO<sub>2</sub><br>
        Obtenga la ecuación global, identifique el intermedio y deduzca la ley de velocidad sin que aparezcan intermedios.""",
        "solution": f"""Global: <b>2 NO + O<sub>2</sub> &rarr; 2 NO<sub>2</sub></b>. Intermedio: <b>N<sub>2</sub>O<sub>2</sub></b>.<br>
        Etapa lenta: v = k<sub>2</sub>[N<sub>2</sub>O<sub>2</sub>][O<sub>2</sub>]. Del equilibrio 1: K<sub>c</sub> = {frac("[N<sub>2</sub>O<sub>2</sub>]","[NO]<sup>2</sup>")} &rArr; [N<sub>2</sub>O<sub>2</sub>] = K<sub>c</sub>[NO]<sup>2</sup>.<br>
        Sustituyendo: v = k<sub>2</sub>K<sub>c</sub>[NO]<sup>2</sup>[O<sub>2</sub>] = <b>k<sub>obs</sub>[NO]<sup>2</sup>[O<sub>2</sub>]</b>."""
    },
    {
        "tag": "mec_molecularidad_3",
        "prompt": """Explique por qué las etapas elementales termoleculares (molecularidad 3) son muy poco frecuentes en la naturaleza y ponga un ejemplo de reacción unimolecular y otro de bimolecular.""",
        "solution": """Para una etapa termolecular deben chocar <b>tres moléculas simultáneamente</b> en el mismo punto, con energía &ge; E<sub>a</sub> y orientación adecuada, lo cual es estadísticamente muy improbable.<br>
        &bull; <b>Unimolecular:</b> N<sub>2</sub>O<sub>5</sub> &rarr; NO<sub>2</sub> + NO<sub>3</sub> (1 molécula se descompone).<br>
        &bull; <b>Bimolecular:</b> NO + O<sub>3</sub> &rarr; NO<sub>2</sub> + O<sub>2</sub> (chocan 2 moléculas)."""
    },

    # --- CASO 6: AMPLIACIÓN CEU — LEYES INTEGRADAS Y t1/2 SIN INTEGRALES (42-46) ---
    {
        "tag": "int_orden1_calculo",
        "prompt": """<i>(Ampliación CEU — sin integrales)</i> La descomposición de primer orden de cierto compuesto A &rarr; Productos tiene una vida media t<sub>1/2</sub> = 20,0 min a 25 &deg;C. Si la concentración inicial es [A]<sub>0</sub> = 0,60 M:<br>
        a) Calcule la constante de velocidad k en s<sup>&minus;1</sup>.<br>
        b) Calcule la concentración de A que queda al cabo de 50,0 min.""",
        "solution": f"""a) Para orden 1, t<sub>1/2</sub> = {frac("ln 2","k")} &rArr; k = {frac("ln 2","20,0 &middot; 60 s")} = {frac("0,6931","1200")} = <b>5,78 &middot; 10<sup>&minus;4</sup> s<sup>&minus;1</sup></b>.<br>
        b) Usando [A]<sub>t</sub> = [A]<sub>0</sub>&middot;e<sup>&minus;kt</sup> con t = 50,0 &middot; 60 = 3000 s:<br>
        [A] = 0,60 &middot; e<sup>&minus;5,776&middot;10<sup>&minus;4</sup> &middot; 3000</sup> = 0,60 &middot; e<sup>&minus;1,7329</sup> = <b>0,106 M</b>."""
    },
    {
        "tag": "int_orden1_mitades",
        "prompt": """<i>(Ampliación CEU — sin calculadora)</i> Una reacción de primer orden A &rarr; Productos tiene t<sub>1/2</sub> = 15 min.<br>
        a) ¿Cuánto tiempo tarda en descomponerse el 87,5 % de A?<br>
        b) ¿Cambiaría ese tiempo si duplicamos la concentración inicial [A]<sub>0</sub>? Razónelo.""",
        "solution": """a) Si se descompone el 87,5 %, queda el <b>12,5 %</b> = 1/8 = (1/2)<sup>3</sup>. Por mitades sucesivas (100 % &rarr; 50 % &rarr; 25 % &rarr; 12,5 %) pasan 3 vidas medias: t = 3 &middot; 15 = <b>45 min</b>.<br>
        b) <b>No cambiaría</b>, porque en las reacciones de primer orden t<sub>1/2</sub> = (ln 2)/k es independiente de [A]<sub>0</sub>."""
    },
    {
        "tag": "int_orden0",
        "prompt": """<i>(Ampliación CEU)</i> Una reacción de orden cero A &rarr; Productos parte de [A]<sub>0</sub> = 0,80 M con k = 2,5 &middot; 10<sup>&minus;3</sup> mol&middot;L<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>.<br>
        a) Calcule la vida media t<sub>1/2</sub>.<br>
        b) ¿Cuánto tiempo tardará en consumirse por completo el reactivo A?""",
        "solution": f"""Para orden 0: [A]<sub>t</sub> = [A]<sub>0</sub> &minus; kt.<br>
        a) Sustituyendo [A] = [A]<sub>0</sub>/2: t<sub>1/2</sub> = {frac("[A]<sub>0</sub>","2k")} = {frac("0,80","2 &middot; 2,5&middot;10<sup>&minus;3</sup>")} = <b>160 s</b>.<br>
        b) Cuando se consume por completo, [A]<sub>t</sub> = 0 &rArr; 0 = 0,80 &minus; 2,5&middot;10<sup>&minus;3</sup>&middot;t &rArr; t = {frac("0,80","2,5&middot;10<sup>&minus;3</sup>")} = <b>320 s</b>."""
    },
    {
        "tag": "int_orden2",
        "prompt": """<i>(Ampliación CEU)</i> Para una reacción de segundo orden 2 A &rarr; Productos, con [A]<sub>0</sub> = 0,50 M y k = 0,040 L&middot;mol<sup>&minus;1</sup>&middot;s<sup>&minus;1</sup>:<br>
        a) Calcule t<sub>1/2</sub> y la concentración de A a los 150 s.<br>
        b) ¿Qué le ocurriría a t<sub>1/2</sub> si la concentración inicial fuese 1,00 M?""",
        "solution": f"""Para orden 2: {frac("1","[A]<sub>t</sub>")} = {frac("1","[A]<sub>0</sub>")} + kt.<br>
        a) t<sub>1/2</sub> = {frac("1","k[A]<sub>0</sub>")} = {frac("1","0,040 &middot; 0,50")} = <b>50 s</b>. A t = 150 s: {frac("1","[A]")} = {frac("1","0,50")} + 0,040 &middot; 150 = 2 + 6 = 8 &rArr; [A] = <b>0,125 M</b>.<br>
        b) Como t<sub>1/2</sub> es inversamente proporcional a [A]<sub>0</sub>, al duplicar [A]<sub>0</sub> se reduce a la mitad: <b>25 s</b>."""
    },
    {
        "tag": "int_identificar_grafica",
        "prompt": f"""<i>(Ampliación CEU)</i> Al estudiar experimentalmente la cinética de A &rarr; Productos se representan [A], ln[A] y 1/[A] frente al tiempo, obteniéndose las gráficas adjuntas:{svg_integrated_plots()}
        a) ¿Cuál es el orden de la reacción y por qué?<br>
        b) Si la recta de la Gráfica II tiene pendiente &minus;0,020 s<sup>&minus;1</sup>, ¿cuál es el valor de k con sus unidades y cuánto vale t<sub>1/2</sub>?""",
        "solution": f"""a) Es de <b>primer orden (n = 1)</b>, porque la única representación lineal es ln[A] frente a t (Gráfica II, ecuación ln[A]<sub>t</sub> = ln[A]<sub>0</sub> &minus; kt).<br>
        b) Pendiente = &minus;k = &minus;0,020 s<sup>&minus;1</sup> &rArr; <b>k = 0,020 s<sup>&minus;1</sup></b>; &nbsp; t<sub>1/2</sub> = {frac("ln 2","0,020")} &approx; <b>34,7 s</b>."""
    },

    # --- CASO 7: TERMOQUÍMICA/EQUILIBRIO + V/F PAU MADRID (47-50) ---
    {
        "tag": "termo_vs_cinetica_agua",
        "prompt": """La síntesis del agua 2 H<sub>2</sub>(g) + O<sub>2</sub>(g) &rarr; 2 H<sub>2</sub>O(l) tiene &Delta;H&deg; = &minus;571,6 kJ y &Delta;G&deg; &lt; 0 a 25 &deg;C; sin embargo, una mezcla de ambos gases permanece intacta durante años en un recipiente cerrado.<br>
        a) Explique esta aparente paradoja entre Termodinámica y Cinética.<br>
        b) Indique dos formas experimentales de conseguir que la reacción ocurra con rapidez.""",
        "solution": """a) Que &Delta;G&deg; &lt; 0 indica que el proceso es <b>termodinámicamente espontáneo</b>, pero no dice nada de la velocidad. Para iniciar la reacción hay que romper enlaces covalentes muy fuertes (H&minus;H y O=O), lo que implica una <b>E<sub>a</sub> muy elevada</b> que casi ninguna molécula supera a 25 &deg;C (cinéticamente bloqueada).<br>
        b) (1) Aportar una <b>chispa o llama</b> inicial para superar E<sub>a</sub> (el calor liberado autopropaga el proceso); (2) añadir un <b>catalizador</b> (como Pt o Pd finamente dividido) que rebaje E<sub>a</sub>."""
    },
    {
        "tag": "vf_pau_pack1",
        "prompt": """Razone si las siguientes afirmaciones son verdaderas o falsas:<br>
        a) En una reacción a A + b B &rarr; Productos, los órdenes parciales coinciden siempre con a y b.<br>
        b) Si se añade un catalizador positivo a un sistema en equilibrio, aumenta el rendimiento de productos.<br>
        c) Las unidades de la constante cinética k son siempre s<sup>&minus;1</sup>.""",
        "solution": """a) <b>Falso:</b> los órdenes parciales se determinan experimentalmente y solo coinciden con los coeficientes estequiométricos si la reacción es elemental.<br>
        b) <b>Falso:</b> el catalizador reduce por igual E<sub>a,dir</sub> y E<sub>a,inv</sub>, acelerando ambos sentidos en la misma proporción. Disminuye el tiempo para llegar al equilibrio, pero K<sub>c</sub> y el rendimiento final no cambian.<br>
        c) <b>Falso:</b> sus unidades dependen del orden total n según mol<sup>1&minus;n</sup>&middot;L<sup>n&minus;1</sup>&middot;s<sup>&minus;1</sup>; solo son s<sup>&minus;1</sup> cuando n = 1."""
    },
    {
        "tag": "vf_pau_pack2",
        "prompt": """Indique si son verdaderas o falsas las siguientes afirmaciones, justificando brevemente:<br>
        a) Toda reacción exotérmica es rápida a temperatura ambiente.<br>
        b) Al duplicar la concentración de un reactivo, la velocidad siempre se duplica.<br>
        c) Al aumentar la concentración de los reactivos, aumenta el valor de k.""",
        "solution": """a) <b>Falso:</b> &Delta;H &lt; 0 es un criterio termodinámico; la rapidez depende de E<sub>a</sub> (criterio cinético). Si E<sub>a</sub> es muy alta, será lenta.<br>
        b) <b>Falso:</b> solo se duplica si el orden parcial respecto a ese reactivo es 1; si es 0 no cambia y si es 2 se cuadruplica.<br>
        c) <b>Falso:</b> aumentar la concentración aumenta v (si el orden &gt; 0), pero k solo depende de la temperatura y de los catalizadores."""
    },
    {
        "tag": "vf_equilibrio_k_Kc",
        "prompt": """Para una reacción reversible elemental A + B &#8652; C, cuya constante de equilibrio es K<sub>c</sub> = k<sub>d</sub> / k<sub>i</sub>:<br>
        a) Explique cinéticamente qué significa alcanzar el equilibrio químico.<br>
        b) Razone por qué cambiar la temperatura SÍ modifica K<sub>c</sub>, mientras que añadir un catalizador NO modifica K<sub>c</sub>.""",
        "solution": """a) El equilibrio dinámico se alcanza cuando la velocidad de la reacción directa iguala a la de la inversa (v<sub>d</sub> = v<sub>i</sub>), de modo que las concentraciones macroscópicas permanecen constantes.<br>
        b) Si cambia T, como E<sub>a,dir</sub> &ne; E<sub>a,inv</sub> (salvo que &Delta;H = 0), la ecuación de Arrhenius modifica k<sub>d</sub> y k<sub>i</sub> en <b>distinta proporción</b>, luego K<sub>c</sub> = k<sub>d</sub>/k<sub>i</sub> cambia. En cambio, un catalizador rebaja ambas E<sub>a</sub> en la misma cuantía, multiplicando k<sub>d</sub> y k<sub>i</sub> por el <b>mismo factor</b>, por lo que el cociente K<sub>c</sub> permanece idéntico."""
    },
]

assert len(exercises) == 50, f"Se esperaban 50 ejercicios y hay {len(exercises)}"
verify_all()

# Mezclar "como sacados de una bolsa" manteniendo reproducibilidad
rng = random.Random(20261205)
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
