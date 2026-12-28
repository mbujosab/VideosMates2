from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Conjunto de soluciones de un sistema", "Solution set of a system")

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

# ---- propio de L08-V01 ----
# los dos ejemplos del libro (Sección 8.1): la misma matriz de coeficientes con dos lados derechos
INC = ["x_1", "x_2", "x_3"]                                # las incógnitas
A8_COLS = [[1, 2, 3, 4], [1, 2, 1, 1], [2, 4, 4, 5]]       # la matriz de coeficientes, por columnas
B8, C8 = [5, 10, 1, -1], [5, -1, 1, -1]                    # con b hay solución; con c, no
NB8, NC8 = [-x for x in B8], [-x for x in C8]
AMP_B, AMP_C = A8_COLS + [NB8], A8_COLS + [NC8]            # las dos matrices ampliadas
I4 = identidad(4)
PASO_A = [(-1, 1, 2), (-2, 1, 3), (5, 1, 4)]               # con el pivote de la primera columna
PASO_B = [(-1, 2, 3), (7, 2, 4)]                           # con el pivote de la segunda
assert all(i != 4 for _, i, _ in PASO_A + PASO_B)          # la última columna no se suma a ninguna otra
KB1, E1 = transforma(AMP_B, PASO_A), transforma(I4, PASO_A)
KB2, E2 = transforma(KB1, PASO_B), transforma(E1, PASO_B)
assert KB1 == [[1, 2, 3, 4], [0, 0, -2, -3], [0, 0, -2, -3], [0, 0, 14, 21]]
assert KB2 == [[1, 2, 3, 4], [0, 0, -2, -3], [0, 0, 0, 0], [0, 0, 0, 0]] and es_preescalonada(KB2) and pivotes(KB2) == [(0, 0), (2, 1)]
assert E2 == [[1, 0, 0, 0], [-1, 1, 0, 0], [-1, -1, 1, 0], [-2, 7, 0, 1]]             # la parte inferior del libro
assert producto(AMP_B, E1) == KB1 and producto(AMP_B, E2) == KB2
KC2 = transforma(transforma(AMP_C, PASO_A), PASO_B)        # las mismas transformaciones con el otro lado derecho
assert KC2 == [[1, 2, 3, 4], [0, 0, -2, -3], [0, 0, 0, 0], [0, 11, 0, 0]] and es_preescalonada(KC2)
assert pivotes(KC2) == [(0, 0), (2, 1), (1, 3)] and producto(AMP_C, E2) == KC2
SOL_P, SOL_H = E2[3][:3], E2[2][:3]                        # una solución de Ax = b y la solución especial de Ax = 0
SOL_1 = [a + b for a, b in zip(SOL_P, SOL_H)]              # la solución con p = 1
assert SOL_P == [-2, 7, 0] and SOL_H == [-1, -1, 1] and SOL_1 == [-3, 6, 1] and E2[3][3] == 1 and E2[2][3] == 0
assert por(A8_COLS, SOL_P) == B8 and por(A8_COLS, SOL_H) == [0, 0, 0, 0] and por(A8_COLS, SOL_1) == B8
ESC_AP = 0.68                                              # escala de las matrices apiladas en fila (escenas 4 y 7)
SUMA_P = ["-2-p", "7-p", "p", "1"]                         # (-2, 7, 0, 1) + p(-1, -1, 1, 0)

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L08-V01/glifos.py)
T_XU = r"\begin{pmatrix}\Vect{x}\\\hline 1\end{pmatrix}"
T_AMPB = r"\big[\Mat{A}|\!-\!\Vect{b}\big]"                                                       # 6 glifos
T_SEL = r"\Mat{A}\Vect{x}=\Vect{b}"                                                               # 4
T_RESTA = r"\Mat{A}\Vect{x}-\Vect{b}=\Vect{0}"                                                    # 6
T_HOM = r"\left[\begin{array}{c|c}\Mat{A}&-\Vect{b}\end{array}\right]" + T_XU + r"=\Vect{0}"      # 13
T_SII = r"\Longleftrightarrow"                                                                    # 2
T_PERT = T_XU + r"\in\Nulls{" + T_AMPB + "}"                                                      # 15
T_APIL = r"\left[\begin{array}{c|c}\Mat{A}&-\Vect{b}\\\hline \Mat{I}&\\\hline &1\end{array}\right]"   # 14
T_ORDA, T_ORDB, T_BNE0 = r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[m]", r"\Vect{b}\ne\Vect{0}"   # 6, 4, 4
K_SEL = {0: COLOR_MA, 1: COLOR_X, 3: COLOR_LD}
K_RESTA = {0: COLOR_MA, 1: COLOR_X, 3: COLOR_LD}
K_HOM = {1: COLOR_MA, 3: COLOR_LD, 4: COLOR_LD, 7: COLOR_X, 9: COLOR_X}
K_AMPB = {1: COLOR_MA, 3: COLOR_LD, 4: COLOR_LD}
K_PERT = {1: COLOR_X, 3: COLOR_X, 6: COLOR_CONJ, 9: COLOR_MA, 11: COLOR_LD, 12: COLOR_LD}
K_APIL = {2: COLOR_MA, 4: COLOR_LD, 5: COLOR_LD}
K_ORDA, K_ORDB = {0: COLOR_MA, (2, 6): COLOR_CONJ}, {0: COLOR_LD, (2, 4): COLOR_CONJ}


def pon_barra(m):
    """Añade a la matriz numérica m la raya vertical que separa su última columna (atributo `barra`), como en la
    matriz ampliada del libro. Va a media distancia entre el borde derecho de la penúltima columna y el izquierdo
    de la última."""
    cols, (ci, cd) = m.get_columns(), m.get_brackets()
    x = (cols[-2].get_right()[0] + cols[-1].get_left()[0])/2
    m.barra = Line([x, ci.get_top()[1] - 0.04, 0], [x, ci.get_bottom()[1] + 0.04, 0], stroke_width=2.5, color=GRAY_B)
    m.add(m.barra)
    return m


def pon_raya(v, margen=0.0):
    """Añade al vector en columna v (o a una matriz) la raya horizontal que separa su última fila (atributo
    `raya_u`), a media altura entre las dos últimas filas."""
    filas, (ci, cd) = v.get_rows(), v.get_brackets()
    y = (filas[-2].get_bottom()[1] + filas[-1].get_top()[1])/2
    v.raya_u = Line([ci.get_x() + margen, y, 0], [cd.get_x() - margen, y, 0], stroke_width=2.5, color=GRAY_B)
    v.add(v.raya_u)
    return v


def apilada_amp(arriba, abajo, escala=ESC_AP, h_buff=1.0, v_buff=0.72):
    """La matriz ampliada `arriba` apilada sobre la identidad (o la identidad transformada) `abajo`, las dos dadas por
    sus columnas, con las rayas del libro: la de `apilada` entre las dos partes (`raya`), otra horizontal sobre la
    última fila (`raya2`) y la vertical ante la última columna (`barra`)."""
    m = apilada(arriba, abajo, escala, h_buff, v_buff)
    pon_barra(m)
    filas, (ci, cd) = m.get_rows(), m.get_brackets()
    y = (filas[-2].get_bottom()[1] + filas[-1].get_top()[1])/2
    m.raya2 = Line([ci.get_left()[0] + 0.04, y, 0], [cd.get_right()[0] - 0.04, y, 0], stroke_width=2.5, color=GRAY_B)
    m.add(m.raya2)
    return m


def se_apila_amp(escena, suelta_, m, run_time=1.1):
    """Como se_apila (L05-V07), para la matriz ampliada: la matriz suelta_ (matriz_t con pon_barra y las medidas de
    m) pasa a ser la parte superior de m, su raya vertical se alarga y aparecen las rayas horizontales y la parte
    inferior. Al acabar, m está en la escena como un solo objeto."""
    escena.play(ReplacementTransform(suelta_.get_entries(), entradas_parte(m, True)),
                ReplacementTransform(suelta_.get_brackets(), m.get_brackets()),
                ReplacementTransform(suelta_.barra, m.barra),
                FadeIn(m.raya), FadeIn(m.raya2), FadeIn(entradas_parte(m, False)), run_time=run_time)
    escena.remove(suelta_); escena.add(m)


