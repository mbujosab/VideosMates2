from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Sistemas homogéneos por eliminación", "Homogeneous systems by elimination")

COLOR_TAU = ManimColor("#4FC3F7")   # transformaciones elementales y matrices elementales (lecciones 4 y 5): celeste


def t_su(l, i, j):
    r"""LaTeX de una transformación elemental de Tipo I, \OEsu{l}{i}{j}: suma l veces el vector i al vector j."""
    return rf"\OEsu{{{l}}}{{{i}}}{{{j}}}"


def t_Msu(l, i, j, M="A", par=""):
    r"""LaTeX de la matriz M con la transformación de Tipo I como subíndice a la derecha (sobre las columnas):
    \TESC{l}{i}{j}{\Mat{M}}. `par`: "" sin paréntesis; "pE" o "PE", toda la expresión entre paréntesis pequeños o
    grandes (el libro usa los grandes al seleccionar una columna y al multiplicar)."""
    return rf"\TESC{par}{{{l}}}{{{i}}}{{{j}}}{{\Mat{{{M}}}}}"


def k_tau(k0, nl=1):
    """Colores de los glifos de una transformación de Tipo I cuyo glifo tau es el k0 (tau [ ( l ) i + j ]: 8 + nl
    glifos, con nl glifos para el número): todo celeste y el número amarillo."""
    k = {k0 + d: COLOR_TAU for d in range(8 + nl)}
    k.update({k0 + 3 + d: COLOR_ESCALAR for d in range(nl)})
    return k


def partes_tau(m, k0=0, nl=1):
    """Las piezas de una transformación de Tipo I dentro de la fórmula m (su glifo tau es el k0)."""
    g = m[0]
    return {"tau": g[k0], "corchetes": VGroup(g[k0 + 1], g[k0 + 7 + nl]),
            "escalar": VGroup(*g[k0 + 2:k0 + 4 + nl]),   # el número, con sus paréntesis
            "i": g[k0 + 4 + nl], "mas": g[k0 + 5 + nl], "j": g[k0 + 6 + nl]}


def tau_su(l, i, j, font_size=44, nl=1):
    """La transformación de Tipo I sola (tau con sus detalles debajo), con sus colores."""
    m = MathTex(t_su(l, i, j), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 8 + nl, (m.tex_string, len(m[0]))
    for k, c in k_tau(0, nl).items():
        m[0][k].set_color(c)
    return m


def subindice(m, op, k0=0, dx=0.06):
    """Coloca la transformación op (una MathTex cuyo glifo tau es el k0) como subíndice a la derecha de la matriz
    numérica m, que ya debe estar en su sitio: tau a la altura del pie del corchete, los detalles debajo."""
    op.shift([m.get_right()[0] + dx - op.get_left()[0], m.get_bottom()[1] + 0.02 - op[0][k0].get_y(), 0])
    return op


def identidad(n):
    """Las columnas de la matriz identidad de orden n."""
    return [[1 if f == c else 0 for f in range(n)] for c in range(n)]


def suma_columna(cols, l, i, j):
    """Transformación elemental de Tipo I sobre una matriz dada por sus columnas: suma l veces la columna i a la
    columna j (índices desde 1, como en el libro; j distinto de i). Devuelve las columnas nuevas."""
    assert i != j, "en una transformación de Tipo I los dos índices son distintos"
    nuevas = [list(c) for c in cols]
    nuevas[j-1] = [l*a + b for a, b in zip(cols[i-1], cols[j-1])]
    return nuevas

def t_pr(a, i):
    r"""LaTeX de una transformación elemental de Tipo II, \OEpr{a}{i}: multiplica por a el vector i (a distinto de 0)."""
    return rf"\OEpr{{{a}}}{{{i}}}"


def t_Mpr(a, i, M="A", par=""):
    r"""LaTeX de la matriz M con la transformación de Tipo II como subíndice a la derecha (sobre las columnas):
    \TEPC{a}{i}{\Mat{M}}. `par`: "" sin paréntesis; "pE" o "PE", toda la expresión entre paréntesis pequeños o grandes."""
    return rf"\TEPC{par}{{{a}}}{{{i}}}{{\Mat{{{M}}}}}"


def k_tau2(k0, nl=1):
    """Colores de los glifos de una transformación de Tipo II cuyo glifo tau es el k0 (tau [ ( a ) i ]: 6 + nl glifos,
    con nl glifos para el número): todo celeste y el número amarillo."""
    k = {k0 + d: COLOR_TAU for d in range(6 + nl)}
    k.update({k0 + 3 + d: COLOR_ESCALAR for d in range(nl)})
    return k


def partes_tau2(m, k0=0, nl=1):
    """Las piezas de una transformación de Tipo II dentro de la fórmula m (su glifo tau es el k0)."""
    g = m[0]
    return {"tau": g[k0], "corchetes": VGroup(g[k0 + 1], g[k0 + 5 + nl]),
            "escalar": VGroup(*g[k0 + 2:k0 + 4 + nl]),   # el número, con sus paréntesis
            "i": g[k0 + 4 + nl]}


def tau_pr(a, i, font_size=44, nl=1):
    """La transformación de Tipo II sola (tau con sus detalles debajo), con sus colores."""
    m = MathTex(t_pr(a, i), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 6 + nl, (m.tex_string, len(m[0]))
    for k, c in k_tau2(0, nl).items():
        m[0][k].set_color(c)
    return m


def multiplica_columna(cols, a, i):
    """Transformación elemental de Tipo II sobre una matriz dada por sus columnas: multiplica por a la columna i
    (índice desde 1, como en el libro; a distinto de cero). Devuelve las columnas nuevas."""
    assert a != 0, "en una transformación de Tipo II el número es distinto de cero"
    nuevas = [list(c) for c in cols]
    nuevas[i-1] = [a*x for x in cols[i-1]]
    return nuevas


# la regla para cualquier transformación elemental (tau sin detalles): A_tau = A (I_tau)
T_G = r"\TEC{\Mat{A}}=\Mat{A}\TECpE{\Mat{I}}"
K_G = {0: COLOR_B, 1: COLOR_TAU, 3: COLOR_B, 5: COLOR_TAU, 6: COLOR_TAU}


def regla_general(font_size=52):
    """A_tau = A (I_tau), con tau sin detalles: 8 glifos; el lado izquierdo, 0-1; el igual, 2."""
    m = MathTex(T_G, tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 8, (m.tex_string, len(m[0]))
    for k, c in K_G.items():
        m[0][k].set_color(c)
    return m

def elem_su(l, i, j, font_size=56, nl=1):
    """La matriz elemental de Tipo I con su letra, I con la transformación como subíndice: I 0, tau 1 y los detalles
    hasta el 8 + nl. Todo celeste y el número amarillo."""
    m = MathTex(t_Msu(l, i, j, "I"), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 9 + nl, (m.tex_string, len(m[0]))
    m[0][0].set_color(COLOR_TAU)
    for k, c in k_tau(1, nl).items():
        m[0][k].set_color(c)
    return m


def elem_pr(a, i, font_size=56, nl=1):
    """La matriz elemental de Tipo II con su letra: I 0, tau 1 y los detalles hasta el 6 + nl."""
    m = MathTex(t_Mpr(a, i, "I"), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 7 + nl, (m.tex_string, len(m[0]))
    m[0][0].set_color(COLOR_TAU)
    for k, c in k_tau2(1, nl).items():
        m[0][k].set_color(c)
    return m

def k_sec(k0):
    r"""Colores de los siete glifos de la secuencia \OEg[1]\cdots\OEg[k] cuyo primer glifo es el k0: celestes."""
    return {k0 + d: COLOR_TAU for d in range(7)}


def flecha_tau(op_tex, colores, n_op, font_size=60):
    """Un paso del esquema: una flecha con la transformación encima. Los n_op primeros glifos son la transformación
    (atributo `op`); el último, la punta de la flecha (atributo `punta`)."""
    m = MathTex(r"\xrightarrow{" + op_tex + "}", tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) >= n_op + 2, (m.tex_string, len(m[0]))
    for k, c in colores.items():
        m[0][k].set_color(c)
    m.op, m.punta = VGroup(*m[0][:n_op]), m[0][-1]
    return m


def flecha_pr(a, i, font_size=60, nl=1):
    """El paso de una transformación de Tipo II."""
    return flecha_tau(t_pr(a, i), k_tau2(0, nl), 6 + nl, font_size)


def flecha_su(l, i, j, font_size=60, nl=1):
    """El paso de una transformación de Tipo I."""
    return flecha_tau(t_su(l, i, j), k_tau(0, nl), 8 + nl, font_size)


def det_pr(a, i, nl=1):
    """Detalles de una transformación de Tipo II, como los escribe el libro en una flecha que agrupa varios pasos, y
    su número de glifos."""
    return rf"\left[\left({a}\right)\mathbf{{{i}}}\right]", 5 + nl


def det_su(l, i, j, nl=1):
    """Detalles de una transformación de Tipo I, y su número de glifos."""
    return rf"\left[\left({l}\right)\mathbf{{{i}}}+\mathbf{{{j}}}\right]", 7 + nl


def flecha_apilada(detalles, font_size=52):
    """La flecha que agrupa varios pasos (libro, Sección 4.1): bajo la letra tau, los detalles de cada transformación,
    apilados en el orden en que se aplican. `detalles`: lista de pares (LaTeX, número de glifos), de det_pr y det_su.
    Atributos: `tau`, `bloques` (los glifos de cada transformación), `asta` (la flecha entera) y `punta`."""
    cuerpo = r"\\".join(t for t, _ in detalles)
    m = MathTex(r"\xrightarrow{\underset{\begin{subarray}{c}" + cuerpo + r"\end{subarray}}{\OEg}}",
                tex_template=myTemplate, font_size=font_size)
    n_op = 1 + sum(n for _, n in detalles)
    assert len(m[0]) >= n_op + 2, (m.tex_string, len(m[0]))
    m[0][:n_op].set_color(COLOR_TAU)
    m.tau, m.bloques, k = m[0][0], [], 1
    for _, n in detalles:
        m.bloques.append(VGroup(*m[0][k:k + n]))
        m[0][k + 2].set_color(COLOR_ESCALAR)   # el número: tras el corchete y el paréntesis (un glifo)
        k += n
    m.asta, m.punta = VGroup(*m[0][n_op:]), m[0][-1]
    return m


def esquema(piezas, y, buff=0.3, x=0):
    """Coloca en fila, centradas en x, las piezas de un esquema: matrices (su centro, a la altura y) y flechas de
    flecha_tau o flecha_apilada (su punta, a la altura y)."""
    for k, pz in enumerate(piezas):
        if k:
            pz.next_to(piezas[k-1], RIGHT, buff=buff)
        ref = getattr(pz, "punta", pz)
        pz.shift([0, y - ref.get_y(), 0])
    VGroup(*piezas).set_x(x)
    return piezas


def subindices(m, ops, buff=0.1):
    """Coloca las transformaciones ops (MathTex con la tau en el glifo 0) una tras otra como subíndice a la derecha de
    la matriz numérica m, que ya debe estar en su sitio: a la izquierda, la que se aplica primero."""
    subindice(m, ops[0])
    for a, b in zip(ops, ops[1:]):
        b.next_to(a, RIGHT, buff=buff)
        b.shift([0, a[0][0].get_y() - b[0][0].get_y(), 0])
    return ops


# la regla de las secuencias: A con la secuencia = A por la identidad transformada con la secuencia
T_R = r"\SITEC{1}{k}{\Mat{A}}=\Mat{A}\SITECpE{1}{k}{\Mat{I}}"


def regla_secuencia(font_size=52):
    """20 glifos: A 0, la secuencia 1-7, = 8, A 9, ( 10, I 11, la secuencia 12-18, ) 19."""
    m = MathTex(T_R, tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 20, (m.tex_string, len(m[0]))
    for k, c in {0: COLOR_B, **k_sec(1), 9: COLOR_B, 11: COLOR_TAU, **k_sec(12)}.items():
        m[0][k].set_color(c)
    return m

def t_in(i, j):
    r"""LaTeX de un intercambio, \OEin{i}{j}: intercambia los vectores i y j."""
    return rf"\OEin{{{i}}}{{{j}}}"


def t_Min(i, j, M="A", par=""):
    r"""LaTeX de la matriz M con el intercambio como subíndice a la derecha (sobre las columnas):
    \TEIC{i}{j}{\Mat{M}}. `par`: "" sin paréntesis; "pE" o "PE", toda la expresión entre paréntesis pequeños o grandes."""
    return rf"\TEIC{par}{{{i}}}{{{j}}}{{\Mat{{{M}}}}}"


def k_tau3(k0):
    """Colores de los glifos de un intercambio cuyo glifo tau es el k0 (tau [ i <=> j ]: 6 glifos): todo celeste."""
    return {k0 + d: COLOR_TAU for d in range(6)}


def partes_tau3(m, k0=0):
    """Las piezas de un intercambio dentro de la fórmula m (su glifo tau es el k0)."""
    g = m[0]
    return {"tau": g[k0], "corchetes": VGroup(g[k0 + 1], g[k0 + 5]), "i": g[k0 + 2], "flechas": g[k0 + 3], "j": g[k0 + 4]}


def tau_in(i, j, font_size=44):
    """El intercambio solo (tau con sus detalles debajo), con sus colores."""
    m = MathTex(t_in(i, j), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 6, (m.tex_string, len(m[0]))
    return m.set_color(COLOR_TAU)


def elem_in(i, j, font_size=56):
    """La matriz de intercambio con su letra, I con el intercambio como subíndice: I 0, tau 1 y los detalles hasta el 6."""
    m = MathTex(t_Min(i, j, "I"), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 7, (m.tex_string, len(m[0]))
    return m.set_color(COLOR_TAU)


def elem_per(font_size=56):
    r"""La matriz de permutación con su letra, \MP: I 0, tau 1, [ 2, la letra de la permutación 3, ] 4."""
    m = MathTex(r"\MP", tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 5, (m.tex_string, len(m[0]))
    return m.set_color(COLOR_TAU)


def intercambia(cols, i, j):
    """Intercambio de las columnas i y j de una matriz dada por sus columnas (índices desde 1, como en el libro).
    Devuelve las columnas nuevas."""
    nuevas = [list(c) for c in cols]
    nuevas[i-1], nuevas[j-1] = list(cols[j-1]), list(cols[i-1])
    return nuevas


def pasos_intercambio(i, j):
    """Las cuatro transformaciones elementales que intercambian los vectores i y j (ejercicio del libro): tres de
    Tipo I (número, índice que se multiplica, índice que cambia) y una de Tipo II (número, índice)."""
    return [(1, i, j), (-1, j, i), (1, i, j), (-1, i)]


def aplica(cols, paso):
    """Aplica una transformación elemental (una tupla de pasos_intercambio) a una matriz dada por sus columnas."""
    return suma_columna(cols, *paso) if len(paso) == 3 else multiplica_columna(cols, *paso)


def tau_paso(paso, font_size=40):
    """La transformación elemental de una tupla de pasos_intercambio, escrita y coloreada."""
    nl = len(str(paso[0]))
    return tau_su(*paso, font_size=font_size, nl=nl) if len(paso) == 3 else tau_pr(*paso, font_size=font_size, nl=nl)

from fractions import Fraction

COLOR_MA = COLOR_B                      # la matriz K (y su inversa), naranja (colores de la tanda de las lecciones 3 a 5)
COLOR_PIVOTE = ManimColor("#57E05A")    # los pivotes: verde vivo (L04-V06)
COLOR_NO = RED_C                        # lo que impide la inversa: una columna nula


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda."""
    return [por(A_cols, b) for b in B_cols]


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def texto(t, font_size=36, color=GRAY_A):
    return Tex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def colorea(m, colores, n):
    """Colores de los glifos de una fórmula; n es el número de glifos que debe tener (contados con una lista numerada)."""
    assert len(m[0]) == n, (m.tex_string, len(m[0]), n)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m


def marco(mob, color=COLOR_ESCALAR, buff=0.12):
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08, stroke_width=3)


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def senala(escena, mobs, color=COLOR_ESCALAR, factor=1.35, run_time=0.25):
    """Indicación habitual de algo blanco que la voz nombra: crece y pasa a amarillo. Se deshace con
    suelta(escena, mobs, antes)."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.scale(factor).set_color(color) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def franja_fila(m, i, color=COLOR_ESCALAR):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m (L02-V09)."""
    fila_i = m.get_rows()[i]
    return Rectangle(width=m.width, height=fila_i.height + 0.22, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), fila_i.get_y(), 0])


def franja_derecha(m, i, j, color=COLOR_PIVOTE):
    """Franja translúcida sobre las componentes que hay a la derecha de la componente (i, j) (desde 0) de la matriz m,
    en su misma fila, hasta el corchete: las que la eliminación anula cuando (i, j) es un pivote."""
    cols, filas = m.get_columns(), m.get_rows()
    assert j < len(cols) - 1, "a la derecha de la última columna no hay componentes"
    paso = cols[1].get_x() - cols[0].get_x()
    x0, x1 = cols[j].get_x() + paso/2, cols[-1].get_x() + paso/2
    alto = 0.8*abs(filas[0].get_y() - filas[1].get_y())
    return Rectangle(width=x1 - x0, height=alto, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([(x0 + x1)/2, filas[i].get_y(), 0])


def franja_izquierda(m, i, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre las componentes que hay a la izquierda de la componente (i, j) (desde 0) de la matriz
    m, en su misma fila, desde el corchete: las que se anulan con el pivote (i, j) para llegar a la identidad."""
    cols, filas = m.get_columns(), m.get_rows()
    assert j > 0, "a la izquierda de la primera columna no hay componentes"
    paso = cols[1].get_x() - cols[0].get_x()
    x0, x1 = cols[0].get_x() - paso/2, cols[j].get_x() - paso/2
    alto = 0.8*abs(filas[0].get_y() - filas[1].get_y())
    return Rectangle(width=x1 - x0, height=alto, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([(x0 + x1)/2, filas[i].get_y(), 0])


def rotulo(es, en, font_size=34, color=GRAY_A):
    return Tex(tr(es, en), tex_template=myTemplate, font_size=font_size).set_color(color)


def rotulo2(es, en, font_size=34, color=GRAY_A, buff=0.14):
    """Un rótulo en dos líneas centradas (cada idioma, un par de líneas): Tex parte por su cuenta una línea larga y
    deja la segunda a la izquierda."""
    return VGroup(*[rotulo(a, b, font_size, color) for a, b in zip(es, en)]).arrange(DOWN, buff=buff)


def pivotes(cols):
    """Los pivotes de una matriz dada por sus columnas: pares (fila, columna), desde 0, de la primera componente no
    nula de cada columna no nula."""
    return [(next(i for i, x in enumerate(c) if x != 0), j) for j, c in enumerate(cols) if any(c)]


def es_preescalonada(cols):
    """Las componentes a la derecha de cada pivote son nulas."""
    return all(cols[k][i] == 0 for i, j in pivotes(cols) for k in range(j + 1, len(cols)))


def comp(m, i, j):
    """La componente de la fila i y la columna j (desde 0) de una matriz numérica."""
    return m.get_rows()[i][j]


def pinta_pivotes(m, cols):
    for i, j in pivotes(cols):
        comp(m, i, j).set_color(COLOR_PIVOTE)
    return m


def nombra_pivote(escena, e, factor=1.4, run_time=0.3):
    """El pivote pasa a verde (y se queda así) y crece un instante, cuando la voz lo nombra."""
    escena.play(e.animate.set_color(COLOR_PIVOTE).scale(factor), run_time=run_time)
    escena.play(e.animate.scale(1/factor), run_time=run_time)


def esq_matriz(filas, escala=0.85, h_buff=0.9, v_buff=0.7):
    """El esquema de una matriz cualquiera: sus componentes son fórmulas (asteriscos, ceros, un cuadrado)."""
    m = Matrix(filas, left_bracket="[", right_bracket="]", h_buff=h_buff, v_buff=v_buff,
               element_to_mobject_config={"tex_template": myTemplate})
    return m.scale(escala)


def transforma(cols, pasos):
    """Aplica a una matriz dada por sus columnas una lista de transformaciones (índices desde 1, como en el libro):
    ("in", i, j), intercambio de las columnas i y j; (l, i, j), Tipo I: suma l veces la columna i a la j; (a, i),
    Tipo II: multiplica por a la columna i."""
    for p in pasos:
        if p[0] == "in":
            cols = intercambia(cols, p[1], p[2])
        elif len(p) == 3:
            cols = suma_columna(cols, *p)
        else:
            cols = multiplica_columna(cols, *p)
    return cols


def q_tex(q):
    """LaTeX de un número racional: el entero, o la fracción con el signo delante."""
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return ("-" if q < 0 else "") + rf"\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def matriz_q(columnas, escala=0.7, h_buff=1.25, v_buff=1.2):
    """Una matriz numérica con fracciones, dada por sus columnas (sus componentes son fórmulas)."""
    return esq_matriz([[q_tex(x) for x in fila] for fila in zip(*columnas)], escala, h_buff, v_buff)


def flecha_sec(font_size=52):
    """La flecha de un esquema con la secuencia tau_1 ... tau_k encima (12 glifos: la secuencia, 0 a 6)."""
    return flecha_tau(r"\OEg[1]\cdots\OEg[k]", k_sec(0), 7, font_size)


def entero(escena, m):
    """Tras nacer glifo a glifo, la fórmula m (una MathTex) vuelve a estar en la escena como un solo objeto."""
    escena.remove(*m[0]); escena.add(m)


def nace_eq(escena, mo, md, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=1.0, arco=0):
    """Una igualdad entera (MathTex md) nace de otra (mo), glifo a glifo; índices de glifos de mo y md. Lo que no
    cambia (fijos) baja atenuado y sin el igual, que iría en `aparecen` (solo, se leería como una igualdad falsa); en
    la marca viaja lo que el paso mueve (moviles), surge lo nuevo y lo atenuado se enciende. Si dos glifos de origen
    van al mismo destino, el segundo viaja como copia y se retira. Comprueba que cada glifo del destino tiene origen o
    aparece."""
    go, gd = mo[0], md[0]
    cubiertos = sorted({j for _, j in fijos} | {j for _, j in moviles} | set(aparecen))
    assert cubiertos == list(range(len(gd))), (cubiertos, len(gd))
    for _, j in fijos:
        gd[j].set_opacity(0.3)
    if fijos or extra:
        escena.play(*extra, *[TransformFromCopy(go[i], gd[j]) for i, j in fijos], run_time=t_fijos)
    if marca is not None:
        escena.wait_until_bookmark(marca)
    vistos, sobran, anims = {j for _, j in fijos}, [], []
    for i, j in moviles:
        if j in vistos:
            viajero = go[i].copy(); sobran.append(viajero)
            anims.append(Transform(viajero, gd[j].copy(), path_arc=arco))
        else:
            vistos.add(j); anims.append(TransformFromCopy(go[i], gd[j], path_arc=arco))
    escena.play(*anims, *[gd[j].animate.set_opacity(1) for _, j in fijos], *[FadeIn(gd[j]) for j in aparecen], run_time=t_moviles)
    escena.remove(*sobran)
    entero(escena, md)

# ---- propio de L05-V07 ----
COLOR_MB = PURPLE_A      # la matriz B: morado (colores de la tanda de las lecciones 3 a 5)
COLOR_X = COLOR_A        # el vector que queda debajo de la columna nula: azul


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles (L02-V05; copia de L05-V08)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def q_tfrac(q):
    r"""Como q_tex, con la fracción pequeña (\tfrac), para que quepa en una fila de una matriz apilada."""
    return q_tex(q).replace(r"\frac", r"\tfrac")


def matriz_t(columnas, escala=0.7, h_buff=1.15, v_buff=0.9):
    r"""Una matriz numérica dada por sus columnas, con las fracciones pequeñas (\tfrac) y las medidas de las matrices
    apiladas de este vídeo: la matriz suelta que después se apila (se_apila)."""
    return esq_matriz([[q_tfrac(x) for x in fila] for fila in zip(*columnas)], escala, h_buff, v_buff)


def apilada(arriba, abajo, escala=0.7, h_buff=1.15, v_buff=0.9, alto=None):
    """La matriz apilada numérica: la matriz `arriba` sobre la matriz `abajo` (las dos dadas por sus columnas, con el
    mismo número de columnas; admiten fracciones, que se escriben pequeñas), con una raya entre las dos partes, como en
    el libro. Atributos: `raya` (es parte de la matriz) y `na` (filas de la parte superior). Las columnas son las
    largas. Las componentes se apoyan por abajo en su fila (como en IntegerMatrix), así que la raya va a media altura
    entre el pie de la última fila de arriba y la cabeza de la primera de abajo; `alto` es la altura de esa cabeza
    (por defecto, la de una cifra; con fracciones en alguna matriz de la misma fila, la de la fracción en todas)."""
    assert len(arriba) == len(abajo), "las dos matrices deben tener el mismo número de columnas"
    cols = [list(a) + list(b) for a, b in zip(arriba, abajo)]
    m = matriz_t(cols, escala, h_buff, v_buff)
    m.na = len(arriba[0])
    filas, (ci, cd) = m.get_rows(), m.get_brackets()
    alto = alto if alto is not None else min(e.height for e in m.get_entries())
    y = (filas[m.na - 1][0].get_bottom()[1] + filas[m.na][0].get_bottom()[1] + alto)/2
    m.raya = Line([ci.get_left()[0] + 0.04, y, 0], [cd.get_right()[0] - 0.04, y, 0], stroke_width=2.5, color=GRAY_B)
    m.add(m.raya)
    return m


def parte(m, j, arriba=True):
    """Las componentes de la columna j (desde 0) de la matriz apilada m que están en su parte superior (o inferior)."""
    col = m.get_columns()[j]
    return VGroup(*(col[:m.na] if arriba else col[m.na:]))


def entradas_parte(m, arriba=True):
    """Todas las componentes de la parte superior (o inferior) de la matriz apilada m, por filas."""
    filas = m.get_rows()
    return VGroup(*[e for f in (filas[:m.na] if arriba else filas[m.na:]) for e in f])


def y_parte(m, arriba=True):
    """La altura del centro de la parte superior (o inferior) de la matriz apilada m."""
    ci = m.get_brackets()[0]
    return ((ci.get_top()[1] if arriba else ci.get_bottom()[1]) + m.raya.get_y())/2


def franja_parte(m, j=None, arriba=True, color=COLOR_ESCALAR):
    """Franja translúcida sobre la parte superior (o inferior) de la columna j (desde 0) de la matriz apilada m; con
    j=None, sobre toda esa parte."""
    ci, cd = m.get_brackets()
    y0, y1 = sorted([m.raya.get_y(), ci.get_top()[1] if arriba else ci.get_bottom()[1]])
    if j is None:
        x, ancho = (ci.get_x() + cd.get_x())/2, cd.get_x() - ci.get_x()
    else:
        col = m.get_columns()[j]
        x, ancho = col.get_x(), col.width + 0.3
    return Rectangle(width=ancho, height=y1 - y0 - 0.08, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([x, (y0 + y1)/2, 0])


def etiqueta_parte(m, mob, arriba=True, lado=LEFT, buff=0.25):
    """Coloca la fórmula mob a un lado de la matriz apilada m, a la altura del centro de una de sus partes."""
    mob.next_to(m, lado, buff=buff)
    return mob.set_y(y_parte(m, arriba))


def apila_tex(a, b):
    r"""LaTeX de una matriz apilada con letras, como en el libro: a sobre b, con una raya (\hline) entre las dos."""
    return r"\begin{bmatrix}" + a + r"\\\hline " + b + r"\end{bmatrix}"


def se_apila(escena, suelta_, m, run_time=1.1):
    """La matriz suelta_ (hecha con matriz_t y las medidas de m) pasa a ser la parte superior de la matriz apilada m,
    y aparecen la raya y la parte inferior. Al acabar, m está en la escena como un solo objeto."""
    escena.play(ReplacementTransform(suelta_.get_entries(), entradas_parte(m, True)),
                ReplacementTransform(suelta_.get_brackets(), m.get_brackets()),
                FadeIn(m.raya), FadeIn(entradas_parte(m, False)), run_time=run_time)
    escena.remove(suelta_); escena.add(m)


def paso_columnas(escena, origen, flecha, pasos, marcas, antes=()):
    """Las transformaciones de Tipo I de una flecha de detalles apilados aparecen una a una, cada una en su marca, con
    una franja amarilla en la columna que se suma y otra celeste en la que cambia (sobre la matriz `origen`). Devuelve
    las franjas que quedan en pantalla."""
    fr = list(antes)
    for k, (marca, (l, i, j)) in enumerate(zip(marcas, pasos)):
        escena.wait_until_bookmark(marca)
        nuevas = [franja_columna(origen, i - 1, COLOR_ESCALAR), franja_columna(origen, j - 1, COLOR_TAU)]
        escena.play(*[FadeOut(f) for f in fr], *[FadeIn(f) for f in nuevas],
                    *([FadeIn(flecha.asta), FadeIn(flecha.tau)] if k == 0 else []), FadeIn(flecha.bloques[k]), run_time=0.5)
        fr = nuevas
    return fr

# --- Colores de la lección 7 (los del plan) ---
VERDE_VIVO = ManimColor("#57E05A")
COLOR_CONJ = ManimColor("#F48FB1")      # conjuntos: rosa claro (lección 6)
COLOR_MA   = COLOR_B                    # matriz de coeficientes: naranja
COLOR_X    = COLOR_A                    # incógnitas, vector de incógnitas y soluciones: azul
COLOR_LD   = VERDE_VIVO                 # vector del lado derecho: verde vivo

# --- El ejemplo: la matriz de coeficientes del libro (Sección 7.1) con otro lado derecho (decisión 3) ---
VARS    = ["x", "y", "z"]
A_FILAS = [[1, 1, -2], [1, -2, 1], [-2, 1, 1]]
B_LD    = [1, -2, 1]
A_COLS  = [list(c) for c in zip(*A_FILAS)]
SOL1, SOL2 = [1, 2, 1], [0, 1, 0]       # dos soluciones
ECS = [([(a, v) for a, v in zip(f, VARS)], b) for f, b in zip(A_FILAS, B_LD)]
REORDEN = [(1, [0, 2, 1]), (0, [1, 0, 2]), (2, [2, 1, 0])]     # (ecuación de origen, orden de sus sumandos)
ECS2 = [([ECS[i][0][j] for j in js], ECS[i][1]) for i, js in REORDEN]


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


assert por(A_COLS, SOL1) == B_LD and por(A_COLS, SOL2) == B_LD and A_COLS[1] == B_LD


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def vector_col(valores, color=WHITE, escala=0.8, v_buff=0.62):
    """Un vector numérico en columna, entre paréntesis (L02-V06)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def vector_inc(letras=VARS, escala=0.8, v_buff=0.62):
    """El vector de incógnitas, en columna y en azul."""
    v = Matrix([[x] for x in letras], v_buff=v_buff, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(COLOR_X)
    return v.scale(escala)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def colorea(m, colores, n):
    """Colores de los glifos de una fórmula; n es el número de glifos que debe tener (contados con una lista numerada).
    Una clave puede ser un índice o una pareja (desde, hasta) para varios glifos seguidos."""
    assert len(m[0]) == n, (m.tex_string, len(m[0]), n)
    for k, c in colores.items():
        if isinstance(k, tuple):
            m[0][k[0]:k[1]].set_color(c)
        else:
            m[0][k].set_color(c)
    return m


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def resalta(escena, mobs, factor=1.3, run_time=0.25):
    """La indicación habitual para lo que es blanco o gris: crece y se pone en amarillo. Se deshace con suelta."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.scale(factor).set_color(COLOR_ESCALAR) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    if mobs:
        escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def nombra(escena, pasos, factor=1.25):
    """Indicación sostenida de varias cosas dentro de una locución: pasos = [(marca, [objetos]), ...]. En cada marca
    crecen (con su color) los objetos de ese paso y vuelven a su tamaño los del anterior. Devuelve (objetos, copias)
    del último paso, para soltarlo al acabar la frase: suelta(escena, *ultimo)."""
    mobs, antes = [], []
    for marca, nuevos in pasos:
        escena.wait_until_bookmark(marca)
        vuelven = [Transform(x, a) for x, a in zip(mobs, antes)]
        mobs = list(nuevos); antes = [x.copy() for x in mobs]
        escena.play(*vuelven, *[x.animate.scale(factor) for x in mobs], run_time=0.25)
    return mobs, antes


def franja(mob, color=COLOR_ESCALAR, buff=0.12):
    """Franja translúcida sobre un objeto cualquiera (una ecuación, un vector, una columna de incógnitas)."""
    return Rectangle(width=mob.width + 2*buff, height=mob.height + 2*buff, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to(mob)


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def franja_fila(m, i, color=COLOR_ESCALAR):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m (L02-V09)."""
    f = m.get_rows()[i]
    b = m.get_brackets()
    return Rectangle(width=b[1].get_x() - b[0].get_x(), height=f.height + 0.2, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), f.get_y(), 0])


# --- Sistemas de ecuaciones escritos a partir de sus coeficientes ---
def _termino(j, a):
    """El signo (u operador) y las cifras del término j, de coeficiente a."""
    assert a != 0
    signo = ("-" if a < 0 else "") if j == 0 else ("-" if a < 0 else "+")
    return signo, ("" if abs(a) == 1 else str(abs(a)))


def _lado(terminos):
    """Las celdas del lado izquierdo de una ecuación y, por término, (glifos del signo, glifos de las cifras)."""
    celdas, info = [], []
    for j, (a, v) in enumerate(terminos):
        s, d = _termino(j, a)
        celdas += [s + d + v] if j == 0 else [s, d + v]
        info.append((len(s), len(d)))
    return celdas, info


def _izq(m, g, k, info):
    """Reparte los glifos de un lado izquierdo, que empieza en el glifo k; devuelve el índice siguiente."""
    k0, sig, dig, var = k, [], [], []
    for s, d in info:
        sig.append(g[k:k+s]); k += s
        dig.append(g[k:k+d]); k += d
        var.append(g[k]); k += 1
    m.sig.append(sig); m.dig.append(dig); m.var.append(var); m.izq.append(g[k0:k])
    return k


def sistema(ecs, llave=True, vector=False, font_size=48):
    """Un sistema de ecuaciones (o una ecuación suelta, con llave=False) en una sola MathTex, con las incógnitas en
    columnas. ecs = [(términos, lado derecho), ...] y términos = [(coeficiente, variable), ...]. Con vector=True, el
    vector de los lados izquierdos igualado al vector de los lados derechos. Reparte los glifos en .llave, .sig,
    .dig, .var, .izq, .ig, .ld (y .par, los cuatro paréntesis, si vector)."""
    lados = [_lado(t) for t, _ in ecs]
    n, bs = len(ecs[0][0]), [str(b) for _, b in ecs]
    cols = "rc"*(n - 1) + "r"
    if vector:
        cuerpo = (r"\left(\begin{array}{" + cols + "}" + r"\\ ".join("&".join(c) for c, _ in lados)
                  + r"\end{array}\right)=\left(\begin{array}{r}" + r"\\ ".join(bs) + r"\end{array}\right)")
    else:
        filas = r"\\ ".join("&".join(c + ["=", b]) for (c, _), b in zip(lados, bs))
        cuerpo = (r"\left\{" if llave else "") + r"\begin{array}{" + cols + "cr}" + filas + r"\end{array}" + (r"\right." if llave else "")
    m = MathTex(r"{\arraycolsep=2pt " + cuerpo + "}", tex_template=myTemplate, font_size=font_size)
    g = m[0]
    contenido = sum(s + d + 1 for _, info in lados for s, d in info) + sum(len(b) for b in bs) + (1 if vector else len(ecs))
    resto = len(g) - contenido              # glifos de la llave o de los cuatro paréntesis
    m.coefs = [[a for a, _ in t] for t, _ in ecs]
    m.sig, m.dig, m.var, m.izq, m.ld = [], [], [], [], []
    if vector:
        d = resto // 4
        assert d >= 1 and resto == 4*d, (len(g), contenido)
        m.par, k = [g[0:d]], d
        for _, info in lados:
            k = _izq(m, g, k, info)
        m.par.append(g[k:k+d]); k += d
        m.ig = g[k]; k += 1
        m.par.append(g[k:k+d]); k += d
        for b in bs:
            m.ld.append(g[k:k+len(b)]); k += len(b)
        m.par.append(g[k:k+d]); k += d
    else:
        assert (resto >= 1) if llave else (resto == 0), (len(g), contenido)
        m.llave, m.ig, k = g[0:resto], [], resto
        for (_, info), b in zip(lados, bs):
            k = _izq(m, g, k, info)
            m.ig.append(g[k]); k += 1
            m.ld.append(g[k:k+len(b)]); k += len(b)
    assert k == len(g)
    for vs in m.var:
        for v in vs:
            v.set_color(COLOR_X)
    return m


def coef(S, i, j):
    """Los glifos del coeficiente del término j de la ecuación i: su signo menos, si lo tiene, y sus cifras
    (ninguno si el coeficiente es 1)."""
    return VGroup(*(S.sig[i][j] if S.coefs[i][j] < 0 else []), *S.dig[i][j])


def ecuacion(S, i):
    """Todos los glifos de la ecuación i de un sistema."""
    return VGroup(*S.izq[i], S.ig[i], *S.ld[i])


def variables(S):
    """Todas las incógnitas de un sistema, glifo a glifo."""
    return [v for vs in S.var for v in vs]


def sustituida(terminos, b, valores, font_size=44):
    """La igualdad numérica que queda al reemplazar cada variable por su valor (valores: diccionario; los valores,
    en azul): 1+2-2·1=1. Glifos en .sig, .dig, .pto, .val (por término), .ig y .ld."""
    tex, plan = "", []
    for j, (a, v) in enumerate(terminos):
        s, d = _termino(j, a)
        val = str(valores[v]); assert valores[v] >= 0
        tex += s + d + (r"\cdot " if d else "") + val
        plan.append((len(s), len(d), 1 if d else 0, len(val)))
    m = tx(tex + "=" + str(b), font_size=font_size)
    g, k = m[0], 0
    m.sig, m.dig, m.pto, m.val = [], [], [], []
    for s, d, p, w in plan:
        m.sig.append(g[k:k+s]); k += s
        m.dig.append(g[k:k+d]); k += d
        m.pto.append(g[k:k+p]); k += p
        m.val.append(g[k:k+w].set_color(COLOR_X)); k += w
    m.ig, m.ld = g[k], g[k+1:]
    assert len(m.ld) == len(str(b)), (tex, len(g))
    return m


def anims_sustitucion(S, i, L):
    """La igualdad L (de sustituida) nace de la ecuación i de S: signos, cifras, igual y lado derecho se copian, y
    cada variable se convierte en su valor."""
    an = []
    for j in range(len(L.val)):
        for o, d in ((S.sig[i][j], L.sig[j]), (S.dig[i][j], L.dig[j])):
            if len(d):
                an.append(TransformFromCopy(o, d))
        if len(L.pto[j]):
            an.append(FadeIn(L.pto[j]))
        an.append(TransformFromCopy(S.var[i][j], L.val[j]))
    return an + [TransformFromCopy(S.ig[i], L.ig), TransformFromCopy(S.ld[i], L.ld)]


def anims_reorden(S, S2, reorden):
    """El sistema S2 nace de S: reorden[i2] = (ecuación de S de la que sale la ecuación i2, orden de sus sumandos)."""
    an = [TransformFromCopy(S.llave, S2.llave)]
    for i2, (i, js) in enumerate(reorden):
        for j2, j in enumerate(js):
            an.append(TransformFromCopy(S.var[i][j], S2.var[i2][j2]))
            if len(S2.dig[i2][j2]):
                an.append(TransformFromCopy(S.dig[i][j], S2.dig[i2][j2]))
            if len(S2.sig[i2][j2]):   # un «+» que antes no se escribía, aparece
                an.append(TransformFromCopy(S.sig[i][j], S2.sig[i2][j2]) if len(S.sig[i][j]) else FadeIn(S2.sig[i2][j2]))
        an += [TransformFromCopy(S.ig[i], S2.ig[i2]), TransformFromCopy(S.ld[i], S2.ld[i2])]
    return an


def ec_matricial(centro, escala=0.8):
    """La igualdad del ejemplo con números: la matriz de coeficientes, el vector de incógnitas, el igual y el vector
    del lado derecho, en fila y centrados en `centro`."""
    MA, VX, IG, VB = matriz(A_COLS, escala=escala), vector_inc(escala=escala), tx("=", font_size=60*escala), vector_col(B_LD, escala=escala)
    fila([MA, VX, IG, VB], pegados=(0,)).move_to(centro)
    return MA, VX, IG, VB


def combinacion(y, escala=0.8):
    """La combinación lineal de las columnas de la matriz del ejemplo, cada una con su incógnita a la derecha,
    igualada al vector del lado derecho: (columnas, incógnitas, signos más, igual, vector)."""
    cols = [vector_col(c, escala=escala) for c in A_COLS]
    ks = [tx(v, COLOR_X) for v in VARS]
    mas, ig, vb = [tx("+"), tx("+")], tx("="), vector_col(B_LD, escala=escala)
    fila([cols[0], ks[0], mas[0], cols[1], ks[1], mas[1], cols[2], ks[2], ig, vb], pegados=(0, 3, 6)).move_to([0, y, 0])
    return cols, ks, mas, ig, vb


def etiqueta(letra, color, nombres, arriba=False, font_size=28):
    """La letra de una pieza y, en dos líneas, su nombre, con su color. Se coloca bajo la pieza (o sobre ella, y
    entonces la letra queda abajo, junto a la pieza). [0] es la letra y [1] el nombre."""
    l = tx(letra, color, 44)
    n = VGroup(*[Tex(t, font_size=font_size).set_color(color) for t in nombres]).arrange(DOWN, buff=0.08)
    g = VGroup(l, n)
    n.next_to(l, UP if arriba else DOWN, buff=0.14)
    return g


def sel_ab(font_size=72):
    """La ecuación matricial A x = b, con los colores de la lección: [0][0] A, [0][1] x, [0][2] =, [0][3] b."""
    return colorea(tx(r"\Mat{A}\Vect{x}=\Vect{b}", font_size=font_size), {0: COLOR_MA, 1: COLOR_X, 3: COLOR_LD}, 4)


def comb_general(font_size=48):
    """A|1 x_1 + ... + A|n x_n = b (17 glifos: A | 1 x 1 + · · · + A | n x n = b)."""
    return colorea(tx(r"\VectC{A}{1}x_1+\cdots+\VectC{A}{n}x_n=\Vect{b}", font_size=font_size),
                   {0: COLOR_MA, (3, 5): COLOR_X, 10: COLOR_MA, (13, 15): COLOR_X, 16: COLOR_LD}, 17)


def rotulo_resolver(font_size=34):
    """«Resolver el sistema: encontrar el conjunto de todas sus soluciones», con «conjunto» en el color de los conjuntos."""
    r = Tex(tr(r"\textbf{Resolver} el sistema: encontrar el ", r"\textbf{Solving} the system: finding the "),
            tr("conjunto", "set"), tr(" de todas sus soluciones", " of all its solutions"), font_size=font_size)
    r[1].set_color(COLOR_CONJ)
    return r

# ---- propio de L07-V04 ----
# el ejemplo del libro (Sección 7.4): filas (1,2,0,1), (0,1,1,0) y (1,2,0,1), dado por sus columnas
INC = ["x_1", "x_2", "x_3", "x_4"]                         # las incógnitas
A7_COLS = [[1, 0, 1], [2, 1, 2], [0, 1, 0], [1, 0, 1]]
PASO_A = [(-2, 1, 2), (-1, 1, 4)]                          # con el pivote de la primera columna
PASO_B = [(-1, 2, 3)]                                      # con el pivote de la segunda
K1_COLS, E1_COLS = transforma(A7_COLS, PASO_A), transforma(identidad(4), PASO_A)
K2_COLS, E2_COLS = transforma(K1_COLS, PASO_B), transforma(E1_COLS, PASO_B)
assert K1_COLS == [[1, 0, 1], [0, 1, 0], [0, 1, 0], [0, 0, 0]] and pivotes(K1_COLS) == [(0, 0), (1, 1), (1, 2)]
assert K2_COLS == [[1, 0, 1], [0, 1, 0], [0, 0, 0], [0, 0, 0]] and es_preescalonada(K2_COLS) and pivotes(K2_COLS) == [(0, 0), (1, 1)]
assert E2_COLS == [[1, 0, 0, 0], [-2, 1, 0, 0], [2, -1, 1, 0], [-1, 0, 0, 1]]           # la matriz E del libro
# en cada paso, cada columna de arriba es la matriz por la columna de debajo
assert producto(A7_COLS, identidad(4)) == A7_COLS and producto(A7_COLS, E1_COLS) == K1_COLS and producto(A7_COLS, E2_COLS) == K2_COLS
SOL_A, SOL_B = E2_COLS[2], E2_COLS[3]                      # los vectores de debajo de las dos columnas nulas
assert SOL_A == [2, -1, 1, 0] and SOL_B == [-1, 0, 0, 1] and por(A7_COLS, SOL_A) == [0, 0, 0] and por(A7_COLS, SOL_B) == [0, 0, 0]
assert por(A7_COLS, [a + b for a, b in zip(SOL_A, SOL_B)]) == [0, 0, 0]

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L07-V04/glifos.py)
T_AI = apila_tex(r"\Mat{A}", r"\Mat{I}")                                            # 5 glifos
T_AIK = apila_tex(r"\TrC{\Mat{A}}", r"\TrC{\Mat{I}}")                               # 19
T_AEE = apila_tex(r"\Mat{A}\Mat{E}", r"\Mat{E}")                                    # 6
T_KE = apila_tex(r"\Mat{K}", r"\Mat{E}")                                            # 5
T_DEFE = r"\Mat{E}=\TrC{\Mat{I}}"                                                   # 10
T_REGE = r"\TrC{\Mat{A}}=\Mat{A}\TrCpE{\Mat{I}}=\Mat{A}\Mat{E}"                     # 23
T_COLJ = r"\left(\begin{matrix}\Mat{A}\VectCpE*{E}{j}\\\hline\VectC{E}{j}\end{matrix}\right)"   # 12
T_SOL = r"\VectC{K}{j}=\Mat{A}\VectCpE*{E}{j}=\Vect{0}"                             # 12
T_KJ = r"\VectC{K}{j}=\Mat{A}\VectCpE*{E}{j}"                                       # 10
T_K0 = r"\VectC{K}{j}=\Vect{0}"                                                     # 5
T_PERT = r"\VectC{E}{j}\in\nulls{A}"                                                # 8
T_NA = r"\in\nulls{A}"                                                              # 5
K_AI = {1: COLOR_MA}
K_AIK = {1: COLOR_MA, **k_sec(2), 10: COLOR_TAU, **k_sec(11)}
K_AEE = {1: COLOR_MA, 2: COLOR_TAU, 4: COLOR_TAU}
K_KE = {3: COLOR_TAU}
K_DEFE = {0: COLOR_TAU, 2: COLOR_TAU, **k_sec(3)}
K_REGE = {0: COLOR_MA, **k_sec(1), 9: COLOR_MA, 11: COLOR_TAU, **k_sec(12), 21: COLOR_MA, 22: COLOR_TAU}
K_COLJ = {1: COLOR_MA, 3: COLOR_TAU, 8: COLOR_TAU}
K_SOL = {4: COLOR_MA, 6: COLOR_TAU}
K_PERT = {0: COLOR_TAU, 4: COLOR_CONJ, 6: COLOR_MA}
K_NA = {1: COLOR_CONJ, 3: COLOR_MA}


def letra(t, color=WHITE, font_size=40):
    """Una letra con su color, para las etiquetas de las partes de una matriz apilada."""
    return tx(t, color, font_size)


def tres_apiladas(y=0.75, escala=0.6, h_buff=1.0, v_buff=0.72, buff=0.22):
    """Las tres matrices apiladas de la eliminación del ejemplo y sus dos flechas, colocadas en fila a la altura y:
    (S0, f1, S1, f2, S2). f1 agrupa las dos transformaciones de PASO_A (flecha_apilada) y f2 es la de PASO_B."""
    S0 = apilada(A7_COLS, identidad(4), escala, h_buff, v_buff)
    S1 = apilada(K1_COLS, E1_COLS, escala, h_buff, v_buff)
    S2 = apilada(K2_COLS, E2_COLS, escala, h_buff, v_buff)
    f1 = flecha_apilada([det_su(*p, nl=2) for p in PASO_A], font_size=44)
    for b in f1.bloques:
        b[2:4].set_color(COLOR_ESCALAR)       # el número (-2, -1) son dos glifos
    f2 = flecha_su(*PASO_B[0], font_size=44, nl=2)
    esquema([S0, f1, S1, f2, S2], y, buff=buff)
    return S0, f1, S1, f2, S2


def producto_num(v, u, y, x_izq, color_v=WHITE, escala=0.6):
    """La matriz de coeficientes del ejemplo por el vector v, igualada al vector u: (matriz, vector, igual,
    resultado), en fila, a la altura y y con el borde izquierdo en x_izq."""
    PA, vv, ig, uu = matriz(A7_COLS, escala=escala), vector_col(v, color_v, escala), tx("=", font_size=40), vector_col(u, WHITE, escala)
    g = fila([PA, vv, ig, uu], pegados=(0,))
    g.move_to([0, y, 0]); g.shift((x_izq - g.get_left()[0])*RIGHT)
    return PA, vv, ig, uu


def nace_vector(escena, origen, v, extra=(), run_time=0.9):
    """El vector v (de vector_col) aparece con sus componentes viajando desde las de `origen` (una parte de una
    columna de la matriz apilada). Al acabar, v está en la escena como un solo objeto."""
    escena.play(*extra, FadeIn(v.get_brackets()), TransformFromCopy(origen, v.get_entries()), run_time=run_time)
    escena.add(v)

class L07_V04_ResolucionPorEliminacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        MA, VX, IG, V0 = matriz(A7_COLS, escala=0.8), vector_inc(INC, escala=0.8), tx("=", font_size=48), vector_col([0, 0, 0], escala=0.8)
        fila([MA, VX, IG, V0], pegados=(0,)).move_to([0, 0.35, 0])
        pregunta = rotulo(r"¿Qué combinaciones lineales de las columnas dan $\Vect{0}$?",
                          r"Which linear combinations of the columns give $\Vect{0}$?", 38, COLOR_ESCALAR).move_to([0, -2.3, 0])
        
        with self.voiceover(text=tr("""En este vídeo usaremos el método de eliminación para encontrar soluciones de un sistema homogéneo.""",
                                    """In this video we will use the elimination method to find solutions of a homogeneous system.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos este sistema homogéneo. <bookmark mark='a'/> Su matriz de coeficientes tiene tres filas y cuatro columnas, <bookmark mark='x'/> así que hay tres ecuaciones y cuatro incógnitas. <bookmark mark='o'/> Y el lado derecho es el vector nulo.""",
                                    """Take this homogeneous system. <bookmark mark='a'/> Its coefficient matrix has three rows and four columns, <bookmark mark='x'/> so there are three equations and four unknowns. <bookmark mark='o'/> And the right-hand side is the zero vector.""")) as tracker:
            self.play(FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(V0), run_time=0.9)
            self.wait_until_bookmark("a")
            fa = franja(MA, COLOR_MA)
            self.play(FadeIn(fa), run_time=0.3)
            self.wait_until_bookmark("x")
            fx = franja(VX, COLOR_X)
            self.play(FadeOut(fa), FadeIn(fx), run_time=0.3)
            self.wait_until_bookmark("o")
            fo = franja(V0, GRAY_B)
            self.play(FadeOut(fx), FadeIn(fo), run_time=0.3)
        self.play(FadeOut(fo), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una solución es un vector <bookmark mark='v'/> cuyo producto por la matriz es el vector nulo. Por tanto, resolver el sistema es buscar las combinaciones lineales <bookmark mark='c'/> de las columnas de la matriz que dan el vector nulo.""",
                                    """A solution is a vector <bookmark mark='v'/> whose product with the matrix is the zero vector. So solving the system means looking for the linear combinations <bookmark mark='c'/> of the columns of the matrix that give the zero vector.""")) as tracker:
            self.wait_until_bookmark("v")
            fx = franja(VX, COLOR_X)
            self.play(FadeIn(fx), run_time=0.3)
            self.wait_until_bookmark("c")
            self.play(FadeOut(fx), run_time=0.25)
            for j in range(4):
                f = franja_columna(MA, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.2)
                self.wait(0.35)
                self.play(FadeOut(f), run_time=0.2)
            self.play(FadeIn(pregunta), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para encontrarlas usaremos las transformaciones elementales de las columnas.""",
                                    """To find them we will use elementary operations on the columns.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Eliminación en la matriz apilada", "Elimination on the stacked matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, f1, S1, f2, S2 = tres_apiladas(0.75)
        comp(S1, 0, 0).set_color(COLOR_PIVOTE)
        for i, j in pivotes(K2_COLS):
            comp(S2, i, j).set_color(COLOR_PIVOTE)
        M0 = matriz_t(A7_COLS, 0.6, 1.0, 0.72).move_to(S0)
        lA, lI = etiqueta_parte(S0, letra(r"\Mat{A}", COLOR_MA), True, LEFT, 0.15), etiqueta_parte(S0, letra(r"\Mat{I}"), False, LEFT, 0.15)
        
        with self.voiceover(text=tr("""Apilamos la matriz de coeficientes <bookmark mark='a'/> sobre la matriz identidad de orden cuatro, que tiene su mismo número de columnas.""",
                                    """We stack the coefficient matrix <bookmark mark='a'/> on top of the identity matrix of order four, which has the same number of columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ya vimos que cada transformación elemental de las columnas de una matriz apilada <bookmark mark='t'/> actúa a la vez en sus dos partes.""",
                                    """We already saw that each elementary operation on the columns of a stacked matrix <bookmark mark='t'/> acts on both of its parts at once.""")) as tracker:
            self.wait_until_bookmark("t")
            ga, gb = franja_parte(S0, None, True, COLOR_MA), franja_parte(S0, None, False, GRAY_B)
            self.play(FadeIn(ga), FadeIn(gb), run_time=0.4)
        self.play(FadeOut(ga), FadeOut(gb), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Apliquemos el método de eliminación, fijándonos en la parte superior. El pivote de la primera columna <bookmark mark='p'/> es este uno. Para anular las componentes que tiene a su derecha, <bookmark mark='a'/> restamos de la segunda columna dos veces la primera. <bookmark mark='b'/> Y restamos de la cuarta columna la primera.""",
                                    """Let us apply the elimination method, looking at the upper part. The pivot of the first column <bookmark mark='p'/> is the number one at the top. To eliminate the components on its right, <bookmark mark='a'/> we subtract twice the first column from the second. <bookmark mark='b'/> And we subtract the first column from the fourth.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S0, 0, 0))
            fd = franja_derecha(S0, 0, 0)
            self.play(FadeIn(fd), run_time=0.3)
            fr = paso_columnas(self, S0, f1, PASO_A, "ab", antes=[fd])
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda columna, el pivote <bookmark mark='p'/> es ahora este uno. A su derecha <bookmark mark='q'/> queda otro uno. Para anularlo, <bookmark mark='c'/> restamos de la tercera columna la segunda.""",
                                    """In the second column, the pivot <bookmark mark='p'/> is now this number one. On its right <bookmark mark='q'/> there is another number one. To eliminate it, <bookmark mark='c'/> we subtract the second column from the third.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S1, 1, 1))
            self.wait_until_bookmark("q")
            fd = franja_derecha(S1, 1, 1)
            self.play(FadeIn(fd), run_time=0.3)
            antes = destaca(self, [comp(S1, 1, 2)], factor=1.35)
            self.wait_until_bookmark("c")
            suelta(self, [comp(S1, 1, 2)], antes)
            fi, fj = franja_columna(S1, 1, COLOR_ESCALAR), franja_columna(S1, 2, COLOR_TAU)
            self.play(FadeOut(fd), FadeIn(fi), FadeIn(fj), FadeIn(f2, shift=0.3*RIGHT), run_time=0.6)
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(FadeOut(fi), FadeOut(fj), FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='k'/> ya es pre-escalonada: a la derecha de cada pivote <bookmark mark='d'/> solo hay ceros. <bookmark mark='n'/> Y sus dos últimas columnas son nulas.""",
                                    """The upper part <bookmark mark='k'/> is now in pre-echelon form: to the right of each pivot <bookmark mark='d'/> there are only zeros. <bookmark mark='n'/> And its last two columns are zero columns.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gk), run_time=0.4)
            self.wait_until_bookmark("d")
            fds = [franja_derecha(S2, i, j) for i, j in pivotes(K2_COLS)]
            self.play(FadeOut(gk), *[FadeIn(f) for f in fds], run_time=0.4)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeOut(f) for f in fds], *[FadeIn(f) for f in fns], run_time=0.4)
        self.wait(0.6)
        self.play(*[FadeOut(f) for f in fns], run_time=0.3)
        self.wait(1.3)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La parte inferior de cada columna", "The lower part of each column"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, f1, S1, f2, S2 = tres_apiladas(0.75)
        for S, K in ((S0, A7_COLS[:1]), (S1, K1_COLS[:2]), (S2, K2_COLS)):
            for i, j in pivotes(K):
                comp(S, i, j).set_color(COLOR_PIVOTE)
        YP, XP = -2.6, -6.3
        PA, v1, ig1, u1 = producto_num(identidad(4)[0], A7_COLS[0], YP, XP)
        _, v2, ig2, u2 = producto_num(E1_COLS[1], K1_COLS[1], YP, XP)
        conc = rotulo2(["la parte inferior de la columna indica", r"la combinación lineal de las columnas de $\Mat{A}$", "que da su parte superior"],
                       ["the lower part of the column gives", r"the linear combination of the columns of $\Mat{A}$", "that produces its upper part"], 32, WHITE).move_to([3.3, YP, 0])
        
        with self.voiceover(text=tr("""Fijémonos ahora en la parte inferior de cada columna.""",
                                    """Let us now look at the lower part of each column.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (S0, f1, S1, f2, S2)], run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Al principio, la parte inferior <bookmark mark='i'/> es la identidad. Bajo la primera columna <bookmark mark='a'/> está este vector. <bookmark mark='m'/> Y la matriz de coeficientes por este vector <bookmark mark='r'/> da la propia columna.""",
                                    """At the start, the lower part <bookmark mark='i'/> is the identity. Below the first column <bookmark mark='a'/> there is this vector. <bookmark mark='m'/> And the coefficient matrix times this vector <bookmark mark='r'/> gives the column itself.""")) as tracker:
            self.wait_until_bookmark("i")
            gi = franja_parte(S0, None, False, GRAY_B)
            self.play(FadeIn(gi), run_time=0.3)
            self.wait_until_bookmark("a")
            pb = franja_parte(S0, 0, False, COLOR_TAU)
            self.play(FadeOut(gi), FadeIn(pb), run_time=0.3)
            self.wait_until_bookmark("m")
            nace_vector(self, parte(S0, 0, False), v1, extra=[FadeIn(PA)])
            self.wait_until_bookmark("r")
            pa = franja_parte(S0, 0, True, GRAY_B)
            nace_vector(self, parte(S0, 0, True), u1, extra=[FadeIn(pa), FadeIn(ig1)])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Tras el primer paso, bajo la segunda columna <bookmark mark='a'/> ha quedado este otro vector. Guarda la cuenta que hemos hecho: <bookmark mark='c'/> menos dos veces la primera columna, más la segunda. <bookmark mark='m'/> Así que la matriz de coeficientes por este vector <bookmark mark='r'/> da de nuevo la columna de arriba.""",
                                    """After the first step, below the second column <bookmark mark='a'/> we are left with this other vector. It records what we have done: <bookmark mark='c'/> minus twice the first column, plus the second. <bookmark mark='m'/> So the coefficient matrix times this vector <bookmark mark='r'/> gives, again, the column above it.""")) as tracker:
            self.play(FadeOut(pa), FadeOut(pb), FadeOut(v1), FadeOut(ig1), FadeOut(u1), run_time=0.4)
            self.wait_until_bookmark("a")
            qb = franja_parte(S1, 1, False, COLOR_TAU)
            self.play(FadeIn(qb), run_time=0.3)
            self.wait_until_bookmark("c")
            tr1 = [f1.bloques[0]]
            antes = destaca(self, tr1, factor=1.25)
            self.wait_until_bookmark("m")
            suelta(self, tr1, antes)
            nace_vector(self, parte(S1, 1, False), v2)
            self.wait_until_bookmark("r")
            qa = franja_parte(S1, 1, True, GRAY_B)
            nace_vector(self, parte(S1, 1, True), u2, extra=[FadeIn(qa), FadeIn(ig2)])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En los dos casos, la parte inferior de la columna <bookmark mark='d'/> indica la combinación lineal de las columnas de la matriz de coeficientes que da su parte superior.""",
                                    """In both cases, the lower part of the column <bookmark mark='d'/> gives the linear combination of the columns of the coefficient matrix that produces its upper part.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(conc), run_time=0.7)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Por qué ocurre", "Why it happens"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        g0, g1, g2 = colorea(tx(T_AI, font_size=44), K_AI, 5), colorea(tx(T_AIK, font_size=44), K_AIK, 19), colorea(tx(T_AEE, font_size=44), K_AEE, 6)
        fs, ig = flecha_sec(48), tx("=", font_size=44)
        esquema([g0, fs, g1], 2.0)
        ig.next_to(g1, RIGHT, buff=0.25); g2.next_to(ig, RIGHT, buff=0.25)
        VGroup(g0, fs, g1, ig, g2).set_x(0)
        regla = colorea(tx(T_REGE, font_size=44), K_REGE, 23).move_to([-2.3, 0.35, 0])
        defE = colorea(tx(T_DEFE, font_size=44), K_DEFE, 10).move_to([4.2, 0.35, 0])
        colj = colorea(tx(T_COLJ, font_size=52), K_COLJ, 12).move_to([-5.2, -1.85, 0])
        r_sup = rotulo("parte superior", "upper part", 30).next_to(colj, RIGHT, buff=0.25).set_y(VGroup(*colj[0][1:7]).get_y())
        r_inf = rotulo("parte inferior", "lower part", 30).next_to(colj, RIGHT, buff=0.25).set_y(VGroup(*colj[0][8:11]).get_y())
        conc = rotulo2(["la parte inferior de cada columna indica", r"la combinación lineal de las columnas de $\Mat{A}$", "que da su parte superior"],
                       ["the lower part of each column gives", r"the linear combination of the columns of $\Mat{A}$", "that produces its upper part"], 32, WHITE).move_to([2.9, -1.75, 0])
        m_conc = marco(conc, buff=0.2)
        todos = rotulo("en todos los pasos de la eliminación", "at every step of the elimination", 32, COLOR_ESCALAR).next_to(m_conc, DOWN, buff=0.25)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre con cualquier matriz. <bookmark mark='a'/> Apilamos una matriz sobre la identidad, <bookmark mark='s'/> y aplicamos una secuencia de transformaciones elementales a las columnas. <bookmark mark='t'/> La secuencia transforma a la vez las dos partes.""",
                                    """Let us prove that this happens with any matrix. <bookmark mark='a'/> We stack a matrix on top of the identity, <bookmark mark='s'/> and we apply a sequence of elementary operations to the columns. <bookmark mark='t'/> The sequence transforms both parts at once.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(g0), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(g1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que transformar las columnas de una matriz <bookmark mark='r'/> da lo mismo que multiplicarla <bookmark mark='m'/> por la identidad transformada.""",
                                    """We already saw that transforming the columns of a matrix <bookmark mark='r'/> gives the same as multiplying it <bookmark mark='m'/> by the transformed identity.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(VGroup(*regla[0][:8])), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(VGroup(*regla[0][8:20])), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A la identidad transformada <bookmark mark='e'/> la escribimos con la letra E. <bookmark mark='p'/> Así, en la parte superior queda el producto de la matriz inicial por la identidad transformada. <bookmark mark='q'/> Y en la parte inferior queda la propia identidad transformada.""",
                                    """We write the transformed identity <bookmark mark='e'/> with the letter E. <bookmark mark='p'/> So the upper part is the product of the initial matrix by the transformed identity. <bookmark mark='q'/> And the lower part is the transformed identity itself.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(defE), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*regla[0][20:])), run_time=0.5)
            entero(self, regla)
            self.play(FadeIn(ig), FadeIn(VGroup(g2[0][0], g2[0][1], g2[0][2], g2[0][3], g2[0][5])), run_time=0.7)
            self.wait_until_bookmark("q")
            self.play(FadeIn(g2[0][4]), run_time=0.5)
            entero(self, g2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Fijémonos en una columna cualquiera de la matriz apilada. <bookmark mark='i'/> Su parte inferior es una columna de la identidad transformada. <bookmark mark='u'/> Y su parte superior es la columna correspondiente del producto. <bookmark mark='d'/> Por la definición del producto de matrices, es la matriz inicial por esa misma columna.""",
                                    """Let us look at any column of the stacked matrix. <bookmark mark='i'/> Its lower part is a column of the transformed identity. <bookmark mark='u'/> And its upper part is the corresponding column of the product. <bookmark mark='d'/> By the definition of the product of matrices, it is the initial matrix times that same column.""")) as tracker:
            self.play(FadeIn(VGroup(colj[0][0], colj[0][7], colj[0][11])), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(*colj[0][8:11])), FadeIn(r_inf), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r_sup), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*colj[0][1:7])), run_time=0.7)
            entero(self, colj)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, la parte inferior de cada columna <bookmark mark='c'/> indica la combinación lineal de las columnas de la matriz inicial que da su parte superior. <bookmark mark='t'/> Y esto es cierto en todos los pasos de la eliminación, porque la secuencia puede ser cualquiera.""",
                                    """Therefore, the lower part of each column <bookmark mark='c'/> gives the linear combination of the columns of the initial matrix that produces its upper part. <bookmark mark='t'/> And this is true at every step of the elimination, because the sequence can be any sequence.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(conc), run_time=0.6)
            self.play(Create(m_conc), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(todos), run_time=0.6)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Bajo las columnas nulas", "Below the zero columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = apilada(K2_COLS, E2_COLS, 0.65, 1.1, 0.85).move_to([-4.3, 0.3, 0])
        for i, j in pivotes(K2_COLS):
            comp(S, i, j).set_color(COLOR_PIVOTE)
        lK, lE = etiqueta_parte(S, letra(r"\Mat{K}"), True, LEFT, 0.2), etiqueta_parte(S, letra(r"\Mat{E}", COLOR_TAU), False, LEFT, 0.2)
        XP = 0.6
        PA1, x1, ig1, z1 = producto_num(SOL_A, [0, 0, 0], 2.0, XP, COLOR_X)
        PA2, x2, ig2, z2 = producto_num(SOL_B, [0, 0, 0], 0.1, XP, COLOR_X)
        m1, m2 = marco(x1, COLOR_X, 0.08), marco(x2, COLOR_X, 0.08)
        sol, imp, pert = colorea(tx(T_SOL, font_size=44), K_SOL, 12), tx(r"\Rightarrow", font_size=44), colorea(tx(T_PERT, font_size=44), K_PERT, 8)
        fila([sol, imp, pert], buff=0.3).move_to([3.0, -1.35, 0])
        ca, cb, mas, na = tx("a", COLOR_ESCALAR, 44), tx("b", COLOR_ESCALAR, 44), tx("+", font_size=44), colorea(tx(T_NA, font_size=44), K_NA, 5)
        y1, y2 = vector_col(SOL_A, COLOR_X, 0.6), vector_col(SOL_B, COLOR_X, 0.6)
        fila([ca, y1, mas, cb, y2, na], pegados=(0, 3), buff=0.25).move_to([3.0, -2.85, 0])
        
        with self.voiceover(text=tr("""Volvamos a la matriz apilada que ha dado la eliminación. <bookmark mark='k'/> Su parte superior es una forma pre-escalonada de la matriz de coeficientes. <bookmark mark='e'/> Y su parte inferior es la identidad transformada.""",
                                    """Let us go back to the stacked matrix that the elimination has given. <bookmark mark='k'/> Its upper part is a pre-echelon form of the coefficient matrix. <bookmark mark='e'/> And its lower part is the transformed identity.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=1.0)
            self.wait_until_bookmark("k")
            gk = franja_parte(S, None, True, GRAY_B)
            self.play(FadeIn(gk), FadeIn(lK), run_time=0.5)
            self.wait_until_bookmark("e")
            ge = franja_parte(S, None, False, COLOR_TAU)
            self.play(FadeOut(gk), FadeIn(ge), FadeIn(lE), run_time=0.5)
        self.play(FadeOut(ge), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La tercera columna de la parte superior <bookmark mark='n'/> es nula. <bookmark mark='x'/> Así que la matriz de coeficientes por el vector que tiene debajo <bookmark mark='m'/> da el vector nulo. <bookmark mark='s'/> Ese vector es una solución del sistema.""",
                                    """The third column of the upper part <bookmark mark='n'/> is a zero column. <bookmark mark='x'/> So the coefficient matrix times the vector below it <bookmark mark='m'/> gives the zero vector. <bookmark mark='s'/> That vector is a solution of the system.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_parte(S, 2, True, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("x")
            fx = franja_parte(S, 2, False, COLOR_X)
            self.play(FadeIn(fx), parte(S, 2, False).animate.set_color(COLOR_X), run_time=0.4)
            nace_vector(self, parte(S, 2, False), x1, extra=[FadeIn(PA1)])
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig1), FadeIn(z1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(Create(m1), run_time=0.5)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Busque otra solución en la matriz apilada.", "Find another solution in the stacked matrix."),
                               invitacion_voz=tr("Pause el vídeo y busque otra solución del sistema en esta matriz apilada.",
                                                 "Pause the video and look for another solution of the system in this stacked matrix."))
        
        with self.voiceover(text=tr("""La cuarta columna de la parte superior <bookmark mark='n'/> también es nula. <bookmark mark='x'/> Así que el vector que tiene debajo <bookmark mark='m'/> es otra solución del sistema.""",
                                    """The fourth column of the upper part <bookmark mark='n'/> is also a zero column. <bookmark mark='x'/> So the vector below it <bookmark mark='m'/> is another solution of the system.""")) as tracker:
            self.wait_until_bookmark("n")
            fn2 = franja_parte(S, 3, True, GRAY_B)
            self.play(FadeOut(fn), FadeOut(fx), FadeIn(fn2), run_time=0.4)
            self.wait_until_bookmark("x")
            fx2 = franja_parte(S, 3, False, COLOR_X)
            self.play(FadeIn(fx2), parte(S, 3, False).animate.set_color(COLOR_X), run_time=0.4)
            nace_vector(self, parte(S, 3, False), x2, extra=[FadeIn(PA2)])
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig2), FadeIn(z2), run_time=0.5)
            self.play(Create(m2), run_time=0.5)
        self.play(FadeOut(fn2), FadeOut(fx2), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo mismo vale para cualquier matriz. Si una columna de la forma pre-escalonada es nula, <bookmark mark='k'/> la matriz por la columna que hay debajo es el vector nulo. <bookmark mark='p'/> Así que esa columna de la parte inferior pertenece al espacio nulo de la matriz.""",
                                    """The same holds for any matrix. If a column of the pre-echelon form is a zero column, <bookmark mark='k'/> the matrix times the column below it is the zero vector. <bookmark mark='p'/> So that column of the lower part belongs to the null space of the matrix.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(sol), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(imp), FadeIn(pert), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y como el espacio nulo es un subespacio, las combinaciones lineales <bookmark mark='c'/> de estas dos soluciones también son soluciones del sistema.""",
                                    """And since the null space is a subspace, the linear combinations <bookmark mark='c'/> of these two solutions are also solutions of the system.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(ca), FadeIn(mas), FadeIn(cb), TransformFromCopy(x1, y1), TransformFromCopy(x2, y2), run_time=1.0)
            self.play(FadeIn(na), run_time=0.5)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        g0, g1 = colorea(tx(T_AI, font_size=50), K_AI, 5), colorea(tx(T_KE, font_size=50), K_KE, 5)
        fs = flecha_sec(52)
        esquema([g0, fs, g1], 1.9, buff=0.35)
        p1 = rotulo(r"se pre-escalona la parte superior con transformaciones elementales de las columnas",
                    r"the upper part is reduced to pre-echelon form with elementary column operations", 32).move_to([0, 0.6, 0])
        kj = colorea(tx(T_KJ, font_size=48), K_SOL, 10).move_to([0, -0.6, 0])
        k0, imp, pert = tx(T_K0, font_size=48), tx(r"\Rightarrow", font_size=48), colorea(tx(T_PERT, font_size=48), K_PERT, 8)
        assert len(k0[0]) == 5
        fila([k0, imp, pert], buff=0.35).move_to([0, -2.1, 0])
        m_fin = marco(VGroup(k0, imp, pert), buff=0.22)
        
        with self.voiceover(text=tr("""Resumamos. Para buscar soluciones de un sistema homogéneo, <bookmark mark='a'/> apilamos su matriz de coeficientes sobre la identidad. <bookmark mark='b'/> Después pre-escalonamos la parte superior con transformaciones elementales de las columnas.""",
                                    """Let us sum up. To look for solutions of a homogeneous system, <bookmark mark='a'/> we stack its coefficient matrix on top of the identity. <bookmark mark='b'/> Then we reduce the upper part to pre-echelon form with elementary operations on the columns.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(g0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(g1), FadeIn(p1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cada columna de la matriz apilada, <bookmark mark='k'/> la parte superior es la matriz de coeficientes por la parte inferior.""",
                                    """In each column of the stacked matrix, <bookmark mark='k'/> the upper part is the coefficient matrix times the lower part.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(kj), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, los vectores que quedan bajo las columnas nulas <bookmark mark='s'/> son soluciones del sistema.""",
                                    """That is why the vectors left below the zero columns <bookmark mark='s'/> are solutions of the system.""")) as tracker:
            self.play(FadeIn(k0), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(imp), FadeIn(pert), run_time=0.6)
            self.play(Create(m_fin), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo llamaremos soluciones especiales a esos vectores, y demostraremos que todas las soluciones del sistema son combinaciones lineales de las soluciones especiales.""",
                                    """In the next video we will call those vectors special solutions, and we will prove that all the solutions of the system are linear combinations of the special solutions.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L07_V04_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L07_V04_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        MA, VX, IG, V0 = matriz(A7_COLS, escala=0.8), vector_inc(INC, escala=0.8), tx("=", font_size=48), vector_col([0, 0, 0], escala=0.8)
        fila([MA, VX, IG, V0], pegados=(0,)).move_to([0, 0.35, 0])
        pregunta = rotulo(r"¿Qué combinaciones lineales de las columnas dan $\Vect{0}$?",
                          r"Which linear combinations of the columns give $\Vect{0}$?", 38, COLOR_ESCALAR).move_to([0, -2.3, 0])
        
        with self.voiceover(text=tr("""En este vídeo usaremos el método de eliminación para encontrar soluciones de un sistema homogéneo.""",
                                    """In this video we will use the elimination method to find solutions of a homogeneous system.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos este sistema homogéneo. <bookmark mark='a'/> Su matriz de coeficientes tiene tres filas y cuatro columnas, <bookmark mark='x'/> así que hay tres ecuaciones y cuatro incógnitas. <bookmark mark='o'/> Y el lado derecho es el vector nulo.""",
                                    """Take this homogeneous system. <bookmark mark='a'/> Its coefficient matrix has three rows and four columns, <bookmark mark='x'/> so there are three equations and four unknowns. <bookmark mark='o'/> And the right-hand side is the zero vector.""")) as tracker:
            self.play(FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(V0), run_time=0.9)
            self.wait_until_bookmark("a")
            fa = franja(MA, COLOR_MA)
            self.play(FadeIn(fa), run_time=0.3)
            self.wait_until_bookmark("x")
            fx = franja(VX, COLOR_X)
            self.play(FadeOut(fa), FadeIn(fx), run_time=0.3)
            self.wait_until_bookmark("o")
            fo = franja(V0, GRAY_B)
            self.play(FadeOut(fx), FadeIn(fo), run_time=0.3)
        self.play(FadeOut(fo), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una solución es un vector <bookmark mark='v'/> cuyo producto por la matriz es el vector nulo. Por tanto, resolver el sistema es buscar las combinaciones lineales <bookmark mark='c'/> de las columnas de la matriz que dan el vector nulo.""",
                                    """A solution is a vector <bookmark mark='v'/> whose product with the matrix is the zero vector. So solving the system means looking for the linear combinations <bookmark mark='c'/> of the columns of the matrix that give the zero vector.""")) as tracker:
            self.wait_until_bookmark("v")
            fx = franja(VX, COLOR_X)
            self.play(FadeIn(fx), run_time=0.3)
            self.wait_until_bookmark("c")
            self.play(FadeOut(fx), run_time=0.25)
            for j in range(4):
                f = franja_columna(MA, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.2)
                self.wait(0.35)
                self.play(FadeOut(f), run_time=0.2)
            self.play(FadeIn(pregunta), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para encontrarlas usaremos las transformaciones elementales de las columnas.""",
                                    """To find them we will use elementary operations on the columns.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas

class L07_V04_E02_Eliminacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Eliminación en la matriz apilada", "Elimination on the stacked matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, f1, S1, f2, S2 = tres_apiladas(0.75)
        comp(S1, 0, 0).set_color(COLOR_PIVOTE)
        for i, j in pivotes(K2_COLS):
            comp(S2, i, j).set_color(COLOR_PIVOTE)
        M0 = matriz_t(A7_COLS, 0.6, 1.0, 0.72).move_to(S0)
        lA, lI = etiqueta_parte(S0, letra(r"\Mat{A}", COLOR_MA), True, LEFT, 0.15), etiqueta_parte(S0, letra(r"\Mat{I}"), False, LEFT, 0.15)
        
        with self.voiceover(text=tr("""Apilamos la matriz de coeficientes <bookmark mark='a'/> sobre la matriz identidad de orden cuatro, que tiene su mismo número de columnas.""",
                                    """We stack the coefficient matrix <bookmark mark='a'/> on top of the identity matrix of order four, which has the same number of columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ya vimos que cada transformación elemental de las columnas de una matriz apilada <bookmark mark='t'/> actúa a la vez en sus dos partes.""",
                                    """We already saw that each elementary operation on the columns of a stacked matrix <bookmark mark='t'/> acts on both of its parts at once.""")) as tracker:
            self.wait_until_bookmark("t")
            ga, gb = franja_parte(S0, None, True, COLOR_MA), franja_parte(S0, None, False, GRAY_B)
            self.play(FadeIn(ga), FadeIn(gb), run_time=0.4)
        self.play(FadeOut(ga), FadeOut(gb), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Apliquemos el método de eliminación, fijándonos en la parte superior. El pivote de la primera columna <bookmark mark='p'/> es este uno. Para anular las componentes que tiene a su derecha, <bookmark mark='a'/> restamos de la segunda columna dos veces la primera. <bookmark mark='b'/> Y restamos de la cuarta columna la primera.""",
                                    """Let us apply the elimination method, looking at the upper part. The pivot of the first column <bookmark mark='p'/> is the number one at the top. To eliminate the components on its right, <bookmark mark='a'/> we subtract twice the first column from the second. <bookmark mark='b'/> And we subtract the first column from the fourth.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S0, 0, 0))
            fd = franja_derecha(S0, 0, 0)
            self.play(FadeIn(fd), run_time=0.3)
            fr = paso_columnas(self, S0, f1, PASO_A, "ab", antes=[fd])
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda columna, el pivote <bookmark mark='p'/> es ahora este uno. A su derecha <bookmark mark='q'/> queda otro uno. Para anularlo, <bookmark mark='c'/> restamos de la tercera columna la segunda.""",
                                    """In the second column, the pivot <bookmark mark='p'/> is now this number one. On its right <bookmark mark='q'/> there is another number one. To eliminate it, <bookmark mark='c'/> we subtract the second column from the third.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S1, 1, 1))
            self.wait_until_bookmark("q")
            fd = franja_derecha(S1, 1, 1)
            self.play(FadeIn(fd), run_time=0.3)
            antes = destaca(self, [comp(S1, 1, 2)], factor=1.35)
            self.wait_until_bookmark("c")
            suelta(self, [comp(S1, 1, 2)], antes)
            fi, fj = franja_columna(S1, 1, COLOR_ESCALAR), franja_columna(S1, 2, COLOR_TAU)
            self.play(FadeOut(fd), FadeIn(fi), FadeIn(fj), FadeIn(f2, shift=0.3*RIGHT), run_time=0.6)
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(FadeOut(fi), FadeOut(fj), FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='k'/> ya es pre-escalonada: a la derecha de cada pivote <bookmark mark='d'/> solo hay ceros. <bookmark mark='n'/> Y sus dos últimas columnas son nulas.""",
                                    """The upper part <bookmark mark='k'/> is now in pre-echelon form: to the right of each pivot <bookmark mark='d'/> there are only zeros. <bookmark mark='n'/> And its last two columns are zero columns.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gk), run_time=0.4)
            self.wait_until_bookmark("d")
            fds = [franja_derecha(S2, i, j) for i, j in pivotes(K2_COLS)]
            self.play(FadeOut(gk), *[FadeIn(f) for f in fds], run_time=0.4)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeOut(f) for f in fds], *[FadeIn(f) for f in fns], run_time=0.4)
        self.wait(0.6)
        self.play(*[FadeOut(f) for f in fns], run_time=0.3)
        self.wait(1.3)   # entre escenas

class L07_V04_E03_ParteInferior(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La parte inferior de cada columna", "The lower part of each column"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, f1, S1, f2, S2 = tres_apiladas(0.75)
        for S, K in ((S0, A7_COLS[:1]), (S1, K1_COLS[:2]), (S2, K2_COLS)):
            for i, j in pivotes(K):
                comp(S, i, j).set_color(COLOR_PIVOTE)
        YP, XP = -2.6, -6.3
        PA, v1, ig1, u1 = producto_num(identidad(4)[0], A7_COLS[0], YP, XP)
        _, v2, ig2, u2 = producto_num(E1_COLS[1], K1_COLS[1], YP, XP)
        conc = rotulo2(["la parte inferior de la columna indica", r"la combinación lineal de las columnas de $\Mat{A}$", "que da su parte superior"],
                       ["the lower part of the column gives", r"the linear combination of the columns of $\Mat{A}$", "that produces its upper part"], 32, WHITE).move_to([3.3, YP, 0])
        
        with self.voiceover(text=tr("""Fijémonos ahora en la parte inferior de cada columna.""",
                                    """Let us now look at the lower part of each column.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (S0, f1, S1, f2, S2)], run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Al principio, la parte inferior <bookmark mark='i'/> es la identidad. Bajo la primera columna <bookmark mark='a'/> está este vector. <bookmark mark='m'/> Y la matriz de coeficientes por este vector <bookmark mark='r'/> da la propia columna.""",
                                    """At the start, the lower part <bookmark mark='i'/> is the identity. Below the first column <bookmark mark='a'/> there is this vector. <bookmark mark='m'/> And the coefficient matrix times this vector <bookmark mark='r'/> gives the column itself.""")) as tracker:
            self.wait_until_bookmark("i")
            gi = franja_parte(S0, None, False, GRAY_B)
            self.play(FadeIn(gi), run_time=0.3)
            self.wait_until_bookmark("a")
            pb = franja_parte(S0, 0, False, COLOR_TAU)
            self.play(FadeOut(gi), FadeIn(pb), run_time=0.3)
            self.wait_until_bookmark("m")
            nace_vector(self, parte(S0, 0, False), v1, extra=[FadeIn(PA)])
            self.wait_until_bookmark("r")
            pa = franja_parte(S0, 0, True, GRAY_B)
            nace_vector(self, parte(S0, 0, True), u1, extra=[FadeIn(pa), FadeIn(ig1)])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Tras el primer paso, bajo la segunda columna <bookmark mark='a'/> ha quedado este otro vector. Guarda la cuenta que hemos hecho: <bookmark mark='c'/> menos dos veces la primera columna, más la segunda. <bookmark mark='m'/> Así que la matriz de coeficientes por este vector <bookmark mark='r'/> da de nuevo la columna de arriba.""",
                                    """After the first step, below the second column <bookmark mark='a'/> we are left with this other vector. It records what we have done: <bookmark mark='c'/> minus twice the first column, plus the second. <bookmark mark='m'/> So the coefficient matrix times this vector <bookmark mark='r'/> gives, again, the column above it.""")) as tracker:
            self.play(FadeOut(pa), FadeOut(pb), FadeOut(v1), FadeOut(ig1), FadeOut(u1), run_time=0.4)
            self.wait_until_bookmark("a")
            qb = franja_parte(S1, 1, False, COLOR_TAU)
            self.play(FadeIn(qb), run_time=0.3)
            self.wait_until_bookmark("c")
            tr1 = [f1.bloques[0]]
            antes = destaca(self, tr1, factor=1.25)
            self.wait_until_bookmark("m")
            suelta(self, tr1, antes)
            nace_vector(self, parte(S1, 1, False), v2)
            self.wait_until_bookmark("r")
            qa = franja_parte(S1, 1, True, GRAY_B)
            nace_vector(self, parte(S1, 1, True), u2, extra=[FadeIn(qa), FadeIn(ig2)])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En los dos casos, la parte inferior de la columna <bookmark mark='d'/> indica la combinación lineal de las columnas de la matriz de coeficientes que da su parte superior.""",
                                    """In both cases, the lower part of the column <bookmark mark='d'/> gives the linear combination of the columns of the coefficient matrix that produces its upper part.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(conc), run_time=0.7)
        self.wait(1.4)   # entre escenas