def vector_u(valores, color=COLOR_X, escala=0.7, v_buff=0.62):
    """Un vector en columna con una raya sobre su última componente (el vector de incógnitas alargado con un 1, o un
    vector del espacio nulo de la matriz ampliada). Sus componentes son fórmulas."""
    v = Matrix([[str(x)] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")",
               element_to_mobject_config={"tex_template": myTemplate})
    v.get_entries().set_color(color)
    return pon_raya(v.scale(escala))


def nace_u(escena, origen, v, extra=(), run_time=0.9):
    """El vector v (de vector_u) aparece con sus componentes viajando desde las de `origen` (la parte inferior de una
    columna de la matriz apilada). Al acabar, v está en la escena como un solo objeto."""
    escena.play(*extra, FadeIn(v.get_brackets()), FadeIn(v.raya_u), TransformFromCopy(origen, v.get_entries()), run_time=run_time)
    escena.add(v)


def nace_vector(escena, origen, v, extra=(), run_time=0.9):
    """El vector v (de vector_col) aparece con sus componentes viajando desde las de `origen` (de L07-V04)."""
    escena.play(*extra, FadeIn(v.get_brackets()), TransformFromCopy(origen, v.get_entries()), run_time=run_time)
    escena.add(v)


def flecha_pasos(pasos, font_size=40):
    """La flecha que agrupa varias transformaciones de Tipo I (flecha_apilada), con el número de cada una en amarillo
    aunque sea negativo (dos glifos)."""
    f = flecha_apilada([det_su(l, i, j, nl=len(str(l))) for l, i, j in pasos], font_size=font_size)
    for b, (l, _, _) in zip(f.bloques, pasos):
        b[2:2 + len(str(l))].set_color(COLOR_ESCALAR)
    return f


def tres_ampliadas(amp_cols, y=0.3, escala=ESC_AP, h_buff=1.0, v_buff=0.72, buff=0.2):
    """Las tres matrices apiladas de la eliminación del ejemplo (la matriz ampliada amp_cols sobre la identidad) y sus
    dos flechas, colocadas en fila a la altura y: (S0, f1, S1, f2, S2)."""
    k1, e1 = transforma(amp_cols, PASO_A), transforma(I4, PASO_A)
    k2, e2 = transforma(k1, PASO_B), transforma(e1, PASO_B)
    S0, S1, S2 = [apilada_amp(k, e, escala, h_buff, v_buff) for k, e in ((amp_cols, I4), (k1, e1), (k2, e2))]
    f1, f2 = flecha_pasos(PASO_A), flecha_pasos(PASO_B)
    esquema([S0, f1, S1, f2, S2], y, buff=buff)
    return S0, f1, S1, f2, S2


def producto_a(v, u, y, x_izq, color_v=COLOR_X, color_u=COLOR_LD, escala=0.6):
    """La matriz de coeficientes del ejemplo por el vector v, igualada al vector u: (matriz, vector, igual,
    resultado), en fila, a la altura y y con el borde izquierdo en x_izq."""
    PA, vv, ig, uu = matriz(A8_COLS, escala=escala), vector_col(v, color_v, escala), tx("=", font_size=40), vector_col(u, color_u, escala)
    g = fila([PA, vv, ig, uu], pegados=(0,))
    g.move_to([0, y, 0]); g.shift((x_izq - g.get_left()[0])*RIGHT)
    return PA, vv, ig, uu

# ---- propio de L08-V02 ----
# el ejemplo del vídeo: tres ecuaciones, tres incógnitas, rango 2; la eliminación acaba con un 2 en la última componente
INC2 = ["x_1", "x_2", "x_3"]                               # las incógnitas
A2_COLS = [[1, 1, 2], [1, 3, 2], [2, 4, 4]]                # la matriz de coeficientes, por columnas
B2, C2 = [1, 2, 2], [1, 2, 3]                              # con el primer lado derecho hay solución; con el segundo, no
AMP2_B, AMP2_C = A2_COLS + [[-x for x in B2]], A2_COLS + [[-x for x in C2]]   # las dos matrices ampliadas
I3 = identidad(3)
P_A = [(-1, 1, 2), (-2, 1, 3), (1, 1, 4)]                  # con el pivote de la primera columna
P_B = [(-1, 2, 3), (2, 4), (1, 2, 4)]                      # con el de la segunda: (2, 4) multiplica por 2 la última columna
P_TODAS = P_A + P_B
assert all(p[1] != 4 for p in P_TODAS if len(p) == 3)      # la última columna no se suma a ninguna otra
CLASE1 = [p for p in P_TODAS if p[-1] != 4]                # primera clase: transforman una de las tres primeras columnas
CLASE2 = [p for p in P_TODAS if p[-1] == 4]                # segunda clase: transforman la última columna
assert len(CLASE1) == 3 and len(CLASE2) == 3 and all(len(p) == 3 for p in CLASE1)
U1, D1 = transforma(AMP2_B, P_A), transforma(I4, P_A)      # parte superior e inferior tras el primer grupo
U2, D2 = transforma(U1, P_B), transforma(D1, P_B)          # y al final
assert U1 == [[1, 1, 2], [0, 2, 0], [0, 2, 0], [0, -1, 0]]
assert U2 == [[1, 1, 2], [0, 2, 0], [0, 0, 0], [0, 0, 0]] and es_preescalonada(U2) and pivotes(U2) == [(0, 0), (1, 1)]
assert D2 == [[1, 0, 0, 0], [-1, 1, 0, 0], [-1, -1, 1, 0], [1, 1, 0, 2]] and producto(AMP2_B, D2) == U2
KA, EA = transforma(A2_COLS, CLASE1), transforma(I3, CLASE1)   # punto 1 del lema: solo las de la primera clase
assert KA == U2[:3] and EA == [c[:3] for c in D2[:3]] and all(c[3] == 0 for c in D2[:3])
assert es_preescalonada(KA) and por(A2_COLS, EA[2]) == [0, 0, 0]   # punto 3: bajo la columna nula, una solución especial
W2, D_ULT = D2[3][:3], D2[3][3]                            # w y d
S_Q = [Fraction(x, D_ULT) for x in W2]                     # la solución s = w/d
assert W2 == [1, 1, 0] and D_ULT == 2 and por(A2_COLS, S_Q) == B2
UC2 = transforma(transforma(AMP2_C, P_A), P_B)             # las mismas transformaciones con el otro lado derecho
assert UC2 == [[1, 1, 2], [0, 2, 0], [0, 0, 0], [0, 0, -2]] and es_preescalonada(UC2)
assert pivotes(UC2) == [(0, 0), (1, 1), (2, 3)] and producto(AMP2_C, D2) == UC2

# las fórmulas del lema y sus colores (glifos contados con tmp/glifos_L08-V02/glifos.py)
SUB_T = r"\SOEg[j_1][j_q]"                                                                         # 9 glifos
T_APIL0 = r"\left[\begin{array}{c|c}\Mat{A}&-\Vect{b}\\\hline \Mat{I}&\Vect{0}\\\hline 0\,\cdots\,0&1\end{array}\right]"   # 20
T_FIN = (r"\left[\begin{array}{c|c}\Mat{K}&\Vect{f}\\\hline \TrC[{" + SUB_T + r"}]{\Mat{I}}&\Vect{w}"
         + r"\\\hline 0\,\cdots\,0&d\end{array}\right]")                                             # 30
T_K = r"\Mat{K}=\TrC[{" + SUB_T + r"}]{\Mat{A}}"                                                   # 12
T_DNE0, T_FNE0, T_FEQ0 = r"d\ne0", r"\Vect{f}\ne\Vect{0}", r"\Vect{f}=\Vect{0}"                    # 4, 4, 3
T_S, T_AS = r"\Vect{s}=\frac{1}{d}\Vect{w}", r"\Mat{A}\Vect{s}=\Vect{b}"                           # 6, 4
T_SUMA, T_PROD = r"1+\lambda\cdot0=1", r"\alpha\cdot1=\alpha"                                      # 7, 5
K_APIL0 = {2: COLOR_MA, 4: COLOR_LD, 5: COLOR_LD}
K_FIN = {5: COLOR_LD, (7, 17): COLOR_TAU, 18: COLOR_X, 26: COLOR_ESCALAR}
K_K = {2: COLOR_MA, (3, 12): COLOR_TAU}
K_S, K_AS = {0: COLOR_X, 4: COLOR_ESCALAR, 5: COLOR_X}, {0: COLOR_MA, 1: COLOR_X, 3: COLOR_LD}
ESQ_FIN = [0, 1, 2, 4, 6, 17, 19, 25, 27, 28, 29]          # corchetes y rayas de T_FIN


def flecha_mixta(pasos, font_size=40):
    """La flecha que agrupa varias transformaciones (flecha_apilada), de Tipo I (número, índice que se suma, índice
    que cambia) o de Tipo II (número, índice), con el número de cada una en amarillo aunque sea negativo."""
    dets = [det_su(*p, nl=len(str(p[0]))) if len(p) == 3 else det_pr(*p, nl=len(str(p[0]))) for p in pasos]
    f = flecha_apilada(dets, font_size=font_size)
    for b, p in zip(f.bloques, pasos):
        b[2:2 + len(str(p[0]))].set_color(COLOR_ESCALAR)
    return f


def paso_mixto(escena, origen, flecha, pasos, marcas, antes=()):
    """Como paso_columnas (L05-V07), con transformaciones de los dos tipos: cada una aparece en su marca, con una
    franja amarilla en la columna que se suma (solo en las de Tipo I) y otra celeste en la que cambia. Devuelve las
    franjas que quedan en pantalla."""
    fr = list(antes)
    for k, (marca, p) in enumerate(zip(marcas, pasos)):
        escena.wait_until_bookmark(marca)
        nuevas = [franja_columna(origen, p[-1] - 1, COLOR_TAU)]
        if len(p) == 3:
            nuevas.insert(0, franja_columna(origen, p[1] - 1, COLOR_ESCALAR))
        escena.play(*[FadeOut(f) for f in fr], *[FadeIn(f) for f in nuevas],
                    *([FadeIn(flecha.asta), FadeIn(flecha.tau)] if k == 0 else []), FadeIn(flecha.bloques[k]), run_time=0.5)
        fr = nuevas
    return fr


def tres_amp2(amp_cols, y=0.35, escala=ESC_AP, h_buff=1.0, v_buff=0.72, buff=0.2):
    """Las tres matrices apiladas de la eliminación del ejemplo (la matriz ampliada amp_cols sobre la identidad) y sus
    dos flechas, colocadas en fila a la altura y: (S0, f1, S1, f2, S2)."""
    k1, e1 = transforma(amp_cols, P_A), transforma(I4, P_A)
    k2, e2 = transforma(k1, P_B), transforma(e1, P_B)
    S0, S1, S2 = [apilada_amp(k, e, escala, h_buff, v_buff) for k, e in ((amp_cols, I4), (k1, e1), (k2, e2))]
    f1, f2 = flecha_mixta(P_A), flecha_mixta(P_B)
    esquema([S0, f1, S1, f2, S2], y, buff=buff)
    return S0, f1, S1, f2, S2


def ejemplo_en_fila(y=0.35, todos=False):
    """La eliminación del ejemplo en fila, con los pivotes en verde: el de la segunda matriz que ya se ha usado y los
    de la tercera; con todos=True, también los que la escena 2 pone en verde al nombrarlos."""
    S0, f1, S1, f2, S2 = tres_amp2(AMP2_B, y)
    comp(S1, 0, 0).set_color(COLOR_PIVOTE)
    pinta_pivotes(S2, U2)
    if todos:
        comp(S0, 0, 0).set_color(COLOR_PIVOTE); comp(S1, 1, 1).set_color(COLOR_PIVOTE)
    return S0, f1, S1, f2, S2


def bloques_clase(f1, f2):
    """Los detalles de las transformaciones de la primera clase y los de la segunda, dentro de las flechas f1 (P_A) y
    f2 (P_B): dos listas."""
    pares = list(zip(f1.bloques, P_A)) + list(zip(f2.bloques, P_B))
    return [b for b, p in pares if p in CLASE1], [b for b, p in pares if p in CLASE2]


def franja_bloque(m, filas, cols, color=COLOR_ESCALAR, buff=0.12):
    """Franja translúcida sobre las componentes de las filas y columnas dadas (desde 0) de una matriz numérica."""
    return franja(VGroup(*[comp(m, i, j) for i in filas for j in cols]), color, buff)


def vector_q(valores, color=COLOR_X, escala=0.7, v_buff=0.8):
    """Un vector en columna con fracciones pequeñas (sus componentes son fórmulas)."""
    v = Matrix([[q_tfrac(x)] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")",
               element_to_mobject_config={"tex_template": myTemplate})
    v.get_entries().set_color(color)
    return v.scale(escala)


def lema_en_fila(y=1.55, font_size=44):
    """La matriz apilada con letras antes y después de la eliminación, la flecha con la secuencia y, debajo, el rótulo
    de la condición: (G0, fs, GF, cond)."""
    G0, GF = colorea(tx(T_APIL0, font_size=font_size), K_APIL0, 20), colorea(tx(T_FIN, font_size=font_size), K_FIN, 30)
    fs = flecha_sec(font_size + 4)
    esquema([G0, fs, GF], y, buff=0.3)
    cond = rotulo("sin sumar la última columna a las demás", "without adding the last column to the others", 30, COLOR_ESCALAR)
    cond.next_to(VGroup(G0, GF), DOWN, buff=0.22).set_x(fs.get_x())
    return G0, fs, GF, cond


def solucion_general(font_size=38):
    """Las piezas de «f = 0 => s = (1/d) w»: (f = 0, flecha, s = w/d)."""
    return (colorea(tx(T_FEQ0, font_size=font_size), {0: COLOR_LD}, 3), tx(r"\Longrightarrow", font_size=font_size),
            colorea(tx(T_S, font_size=font_size), K_S, 6))

# ---- copia de L07-V06 (que lo copió de L07-V05) ----
T_NA0 = r"\nulls{A}=\{\Vect{0}\}"                                                   # 8
K_NA0 = {0: COLOR_CONJ, 2: COLOR_MA}
RG = tr(r"\operatorname{rg}", r"\operatorname{rank}")    # el nombre del rango, como cada edición del libro (L05-V08)
NRG = len(tr("rg", "rank"))                              # y su número de glifos


def na_comb(font_size=36):
    r"""N(A) = {combinaciones lineales de las soluciones especiales}, como el Corolario del libro."""
    m = tx(r"\nulls{A}=\{\text{" + tr("combinaciones lineales de las soluciones especiales",
                                      "linear combinations of the special solutions") + r"}\}", font_size=font_size)
    m[0][0].set_color(COLOR_CONJ); m[0][2].set_color(COLOR_MA)
    return m


def con_rango(antes="", n_antes=0, despues="", n_despues=0, font_size=44):
    """Una fórmula con el rango de la matriz en medio; n_antes y n_despues, los glifos de lo que va delante y detrás.
    La matriz, en naranja."""
    return colorea(tx(antes + RG + r"(\Mat{A})" + despues, font_size=font_size), {n_antes + NRG + 1: COLOR_MA},
                   n_antes + NRG + 3 + n_despues)


# ---- propio de L08-V03 ----
COLOR_P = COLOR_ESCALAR                                    # los parámetros: amarillo
# el último paso del ejemplo de L08-V02: dividir la última columna por su última componente
P_DIV = [(Fraction(1, D_ULT), 4)]
U3, D3 = transforma(U2, P_DIV), transforma(D2, P_DIV)
assert U3 == U2 and D3[:3] == D2[:3] and D3[3] == S_Q + [1]
assert [j for j, c in enumerate(U2) if not any(c)] == [2, 3]              # las columnas nulas de la parte superior
Y_S, Y_E = D3[3], D3[2]                                    # las dos soluciones especiales: acaba en uno, acaba en cero
assert Y_E == [-1, -1, 1, 0] and por(AMP2_B, Y_S) == [0, 0, 0] and por(AMP2_B, Y_E) == [0, 0, 0]
V_ESP = Y_E[:3]                                            # la solución especial de A x = 0
assert por(A2_COLS, V_ESP) == [0, 0, 0] and por(A2_COLS, S_Q) == B2
SOLS_P = [[s + v*p for s, v in zip(S_Q, V_ESP)] for p in (0, 1, 2)]      # las soluciones con p = 0, 1, 2
assert all(por(A2_COLS, x) == B2 for x in SOLS_P) and SOLS_P[0] == S_Q and len({tuple(x) for x in SOLS_P}) == 3

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L08-V03/glifos.py)
T_FINS = (r"\left[\begin{array}{c|c}\Mat{K}&\Vect{0}\\\hline \TrC[{" + SUB_T + r"}]{\Mat{I}}&\Vect{s}"
          + r"\\\hline 0\,\cdots\,0&1\end{array}\right]")                                           # 30
T_CAD = r"\Mat{A}(\Vect{s}+\Vect{v})=\Mat{A}\Vect{s}+\Mat{A}\Vect{v}=\Vect{b}+\Vect{0}=\Vect{b}"     # 18
T_UC, T_Z1 = r"1\cdot z+0\cdot p=z", "z=1"                                                         # 9, 3
T_AV0, T_NANE, T_SVA = r"\Mat{A}\Vect{v}=\Vect{0}", r"\nulls{A}\ne\{\Vect{0}\}", r"\Vect{s}+a\Vect{v}"   # 4, 9, 4
K_FINS = {(7, 17): COLOR_TAU, 18: COLOR_X}
K_CAD = {0: COLOR_MA, 2: COLOR_X, 4: COLOR_X, 7: COLOR_MA, 8: COLOR_X, 10: COLOR_MA, 11: COLOR_X, 13: COLOR_LD, 17: COLOR_LD}
K_UC, K_Z1 = {2: COLOR_P, 6: COLOR_P, 8: COLOR_P}, {0: COLOR_P}
K_AV0, K_NANE, K_SVA = {0: COLOR_MA, 1: COLOR_X}, {0: COLOR_CONJ, 2: COLOR_MA}, {0: COLOR_X, 2: COLOR_P, 3: COLOR_X}


def ejemplo_dividido(y=0.35, escala=ESC_AP, h_buff=1.0, v_buff=0.72, buff=0.2):
    """La fila de la escena 2: la matriz ampliada del ejemplo apilada sobre la identidad, la flecha con la secuencia,
    la matriz apilada pre-escalonada (con sus pivotes en verde), la flecha que divide la última columna por dos y la
    matriz apilada final: (S0, fs, S2, fd, S3)."""
    S0, S2, S3 = [apilada_amp(k, e, escala, h_buff, v_buff) for k, e in ((AMP2_B, I4), (U2, D2), (U3, D3))]
    pinta_pivotes(S2, U2); pinta_pivotes(S3, U3)
    fs, fd = flecha_sec(44), flecha_pr(r"\frac{1}{2}", 4, 44, nl=3)
    esquema([S0, fs, S2, fd, S3], y, buff=buff)
    return S0, fs, S2, fd, S3


def conjunto_soluciones(font_size=40):
    r"""El conjunto de soluciones como el recuadro del libro: {x en R^n | existe v en N(A) tal que x = s + v}. El
    número de glifos cambia con el idioma. Atributos: `s`, `v` (los del final) y `na` (los glifos de «v en N(A)»)."""
    e, t = tr("existe", "there exists"), tr("tal que", "such that")
    m = tx(r"\left\{\Vect{x}\in\R[n]\;\middle|\;\text{" + e + r" }\Vect{v}\in\nulls{A}\text{ " + t
           + r" }\Vect{x}=\Vect{s}+\Vect{v}\right\}", font_size=font_size)
    g, k = m[0], 7 + len(e.replace(" ", ""))               # k: el glifo de v, tras la llave, x, el signo, R^n, la barra (2) y el texto
    assert len(g) == k + 6 + len(t.replace(" ", "")) + 6, (m.tex_string, len(g))
    for i in (1, k, -6, -4, -2):
        g[i].set_color(COLOR_X)
    g[3:5].set_color(COLOR_CONJ); g[k + 2].set_color(COLOR_CONJ); g[k + 4].set_color(COLOR_MA)
    m.s, m.v, m.na = g[-4], g[-2], VGroup(*g[k:k + 6])
    return m


def cadena_directa(font_size=52):
    """A(s + v) = A s + A v = b + 0 = b, con sus colores (18 glifos)."""
    return colorea(tx(T_CAD, font_size=font_size), K_CAD, 18)


def valor_p(k, sol, escala=0.62):
    """«p = k» y la solución que da ese valor del parámetro, en fila."""
    return fila([colorea(tx(f"p={k}", font_size=36), {0: COLOR_P, 2: COLOR_P}, 3), vector_q(sol, COLOR_X, escala, 0.8)], buff=0.2)


def a_la(m, x, y, derecha=False):
    """Coloca m con su borde izquierdo (o derecho) en x, a la altura y."""
    m.move_to([0, y, 0])
    return m.shift((x - (m.get_right() if derecha else m.get_left())[0])*RIGHT)

class L08_V03_ConjuntoDeSoluciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        sel = colorea(tx(T_SEL, font_size=72), K_SEL, 4).move_to([0, 1.3, 0])
        r_c = rotulo("el conjunto de todas las soluciones", "the set of all the solutions", 40, COLOR_CONJ).move_to([0, -0.1, 0])
        r_u = rotulo("una sola solución, o infinitas", "only one solution, or infinitely many", 38).move_to([0, -1.3, 0])
        r_a = rotulo("un algoritmo para resolver el sistema", "an algorithm to solve the system", 38).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""En este vídeo describiremos <bookmark mark='c'/> el conjunto de todas las soluciones <bookmark mark='x'/> de un sistema de ecuaciones lineales. <bookmark mark='u'/> Veremos que un sistema con solución tiene una sola, o infinitas. <bookmark mark='a'/> Y reuniremos los pasos en un algoritmo para resolverlo.""",
                                    """In this video we will describe <bookmark mark='c'/> the set of all the solutions <bookmark mark='x'/> of a system of linear equations. <bookmark mark='u'/> We will see that a system with a solution has only one, or infinitely many. <bookmark mark='a'/> And we will gather the steps into an algorithm to solve it.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_c), run_time=0.6)
            self.wait_until_bookmark("x")
            self.play(FadeIn(sel), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r_u), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(r_a), run_time=0.6)
        self.wait(1.3)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un ejemplo", "An example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, fs, S2, fd, S3 = ejemplo_dividido()
        M0 = pon_barra(matriz_t(AMP2_B, ESC_AP, 1.0, 0.72)).move_to(S0)
        MA, VX, IG, VB = matriz(A2_COLS, escala=0.65), vector_inc(INC2, escala=0.65), tx("=", font_size=40), vector_col(B2, COLOR_LD, 0.65)
        sis = fila([MA, VX, IG, VB], pegados=(0,)).move_to([2.6, 0.5, 0])
        ent_a = VGroup(*[M0.get_rows()[i][j] for i in range(3) for j in range(3)])     # las componentes que vienen de la matriz
        cond = rotulo("sin sumar la última columna a las demás", "without adding the last column to the others", 30, COLOR_ESCALAR).move_to([fs.get_x(), -1.8, 0])
        r_si = rotulo("el sistema tiene solución", "the system has a solution", 32).move_to([S2.get_x(), -2.4, 0])
        c1, sii, pert = colorea(tx(T_SEL, font_size=34), K_SEL, 4), tx(T_SII, font_size=34), colorea(tx(T_PERT, font_size=34), K_PERT, 15)
        fila([c1, sii, pert], buff=0.3).move_to([-3.6, -3.2, 0])
        EV = 0.62
        xeq, xs = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), vector_q(S_Q, COLOR_X, EV, 0.8)
        fila([xeq, xs], buff=0.2).move_to([3.7, -2.6, 0])
        r_sol = rotulo2(["una solución", "del sistema"], ["a solution", "of the system"], 30).next_to(xs, RIGHT, buff=0.35)
        
        with self.voiceover(text=tr("""Tomemos este sistema, <bookmark mark='a'/> con tres ecuaciones y tres incógnitas. <bookmark mark='m'/> Su matriz ampliada tiene las columnas de la matriz de coeficientes <bookmark mark='o'/> y, al final, el opuesto del vector del lado derecho.""",
                                    """Take this system, <bookmark mark='a'/> with three equations and three unknowns. <bookmark mark='m'/> Its augmented matrix has the columns of the coefficient matrix <bookmark mark='o'/> and, at the end, the opposite of the right-hand side vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(sis), run_time=1.0)
            self.wait_until_bookmark("a")
            fa = franja(MA, COLOR_MA)
            self.play(FadeIn(fa), run_time=0.3)
            self.wait_until_bookmark("m")
            self.play(FadeOut(fa), FadeIn(M0.get_brackets()), TransformFromCopy(MA.get_entries(), ent_a), run_time=0.9)
            self.wait_until_bookmark("o")
            self.play(TransformFromCopy(VB.get_entries(), M0.get_columns()[3]), FadeIn(M0.barra), run_time=0.9)
            self.add(M0)
        self.wait(0.6)
        self.play(FadeOut(sis), run_time=0.4)
        
        with self.voiceover(text=tr("""La apilamos <bookmark mark='a'/> sobre la matriz identidad de orden cuatro. <bookmark mark='e'/> Y pre-escalonamos la parte superior con transformaciones elementales, sin sumar la última columna a las demás.""",
                                    """We stack it <bookmark mark='a'/> on top of the identity matrix of order four. <bookmark mark='e'/> And we reduce the upper part to pre-echelon form with elementary operations, without adding the last column to the others.""")) as tracker:
            self.wait_until_bookmark("a")
            se_apila_amp(self, M0, S0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(fs, shift=0.2*RIGHT), FadeIn(cond), run_time=0.6)
            self.wait(max(0.3, tracker.get_remaining_duration() - 2.2))
            self.play(FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La última columna de la parte superior <bookmark mark='n'/> se ha anulado, <bookmark mark='s'/> así que el sistema tiene solución. <bookmark mark='d'/> Debajo de ella, la última componente es un dos.""",
                                    """The last column of the upper part <bookmark mark='n'/> has become a zero column, <bookmark mark='s'/> so the system has a solution. <bookmark mark='d'/> Below it, the last component is a two.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_parte(S2, 3, True, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_si), run_time=0.5)
            self.wait_until_bookmark("d")
            dos = [comp(S2, 6, 3)]
            self.play(FadeOut(fn), run_time=0.25)
            antes = resalta(self, dos, factor=1.5)
        self.wait(0.6)
        suelta(self, dos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Recuerde que las soluciones del sistema <bookmark mark='r'/> corresponden a los vectores del espacio nulo de la matriz ampliada que acaban en uno. <bookmark mark='t'/> Por eso dividimos la última columna por ese dos.""",
                                    """Remember that the solutions of the system <bookmark mark='r'/> correspond to the vectors of the null space of the augmented matrix that end in one. <bookmark mark='t'/> That is why we divide the last column by that two.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(c1), FadeIn(sii), FadeIn(pert), run_time=0.6)
            self.wait_until_bookmark("t")
            ft = franja_columna(S2, 3, COLOR_TAU)
            self.play(FadeIn(ft), FadeIn(fd, shift=0.2*RIGHT), run_time=0.5)
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(FadeOut(ft), FadeIn(S3), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora el vector que queda debajo <bookmark mark='u'/> acaba en uno, <bookmark mark='x'/> y sus tres primeras componentes forman una solución del sistema.""",
                                    """Now the vector left below it <bookmark mark='u'/> ends in one, <bookmark mark='x'/> and its first three components form a solution of the system.""")) as tracker:
            self.wait_until_bookmark("u")
            fx = franja_parte(S3, 3, False, COLOR_X)
            self.play(FadeIn(fx), parte(S3, 3, False).animate.set_color(COLOR_X), run_time=0.4)
            unos = [comp(S3, 6, 3)]
            antes = destaca(self, unos, factor=1.5)
            self.wait_until_bookmark("x")
            suelta(self, unos, antes)
            self.play(FadeIn(xeq), FadeIn(xs.get_brackets()), TransformFromCopy(VGroup(*parte(S3, 3, False)[:3]), xs.get_entries()), run_time=0.9)
            self.add(xs)
            self.play(FadeOut(fx), FadeIn(r_sol), run_time=0.4)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Todas las soluciones del ejemplo", "All the solutions of the example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = pinta_pivotes(apilada_amp(U3, D3, 0.7, 1.05, 0.8), U3).move_to([-5.35, -0.3, 0])
        c1, sii, pert = colorea(tx(T_SEL, font_size=38), K_SEL, 4), tx(T_SII, font_size=38), colorea(tx(T_PERT, font_size=38), K_PERT, 15)
        fila([c1, sii, pert], buff=0.35).move_to([1.5, 2.45, 0])
        EV = 0.6
        u_s = vector_u([q_tfrac(x) for x in Y_S], COLOR_X, EV, 0.8)
        u_e = vector_u(Y_E, COLOR_X, EV, 0.8)
        z, mas, p = tx("z", COLOR_P, 44), tx("+", font_size=44), tx("p", COLOR_P, 44)
        fila([u_s, z, mas, u_e, p], pegados=(0, 3)).move_to([-0.9, 0.5, 0])
        uno = tx("1", COLOR_P, 44).move_to(z)
        l_u = rotulo("última componente:", "last component:", 30).move_to([4.5, 1.15, 0])
        f_u = colorea(tx(T_UC, font_size=38), K_UC, 9).move_to([4.5, 0.5, 0])
        f_z = colorea(tx(T_Z1, font_size=40), K_Z1, 3).move_to([4.5, -0.2, 0])
        r_par = rotulo("parámetro", "parameter", 28, COLOR_P).next_to(p, RIGHT, buff=0.35)
        xeq, xs = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), vector_q(S_Q, COLOR_X, EV, 0.8)
        mas2, xe, p2 = tx("+", font_size=44), vector_col(V_ESP, COLOR_X, EV, v_buff=0.8), tx("p", COLOR_P, 44)
        fila_b = fila([xeq, xs, mas2, xe, p2], pegados=(3,)).move_to([-0.9, -2.2, 0])
        r_tod = rotulo2(["todas las soluciones", "del sistema"], ["all the solutions", "of the system"], 30).next_to(fila_b, RIGHT, buff=0.6)
        r_esp = rotulo(r"solución especial de $\Mat{A}\Vect{x}=\Vect{0}$", r"special solution of $\Mat{A}\Vect{x}=\Vect{0}$", 28, COLOR_X).next_to(xe, DOWN, buff=0.2).align_to(xe, LEFT)
        
        with self.voiceover(text=tr("""Busquemos ahora todas las soluciones. <bookmark mark='s'/> Corresponden a todos los vectores del espacio nulo de la matriz ampliada <bookmark mark='u'/> que acaban en uno.""",
                                    """Let us now look for all the solutions. <bookmark mark='s'/> They correspond to all the vectors of the null space of the augmented matrix <bookmark mark='u'/> that end in one.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), FadeIn(c1), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(sii), FadeIn(pert), run_time=0.6)
            self.wait_until_bookmark("u")
            unos = [pert[0][3]]
            antes = destaca(self, unos, factor=1.5)
        self.wait(0.4)
        suelta(self, unos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='n'/> tiene dos columnas nulas, <bookmark mark='v'/> así que hay dos soluciones especiales: <bookmark mark='a'/> la que acaba en uno, <bookmark mark='b'/> y esta otra, que acaba en cero.""",
                                    """The upper part <bookmark mark='n'/> has two zero columns, <bookmark mark='v'/> so there are two special solutions: <bookmark mark='a'/> the one that ends in one, <bookmark mark='b'/> and this other one, which ends in zero.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = [franja_parte(S, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fn], run_time=0.4)
            self.wait_until_bookmark("v")
            fx = [franja_parte(S, j, False, COLOR_X) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fx], parte(S, 2, False).animate.set_color(COLOR_X), parte(S, 3, False).animate.set_color(COLOR_X), run_time=0.4)
            self.wait_until_bookmark("a")
            nace_u(self, parte(S, 3, False), u_s)
            self.wait_until_bookmark("b")
            nace_u(self, parte(S, 2, False), u_e)
        self.wait(0.4)
        self.play(*[FadeOut(f) for f in fn + fx], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ya vimos que todos los vectores del espacio nulo son combinaciones lineales de las soluciones especiales. Aquí son <bookmark mark='z'/> la primera, multiplicada por un número, <bookmark mark='p'/> más la segunda, multiplicada por otro.""",
                                    """We already saw that all the vectors of the null space are linear combinations of the special solutions. Here they are <bookmark mark='z'/> the first one, multiplied by a number, <bookmark mark='p'/> plus the second one, multiplied by another.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(z), run_time=0.4)
            self.wait_until_bookmark("p")
            self.play(FadeIn(mas), FadeIn(p), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La última componente de esa combinación <bookmark mark='c'/> solo depende del primer número, porque la segunda solución especial acaba en cero.""",
                                    """The last component of that combination <bookmark mark='c'/> depends only on the first number, because the second special solution ends in zero.""")) as tracker:
            self.wait_until_bookmark("c")
            ult = [u_s.get_entries()[3], u_e.get_entries()[3]]
            antes = destaca(self, ult, factor=1.5)
            self.play(FadeIn(l_u), FadeIn(f_u), run_time=0.5)
        self.wait(0.4)
        suelta(self, ult, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para que el vector acabe en uno, <bookmark mark='u'/> ese número tiene que ser un uno. <bookmark mark='q'/> El otro puede ser cualquiera: es un parámetro.""",
                                    """For the vector to end in one, <bookmark mark='u'/> that number has to be a one. <bookmark mark='q'/> The other one can be any number: it is a parameter.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(f_z), run_time=0.4)
            self.play(ReplacementTransform(z, uno), run_time=0.6)
            self.wait_until_bookmark("q")
            ps = [p]
            antes = destaca(self, ps, factor=1.5)
            self.play(FadeIn(r_par), run_time=0.4)
        self.wait(0.4)
        suelta(self, ps, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al quitar la última componente <bookmark mark='x'/> obtenemos todas las soluciones del sistema: <bookmark mark='a'/> la solución que ya teníamos, <bookmark mark='b'/> más un múltiplo cualquiera de este otro vector. <bookmark mark='e'/> Y ese vector es la solución especial del sistema homogéneo de la matriz de coeficientes.""",
                                    """Dropping the last component <bookmark mark='x'/> we get all the solutions of the system: <bookmark mark='a'/> the solution we already had, <bookmark mark='b'/> plus any multiple of this other vector. <bookmark mark='e'/> And that vector is the special solution of the homogeneous system of the coefficient matrix.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(xeq), FadeIn(xs.get_brackets()), TransformFromCopy(VGroup(*u_s.get_entries()[:3]), xs.get_entries()),
                      FadeIn(mas2), FadeIn(xe.get_brackets()), TransformFromCopy(VGroup(*u_e.get_entries()[:3]), xe.get_entries()),
                      TransformFromCopy(p, p2), run_time=1.1)
            self.add(xs, xe)
            self.play(FadeIn(r_tod), run_time=0.4)
            self.wait_until_bookmark("a")
            v1 = [xs]
            antes = destaca(self, v1, factor=1.2)
            self.wait_until_bookmark("b")
            suelta(self, v1, antes)
            v2 = [xe, p2]
            antes = destaca(self, v2, factor=1.2)
            self.wait_until_bookmark("e")
            suelta(self, v2, antes)
            self.play(FadeIn(r_esp), run_time=0.5)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Con cualquier sistema", "With any system"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        GS = colorea(tx(T_FINS, font_size=44), K_FINS, 30).move_to([-5.0, 1.0, 0])
        g = GS[0]
        l_1 = fila([rotulo("bajo la última columna: una solución,", "below the last column: a solution,", 30),
                    colorea(tx(T_AS, font_size=36), K_AS, 4)], buff=0.2).move_to([1.9, 2.3, 0])
        l_2 = rotulo2([r"bajo las columnas nulas de $\Mat{K}$, sin el cero final:", r"soluciones especiales de $\Mat{A}\Vect{x}=\Vect{0}$"],
                      [r"below the zero columns of $\Mat{K}$, without the final zero:", r"special solutions of $\Mat{A}\Vect{x}=\Vect{0}$"], 30, COLOR_X).move_to([1.9, 1.2, 0])
        l_3 = na_comb(30).move_to([1.9, 0.1, 0])
        r_c = fila([rotulo("conjunto de soluciones de", "solution set of", 32), colorea(tx(T_SEL, font_size=38), K_SEL, 4)], buff=0.2).move_to([0, -1.35, 0])
        conj = conjunto_soluciones(tr(42, 36)).move_to([0, -2.45, 0])
        m_c = marco(conj, COLOR_ESCALAR, 0.2)
        
        with self.voiceover(text=tr("""El razonamiento no depende del ejemplo. Tomemos cualquier sistema que tenga solución. <bookmark mark='g'/> Tras la eliminación, y tras dividir la última columna por su última componente, queda esta matriz apilada.""",
                                    """The argument does not depend on the example. Take any system that has a solution. <bookmark mark='g'/> After elimination, and after dividing the last column by its last component, we are left with this stacked matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("g")
            self.play(FadeIn(GS), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El vector que queda bajo la última columna <bookmark mark='s'/> acaba en uno, <bookmark mark='a'/> y da una solución del sistema.""",
                                    """The vector left below the last column <bookmark mark='s'/> ends in one, <bookmark mark='a'/> and it gives a solution of the system.""")) as tracker:
            self.wait_until_bookmark("s")
            ss = [g[18], g[26]]
            antes = destaca(self, ss, factor=1.4)
            self.wait_until_bookmark("a")
            self.play(FadeIn(l_1), run_time=0.5)
        self.wait(0.4)
        suelta(self, ss, antes)
        entero(self, GS)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Los vectores que quedan bajo las columnas nulas de la parte superior <bookmark mark='z'/> acaban en cero. <bookmark mark='e'/> Sin ese cero, son las soluciones especiales del sistema homogéneo de la matriz de coeficientes. <bookmark mark='n'/> Y sus combinaciones lineales forman el espacio nulo de esa matriz.""",
                                    """The vectors left below the zero columns of the upper part <bookmark mark='z'/> end in zero. <bookmark mark='e'/> Without that zero, they are the special solutions of the homogeneous system of the coefficient matrix. <bookmark mark='n'/> And their linear combinations form the null space of that matrix.""")) as tracker:
            self.wait_until_bookmark("z")
            ceros = [VGroup(*g[20:25])]
            antes = resalta(self, ceros, factor=1.3)
            self.wait_until_bookmark("e")
            suelta(self, ceros, antes)
            entero(self, GS)
            self.play(FadeIn(l_2), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(l_3), run_time=0.5)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Como en el ejemplo, los vectores que acaban en uno son la suma del primero y una combinación lineal de los demás. <bookmark mark='c'/> Por tanto, las soluciones del sistema <bookmark mark='x'/> son las sumas de esa solución <bookmark mark='v'/> y un vector cualquiera del espacio nulo de la matriz de coeficientes.""",
                                    """As in the example, the vectors that end in one are the sum of the first one and a linear combination of the others. <bookmark mark='c'/> Therefore, the solutions of the system <bookmark mark='x'/> are the sums of that solution <bookmark mark='v'/> and any vector of the null space of the coefficient matrix.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_c), FadeIn(conj), Create(m_c), run_time=0.8)
            self.wait_until_bookmark("x")
            s1 = [conj.s]
            antes = destaca(self, s1, factor=1.5)
            self.wait_until_bookmark("v")
            suelta(self, s1, antes)
            s2 = [conj.na, conj.v]
            antes = destaca(self, s2, factor=1.15)
        self.wait(0.5)
        suelta(self, s2, antes)
        entero(self, conj)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sumar un vector del espacio nulo", "Adding a vector of the null space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        conj = conjunto_soluciones(tr(38, 32)).move_to([0, 2.25, 0])
        h1, r_y, h2 = colorea(tx(T_AS, font_size=44), K_AS, 4), rotulo("y", "and", 34), colorea(tx(T_AV0, font_size=44), K_AV0, 4)
        fila([h1, r_y, h2], buff=0.6).move_to([0, 1.0, 0])
        cad = cadena_directa(52).move_to([0, -0.4, 0])
        g = cad[0]
        r_d = rotulo("propiedad distributiva", "distributive property", 28).next_to(g[6], DOWN, buff=0.45)
        
        with self.voiceover(text=tr("""Una parte de este resultado se puede demostrar directamente. <bookmark mark='h'/> Tomemos una solución del sistema <bookmark mark='n'/> y un vector del espacio nulo de la matriz de coeficientes. <bookmark mark='m'/> Y multipliquemos la matriz por su suma.""",
                                    """One part of this result can be proved directly. <bookmark mark='h'/> Take a solution of the system <bookmark mark='n'/> and a vector of the null space of the coefficient matrix. <bookmark mark='m'/> And let us multiply the matrix by their sum.""")) as tracker:
            self.play(Write(cabecera), FadeIn(conj), run_time=1.0)
            self.wait_until_bookmark("h")
            self.play(FadeIn(h1), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_y), FadeIn(h2), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(VGroup(*g[0:6])), run_time=0.6)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Vect{s}+\Vect{v}$ es otra solución del sistema.", r"Prove that $\Vect{s}+\Vect{v}$ is another solution of the system."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la suma de estos dos vectores es otra solución del sistema.",
                                                 "Pause the video and try to prove that the sum of these two vectors is another solution of the system."))
        
        with self.voiceover(text=tr("""Por la propiedad distributiva del producto de una matriz por un vector, <bookmark mark='d'/> podemos multiplicar la matriz por cada sumando.""",
                                    """By the distributive property of the product of a matrix by a vector, <bookmark mark='d'/> we can multiply the matrix by each term.""")) as tracker:
            self.play(FadeIn(r_d), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(TransformFromCopy(g[0], g[7]), TransformFromCopy(g[0], g[10]), TransformFromCopy(g[2], g[8]),
                      TransformFromCopy(g[3], g[9]), TransformFromCopy(g[4], g[11]), FadeIn(g[6]), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El primer producto <bookmark mark='b'/> es el vector del lado derecho, porque el primer vector es una solución. <bookmark mark='z'/> Y el segundo es el vector nulo, porque el segundo vector pertenece al espacio nulo.""",
                                    """The first product <bookmark mark='b'/> is the right-hand side vector, because the first vector is a solution. <bookmark mark='z'/> And the second one is the zero vector, because the second vector belongs to the null space.""")) as tracker:
            self.wait_until_bookmark("b")
            hs = [h1]
            antes = destaca(self, hs, factor=1.25)
            self.play(FadeIn(g[12]), FadeTransform(VGroup(g[7], g[8]).copy(), g[13]), run_time=0.8)
            self.wait_until_bookmark("z")
            suelta(self, hs, antes)
            hs = [h2]
            antes = destaca(self, hs, factor=1.25)
            self.play(FadeIn(g[14]), FadeTransform(VGroup(g[10], g[11]).copy(), g[15]), run_time=0.8)
        self.wait(0.4)
        suelta(self, hs, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sumar el vector nulo no cambia nada. <bookmark mark='r'/> Así pues, la suma es otra solución del sistema. <bookmark mark='c'/> Y la eliminación nos ha enseñado que no hay más soluciones que estas.""",
                                    """Adding the zero vector changes nothing. <bookmark mark='r'/> So the sum is another solution of the system. <bookmark mark='c'/> And elimination has shown us that there are no other solutions.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(g[16]), TransformFromCopy(g[13], g[17]), run_time=0.7)
            entero(self, cad)
            ext = [VGroup(*g[0:6]), g[17]]
            antes = destaca(self, ext, factor=1.25)
            self.wait_until_bookmark("c")
            suelta(self, ext, antes)
            cs = [conj]
            antes = destaca(self, cs, factor=1.08)
        self.wait(0.5)
        suelta(self, cs, antes)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una solución o infinitas", "One solution or infinitely many"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EV, YE = 0.62, 1.6
        xeq, xs = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), vector_q(S_Q, COLOR_X, EV, 0.8)
        mas, xe, p = tx("+", font_size=44), vector_col(V_ESP, COLOR_X, EV, v_buff=0.8), tx("p", COLOR_P, 44)
        a_la(fila([xeq, xs, mas, xe, p], pegados=(3,)), -6.5, YE)
        vals = [valor_p(k, sol).move_to([x, YE, 0]) for k, sol, x in zip((0, 1, 2), SOLS_P, (-0.2, 2.4, 5.2))]
        XC, XI, XR, XN = -3.6, -3.1, -2.6, 1.9          # condición (borde derecho), flecha, resultado y nombre (borde izquierdo)
        YU, YI, YP, YN = -0.45, -1.3, -2.05, -3.0       # solución única, infinitas, sus parámetros, sin solución
        na0 = a_la(colorea(tx(T_NA0, font_size=40), K_NA0, 8), XC, YU, derecha=True)
        nane = a_la(colorea(tx(T_NANE, font_size=40), K_NANE, 9), XC, YI, derecha=True)
        imp1, imp2 = [tx(r"\Longrightarrow", font_size=40).move_to([XI, y, 0]) for y in (YU, YI)]
        r_un = a_la(rotulo("la solución es única", "the solution is unique", 34, WHITE), XR, YU)
        r_inf = a_la(rotulo("infinitas soluciones", "infinitely many solutions", 34, WHITE), XR, YI)
        sva = a_la(colorea(tx(T_SVA, font_size=40), K_SVA, 4), XR, YP)
        r_par = a_la(fila([rotulo("parámetros:", "parameters:", 30, COLOR_P), con_rango("n-", 2, font_size=36)], buff=0.25), XN, YP)
        r_sin = a_la(rotulo("sin solución", "no solution", 34, COLOR_NO), XR, YN)
        n_det = a_la(Tex(tr("compatible", "consistent"), tr(" determinado", ", determinate"), tex_template=myTemplate, font_size=32).set_color(COLOR_ESCALAR), XN, YU)
        n_ind = a_la(Tex(tr("compatible", "consistent"), tr(" indeterminado", ", indeterminate"), tex_template=myTemplate, font_size=32).set_color(COLOR_ESCALAR), XN, YI)
        n_inc = a_la(rotulo("incompatible", "inconsistent", 32, COLOR_ESCALAR), XN, YN)
        
        with self.voiceover(text=tr("""En el ejemplo, <bookmark mark='p'/> cada valor del parámetro da una solución distinta. <bookmark mark='a'/> Con cero obtenemos la primera que encontramos; <bookmark mark='b'/> con uno, otra; <bookmark mark='c'/> y con dos, otra más. Hay infinitas.""",
                                    """In the example, <bookmark mark='p'/> each value of the parameter gives a different solution. <bookmark mark='a'/> With zero we get the first one we found; <bookmark mark='b'/> with one, another; <bookmark mark='c'/> and with two, yet another. There are infinitely many.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(xeq, xs, mas, xe, p)), run_time=1.0)
            self.wait_until_bookmark("p")
            ps = [p]
            antes = destaca(self, ps, factor=1.5)
            self.wait_until_bookmark("a")
            suelta(self, ps, antes)
            self.play(FadeIn(vals[0]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(vals[1]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(vals[2]), run_time=0.5)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Con cualquier sistema que tenga solución hay dos posibilidades. Si la forma pre-escalonada de la matriz de coeficientes no tiene columnas nulas, no hay soluciones especiales. <bookmark mark='n'/> Entonces su espacio nulo solo contiene al vector nulo, <bookmark mark='u'/> y la solución es única.""",
                                    """With any system that has a solution there are two possibilities. If the pre-echelon form of the coefficient matrix has no zero columns, there are no special solutions. <bookmark mark='n'/> Then its null space contains only the zero vector, <bookmark mark='u'/> and the solution is unique.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(na0), run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(imp1), FadeIn(r_un), run_time=0.5)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Y si tiene columnas nulas, <bookmark mark='n'/> hay al menos una solución especial, que no es el vector nulo. <bookmark mark='m'/> Al sumar a una solución cada uno de sus múltiplos obtenemos soluciones distintas, <bookmark mark='i'/> así que hay infinitas.""",
                                    """And if it does have zero columns, <bookmark mark='n'/> there is at least one special solution, which is not the zero vector. <bookmark mark='m'/> Adding each of its multiples to a solution we get different solutions, <bookmark mark='i'/> so there are infinitely many.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nane), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(sva), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(imp2), FadeIn(r_inf), run_time=0.5)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Para describirlas todas usamos un parámetro por cada solución especial. <bookmark mark='r'/> Y ya vimos que su número es el número de columnas menos el rango.""",
                                    """To describe them all we use one parameter for each special solution. <bookmark mark='r'/> And we already saw that their number is the number of columns minus the rank.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_par), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Estos casos tienen nombre. Un sistema sin solución <bookmark mark='x'/> se llama incompatible. <bookmark mark='c'/> Un sistema con solución se llama compatible: <bookmark mark='d'/> determinado si la solución es única, <bookmark mark='i'/> e indeterminado si hay más de una.""",
                                    """These cases have names. A system with no solution <bookmark mark='x'/> is called inconsistent. <bookmark mark='c'/> A system with a solution is called consistent: <bookmark mark='d'/> determinate if the solution is unique, <bookmark mark='i'/> and indeterminate if there is more than one.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(r_sin), FadeIn(n_inc), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(n_det[0]), FadeIn(n_ind[0]), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(n_det[1]), run_time=0.4)
            self.wait_until_bookmark("i")
            self.play(FadeIn(n_ind[1]), run_time=0.4)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen: el algoritmo", "Key Takeaways: the algorithm"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        G0, fs, GF, cond = lema_en_fila(1.8, 40)
        XL = -5.2
        fne, imp_n = colorea(tx(T_FNE0, font_size=38), {0: COLOR_NO}, 4), tx(r"\Longrightarrow", font_size=38)
        r_no = rotulo("el sistema no tiene solución", "the system has no solution", 32, COLOR_NO)
        a_la(fila([fne, imp_n, r_no], buff=0.3), XL, -0.35)
        feq, imp, seq = solucion_general(38)
        r_es = rotulo("da una solución", "gives a solution", 32)
        a_la(fila([feq, imp, seq, r_es], buff=0.3), XL, -1.2)
        r_t, conj = rotulo("todas las soluciones:", "all the solutions:", 32), conjunto_soluciones(tr(34, 30))
        a_la(fila([r_t, conj], buff=0.3), XL, -2.15)
        r_u = rotulo(r"$\Mat{K}$ sin columnas nulas: solución única", r"$\Mat{K}$ with no zero columns: unique solution", 30)
        r_i = rotulo(r"$\Mat{K}$ con columnas nulas: infinitas soluciones", r"$\Mat{K}$ with zero columns: infinitely many solutions", 30)
        fila([r_u, r_i], buff=0.9).move_to([0, -3.05, 0])
        
        with self.voiceover(text=tr("""Reunamos los pasos en un algoritmo. <bookmark mark='a'/> Apilamos la matriz ampliada sobre la identidad, <bookmark mark='e'/> y pre-escalonamos la parte superior sin sumar la última columna a las demás.""",
                                    """Let us gather the steps into an algorithm. <bookmark mark='a'/> We stack the augmented matrix on top of the identity, <bookmark mark='e'/> and we reduce the upper part to pre-echelon form without adding the last column to the others.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(G0), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(fs, shift=0.3*RIGHT), FadeIn(cond), FadeIn(GF), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si la última columna de la parte superior <bookmark mark='f'/> no se anula, <bookmark mark='n'/> el sistema no tiene solución.""",
                                    """If the last column of the upper part <bookmark mark='f'/> does not become zero, <bookmark mark='n'/> the system has no solution.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fne), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeIn(imp_n), FadeIn(r_no), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si se anula, <bookmark mark='g'/> dividimos la última columna por su última componente, <bookmark mark='s'/> y el vector que queda debajo da una solución.""",
                                    """If it does become zero, <bookmark mark='g'/> we divide the last column by its last component, <bookmark mark='s'/> and the vector left below it gives a solution.""")) as tracker:
            self.play(FadeIn(feq), run_time=0.4)
            self.wait_until_bookmark("g")
            ds = [GF[0][26]]
            antes = destaca(self, ds, factor=1.5)
            self.wait_until_bookmark("s")
            suelta(self, ds, antes)
            self.play(FadeIn(imp), FadeIn(seq), FadeIn(r_es), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Todas las soluciones <bookmark mark='c'/> son las sumas de esa solución y un vector del espacio nulo de la matriz de coeficientes. <bookmark mark='k'/> Y ese espacio nulo lo forman las combinaciones lineales de las soluciones especiales, que quedan bajo las columnas nulas.""",
                                    """All the solutions <bookmark mark='c'/> are the sums of that solution and a vector of the null space of the coefficient matrix. <bookmark mark='k'/> And that null space is formed by the linear combinations of the special solutions, which are left below the zero columns.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_t), FadeIn(conj), run_time=0.6)
            self.wait_until_bookmark("k")
            ks = [GF[0][3], VGroup(*GF[0][7:17])]
            antes = destaca(self, ks, factor=1.3)
        self.wait(0.4)
        suelta(self, ks, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si no hay columnas nulas, <bookmark mark='u'/> la solución es única. <bookmark mark='i'/> Y si las hay, el sistema tiene infinitas soluciones.""",
                                    """If there are no zero columns, <bookmark mark='u'/> the solution is unique. <bookmark mark='i'/> And if there are, the system has infinitely many solutions.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(r_u), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(r_i), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que el rango de la matriz de coeficientes y el de la matriz ampliada bastan para conocer el número de soluciones de un sistema.""",
                                    """In the next video we will see that the rank of the coefficient matrix and the rank of the augmented matrix are enough to know the number of solutions of a system.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L08_V03_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L08_V03_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        sel = colorea(tx(T_SEL, font_size=72), K_SEL, 4).move_to([0, 1.3, 0])
        r_c = rotulo("el conjunto de todas las soluciones", "the set of all the solutions", 40, COLOR_CONJ).move_to([0, -0.1, 0])
        r_u = rotulo("una sola solución, o infinitas", "only one solution, or infinitely many", 38).move_to([0, -1.3, 0])
        r_a = rotulo("un algoritmo para resolver el sistema", "an algorithm to solve the system", 38).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""En este vídeo describiremos <bookmark mark='c'/> el conjunto de todas las soluciones <bookmark mark='x'/> de un sistema de ecuaciones lineales. <bookmark mark='u'/> Veremos que un sistema con solución tiene una sola, o infinitas. <bookmark mark='a'/> Y reuniremos los pasos en un algoritmo para resolverlo.""",
                                    """In this video we will describe <bookmark mark='c'/> the set of all the solutions <bookmark mark='x'/> of a system of linear equations. <bookmark mark='u'/> We will see that a system with a solution has only one, or infinitely many. <bookmark mark='a'/> And we will gather the steps into an algorithm to solve it.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_c), run_time=0.6)
            self.wait_until_bookmark("x")
            self.play(FadeIn(sel), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r_u), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(r_a), run_time=0.6)
        self.wait(1.3)   # entre escenas

class L08_V03_E02_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un ejemplo", "An example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, fs, S2, fd, S3 = ejemplo_dividido()
        M0 = pon_barra(matriz_t(AMP2_B, ESC_AP, 1.0, 0.72)).move_to(S0)
        MA, VX, IG, VB = matriz(A2_COLS, escala=0.65), vector_inc(INC2, escala=0.65), tx("=", font_size=40), vector_col(B2, COLOR_LD, 0.65)
        sis = fila([MA, VX, IG, VB], pegados=(0,)).move_to([2.6, 0.5, 0])
        ent_a = VGroup(*[M0.get_rows()[i][j] for i in range(3) for j in range(3)])     # las componentes que vienen de la matriz
        cond = rotulo("sin sumar la última columna a las demás", "without adding the last column to the others", 30, COLOR_ESCALAR).move_to([fs.get_x(), -1.8, 0])
        r_si = rotulo("el sistema tiene solución", "the system has a solution", 32).move_to([S2.get_x(), -2.4, 0])
        c1, sii, pert = colorea(tx(T_SEL, font_size=34), K_SEL, 4), tx(T_SII, font_size=34), colorea(tx(T_PERT, font_size=34), K_PERT, 15)
        fila([c1, sii, pert], buff=0.3).move_to([-3.6, -3.2, 0])
        EV = 0.62
        xeq, xs = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), vector_q(S_Q, COLOR_X, EV, 0.8)
        fila([xeq, xs], buff=0.2).move_to([3.7, -2.6, 0])
        r_sol = rotulo2(["una solución", "del sistema"], ["a solution", "of the system"], 30).next_to(xs, RIGHT, buff=0.35)
        
        with self.voiceover(text=tr("""Tomemos este sistema, <bookmark mark='a'/> con tres ecuaciones y tres incógnitas. <bookmark mark='m'/> Su matriz ampliada tiene las columnas de la matriz de coeficientes <bookmark mark='o'/> y, al final, el opuesto del vector del lado derecho.""",
                                    """Take this system, <bookmark mark='a'/> with three equations and three unknowns. <bookmark mark='m'/> Its augmented matrix has the columns of the coefficient matrix <bookmark mark='o'/> and, at the end, the opposite of the right-hand side vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(sis), run_time=1.0)
            self.wait_until_bookmark("a")
            fa = franja(MA, COLOR_MA)
            self.play(FadeIn(fa), run_time=0.3)
            self.wait_until_bookmark("m")
            self.play(FadeOut(fa), FadeIn(M0.get_brackets()), TransformFromCopy(MA.get_entries(), ent_a), run_time=0.9)
            self.wait_until_bookmark("o")
            self.play(TransformFromCopy(VB.get_entries(), M0.get_columns()[3]), FadeIn(M0.barra), run_time=0.9)
            self.add(M0)
        self.wait(0.6)
        self.play(FadeOut(sis), run_time=0.4)
        
        with self.voiceover(text=tr("""La apilamos <bookmark mark='a'/> sobre la matriz identidad de orden cuatro. <bookmark mark='e'/> Y pre-escalonamos la parte superior con transformaciones elementales, sin sumar la última columna a las demás.""",
                                    """We stack it <bookmark mark='a'/> on top of the identity matrix of order four. <bookmark mark='e'/> And we reduce the upper part to pre-echelon form with elementary operations, without adding the last column to the others.""")) as tracker:
            self.wait_until_bookmark("a")
            se_apila_amp(self, M0, S0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(fs, shift=0.2*RIGHT), FadeIn(cond), run_time=0.6)
            self.wait(max(0.3, tracker.get_remaining_duration() - 2.2))
            self.play(FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La última columna de la parte superior <bookmark mark='n'/> se ha anulado, <bookmark mark='s'/> así que el sistema tiene solución. <bookmark mark='d'/> Debajo de ella, la última componente es un dos.""",
                                    """The last column of the upper part <bookmark mark='n'/> has become a zero column, <bookmark mark='s'/> so the system has a solution. <bookmark mark='d'/> Below it, the last component is a two.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_parte(S2, 3, True, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_si), run_time=0.5)
            self.wait_until_bookmark("d")
            dos = [comp(S2, 6, 3)]
            self.play(FadeOut(fn), run_time=0.25)
            antes = resalta(self, dos, factor=1.5)
        self.wait(0.6)
        suelta(self, dos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Recuerde que las soluciones del sistema <bookmark mark='r'/> corresponden a los vectores del espacio nulo de la matriz ampliada que acaban en uno. <bookmark mark='t'/> Por eso dividimos la última columna por ese dos.""",
                                    """Remember that the solutions of the system <bookmark mark='r'/> correspond to the vectors of the null space of the augmented matrix that end in one. <bookmark mark='t'/> That is why we divide the last column by that two.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(c1), FadeIn(sii), FadeIn(pert), run_time=0.6)
            self.wait_until_bookmark("t")
            ft = franja_columna(S2, 3, COLOR_TAU)
            self.play(FadeIn(ft), FadeIn(fd, shift=0.2*RIGHT), run_time=0.5)
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(FadeOut(ft), FadeIn(S3), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora el vector que queda debajo <bookmark mark='u'/> acaba en uno, <bookmark mark='x'/> y sus tres primeras componentes forman una solución del sistema.""",
                                    """Now the vector left below it <bookmark mark='u'/> ends in one, <bookmark mark='x'/> and its first three components form a solution of the system.""")) as tracker:
            self.wait_until_bookmark("u")
            fx = franja_parte(S3, 3, False, COLOR_X)
            self.play(FadeIn(fx), parte(S3, 3, False).animate.set_color(COLOR_X), run_time=0.4)
            unos = [comp(S3, 6, 3)]
            antes = destaca(self, unos, factor=1.5)
            self.wait_until_bookmark("x")
            suelta(self, unos, antes)
            self.play(FadeIn(xeq), FadeIn(xs.get_brackets()), TransformFromCopy(VGroup(*parte(S3, 3, False)[:3]), xs.get_entries()), run_time=0.9)
            self.add(xs)
            self.play(FadeOut(fx), FadeIn(r_sol), run_time=0.4)
        self.wait(1.5)   # entre escenas

class L08_V03_E03_TodasLasSoluciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Todas las soluciones del ejemplo", "All the solutions of the example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = pinta_pivotes(apilada_amp(U3, D3, 0.7, 1.05, 0.8), U3).move_to([-5.35, -0.3, 0])
        c1, sii, pert = colorea(tx(T_SEL, font_size=38), K_SEL, 4), tx(T_SII, font_size=38), colorea(tx(T_PERT, font_size=38), K_PERT, 15)
        fila([c1, sii, pert], buff=0.35).move_to([1.5, 2.45, 0])
        EV = 0.6
        u_s = vector_u([q_tfrac(x) for x in Y_S], COLOR_X, EV, 0.8)
        u_e = vector_u(Y_E, COLOR_X, EV, 0.8)
        z, mas, p = tx("z", COLOR_P, 44), tx("+", font_size=44), tx("p", COLOR_P, 44)
        fila([u_s, z, mas, u_e, p], pegados=(0, 3)).move_to([-0.9, 0.5, 0])
        uno = tx("1", COLOR_P, 44).move_to(z)
        l_u = rotulo("última componente:", "last component:", 30).move_to([4.5, 1.15, 0])
        f_u = colorea(tx(T_UC, font_size=38), K_UC, 9).move_to([4.5, 0.5, 0])
        f_z = colorea(tx(T_Z1, font_size=40), K_Z1, 3).move_to([4.5, -0.2, 0])
        r_par = rotulo("parámetro", "parameter", 28, COLOR_P).next_to(p, RIGHT, buff=0.35)
        xeq, xs = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), vector_q(S_Q, COLOR_X, EV, 0.8)
        mas2, xe, p2 = tx("+", font_size=44), vector_col(V_ESP, COLOR_X, EV, v_buff=0.8), tx("p", COLOR_P, 44)
        fila_b = fila([xeq, xs, mas2, xe, p2], pegados=(3,)).move_to([-0.9, -2.2, 0])
        r_tod = rotulo2(["todas las soluciones", "del sistema"], ["all the solutions", "of the system"], 30).next_to(fila_b, RIGHT, buff=0.6)
        r_esp = rotulo(r"solución especial de $\Mat{A}\Vect{x}=\Vect{0}$", r"special solution of $\Mat{A}\Vect{x}=\Vect{0}$", 28, COLOR_X).next_to(xe, DOWN, buff=0.2).align_to(xe, LEFT)
        
        with self.voiceover(text=tr("""Busquemos ahora todas las soluciones. <bookmark mark='s'/> Corresponden a todos los vectores del espacio nulo de la matriz ampliada <bookmark mark='u'/> que acaban en uno.""",
                                    """Let us now look for all the solutions. <bookmark mark='s'/> They correspond to all the vectors of the null space of the augmented matrix <bookmark mark='u'/> that end in one.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), FadeIn(c1), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(sii), FadeIn(pert), run_time=0.6)
            self.wait_until_bookmark("u")
            unos = [pert[0][3]]
            antes = destaca(self, unos, factor=1.5)
        self.wait(0.4)
        suelta(self, unos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='n'/> tiene dos columnas nulas, <bookmark mark='v'/> así que hay dos soluciones especiales: <bookmark mark='a'/> la que acaba en uno, <bookmark mark='b'/> y esta otra, que acaba en cero.""",
                                    """The upper part <bookmark mark='n'/> has two zero columns, <bookmark mark='v'/> so there are two special solutions: <bookmark mark='a'/> the one that ends in one, <bookmark mark='b'/> and this other one, which ends in zero.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = [franja_parte(S, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fn], run_time=0.4)
            self.wait_until_bookmark("v")
            fx = [franja_parte(S, j, False, COLOR_X) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fx], parte(S, 2, False).animate.set_color(COLOR_X), parte(S, 3, False).animate.set_color(COLOR_X), run_time=0.4)
            self.wait_until_bookmark("a")
            nace_u(self, parte(S, 3, False), u_s)
            self.wait_until_bookmark("b")
            nace_u(self, parte(S, 2, False), u_e)
        self.wait(0.4)
        self.play(*[FadeOut(f) for f in fn + fx], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ya vimos que todos los vectores del espacio nulo son combinaciones lineales de las soluciones especiales. Aquí son <bookmark mark='z'/> la primera, multiplicada por un número, <bookmark mark='p'/> más la segunda, multiplicada por otro.""",
                                    """We already saw that all the vectors of the null space are linear combinations of the special solutions. Here they are <bookmark mark='z'/> the first one, multiplied by a number, <bookmark mark='p'/> plus the second one, multiplied by another.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(z), run_time=0.4)
            self.wait_until_bookmark("p")
            self.play(FadeIn(mas), FadeIn(p), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La última componente de esa combinación <bookmark mark='c'/> solo depende del primer número, porque la segunda solución especial acaba en cero.""",
                                    """The last component of that combination <bookmark mark='c'/> depends only on the first number, because the second special solution ends in zero.""")) as tracker:
            self.wait_until_bookmark("c")
            ult = [u_s.get_entries()[3], u_e.get_entries()[3]]
            antes = destaca(self, ult, factor=1.5)
            self.play(FadeIn(l_u), FadeIn(f_u), run_time=0.5)
        self.wait(0.4)
        suelta(self, ult, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para que el vector acabe en uno, <bookmark mark='u'/> ese número tiene que ser un uno. <bookmark mark='q'/> El otro puede ser cualquiera: es un parámetro.""",
                                    """For the vector to end in one, <bookmark mark='u'/> that number has to be a one. <bookmark mark='q'/> The other one can be any number: it is a parameter.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(f_z), run_time=0.4)
            self.play(ReplacementTransform(z, uno), run_time=0.6)
            self.wait_until_bookmark("q")
            ps = [p]
            antes = destaca(self, ps, factor=1.5)
            self.play(FadeIn(r_par), run_time=0.4)
        self.wait(0.4)
        suelta(self, ps, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al quitar la última componente <bookmark mark='x'/> obtenemos todas las soluciones del sistema: <bookmark mark='a'/> la solución que ya teníamos, <bookmark mark='b'/> más un múltiplo cualquiera de este otro vector. <bookmark mark='e'/> Y ese vector es la solución especial del sistema homogéneo de la matriz de coeficientes.""",
                                    """Dropping the last component <bookmark mark='x'/> we get all the solutions of the system: <bookmark mark='a'/> the solution we already had, <bookmark mark='b'/> plus any multiple of this other vector. <bookmark mark='e'/> And that vector is the special solution of the homogeneous system of the coefficient matrix.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(xeq), FadeIn(xs.get_brackets()), TransformFromCopy(VGroup(*u_s.get_entries()[:3]), xs.get_entries()),
                      FadeIn(mas2), FadeIn(xe.get_brackets()), TransformFromCopy(VGroup(*u_e.get_entries()[:3]), xe.get_entries()),
                      TransformFromCopy(p, p2), run_time=1.1)
            self.add(xs, xe)
            self.play(FadeIn(r_tod), run_time=0.4)
            self.wait_until_bookmark("a")
            v1 = [xs]
            antes = destaca(self, v1, factor=1.2)
            self.wait_until_bookmark("b")
            suelta(self, v1, antes)
            v2 = [xe, p2]
            antes = destaca(self, v2, factor=1.2)
            self.wait_until_bookmark("e")
            suelta(self, v2, antes)
            self.play(FadeIn(r_esp), run_time=0.5)
        self.wait(1.5)   # entre escenas

class L08_V03_E04_CualquierSistema(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Con cualquier sistema", "With any system"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        GS = colorea(tx(T_FINS, font_size=44), K_FINS, 30).move_to([-5.0, 1.0, 0])
        g = GS[0]
        l_1 = fila([rotulo("bajo la última columna: una solución,", "below the last column: a solution,", 30),
                    colorea(tx(T_AS, font_size=36), K_AS, 4)], buff=0.2).move_to([1.9, 2.3, 0])
        l_2 = rotulo2([r"bajo las columnas nulas de $\Mat{K}$, sin el cero final:", r"soluciones especiales de $\Mat{A}\Vect{x}=\Vect{0}$"],
                      [r"below the zero columns of $\Mat{K}$, without the final zero:", r"special solutions of $\Mat{A}\Vect{x}=\Vect{0}$"], 30, COLOR_X).move_to([1.9, 1.2, 0])
        l_3 = na_comb(30).move_to([1.9, 0.1, 0])
        r_c = fila([rotulo("conjunto de soluciones de", "solution set of", 32), colorea(tx(T_SEL, font_size=38), K_SEL, 4)], buff=0.2).move_to([0, -1.35, 0])
        conj = conjunto_soluciones(tr(42, 36)).move_to([0, -2.45, 0])
        m_c = marco(conj, COLOR_ESCALAR, 0.2)
        
        with self.voiceover(text=tr("""El razonamiento no depende del ejemplo. Tomemos cualquier sistema que tenga solución. <bookmark mark='g'/> Tras la eliminación, y tras dividir la última columna por su última componente, queda esta matriz apilada.""",
                                    """The argument does not depend on the example. Take any system that has a solution. <bookmark mark='g'/> After elimination, and after dividing the last column by its last component, we are left with this stacked matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("g")
            self.play(FadeIn(GS), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El vector que queda bajo la última columna <bookmark mark='s'/> acaba en uno, <bookmark mark='a'/> y da una solución del sistema.""",
                                    """The vector left below the last column <bookmark mark='s'/> ends in one, <bookmark mark='a'/> and it gives a solution of the system.""")) as tracker:
            self.wait_until_bookmark("s")
            ss = [g[18], g[26]]
            antes = destaca(self, ss, factor=1.4)
            self.wait_until_bookmark("a")
            self.play(FadeIn(l_1), run_time=0.5)
        self.wait(0.4)
        suelta(self, ss, antes)
        entero(self, GS)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Los vectores que quedan bajo las columnas nulas de la parte superior <bookmark mark='z'/> acaban en cero. <bookmark mark='e'/> Sin ese cero, son las soluciones especiales del sistema homogéneo de la matriz de coeficientes. <bookmark mark='n'/> Y sus combinaciones lineales forman el espacio nulo de esa matriz.""",
                                    """The vectors left below the zero columns of the upper part <bookmark mark='z'/> end in zero. <bookmark mark='e'/> Without that zero, they are the special solutions of the homogeneous system of the coefficient matrix. <bookmark mark='n'/> And their linear combinations form the null space of that matrix.""")) as tracker:
            self.wait_until_bookmark("z")
            ceros = [VGroup(*g[20:25])]
            antes = resalta(self, ceros, factor=1.3)
            self.wait_until_bookmark("e")
            suelta(self, ceros, antes)
            entero(self, GS)
            self.play(FadeIn(l_2), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(l_3), run_time=0.5)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Como en el ejemplo, los vectores que acaban en uno son la suma del primero y una combinación lineal de los demás. <bookmark mark='c'/> Por tanto, las soluciones del sistema <bookmark mark='x'/> son las sumas de esa solución <bookmark mark='v'/> y un vector cualquiera del espacio nulo de la matriz de coeficientes.""",
                                    """As in the example, the vectors that end in one are the sum of the first one and a linear combination of the others. <bookmark mark='c'/> Therefore, the solutions of the system <bookmark mark='x'/> are the sums of that solution <bookmark mark='v'/> and any vector of the null space of the coefficient matrix.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_c), FadeIn(conj), Create(m_c), run_time=0.8)
            self.wait_until_bookmark("x")
            s1 = [conj.s]
            antes = destaca(self, s1, factor=1.5)
            self.wait_until_bookmark("v")
            suelta(self, s1, antes)
            s2 = [conj.na, conj.v]
            antes = destaca(self, s2, factor=1.15)
        self.wait(0.5)
        suelta(self, s2, antes)
        entero(self, conj)
        self.wait(1.5)   # entre escenas