class L07_V04_E04_PorQue(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Por qué ocurre", "Why it happens"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        g0, g1, g2 = colorea(tx(T_AI, font_size=44), K_AI, 5), colorea(tx(T_AIK, font_size=44), K_AIK, 19), colorea(tx(T_AEE, font_size=44), K_AEE, 6)
        fs, ig = flecha_sec(48), tx("=", font_size=44)
        esquema([g0, fs, g1], 2.0)
        ig.next_to(g1, RIGHT, buff=0.25); g2.next_to(ig, RIGHT, buff=0.25)
        VGroup(g0, fs, g1, ig, g2).set_x(0)
        regla = colorea(tx(T_REGE, font_size=44), K_REGE, 23).move_to([-2.3, 0.35, 0])
        defE = colorea(tx(T_DEFE, font_size=44), K_DEFE, 10).move_to([4.2, 0.35, 0])
        colj = colorea(tx(T_COLJ, font_size=52), K_COLJ, 12).move_to([-5.2, -1.85, 0])
        r_sup = rotulo("parte superior", "upper part", 30).next_to(colj, RIGHT, buff=0.25).set_y(VGroup(*colj[0][1:7]).get_y())
        r_inf = rotulo("parte inferior", "lower part", 30).next_to(colj, RIGHT, buff=0.25).set_y(VGroup(*colj[0][8:11]).get_y())
        conc = rotulo2(["la parte inferior de cada columna indica", r"la combinación lineal de las columnas de $\Mat{A}$", "que da su parte superior"],
                       ["the lower part of each column gives", r"the linear combination of the columns of $\Mat{A}$", "that produces its upper part"], 32, WHITE).move_to([2.9, -1.75, 0])
        m_conc = marco(conc, buff=0.2)
        todos = rotulo("en todos los pasos de la eliminación", "at every step of the elimination", 32, COLOR_ESCALAR).next_to(m_conc, DOWN, buff=0.25)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre con cualquier matriz. <bookmark mark='a'/> Apilamos una matriz sobre la identidad, <bookmark mark='s'/> y aplicamos una secuencia de transformaciones elementales a las columnas. <bookmark mark='t'/> La secuencia transforma a la vez las dos partes.""",
                                    """Let us prove that this happens with any matrix. <bookmark mark='a'/> We stack a matrix on top of the identity, <bookmark mark='s'/> and we apply a sequence of elementary operations to the columns. <bookmark mark='t'/> The sequence transforms both parts at once.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(g0), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(g1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que transformar las columnas de una matriz <bookmark mark='r'/> da lo mismo que multiplicarla <bookmark mark='m'/> por la identidad transformada.""",
                                    """We already saw that transforming the columns of a matrix <bookmark mark='r'/> gives the same as multiplying it <bookmark mark='m'/> by the transformed identity.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(VGroup(*regla[0][:8])), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(VGroup(*regla[0][8:20])), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A la identidad transformada <bookmark mark='e'/> la escribimos con la letra E. <bookmark mark='p'/> Así, en la parte superior queda el producto de la matriz inicial por la identidad transformada. <bookmark mark='q'/> Y en la parte inferior queda la propia identidad transformada.""",
                                    """We write the transformed identity <bookmark mark='e'/> with the letter E. <bookmark mark='p'/> So the upper part is the product of the initial matrix by the transformed identity. <bookmark mark='q'/> And the lower part is the transformed identity itself.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(defE), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*regla[0][20:])), run_time=0.5)
            entero(self, regla)
            self.play(FadeIn(ig), FadeIn(VGroup(g2[0][0], g2[0][1], g2[0][2], g2[0][3], g2[0][5])), run_time=0.7)
            self.wait_until_bookmark("q")
            self.play(FadeIn(g2[0][4]), run_time=0.5)
            entero(self, g2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Fijémonos en una columna cualquiera de la matriz apilada. <bookmark mark='i'/> Su parte inferior es una columna de la identidad transformada. <bookmark mark='u'/> Y su parte superior es la columna correspondiente del producto. <bookmark mark='d'/> Por la definición del producto de matrices, es la matriz inicial por esa misma columna.""",
                                    """Let us look at any column of the stacked matrix. <bookmark mark='i'/> Its lower part is a column of the transformed identity. <bookmark mark='u'/> And its upper part is the corresponding column of the product. <bookmark mark='d'/> By the definition of the product of matrices, it is the initial matrix times that same column.""")) as tracker:
            self.play(FadeIn(VGroup(colj[0][0], colj[0][7], colj[0][11])), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(*colj[0][8:11])), FadeIn(r_inf), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r_sup), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*colj[0][1:7])), run_time=0.7)
            entero(self, colj)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, la parte inferior de cada columna <bookmark mark='c'/> indica la combinación lineal de las columnas de la matriz inicial que da su parte superior. <bookmark mark='t'/> Y esto es cierto en todos los pasos de la eliminación, porque la secuencia puede ser cualquiera.""",
                                    """Therefore, the lower part of each column <bookmark mark='c'/> gives the linear combination of the columns of the initial matrix that produces its upper part. <bookmark mark='t'/> And this is true at every step of the elimination, because the sequence can be any sequence.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(conc), run_time=0.6)
            self.play(Create(m_conc), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(todos), run_time=0.6)
        self.wait(1.4)   # entre escenas

class L07_V04_E05_ColumnasNulas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Bajo las columnas nulas", "Below the zero columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = apilada(K2_COLS, E2_COLS, 0.65, 1.1, 0.85).move_to([-4.3, 0.3, 0])
        for i, j in pivotes(K2_COLS):
            comp(S, i, j).set_color(COLOR_PIVOTE)
        lK, lE = etiqueta_parte(S, letra(r"\Mat{K}"), True, LEFT, 0.2), etiqueta_parte(S, letra(r"\Mat{E}", COLOR_TAU), False, LEFT, 0.2)
        XP = 0.6
        PA1, x1, ig1, z1 = producto_num(SOL_A, [0, 0, 0], 2.0, XP, COLOR_X)
        PA2, x2, ig2, z2 = producto_num(SOL_B, [0, 0, 0], 0.1, XP, COLOR_X)
        m1, m2 = marco(x1, COLOR_X, 0.08), marco(x2, COLOR_X, 0.08)
        sol, imp, pert = colorea(tx(T_SOL, font_size=44), K_SOL, 12), tx(r"\Rightarrow", font_size=44), colorea(tx(T_PERT, font_size=44), K_PERT, 8)
        fila([sol, imp, pert], buff=0.3).move_to([3.0, -1.35, 0])
        ca, cb, mas, na = tx("a", COLOR_ESCALAR, 44), tx("b", COLOR_ESCALAR, 44), tx("+", font_size=44), colorea(tx(T_NA, font_size=44), K_NA, 5)
        y1, y2 = vector_col(SOL_A, COLOR_X, 0.6), vector_col(SOL_B, COLOR_X, 0.6)
        fila([ca, y1, mas, cb, y2, na], pegados=(0, 3), buff=0.25).move_to([3.0, -2.85, 0])
        
        with self.voiceover(text=tr("""Volvamos a la matriz apilada que ha dado la eliminación. <bookmark mark='k'/> Su parte superior es una forma pre-escalonada de la matriz de coeficientes. <bookmark mark='e'/> Y su parte inferior es la identidad transformada.""",
                                    """Let us go back to the stacked matrix that the elimination has given. <bookmark mark='k'/> Its upper part is a pre-echelon form of the coefficient matrix. <bookmark mark='e'/> And its lower part is the transformed identity.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=1.0)
            self.wait_until_bookmark("k")
            gk = franja_parte(S, None, True, GRAY_B)
            self.play(FadeIn(gk), FadeIn(lK), run_time=0.5)
            self.wait_until_bookmark("e")
            ge = franja_parte(S, None, False, COLOR_TAU)
            self.play(FadeOut(gk), FadeIn(ge), FadeIn(lE), run_time=0.5)
        self.play(FadeOut(ge), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La tercera columna de la parte superior <bookmark mark='n'/> es nula. <bookmark mark='x'/> Así que la matriz de coeficientes por el vector que tiene debajo <bookmark mark='m'/> da el vector nulo. <bookmark mark='s'/> Ese vector es una solución del sistema.""",
                                    """The third column of the upper part <bookmark mark='n'/> is a zero column. <bookmark mark='x'/> So the coefficient matrix times the vector below it <bookmark mark='m'/> gives the zero vector. <bookmark mark='s'/> That vector is a solution of the system.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_parte(S, 2, True, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("x")
            fx = franja_parte(S, 2, False, COLOR_X)
            self.play(FadeIn(fx), parte(S, 2, False).animate.set_color(COLOR_X), run_time=0.4)
            nace_vector(self, parte(S, 2, False), x1, extra=[FadeIn(PA1)])
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig1), FadeIn(z1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(Create(m1), run_time=0.5)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Busque otra solución en la matriz apilada.", "Find another solution in the stacked matrix."),
                               invitacion_voz=tr("Pause el vídeo y busque otra solución del sistema en esta matriz apilada.",
                                                 "Pause the video and look for another solution of the system in this stacked matrix."))
        
        with self.voiceover(text=tr("""La cuarta columna de la parte superior <bookmark mark='n'/> también es nula. <bookmark mark='x'/> Así que el vector que tiene debajo <bookmark mark='m'/> es otra solución del sistema.""",
                                    """The fourth column of the upper part <bookmark mark='n'/> is also a zero column. <bookmark mark='x'/> So the vector below it <bookmark mark='m'/> is another solution of the system.""")) as tracker:
            self.wait_until_bookmark("n")
            fn2 = franja_parte(S, 3, True, GRAY_B)
            self.play(FadeOut(fn), FadeOut(fx), FadeIn(fn2), run_time=0.4)
            self.wait_until_bookmark("x")
            fx2 = franja_parte(S, 3, False, COLOR_X)
            self.play(FadeIn(fx2), parte(S, 3, False).animate.set_color(COLOR_X), run_time=0.4)
            nace_vector(self, parte(S, 3, False), x2, extra=[FadeIn(PA2)])
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig2), FadeIn(z2), run_time=0.5)
            self.play(Create(m2), run_time=0.5)
        self.play(FadeOut(fn2), FadeOut(fx2), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo mismo vale para cualquier matriz. Si una columna de la forma pre-escalonada es nula, <bookmark mark='k'/> la matriz por la columna que hay debajo es el vector nulo. <bookmark mark='p'/> Así que esa columna de la parte inferior pertenece al espacio nulo de la matriz.""",
                                    """The same holds for any matrix. If a column of the pre-echelon form is a zero column, <bookmark mark='k'/> the matrix times the column below it is the zero vector. <bookmark mark='p'/> So that column of the lower part belongs to the null space of the matrix.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(sol), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(imp), FadeIn(pert), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y como el espacio nulo es un subespacio, las combinaciones lineales <bookmark mark='c'/> de estas dos soluciones también son soluciones del sistema.""",
                                    """And since the null space is a subspace, the linear combinations <bookmark mark='c'/> of these two solutions are also solutions of the system.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(ca), FadeIn(mas), FadeIn(cb), TransformFromCopy(x1, y1), TransformFromCopy(x2, y2), run_time=1.0)
            self.play(FadeIn(na), run_time=0.5)
        self.wait(1.5)   # entre escenas