class L08_V03_E05_SumaDirecta(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sumar un vector del espacio nulo", "Adding a vector of the null space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        conj = conjunto_soluciones(tr(38, 32)).move_to([0, 2.25, 0])
        h1, r_y, h2 = colorea(tx(T_AS, font_size=44), K_AS, 4), rotulo("y", "and", 34), colorea(tx(T_AV0, font_size=44), K_AV0, 4)
        fila([h1, r_y, h2], buff=0.6).move_to([0, 1.0, 0])
        cad = cadena_directa(52).move_to([0, -0.4, 0])
        g = cad[0]
        r_d = rotulo("propiedad distributiva", "distributive property", 28).next_to(g[6], DOWN, buff=0.45)
        
        with self.voiceover(text=tr("""Una parte de este resultado se puede demostrar directamente. <bookmark mark='h'/> Tomemos una solución del sistema <bookmark mark='n'/> y un vector del espacio nulo de la matriz de coeficientes. <bookmark mark='m'/> Y multipliquemos la matriz por su suma.""",
                                    """One part of this result can be proved directly. <bookmark mark='h'/> Take a solution of the system <bookmark mark='n'/> and a vector of the null space of the coefficient matrix. <bookmark mark='m'/> And let us multiply the matrix by their sum.""")) as tracker:
            self.play(Write(cabecera), FadeIn(conj), run_time=1.0)
            self.wait_until_bookmark("h")
            self.play(FadeIn(h1), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_y), FadeIn(h2), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(VGroup(*g[0:6])), run_time=0.6)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Vect{s}+\Vect{v}$ es otra solución del sistema.", r"Prove that $\Vect{s}+\Vect{v}$ is another solution of the system."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la suma de estos dos vectores es otra solución del sistema.",
                                                 "Pause the video and try to prove that the sum of these two vectors is another solution of the system."))
        
        with self.voiceover(text=tr("""Por la propiedad distributiva del producto de una matriz por un vector, <bookmark mark='d'/> podemos multiplicar la matriz por cada sumando.""",
                                    """By the distributive property of the product of a matrix by a vector, <bookmark mark='d'/> we can multiply the matrix by each term.""")) as tracker:
            self.play(FadeIn(r_d), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(TransformFromCopy(g[0], g[7]), TransformFromCopy(g[0], g[10]), TransformFromCopy(g[2], g[8]),
                      TransformFromCopy(g[3], g[9]), TransformFromCopy(g[4], g[11]), FadeIn(g[6]), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El primer producto <bookmark mark='b'/> es el vector del lado derecho, porque el primer vector es una solución. <bookmark mark='z'/> Y el segundo es el vector nulo, porque el segundo vector pertenece al espacio nulo.""",
                                    """The first product <bookmark mark='b'/> is the right-hand side vector, because the first vector is a solution. <bookmark mark='z'/> And the second one is the zero vector, because the second vector belongs to the null space.""")) as tracker:
            self.wait_until_bookmark("b")
            hs = [h1]
            antes = destaca(self, hs, factor=1.25)
            self.play(FadeIn(g[12]), FadeTransform(VGroup(g[7], g[8]).copy(), g[13]), run_time=0.8)
            self.wait_until_bookmark("z")
            suelta(self, hs, antes)
            hs = [h2]
            antes = destaca(self, hs, factor=1.25)
            self.play(FadeIn(g[14]), FadeTransform(VGroup(g[10], g[11]).copy(), g[15]), run_time=0.8)
        self.wait(0.4)
        suelta(self, hs, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sumar el vector nulo no cambia nada. <bookmark mark='r'/> Así pues, la suma es otra solución del sistema. <bookmark mark='c'/> Y la eliminación nos ha enseñado que no hay más soluciones que estas.""",
                                    """Adding the zero vector changes nothing. <bookmark mark='r'/> So the sum is another solution of the system. <bookmark mark='c'/> And elimination has shown us that there are no other solutions.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(g[16]), TransformFromCopy(g[13], g[17]), run_time=0.7)
            entero(self, cad)
            ext = [VGroup(*g[0:6]), g[17]]
            antes = destaca(self, ext, factor=1.25)
            self.wait_until_bookmark("c")
            suelta(self, ext, antes)
            cs = [conj]
            antes = destaca(self, cs, factor=1.08)
        self.wait(0.5)
        suelta(self, cs, antes)
        self.wait(1.5)   # entre escenas

class L08_V03_E06_UnaOInfinitas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una solución o infinitas", "One solution or infinitely many"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EV, YE = 0.62, 1.6
        xeq, xs = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), vector_q(S_Q, COLOR_X, EV, 0.8)
        mas, xe, p = tx("+", font_size=44), vector_col(V_ESP, COLOR_X, EV, v_buff=0.8), tx("p", COLOR_P, 44)
        a_la(fila([xeq, xs, mas, xe, p], pegados=(3,)), -6.5, YE)
        vals = [valor_p(k, sol).move_to([x, YE, 0]) for k, sol, x in zip((0, 1, 2), SOLS_P, (-0.2, 2.4, 5.2))]
        XC, XI, XR, XN = -3.6, -3.1, -2.6, 1.9          # condición (borde derecho), flecha, resultado y nombre (borde izquierdo)
        YU, YI, YP, YN = -0.45, -1.3, -2.05, -3.0       # solución única, infinitas, sus parámetros, sin solución
        na0 = a_la(colorea(tx(T_NA0, font_size=40), K_NA0, 8), XC, YU, derecha=True)
        nane = a_la(colorea(tx(T_NANE, font_size=40), K_NANE, 9), XC, YI, derecha=True)
        imp1, imp2 = [tx(r"\Longrightarrow", font_size=40).move_to([XI, y, 0]) for y in (YU, YI)]
        r_un = a_la(rotulo("la solución es única", "the solution is unique", 34, WHITE), XR, YU)
        r_inf = a_la(rotulo("infinitas soluciones", "infinitely many solutions", 34, WHITE), XR, YI)
        sva = a_la(colorea(tx(T_SVA, font_size=40), K_SVA, 4), XR, YP)
        r_par = a_la(fila([rotulo("parámetros:", "parameters:", 30, COLOR_P), con_rango("n-", 2, font_size=36)], buff=0.25), XN, YP)
        r_sin = a_la(rotulo("sin solución", "no solution", 34, COLOR_NO), XR, YN)
        n_det = a_la(Tex(tr("compatible", "consistent"), tr(" determinado", ", determinate"), tex_template=myTemplate, font_size=32).set_color(COLOR_ESCALAR), XN, YU)
        n_ind = a_la(Tex(tr("compatible", "consistent"), tr(" indeterminado", ", indeterminate"), tex_template=myTemplate, font_size=32).set_color(COLOR_ESCALAR), XN, YI)
        n_inc = a_la(rotulo("incompatible", "inconsistent", 32, COLOR_ESCALAR), XN, YN)
        
        with self.voiceover(text=tr("""En el ejemplo, <bookmark mark='p'/> cada valor del parámetro da una solución distinta. <bookmark mark='a'/> Con cero obtenemos la primera que encontramos; <bookmark mark='b'/> con uno, otra; <bookmark mark='c'/> y con dos, otra más. Hay infinitas.""",
                                    """In the example, <bookmark mark='p'/> each value of the parameter gives a different solution. <bookmark mark='a'/> With zero we get the first one we found; <bookmark mark='b'/> with one, another; <bookmark mark='c'/> and with two, yet another. There are infinitely many.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(xeq, xs, mas, xe, p)), run_time=1.0)
            self.wait_until_bookmark("p")
            ps = [p]
            antes = destaca(self, ps, factor=1.5)
            self.wait_until_bookmark("a")
            suelta(self, ps, antes)
            self.play(FadeIn(vals[0]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(vals[1]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(vals[2]), run_time=0.5)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Con cualquier sistema que tenga solución hay dos posibilidades. Si la forma pre-escalonada de la matriz de coeficientes no tiene columnas nulas, no hay soluciones especiales. <bookmark mark='n'/> Entonces su espacio nulo solo contiene al vector nulo, <bookmark mark='u'/> y la solución es única.""",
                                    """With any system that has a solution there are two possibilities. If the pre-echelon form of the coefficient matrix has no zero columns, there are no special solutions. <bookmark mark='n'/> Then its null space contains only the zero vector, <bookmark mark='u'/> and the solution is unique.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(na0), run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(imp1), FadeIn(r_un), run_time=0.5)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Y si tiene columnas nulas, <bookmark mark='n'/> hay al menos una solución especial, que no es el vector nulo. <bookmark mark='m'/> Al sumar a una solución cada uno de sus múltiplos obtenemos soluciones distintas, <bookmark mark='i'/> así que hay infinitas.""",
                                    """And if it does have zero columns, <bookmark mark='n'/> there is at least one special solution, which is not the zero vector. <bookmark mark='m'/> Adding each of its multiples to a solution we get different solutions, <bookmark mark='i'/> so there are infinitely many.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nane), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(sva), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(imp2), FadeIn(r_inf), run_time=0.5)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Para describirlas todas usamos un parámetro por cada solución especial. <bookmark mark='r'/> Y ya vimos que su número es el número de columnas menos el rango.""",
                                    """To describe them all we use one parameter for each special solution. <bookmark mark='r'/> And we already saw that their number is the number of columns minus the rank.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_par), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Estos casos tienen nombre. Un sistema sin solución <bookmark mark='x'/> se llama incompatible. <bookmark mark='c'/> Un sistema con solución se llama compatible: <bookmark mark='d'/> determinado si la solución es única, <bookmark mark='i'/> e indeterminado si hay más de una.""",
                                    """These cases have names. A system with no solution <bookmark mark='x'/> is called inconsistent. <bookmark mark='c'/> A system with a solution is called consistent: <bookmark mark='d'/> determinate if the solution is unique, <bookmark mark='i'/> and indeterminate if there is more than one.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(r_sin), FadeIn(n_inc), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(n_det[0]), FadeIn(n_ind[0]), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(n_det[1]), run_time=0.4)
            self.wait_until_bookmark("i")
            self.play(FadeIn(n_ind[1]), run_time=0.4)
        self.wait(1.5)   # entre escenas

class L08_V03_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen: el algoritmo", "Key Takeaways: the algorithm"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        G0, fs, GF, cond = lema_en_fila(1.8, 40)
        XL = -5.2
        fne, imp_n = colorea(tx(T_FNE0, font_size=38), {0: COLOR_NO}, 4), tx(r"\Longrightarrow", font_size=38)
        r_no = rotulo("el sistema no tiene solución", "the system has no solution", 32, COLOR_NO)
        a_la(fila([fne, imp_n, r_no], buff=0.3), XL, -0.35)
        feq, imp, seq = solucion_general(38)
        r_es = rotulo("da una solución", "gives a solution", 32)
        a_la(fila([feq, imp, seq, r_es], buff=0.3), XL, -1.2)
        r_t, conj = rotulo("todas las soluciones:", "all the solutions:", 32), conjunto_soluciones(tr(34, 30))
        a_la(fila([r_t, conj], buff=0.3), XL, -2.15)
        r_u = rotulo(r"$\Mat{K}$ sin columnas nulas: solución única", r"$\Mat{K}$ with no zero columns: unique solution", 30)
        r_i = rotulo(r"$\Mat{K}$ con columnas nulas: infinitas soluciones", r"$\Mat{K}$ with zero columns: infinitely many solutions", 30)
        fila([r_u, r_i], buff=0.9).move_to([0, -3.05, 0])
        
        with self.voiceover(text=tr("""Reunamos los pasos en un algoritmo. <bookmark mark='a'/> Apilamos la matriz ampliada sobre la identidad, <bookmark mark='e'/> y pre-escalonamos la parte superior sin sumar la última columna a las demás.""",
                                    """Let us gather the steps into an algorithm. <bookmark mark='a'/> We stack the augmented matrix on top of the identity, <bookmark mark='e'/> and we reduce the upper part to pre-echelon form without adding the last column to the others.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(G0), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(fs, shift=0.3*RIGHT), FadeIn(cond), FadeIn(GF), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si la última columna de la parte superior <bookmark mark='f'/> no se anula, <bookmark mark='n'/> el sistema no tiene solución.""",
                                    """If the last column of the upper part <bookmark mark='f'/> does not become zero, <bookmark mark='n'/> the system has no solution.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fne), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeIn(imp_n), FadeIn(r_no), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si se anula, <bookmark mark='g'/> dividimos la última columna por su última componente, <bookmark mark='s'/> y el vector que queda debajo da una solución.""",
                                    """If it does become zero, <bookmark mark='g'/> we divide the last column by its last component, <bookmark mark='s'/> and the vector left below it gives a solution.""")) as tracker:
            self.play(FadeIn(feq), run_time=0.4)
            self.wait_until_bookmark("g")
            ds = [GF[0][26]]
            antes = destaca(self, ds, factor=1.5)
            self.wait_until_bookmark("s")
            suelta(self, ds, antes)
            self.play(FadeIn(imp), FadeIn(seq), FadeIn(r_es), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Todas las soluciones <bookmark mark='c'/> son las sumas de esa solución y un vector del espacio nulo de la matriz de coeficientes. <bookmark mark='k'/> Y ese espacio nulo lo forman las combinaciones lineales de las soluciones especiales, que quedan bajo las columnas nulas.""",
                                    """All the solutions <bookmark mark='c'/> are the sums of that solution and a vector of the null space of the coefficient matrix. <bookmark mark='k'/> And that null space is formed by the linear combinations of the special solutions, which are left below the zero columns.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_t), FadeIn(conj), run_time=0.6)
            self.wait_until_bookmark("k")
            ks = [GF[0][3], VGroup(*GF[0][7:17])]
            antes = destaca(self, ks, factor=1.3)
        self.wait(0.4)
        suelta(self, ks, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si no hay columnas nulas, <bookmark mark='u'/> la solución es única. <bookmark mark='i'/> Y si las hay, el sistema tiene infinitas soluciones.""",
                                    """If there are no zero columns, <bookmark mark='u'/> the solution is unique. <bookmark mark='i'/> And if there are, the system has infinitely many solutions.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(r_u), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(r_i), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que el rango de la matriz de coeficientes y el de la matriz ampliada bastan para conocer el número de soluciones de un sistema.""",
                                    """In the next video we will see that the rank of the coefficient matrix and the rank of the augmented matrix are enough to know the number of solutions of a system.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