class L07_V04_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        g0, g1 = colorea(tx(T_AI, font_size=50), K_AI, 5), colorea(tx(T_KE, font_size=50), K_KE, 5)
        fs = flecha_sec(52)
        esquema([g0, fs, g1], 1.9, buff=0.35)
        p1 = rotulo(r"se pre-escalona la parte superior con transformaciones elementales de las columnas",
                    r"the upper part is reduced to pre-echelon form with elementary column operations", 32).move_to([0, 0.6, 0])
        kj = colorea(tx(T_KJ, font_size=48), K_SOL, 10).move_to([0, -0.6, 0])
        k0, imp, pert = tx(T_K0, font_size=48), tx(r"\Rightarrow", font_size=48), colorea(tx(T_PERT, font_size=48), K_PERT, 8)
        assert len(k0[0]) == 5
        fila([k0, imp, pert], buff=0.35).move_to([0, -2.1, 0])
        m_fin = marco(VGroup(k0, imp, pert), buff=0.22)
        
        with self.voiceover(text=tr("""Resumamos. Para buscar soluciones de un sistema homogéneo, <bookmark mark='a'/> apilamos su matriz de coeficientes sobre la identidad. <bookmark mark='b'/> Después pre-escalonamos la parte superior con transformaciones elementales de las columnas.""",
                                    """Let us sum up. To look for solutions of a homogeneous system, <bookmark mark='a'/> we stack its coefficient matrix on top of the identity. <bookmark mark='b'/> Then we reduce the upper part to pre-echelon form with elementary operations on the columns.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(g0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(g1), FadeIn(p1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cada columna de la matriz apilada, <bookmark mark='k'/> la parte superior es la matriz de coeficientes por la parte inferior.""",
                                    """In each column of the stacked matrix, <bookmark mark='k'/> the upper part is the coefficient matrix times the lower part.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(kj), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, los vectores que quedan bajo las columnas nulas <bookmark mark='s'/> son soluciones del sistema.""",
                                    """That is why the vectors left below the zero columns <bookmark mark='s'/> are solutions of the system.""")) as tracker:
            self.play(FadeIn(k0), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(imp), FadeIn(pert), run_time=0.6)
            self.play(Create(m_fin), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo llamaremos soluciones especiales a esos vectores, y demostraremos que todas las soluciones del sistema son combinaciones lineales de las soluciones especiales.""",
                                    """In the next video we will call those vectors special solutions, and we will prove that all the solutions of the system are linear combinations of the special solutions.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
