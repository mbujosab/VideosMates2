from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Matrices pre-escalonadas con inversa", "Invertible pre-echelon matrices")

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


# el ejemplo del libro (Sección 5.1, «Matrices pre-escalonadas con inversa»): filas (0,5,0), (2,0,0) y (6,9,3)
K_COLS = [[0, 2, 6], [5, 0, 9], [0, 0, 3]]
assert es_preescalonada(K_COLS) and pivotes(K_COLS) == [(1, 0), (0, 1), (2, 2)]   # pivotes 2, 5 y 3: uno por columna
assert sorted(i for i, j in pivotes(K_COLS)) == [0, 1, 2]                          # y uno por fila
PASO_R = [("in", 1, 2)]                       # reordenar: intercambio de las dos primeras columnas
PASO_E = [(-3, 3, 1), (-2, 3, 2)]             # anular a la izquierda del pivote 3: el 9 y el 6
PASO_D = [(Fraction(1, 5), 1), (Fraction(1, 2), 2), (Fraction(1, 3), 3)]   # dividir cada columna por su pivote
K1_COLS = transforma(K_COLS, PASO_R)
K2_COLS = transforma(K1_COLS, PASO_E)
assert K1_COLS == [[5, 0, 9], [0, 2, 6], [0, 0, 3]] and pivotes(K1_COLS) == [(0, 0), (1, 1), (2, 2)]
assert K2_COLS == [[5, 0, 0], [0, 2, 0], [0, 0, 3]]
assert all(l*K1_COLS[2][2] == -K1_COLS[j-1][2] for l, i, j in PASO_E)       # cada número: menos la componente entre el pivote
assert transforma(K2_COLS, PASO_D) == identidad(3)
KINV_COLS = transforma(identidad(3), PASO_R + PASO_E + PASO_D)              # la inversa: la identidad transformada
assert producto(K_COLS, KINV_COLS) == identidad(3) and producto(KINV_COLS, K_COLS) == identidad(3)
# otra matriz pre-escalonada y cuadrada, con la segunda columna nula (escena 6)
N_COLS = [[1, 2, 0], [0, 0, 0], [0, 0, 4]]
assert es_preescalonada(N_COLS) and not any(N_COLS[1])

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L05-V04/glifos.py)
Q0 = r"\TrC{\Mat{K}}=\Mat{I}"                                    # 10 glifos
Q1 = r"\Mat{K}\TrCpE{\Mat{I}}=\Mat{I}"                           # 13
DE = r"\Mat{E}=\TrC{\Mat{I}}"                                    # 10
Q2 = r"\Mat{K}\Mat{E}=\Mat{I}"                                   # 4
Q3 = r"\Mat{K}\Mat{E}\InvMat{E}=\Mat{I}\InvMat{E}"               # 10
Q4 = r"\Mat{K}=\InvMat{E}"                                       # 5
EI = r"\InvMat{E}=\TrC[\InvOEg[k]\cdots\InvOEg[1]]{\Mat{I}}"     # 16
KI = r"\InvMat{K}=\Mat{E}=\TrC{\Mat{I}}"                         # 14
KI2 = r"\InvMat{K}=\TrC{\Mat{I}}"                                # 12
K_Q0 = {0: COLOR_MA, **k_sec(1)}
K_Q1 = {0: COLOR_MA, 2: COLOR_TAU, **k_sec(3)}
K_DE = {0: COLOR_TAU, 2: COLOR_TAU, **k_sec(3)}
K_Q2 = {0: COLOR_MA, 1: COLOR_TAU}
K_Q3 = {0: COLOR_MA, **{k: COLOR_TAU for k in (1, 2, 3, 4, 7, 8, 9)}}
K_Q4 = {0: COLOR_MA, 2: COLOR_TAU, 3: COLOR_TAU, 4: COLOR_TAU}
K_EI = {k: COLOR_TAU for k in (0, 1, 2, *range(4, 16))}
K_KI = {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA, 4: COLOR_TAU, 6: COLOR_TAU, **k_sec(7)}
K_KI2 = {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA, 4: COLOR_TAU, **k_sec(5)}

class L05_V04_PreEscalonadasConInversa(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        K = matriz(K_COLS, escala=0.9).move_to([-2.4, -0.5, 0])
        nomK = colorea(tx(r"\Mat{K}=", font_size=52), {0: COLOR_MA}, 2).next_to(K, LEFT, buff=0.25)
        piv = pivotes(K_COLS)   # (1, 0), (0, 1), (2, 2)
        XD = 3.4
        d_ord = rotulo("cuadrada, de orden 3", "square, of order 3", 38).move_to([XD, 1.0, 0])
        d_pre = rotulo("pre-escalonada", "pre-echelon", 38, COLOR_ESCALAR).move_to([XD, 0.0, 0])
        d_sin = rotulo("sin columnas nulas", "no zero columns", 38, COLOR_ESCALAR).move_to([XD, -1.0, 0])
        d_fil = rotulo("un pivote en cada fila", "a pivot in every row", 38, COLOR_PIVOTE).move_to([XD, -2.0, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos que una matriz pre-escalonada, cuadrada y sin columnas nulas, se puede transformar en la matriz identidad con transformaciones elementales. De ahí deduciremos que tiene inversa.""",
                                    """In this video we will see that a square pre-echelon matrix with no zero columns can be turned into the identity matrix with elementary operations. From that we will deduce that it is invertible.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz de orden tres. El pivote de una columna es su primera componente no nula. <bookmark mark='a'/> En la primera columna es el dos, <bookmark mark='b'/> en la segunda el cinco <bookmark mark='c'/> y en la tercera el tres.""",
                                    """Take this matrix of order three. The pivot of a column is its first nonzero component. <bookmark mark='a'/> In the first column it is the two, <bookmark mark='b'/> in the second the five, <bookmark mark='c'/> and in the third the three.""")) as tracker:
            self.play(FadeIn(nomK), FadeIn(K), FadeIn(d_ord), run_time=0.8)
            for marca, (i, j) in zip("abc", piv):
                self.wait_until_bookmark(marca)
                nombra_pivote(self, comp(K, i, j))
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A la derecha de cada pivote <bookmark mark='f'/> solo hay ceros, <bookmark mark='r'/> así que la matriz es pre-escalonada.""",
                                    """To the right of each pivot <bookmark mark='f'/> there are only zeros, <bookmark mark='r'/> so the matrix is pre-echelon.""")) as tracker:
            self.wait_until_bookmark("f")
            fv = [franja_derecha(K, i, j) for i, j in piv if j < 2]
            self.play(*[FadeIn(f) for f in fv], run_time=0.4)
            ceros = [comp(K, i, c) for i, j in piv for c in range(j + 1, 3)]; antes = senala(self, ceros)
            self.wait_until_bookmark("r")
            suelta(self, ceros, antes)
            self.play(FadeIn(d_pre), run_time=0.6)
        self.play(*[FadeOut(f) for f in fv], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Además, ninguna de sus columnas es nula: <bookmark mark='c'/> las tres tienen pivote. <bookmark mark='h'/> Y los tres pivotes están en filas distintas, así que hay un pivote en cada fila.""",
                                    """Besides, none of its columns is a zero column: <bookmark mark='c'/> all three have a pivot. <bookmark mark='h'/> And the three pivots are in different rows, so there is a pivot in every row.""")) as tracker:
            self.wait_until_bookmark("c")
            for j in range(3):
                f = franja_columna(K, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.25)
                self.play(FadeOut(f), run_time=0.25)
            self.play(FadeIn(d_sin), run_time=0.5)
            self.wait_until_bookmark("h")
            ff = [franja_fila(K, i, COLOR_PIVOTE) for i, j in piv]
            self.play(LaggedStart(*[FadeIn(f) for f in ff], lag_ratio=0.5), run_time=1.2)
            self.wait(max(0.2, tracker.get_remaining_duration() - 1.6))
            self.play(FadeIn(d_fil), run_time=0.6)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("De la matriz a la identidad", "From the matrix to the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E2 = 0.7
        M0, M1, M2, M2b = [pinta_pivotes(matriz(c, escala=E2), c) for c in (K_COLS, K1_COLS, K2_COLS, K2_COLS)]
        MI = pinta_pivotes(matriz(identidad(3), escala=E2), identidad(3))
        f1 = flecha_tau(t_in(1, 2), k_tau3(0), 6, 52)
        f2 = flecha_apilada([det_su(*p, nl=2) for p in PASO_E], font_size=52)
        for b in f2.bloques:
            b[2:4].set_color(COLOR_ESCALAR)       # el número, -3 o -2, son dos glifos
        f3 = flecha_apilada([det_pr(q_tex(a), i, nl=3) for a, i in PASO_D], font_size=52)
        for b in f3.bloques:
            b[2:5].set_color(COLOR_ESCALAR)       # la fracción son tres glifos
        esquema([M0, f1, M1, f2, M2], 1.1)
        esquema([M2b, f3, MI], -2.2)
        d_diag = rotulo("matriz diagonal", "diagonal matrix", 32).next_to(M2, DOWN, buff=0.2)
        pv0, pv1 = [comp(M0, i, j) for i, j in pivotes(K_COLS)], [comp(M1, k, k) for k in range(3)]
        
        with self.voiceover(text=tr("""Vamos a transformar esta matriz en la identidad, en tres pasos. Primero reordenamos las columnas, <bookmark mark='o'/> para que cada pivote quede más abajo que el anterior. <bookmark mark='i'/> Basta intercambiar las dos primeras columnas.""",
                                    """Let us turn this matrix into the identity, in three steps. First we reorder the columns, <bookmark mark='o'/> so that each pivot lies lower than the previous one. <bookmark mark='i'/> It is enough to interchange the first two columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("o")
            antes = destaca(self, pv0, factor=1.4)
            self.wait_until_bookmark("i")
            suelta(self, pv0, antes)
            fa, fb = franja_columna(M0, 0, COLOR_TAU), franja_columna(M0, 1, COLOR_TAU)
            self.play(FadeIn(fa), FadeIn(fb), FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(M1.get_brackets()), TransformFromCopy(M0.get_columns()[0], M1.get_columns()[1], path_arc=-PI/3),
                      TransformFromCopy(M0.get_columns()[1], M1.get_columns()[0], path_arc=-PI/3),
                      TransformFromCopy(M0.get_columns()[2], M1.get_columns()[2]), run_time=1.1)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ahora los tres pivotes <bookmark mark='d'/> están en la diagonal.""",
                                    """Now the three pivots <bookmark mark='d'/> are on the diagonal.""")) as tracker:
            self.wait_until_bookmark("d")
            antes = destaca(self, pv1, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, pv1, antes)
        self.wait(0.8)
        
        # segundo paso: con el pivote 3, anular el 9 y el 6 de su izquierda
        with self.voiceover(text=tr("""Después usamos los pivotes para anular las componentes que tienen a su izquierda. <bookmark mark='t'/> A la izquierda del tres hay un nueve y un seis.""",
                                    """Next we use the pivots to eliminate the components on their left. <bookmark mark='t'/> To the left of the three there are a nine and a six.""")) as tracker:
            self.wait_until_bookmark("t")
            fz = franja_izquierda(M1, 2, 2)
            self.play(FadeIn(fz), run_time=0.4)
            quedan = [comp(M1, 2, 0), comp(M1, 2, 1)]; antes = destaca(self, quedan, factor=1.35)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, quedan, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Para anular el nueve, <bookmark mark='s'/> restamos de la primera columna tres veces la tercera. <bookmark mark='u'/> Y para anular el seis, restamos de la segunda columna dos veces la tercera.""",
                                    """To eliminate the nine, <bookmark mark='s'/> we subtract three times the third column from the first. <bookmark mark='u'/> And to eliminate the six, we subtract twice the third column from the second.""")) as tracker:
            self.wait_until_bookmark("s")
            fi, fj = franja_columna(M1, 2, COLOR_ESCALAR), franja_columna(M1, 0, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fi), FadeIn(fj), FadeIn(f2.asta), FadeIn(f2.tau), FadeIn(f2.bloques[0]), run_time=0.6)
            self.play(FadeIn(M2.get_brackets()), TransformFromCopy(M1.get_columns()[2], M2.get_columns()[2]),
                      FadeIn(M2.get_columns()[0]), run_time=0.9)
            self.wait_until_bookmark("u")
            fk = franja_columna(M1, 1, COLOR_TAU)
            self.play(FadeOut(fj), FadeIn(fk), FadeIn(f2.bloques[1]), run_time=0.5)
            self.play(FadeIn(M2.get_columns()[1]), run_time=0.8)
        self.play(FadeOut(fi), FadeOut(fk), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A la izquierda de los otros pivotes no hay nada que anular, <bookmark mark='g'/> y ha quedado una matriz diagonal.""",
                                    """There is nothing to eliminate to the left of the other pivots, <bookmark mark='g'/> and we are left with a diagonal matrix.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(d_diag), run_time=0.5)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Transforme esta matriz diagonal en la identidad.",
                                             "Turn this diagonal matrix into the identity."),
                               invitacion_voz=tr("Pause el vídeo e intente transformar esta matriz diagonal en la identidad, con transformaciones elementales.",
                                                 "Pause the video and try to turn this diagonal matrix into the identity, with elementary operations."))
        
        # tercer paso: dividir cada columna por su pivote
        with self.voiceover(text=tr("""Por último dividimos cada columna por su pivote: <bookmark mark='m'/> multiplicamos la primera por un quinto, <bookmark mark='n'/> la segunda por un medio <bookmark mark='q'/> y la tercera por un tercio. <bookmark mark='e'/> El resultado es la matriz identidad.""",
                                    """Finally we divide each column by its pivot: <bookmark mark='m'/> we multiply the first by one fifth, <bookmark mark='n'/> the second by one half, <bookmark mark='q'/> and the third by one third. <bookmark mark='e'/> The result is the identity matrix.""")) as tracker:
            self.play(TransformFromCopy(M2, M2b), run_time=0.9)
            fc = None
            for k, marca in enumerate("mnq"):
                self.wait_until_bookmark(marca)
                nueva = franja_columna(M2b, k, COLOR_TAU)
                self.play(*([FadeOut(fc)] if fc is not None else [FadeIn(f3.asta), FadeIn(f3.tau)]), FadeIn(nueva),
                          FadeIn(f3.bloques[k]), run_time=0.5)
                fc = nueva
            self.wait_until_bookmark("e")
            self.play(FadeOut(fc), FadeIn(MI), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un intercambio de columnas <bookmark mark='x'/> es una secuencia de transformaciones elementales. Así que hemos transformado la matriz en la identidad <bookmark mark='y'/> con una secuencia de transformaciones elementales.""",
                                    """An interchange of columns <bookmark mark='x'/> is a sequence of elementary operations. So we have turned the matrix into the identity <bookmark mark='y'/> with a sequence of elementary operations.""")) as tracker:
            self.wait_until_bookmark("x")
            antes = destaca(self, [f1], factor=1.25)
            self.wait(1.6)
            suelta(self, [f1], antes)
            self.wait_until_bookmark("y")
            self.play(Create(marco(M0)), Create(marco(MI)), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Siempre se llega a la identidad", "We always reach the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        e1 = Tex(tr("Si ", "If "), r"$\Mat{K}$", tr(" es cuadrada, pre-escalonada y sin columnas nulas,",
                                                    " is square and pre-echelon, with no zero columns,"), tex_template=myTemplate, font_size=34)
        e1[1].set_color(COLOR_MA)
        e2 = VGroup(Tex(tr("existen transformaciones elementales tales que", "there are elementary operations such that"),
                        tex_template=myTemplate, font_size=34), colorea(tx(Q0, font_size=40), K_Q0, 10)).arrange(RIGHT, buff=0.25)
        enun = VGroup(e1, e2).arrange(DOWN, buff=0.16).move_to([0, 2.3, 0])
        NS, ESQ, SIG = 4, 0.85, [2, 0, 1, 3]     # orden, escala y fila del pivote de cada columna (desde 0)
        ORD = sorted(range(NS), key=lambda j: SIG[j])   # las columnas, ordenadas por la fila de su pivote
        S = esq_matriz([[r"\ast"]*NS for _ in range(NS)], ESQ).move_to([-3.7, -1.0, 0])
        cel = {(i, j): S.get_rows()[i][j].set_color(GRAY_B) for i in range(NS) for j in range(NS)}
        tipo = {ij: "*" for ij in cel}
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        
        def pone(i, j, t, color=WHITE):
            """La componente (i, j) del esquema pasa a ser t: animaciones."""
            vieja = cel[(i, j)]
            cel[(i, j)] = MathTex(t, tex_template=myTemplate).scale(ESQ).set_color(color).move_to([xs[j], ys[i], 0])
            tipo[(i, j)] = {r"\blacksquare": "p", "0": "0"}.get(t, t)
            return [FadeOut(vieja), FadeIn(cel[(i, j)])]
        
        XD = 3.3
        pasos = [rotulo("1. Reordenar las columnas", "1. Reorder the columns", 34, WHITE),
                 rotulo("2. Anular a la izquierda de cada pivote", "2. Eliminate to the left of each pivot", 34, WHITE),
                 rotulo("3. Dividir cada columna por su pivote", "3. Divide each column by its pivot", 34, WHITE)]
        for r, y in zip(pasos, (-0.4, -1.2, -2.0)):
            r.move_to([XD, y, 0]).align_to([0.4, 0, 0], LEFT)
        d_gj = rotulo("Eliminación Gauss-Jordan", "Gauss-Jordan elimination", 36, COLOR_ESCALAR).move_to([XD, 0.5, 0]).align_to([0.4, 0, 0], LEFT)
        igI = tx(r"=\Mat{I}", WHITE, 52).next_to(S, RIGHT, buff=0.25)
        
        with self.voiceover(text=tr("""Lo que hemos hecho en el ejemplo se puede hacer siempre. <bookmark mark='e'/> Si una matriz cuadrada es pre-escalonada y no tiene columnas nulas, <bookmark mark='f'/> existe una secuencia de transformaciones elementales que la transforma en la identidad.""",
                                    """What we did in the example can always be done. <bookmark mark='e'/> If a square matrix is pre-echelon and has no zero columns, <bookmark mark='f'/> there is a sequence of elementary operations that turns it into the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(e1), run_time=0.7)
            self.wait_until_bookmark("f")
            self.play(FadeIn(e2), run_time=0.7)
        self.wait(1.0)
        
        # la matriz: un pivote en cada columna y ceros a su derecha
        with self.voiceover(text=tr("""Vamos a demostrarlo con el esquema de una matriz cualquiera de ese tipo. <bookmark mark='p'/> Como ninguna columna es nula, cada una tiene su pivote. <bookmark mark='z'/> Y a la derecha de cada pivote solo hay ceros.""",
                                    """Let us prove it on the sketch of an arbitrary matrix of that kind. <bookmark mark='p'/> Since no column is a zero column, each one has its pivot. <bookmark mark='z'/> And to the right of each pivot there are only zeros.""")) as tracker:
            self.play(FadeIn(S.get_brackets()), *[FadeIn(c) for c in cel.values()], run_time=0.8)
            self.wait_until_bookmark("p")
            anims = []
            for j in range(NS):
                anims += pone(SIG[j], j, r"\blacksquare", COLOR_PIVOTE)
                for i in range(SIG[j]):
                    anims += pone(i, j, "0")
            self.play(*anims, run_time=0.9)
            self.wait_until_bookmark("z")
            fv = [franja_derecha(S, SIG[j], j) for j in range(NS - 1)]
            anims = []
            for j in range(NS):
                for c in range(j + 1, NS):
                    if tipo[(SIG[j], c)] == "*":
                        anims += pone(SIG[j], c, "0")
            self.play(*[FadeIn(f) for f in fv], *anims, run_time=0.9)
        self.play(*[FadeOut(f) for f in fv], run_time=0.3)
        assert all(tipo[(SIG[j], j)] == "p" for j in range(NS)) and sum(t == "*" for t in tipo.values()) == 4
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ya vimos que en una matriz pre-escalonada cada pivote está en una fila distinta. <bookmark mark='h'/> Esta tiene tantos pivotes como columnas, y tantas filas como columnas. Por tanto, hay un pivote en cada fila.""",
                                    """We already saw that in a pre-echelon matrix each pivot is in a different row. <bookmark mark='h'/> This one has as many pivots as columns, and as many rows as columns. Therefore, there is a pivot in every row.""")) as tracker:
            self.wait_until_bookmark("h")
            ff = [franja_fila(S, SIG[j], COLOR_PIVOTE) for j in range(NS)]
            self.play(LaggedStart(*[FadeIn(f) for f in ff], lag_ratio=0.6), run_time=2.0)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.8)
        
        # paso 1: reordenar las columnas según la fila de su pivote
        with self.voiceover(text=tr("""Primero <bookmark mark='u'/> reordenamos las columnas según la fila de su pivote. <bookmark mark='r'/> Como hay un pivote en cada fila, los pivotes quedan en la diagonal. <bookmark mark='c'/> Y por encima de cada pivote solo hay ceros, porque el pivote es la primera componente no nula de su columna.""",
                                    """First <bookmark mark='u'/> we reorder the columns by the row of their pivot. <bookmark mark='r'/> Since there is a pivot in every row, the pivots end up on the diagonal. <bookmark mark='c'/> And above each pivot there are only zeros, because the pivot is the first nonzero component of its column.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(pasos[0]), run_time=0.4)
            anims = [cel[(i, j)].animate(path_arc=(-PI/2 if ORD.index(j) > j else 0)).set_x(xs[ORD.index(j)])
                     for i in range(NS) for j in range(NS) if ORD.index(j) != j]
            self.play(*anims, run_time=1.4)
            cel = {(i, ORD.index(j)): m for (i, j), m in cel.items()}
            tipo = {(i, ORD.index(j)): t for (i, j), t in tipo.items()}
            assert all(tipo[(k, k)] == "p" for k in range(NS)) and all(tipo[(i, j)] == "0" for i in range(NS) for j in range(i + 1, NS))
            self.wait_until_bookmark("r")
            diag = [cel[(k, k)] for k in range(NS)]; antes = destaca(self, diag, factor=1.3)
            self.wait_until_bookmark("c")
            suelta(self, diag, antes)
            arriba = [cel[(i, j)] for i in range(NS) for j in range(i + 1, NS)]; antes = senala(self, arriba, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, arriba, antes)
        self.wait(0.8)
        
        # paso 2: con cada pivote, anular las componentes de su izquierda
        with self.voiceover(text=tr("""Después, <bookmark mark='u'/> con cada pivote anulamos las componentes que tiene a su izquierda. <bookmark mark='s'/> A cada una de esas columnas le restamos un múltiplo de la columna del pivote.""",
                                    """Next, <bookmark mark='u'/> with each pivot we eliminate the components on its left. <bookmark mark='s'/> From each of those columns we subtract a multiple of the pivot's column.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(pasos[1]), run_time=0.4)
            self.wait_until_bookmark("s")
            for i in range(1, NS):
                quedan = [j for j in range(i) if tipo[(i, j)] == "*"]
                if not quedan:
                    continue
                fz = franja_izquierda(S, i, i)
                self.play(FadeIn(fz), run_time=0.3)
                anims = []
                for j in quedan:
                    anims += pone(i, j, "0")
                self.play(*anims, run_time=0.6)
                self.play(FadeOut(fz), run_time=0.3)
        assert all(t != "*" for t in tipo.values())
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Como la columna del pivote <bookmark mark='z'/> tiene ceros por encima de él, <bookmark mark='f'/> las filas de arriba no cambian.""",
                                    """Since the pivot's column <bookmark mark='z'/> has zeros above the pivot, <bookmark mark='f'/> the rows above do not change.""")) as tracker:
            fc = franja_columna(S, NS - 1, COLOR_PIVOTE)
            self.play(FadeIn(fc), run_time=0.4)
            self.wait_until_bookmark("z")
            arriba = [cel[(i, NS - 1)] for i in range(NS - 1)]; antes = senala(self, arriba, factor=1.25)
            self.wait_until_bookmark("f")
            suelta(self, arriba, antes)
            ff = [franja_fila(S, i, GRAY_B) for i in range(NS - 1)]
            self.play(FadeOut(fc), *[FadeIn(f) for f in ff], run_time=0.5)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.8)
        
        # paso 3: dividir cada columna por su pivote
        with self.voiceover(text=tr("""Por último <bookmark mark='u'/> dividimos cada columna por su pivote, <bookmark mark='n'/> y todos los pivotes pasan a ser unos. <bookmark mark='i'/> Hemos llegado a la matriz identidad.""",
                                    """Finally <bookmark mark='u'/> we divide each column by its pivot, <bookmark mark='n'/> and every pivot becomes a one. <bookmark mark='i'/> We have reached the identity matrix.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(pasos[2]), run_time=0.4)
            self.wait_until_bookmark("n")
            anims = []
            for k in range(NS):
                anims += pone(k, k, "1", COLOR_PIVOTE)
            self.play(*anims, run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(igI), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los tres pasos se hacen con transformaciones elementales: <bookmark mark='g'/> son los del método de eliminación Gauss-Jordan.""",
                                    """All three steps are carried out with elementary operations: <bookmark mark='g'/> they are the steps of Gauss-Jordan elimination.""")) as tracker:
            antes = destaca(self, pasos, factor=1.08)
            self.wait_until_bookmark("g")
            suelta(self, pasos, antes)
            self.play(FadeIn(d_gj), run_time=0.6)
        self.play(Create(marco(enun)), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La matriz es invertible", "The matrix is invertible"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        YS, XI, XD = [2.2, 1.2, 0.1, -0.95, -1.9], -2.6, 3.4
        G = [colorea(tx(t, font_size=50), k, n) for t, k, n in ((Q0, K_Q0, 10), (Q1, K_Q1, 13), (Q2, K_Q2, 4), (Q3, K_Q3, 10), (Q4, K_Q4, 5))]
        for g, ig, y in zip(G, (8, 11, 2, 5, 1), YS):   # alineadas por su signo igual
            g.move_to([0, y, 0])
            g.shift((XI - g[0][ig].get_x())*RIGHT)
        r1 = rotulo2(["transformar las columnas con una secuencia", "es multiplicar por la identidad transformada"],
                     ["operating on the columns with a sequence", "is multiplying by the transformed identity"], 30).move_to([XD, YS[1], 0])
        dE = colorea(tx(DE, font_size=46), K_DE, 10)
        r2 = rotulo("producto de matrices elementales", "product of elementary matrices", 30)
        gE = VGroup(dE, r2).arrange(DOWN, buff=0.14).move_to([XD, YS[2], 0])
        r3 = Tex(tr("multiplicamos los dos lados por ", "we multiply both sides by "), r"$\InvMat{E}$", tex_template=myTemplate,
                 font_size=30).set_color(GRAY_A).move_to([XD, YS[3], 0])
        r3[1].set_color(COLOR_TAU)
        fEI = colorea(tx(EI, font_size=46), K_EI, 16).move_to([XD, YS[4], 0])
        t_inv = Tex(r"$\Mat{K}$", tr(" es invertible", " is invertible"), tex_template=myTemplate, font_size=40)
        t_inv[0].set_color(COLOR_MA)
        fKI = colorea(tx(KI, font_size=50), K_KI, 14)
        VGroup(t_inv, fKI).arrange(RIGHT, buff=1.2).move_to([0, -3.05, 0])
        
        with self.voiceover(text=tr("""Acabamos de ver que existe una secuencia de transformaciones elementales <bookmark mark='a'/> que transforma la matriz en la identidad.""",
                                    """We have just seen that there is a sequence of elementary operations <bookmark mark='a'/> that turns the matrix into the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(G[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar una secuencia a las columnas de una matriz es multiplicarla, por la derecha, <bookmark mark='m'/> por la identidad transformada con esa secuencia.""",
                                    """Applying a sequence to the columns of a matrix is the same as multiplying it, on the right, <bookmark mark='m'/> by the identity transformed with that sequence.""")) as tracker:
            nace_eq(self, G[0], G[1], fijos=[(0, 0), (9, 12)], moviles=[(k, k + 2) for k in range(1, 8)], aparecen=[1, 2, 10, 11],
                    marca="m", extra=[FadeIn(r1)])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='d'/> es un producto de matrices elementales. <bookmark mark='n'/> Para abreviar, la escribimos con la letra E.""",
                                    """The transformed identity <bookmark mark='d'/> is a product of elementary matrices. <bookmark mark='n'/> For short, we write it with the letter 'E'.""")) as tracker:
            par = [VGroup(*G[1][0][1:11])]
            antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("d")
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("n")
            suelta(self, par, antes)
            self.play(FadeIn(dE), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así, el producto de las dos matrices <bookmark mark='p'/> es la identidad.""",
                                    """So the product of the two matrices <bookmark mark='p'/> is the identity.""")) as tracker:
            nace_eq(self, G[1], G[2], fijos=[(0, 0)], moviles=[(k, 1) for k in range(1, 11)] + [(12, 3)], aparecen=[2], marca="p")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya demostramos que todo producto de matrices elementales es invertible. <bookmark mark='m'/> Multiplicamos los dos lados de la igualdad, por la derecha, por su inversa.""",
                                    """We already proved that every product of elementary matrices is invertible. <bookmark mark='m'/> We multiply both sides of the equality, on the right, by its inverse.""")) as tracker:
            antes = destaca(self, [r2], factor=1.12)
            self.wait_until_bookmark("m")
            suelta(self, [r2], antes)
            nace_eq(self, G[2], G[3], fijos=[(0, 0), (1, 1), (3, 6)], aparecen=[2, 3, 4, 5, 7, 8, 9], extra=[FadeIn(r3)], t_fijos=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la izquierda, <bookmark mark='i'/> el producto de una matriz por su inversa es la identidad, <bookmark mark='k'/> y solo queda la primera matriz. <bookmark mark='d'/> A la derecha, la identidad por una matriz da esa misma matriz.""",
                                    """On the left, <bookmark mark='i'/> the product of a matrix and its inverse is the identity, <bookmark mark='k'/> and only the first matrix remains. <bookmark mark='d'/> On the right, the identity times a matrix gives that same matrix.""")) as tracker:
            g3, g4 = G[3][0], G[4][0]
            self.wait_until_bookmark("i")
            par = [VGroup(*g3[1:5])]; antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("k")
            suelta(self, par, antes)
            self.play(TransformFromCopy(g3[0], g4[0]), run_time=0.8)
            self.wait_until_bookmark("d")
            uno = [g3[6]]; antes = destaca(self, uno, factor=1.4)
            self.wait(1.0)
            suelta(self, uno, antes)
            self.play(FadeIn(g4[1]), *[TransformFromCopy(g3[k + 5], g4[k]) for k in (2, 3, 4)], run_time=0.9)
        entero(self, G[4])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, nuestra matriz es la inversa de un producto de matrices elementales, <bookmark mark='o'/> que es otro producto de matrices elementales: <bookmark mark='s'/> el de la secuencia inversa.""",
                                    """So our matrix is the inverse of a product of elementary matrices, <bookmark mark='o'/> which is another product of elementary matrices: <bookmark mark='s'/> the one given by the inverse sequence.""")) as tracker:
            self.play(Create(marco(G[4])), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(FadeIn(fEI), run_time=0.7)
            self.wait_until_bookmark("s")
            sub = [VGroup(*fEI[0][5:16])]; antes = destaca(self, sub, factor=1.2)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, sub, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, <bookmark mark='t'/> la matriz es invertible. Y como la inversa de la inversa es la matriz de partida, <bookmark mark='v'/> su inversa es la identidad transformada con esa misma secuencia.""",
                                    """Therefore, <bookmark mark='t'/> the matrix is invertible. And since the inverse of the inverse is the matrix we started with, <bookmark mark='v'/> its inverse is the identity transformed with that same sequence.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t_inv), run_time=0.6)
            self.wait_until_bookmark("v")
            self.play(FadeIn(fKI), run_time=0.7)
            self.play(Create(marco(fKI)), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La inversa del ejemplo", "The inverse in the example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E5 = 0.7
        Ka, Ia, Ib = pinta_pivotes(matriz(K_COLS, escala=E5), K_COLS), matriz(identidad(3), escala=E5), matriz(identidad(3), escala=E5)
        Kb = matriz_q(KINV_COLS, E5)
        fa, fb = flecha_sec(), flecha_sec()
        esquema([Ka, fa, Ia], 1.45, x=-1.9)
        esquema([Ib, fb, Kb], -1.5)
        VGroup(Ib, fb, Kb).shift((Ka.get_x() - Ib.get_x())*RIGHT)
        nK = colorea(tx(r"\Mat{K}=", font_size=48), {0: COLOR_MA}, 2).next_to(Ka, LEFT, buff=0.2)
        nKi = colorea(tx(r"=\InvMat{K}", font_size=48), {1: COLOR_MA, 2: COLOR_MA, 3: COLOR_MA}, 4).next_to(Kb, RIGHT, buff=0.2)
        chk = colorea(tx(r"\Mat{K}\InvMat{K}=\Mat{I}", font_size=50), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA, 3: COLOR_MA}, 6).move_to([4.6, 1.45, 0])
        
        with self.voiceover(text=tr("""Volvamos al ejemplo. <bookmark mark='k'/> Una secuencia de transformaciones elementales <bookmark mark='f'/> transformaba esta matriz <bookmark mark='i'/> en la identidad.""",
                                    """Back to the example. <bookmark mark='k'/> A sequence of elementary operations <bookmark mark='f'/> turned this matrix <bookmark mark='i'/> into the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("k")
            self.play(FadeIn(nK), FadeIn(Ka), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(fa, shift=0.3*RIGHT), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(Ia), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si aplicamos esas mismas transformaciones <bookmark mark='j'/> a la matriz identidad, <bookmark mark='r'/> obtenemos esta matriz, <bookmark mark='n'/> que es la inversa.""",
                                    """If we apply those same operations <bookmark mark='j'/> to the identity matrix, <bookmark mark='r'/> we get this matrix, <bookmark mark='n'/> which is the inverse.""")) as tracker:
            self.play(TransformFromCopy(fa, fb), run_time=0.9)
            self.wait_until_bookmark("j")
            self.play(FadeIn(Ib), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(Kb), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(FadeIn(nKi), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Puede comprobarlo multiplicando las dos matrices: <bookmark mark='p'/> el producto es la identidad.""",
                                    """You can check it by multiplying the two matrices: <bookmark mark='p'/> the product is the identity.""")) as tracker:
            self.play(Create(marco(Ka)), Create(marco(Kb)), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(chk), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Tres propiedades equivalentes", "Three equivalent properties"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -5.5, [1.2, -0.15, -1.5]
        hip = Tex(r"$\Mat{K}$", tr(" pre-escalonada y cuadrada:", " pre-echelon and square:"), tex_template=myTemplate, font_size=36).set_color(GRAY_A)
        hip[0].set_color(COLOR_MA)
        hip.move_to([0, 2.3, 0]).align_to([XP, 0, 0], LEFT)
        frases = [tr(" no tiene columnas nulas", " has no zero columns"),
                  tr(" es un producto de matrices elementales", " is a product of elementary matrices"),
                  tr(" tiene inversa", " is invertible")]
        props = []
        for k, (f, y) in enumerate(zip(frases, YP)):
            p = Tex(rf"{k + 1}.\;", r"$\Mat{K}$", f, tex_template=myTemplate, font_size=38)
            p[0].set_color(COLOR_ESCALAR); p[1].set_color(COLOR_MA)
            props.append(p.move_to([0, y, 0]).align_to([XP, 0, 0], LEFT))
        baja = [tx(r"\Downarrow", COLOR_ESCALAR, 44).move_to([XP + 1.0, (YP[k] + YP[k + 1])/2, 0]) for k in (0, 1)]
        j1 = rotulo("lo acabamos de demostrar", "we have just proved it", 28).next_to(baja[0], RIGHT, buff=0.3)
        j2 = rotulo("todo producto de matrices elementales es invertible", "every product of elementary matrices is invertible", 28).next_to(baja[1], RIGHT, buff=0.3)
        vuelve = CurvedArrow(props[2].get_left() + 0.2*LEFT, props[0].get_left() + 0.2*LEFT, angle=-PI/2, color=COLOR_ESCALAR, stroke_width=4, tip_length=0.22)
        j3 = rotulo("con una columna nula sería singular", "with a zero column it would be singular", 28).move_to([0, -2.35, 0]).align_to([XP, 0, 0], LEFT)
        XE = 4.7
        Kx = pinta_pivotes(matriz(K_COLS, escala=0.6), K_COLS).move_to([XE, 1.35, 0])
        Nx = pinta_pivotes(matriz(N_COLS, escala=0.6), N_COLS).move_to([XE, -1.55, 0])
        ex1 = rotulo("tiene inversa", "invertible", 32, COLOR_PIVOTE).next_to(Kx, DOWN, buff=0.18)
        ex2 = rotulo("singular", "singular", 32, COLOR_NO).next_to(Nx, DOWN, buff=0.18)
        
        with self.voiceover(text=tr("""Reunamos lo que sabemos de una matriz pre-escalonada y cuadrada. <bookmark mark='a'/> Si no tiene columnas nulas, <bookmark mark='b'/> es un producto de matrices elementales: lo acabamos de demostrar.""",
                                    """Let us gather what we know about a square pre-echelon matrix. <bookmark mark='a'/> If it has no zero columns, <bookmark mark='b'/> it is a product of elementary matrices: we have just proved it.""")) as tracker:
            self.play(Write(cabecera), FadeIn(hip), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(props[0]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(baja[0]), FadeIn(props[1]), FadeIn(j1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si es un producto de matrices elementales, <bookmark mark='c'/> tiene inversa.""",
                                    """If it is a product of elementary matrices, <bookmark mark='c'/> it is invertible.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(baja[1]), FadeIn(props[2]), FadeIn(j2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si tiene inversa, <bookmark mark='v'/> no tiene columnas nulas, porque una matriz cuadrada con una columna nula es singular.""",
                                    """And if it is invertible, <bookmark mark='v'/> it has no zero columns, because a square matrix with a zero column is singular.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(Create(vuelve), FadeIn(j3), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada propiedad lleva a la siguiente, <bookmark mark='e'/> así que las tres son equivalentes: una matriz pre-escalonada y cuadrada que cumple una de ellas, cumple las tres.""",
                                    """Each property leads to the next one, <bookmark mark='e'/> so the three are equivalent: a square pre-echelon matrix that has one of them has all three.""")) as tracker:
            flechas = [baja[0], baja[1], vuelve]
            for f in flechas:
                self.play(f.animate.set_stroke(width=8), run_time=0.25)
                self.play(f.animate.set_stroke(width=4), run_time=0.25)
            self.wait_until_bookmark("e")
            self.play(*[p[0].animate.scale(1.3) for p in props], run_time=0.3)
            self.play(*[p[0].animate.scale(1/1.3) for p in props], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso basta mirar las columnas. <bookmark mark='k'/> La matriz del ejemplo no tiene columnas nulas, y tiene inversa. <bookmark mark='n'/> Esta otra también es pre-escalonada, <bookmark mark='z'/> pero su segunda columna es nula, <bookmark mark='s'/> así que es singular.""",
                                    """So it is enough to look at the columns. <bookmark mark='k'/> The matrix of the example has no zero columns, and it is invertible. <bookmark mark='n'/> This other one is also pre-echelon, <bookmark mark='z'/> but its second column is a zero column, <bookmark mark='s'/> so it is singular.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(Kx), run_time=0.6)
            for j in range(3):
                f = franja_columna(Kx, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.2)
                self.play(FadeOut(f), run_time=0.2)
            self.play(FadeIn(ex1), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(Nx), run_time=0.6)
            self.wait_until_bookmark("z")
            fn = franja_columna(Nx, 1, COLOR_NO)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(ex2), run_time=0.5)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        hip = Tex(r"$\Mat{K}$", tr(" pre-escalonada, cuadrada y sin columnas nulas:", " pre-echelon, square, with no zero columns:"),
                  tex_template=myTemplate, font_size=36).set_color(GRAY_A).move_to([0, 2.3, 0])
        hip[0].set_color(COLOR_MA)
        f1 = colorea(tx(Q0, font_size=50), K_Q0, 10).move_to([-3.6, 1.1, 0])
        f2 = colorea(tx(KI2, font_size=50), K_KI2, 12).move_to([-3.6, -0.3, 0])
        t1 = rotulo2(["se transforma en la identidad con", "una secuencia de transformaciones elementales"],
                     ["it is turned into the identity by", "a sequence of elementary operations"], 30).move_to([2.6, 1.1, 0])
        t2 = rotulo2(["su inversa es la identidad", "transformada con la misma secuencia"],
                     ["its inverse is the identity", "transformed with the same sequence"], 30).move_to([2.6, -0.3, 0])
        f3 = Tex(r"$\Mat{K}$", tr(r" pre-escalonada y cuadrada:\quad tiene inversa $\iff$ no tiene columnas nulas",
                                  r" pre-echelon and square:\quad invertible $\iff$ no zero columns"), tex_template=myTemplate, font_size=36)
        f3[0].set_color(COLOR_MA)
        f3.scale_to_fit_width(min(f3.width, 11.6)).move_to([0, -2.1, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una matriz pre-escalonada, cuadrada y sin columnas nulas <bookmark mark='a'/> se puede transformar en la identidad con una secuencia de transformaciones elementales.""",
                                    """Let us sum up. A square pre-echelon matrix with no zero columns <bookmark mark='a'/> can be turned into the identity with a sequence of elementary operations.""")) as tracker:
            self.play(Write(cabecera), FadeIn(hip), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(f1), FadeIn(t1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su inversa <bookmark mark='b'/> es la identidad transformada con esa misma secuencia.""",
                                    """Its inverse <bookmark mark='b'/> is the identity transformed with that same sequence.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(f2), FadeIn(t2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz pre-escalonada y cuadrada <bookmark mark='c'/> tiene inversa si no tiene columnas nulas, y solo en ese caso.""",
                                    """And a square pre-echelon matrix <bookmark mark='c'/> is invertible if it has no zero columns, and only in that case.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(f3), run_time=0.8)
            self.play(Create(marco(f3, buff=0.2)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo usaremos este resultado para caracterizar todas las matrices invertibles.""",
                                    """In the next video we will use this result to characterize all invertible matrices.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V04_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V04_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        K = matriz(K_COLS, escala=0.9).move_to([-2.4, -0.5, 0])
        nomK = colorea(tx(r"\Mat{K}=", font_size=52), {0: COLOR_MA}, 2).next_to(K, LEFT, buff=0.25)
        piv = pivotes(K_COLS)   # (1, 0), (0, 1), (2, 2)
        XD = 3.4
        d_ord = rotulo("cuadrada, de orden 3", "square, of order 3", 38).move_to([XD, 1.0, 0])
        d_pre = rotulo("pre-escalonada", "pre-echelon", 38, COLOR_ESCALAR).move_to([XD, 0.0, 0])
        d_sin = rotulo("sin columnas nulas", "no zero columns", 38, COLOR_ESCALAR).move_to([XD, -1.0, 0])
        d_fil = rotulo("un pivote en cada fila", "a pivot in every row", 38, COLOR_PIVOTE).move_to([XD, -2.0, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos que una matriz pre-escalonada, cuadrada y sin columnas nulas, se puede transformar en la matriz identidad con transformaciones elementales. De ahí deduciremos que tiene inversa.""",
                                    """In this video we will see that a square pre-echelon matrix with no zero columns can be turned into the identity matrix with elementary operations. From that we will deduce that it is invertible.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz de orden tres. El pivote de una columna es su primera componente no nula. <bookmark mark='a'/> En la primera columna es el dos, <bookmark mark='b'/> en la segunda el cinco <bookmark mark='c'/> y en la tercera el tres.""",
                                    """Take this matrix of order three. The pivot of a column is its first nonzero component. <bookmark mark='a'/> In the first column it is the two, <bookmark mark='b'/> in the second the five, <bookmark mark='c'/> and in the third the three.""")) as tracker:
            self.play(FadeIn(nomK), FadeIn(K), FadeIn(d_ord), run_time=0.8)
            for marca, (i, j) in zip("abc", piv):
                self.wait_until_bookmark(marca)
                nombra_pivote(self, comp(K, i, j))
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A la derecha de cada pivote <bookmark mark='f'/> solo hay ceros, <bookmark mark='r'/> así que la matriz es pre-escalonada.""",
                                    """To the right of each pivot <bookmark mark='f'/> there are only zeros, <bookmark mark='r'/> so the matrix is pre-echelon.""")) as tracker:
            self.wait_until_bookmark("f")
            fv = [franja_derecha(K, i, j) for i, j in piv if j < 2]
            self.play(*[FadeIn(f) for f in fv], run_time=0.4)
            ceros = [comp(K, i, c) for i, j in piv for c in range(j + 1, 3)]; antes = senala(self, ceros)
            self.wait_until_bookmark("r")
            suelta(self, ceros, antes)
            self.play(FadeIn(d_pre), run_time=0.6)
        self.play(*[FadeOut(f) for f in fv], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Además, ninguna de sus columnas es nula: <bookmark mark='c'/> las tres tienen pivote. <bookmark mark='h'/> Y los tres pivotes están en filas distintas, así que hay un pivote en cada fila.""",
                                    """Besides, none of its columns is a zero column: <bookmark mark='c'/> all three have a pivot. <bookmark mark='h'/> And the three pivots are in different rows, so there is a pivot in every row.""")) as tracker:
            self.wait_until_bookmark("c")
            for j in range(3):
                f = franja_columna(K, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.25)
                self.play(FadeOut(f), run_time=0.25)
            self.play(FadeIn(d_sin), run_time=0.5)
            self.wait_until_bookmark("h")
            ff = [franja_fila(K, i, COLOR_PIVOTE) for i, j in piv]
            self.play(LaggedStart(*[FadeIn(f) for f in ff], lag_ratio=0.5), run_time=1.2)
            self.wait(max(0.2, tracker.get_remaining_duration() - 1.6))
            self.play(FadeIn(d_fil), run_time=0.6)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V04_E02_HastaLaIdentidad(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("De la matriz a la identidad", "From the matrix to the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E2 = 0.7
        M0, M1, M2, M2b = [pinta_pivotes(matriz(c, escala=E2), c) for c in (K_COLS, K1_COLS, K2_COLS, K2_COLS)]
        MI = pinta_pivotes(matriz(identidad(3), escala=E2), identidad(3))
        f1 = flecha_tau(t_in(1, 2), k_tau3(0), 6, 52)
        f2 = flecha_apilada([det_su(*p, nl=2) for p in PASO_E], font_size=52)
        for b in f2.bloques:
            b[2:4].set_color(COLOR_ESCALAR)       # el número, -3 o -2, son dos glifos
        f3 = flecha_apilada([det_pr(q_tex(a), i, nl=3) for a, i in PASO_D], font_size=52)
        for b in f3.bloques:
            b[2:5].set_color(COLOR_ESCALAR)       # la fracción son tres glifos
        esquema([M0, f1, M1, f2, M2], 1.1)
        esquema([M2b, f3, MI], -2.2)
        d_diag = rotulo("matriz diagonal", "diagonal matrix", 32).next_to(M2, DOWN, buff=0.2)
        pv0, pv1 = [comp(M0, i, j) for i, j in pivotes(K_COLS)], [comp(M1, k, k) for k in range(3)]
        
        with self.voiceover(text=tr("""Vamos a transformar esta matriz en la identidad, en tres pasos. Primero reordenamos las columnas, <bookmark mark='o'/> para que cada pivote quede más abajo que el anterior. <bookmark mark='i'/> Basta intercambiar las dos primeras columnas.""",
                                    """Let us turn this matrix into the identity, in three steps. First we reorder the columns, <bookmark mark='o'/> so that each pivot lies lower than the previous one. <bookmark mark='i'/> It is enough to interchange the first two columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("o")
            antes = destaca(self, pv0, factor=1.4)
            self.wait_until_bookmark("i")
            suelta(self, pv0, antes)
            fa, fb = franja_columna(M0, 0, COLOR_TAU), franja_columna(M0, 1, COLOR_TAU)
            self.play(FadeIn(fa), FadeIn(fb), FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(M1.get_brackets()), TransformFromCopy(M0.get_columns()[0], M1.get_columns()[1], path_arc=-PI/3),
                      TransformFromCopy(M0.get_columns()[1], M1.get_columns()[0], path_arc=-PI/3),
                      TransformFromCopy(M0.get_columns()[2], M1.get_columns()[2]), run_time=1.1)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ahora los tres pivotes <bookmark mark='d'/> están en la diagonal.""",
                                    """Now the three pivots <bookmark mark='d'/> are on the diagonal.""")) as tracker:
            self.wait_until_bookmark("d")
            antes = destaca(self, pv1, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, pv1, antes)
        self.wait(0.8)
        
        # segundo paso: con el pivote 3, anular el 9 y el 6 de su izquierda
        with self.voiceover(text=tr("""Después usamos los pivotes para anular las componentes que tienen a su izquierda. <bookmark mark='t'/> A la izquierda del tres hay un nueve y un seis.""",
                                    """Next we use the pivots to eliminate the components on their left. <bookmark mark='t'/> To the left of the three there are a nine and a six.""")) as tracker:
            self.wait_until_bookmark("t")
            fz = franja_izquierda(M1, 2, 2)
            self.play(FadeIn(fz), run_time=0.4)
            quedan = [comp(M1, 2, 0), comp(M1, 2, 1)]; antes = destaca(self, quedan, factor=1.35)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, quedan, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Para anular el nueve, <bookmark mark='s'/> restamos de la primera columna tres veces la tercera. <bookmark mark='u'/> Y para anular el seis, restamos de la segunda columna dos veces la tercera.""",
                                    """To eliminate the nine, <bookmark mark='s'/> we subtract three times the third column from the first. <bookmark mark='u'/> And to eliminate the six, we subtract twice the third column from the second.""")) as tracker:
            self.wait_until_bookmark("s")
            fi, fj = franja_columna(M1, 2, COLOR_ESCALAR), franja_columna(M1, 0, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fi), FadeIn(fj), FadeIn(f2.asta), FadeIn(f2.tau), FadeIn(f2.bloques[0]), run_time=0.6)
            self.play(FadeIn(M2.get_brackets()), TransformFromCopy(M1.get_columns()[2], M2.get_columns()[2]),
                      FadeIn(M2.get_columns()[0]), run_time=0.9)
            self.wait_until_bookmark("u")
            fk = franja_columna(M1, 1, COLOR_TAU)
            self.play(FadeOut(fj), FadeIn(fk), FadeIn(f2.bloques[1]), run_time=0.5)
            self.play(FadeIn(M2.get_columns()[1]), run_time=0.8)
        self.play(FadeOut(fi), FadeOut(fk), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A la izquierda de los otros pivotes no hay nada que anular, <bookmark mark='g'/> y ha quedado una matriz diagonal.""",
                                    """There is nothing to eliminate to the left of the other pivots, <bookmark mark='g'/> and we are left with a diagonal matrix.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(d_diag), run_time=0.5)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Transforme esta matriz diagonal en la identidad.",
                                             "Turn this diagonal matrix into the identity."),
                               invitacion_voz=tr("Pause el vídeo e intente transformar esta matriz diagonal en la identidad, con transformaciones elementales.",
                                                 "Pause the video and try to turn this diagonal matrix into the identity, with elementary operations."))
        
        # tercer paso: dividir cada columna por su pivote
        with self.voiceover(text=tr("""Por último dividimos cada columna por su pivote: <bookmark mark='m'/> multiplicamos la primera por un quinto, <bookmark mark='n'/> la segunda por un medio <bookmark mark='q'/> y la tercera por un tercio. <bookmark mark='e'/> El resultado es la matriz identidad.""",
                                    """Finally we divide each column by its pivot: <bookmark mark='m'/> we multiply the first by one fifth, <bookmark mark='n'/> the second by one half, <bookmark mark='q'/> and the third by one third. <bookmark mark='e'/> The result is the identity matrix.""")) as tracker:
            self.play(TransformFromCopy(M2, M2b), run_time=0.9)
            fc = None
            for k, marca in enumerate("mnq"):
                self.wait_until_bookmark(marca)
                nueva = franja_columna(M2b, k, COLOR_TAU)
                self.play(*([FadeOut(fc)] if fc is not None else [FadeIn(f3.asta), FadeIn(f3.tau)]), FadeIn(nueva),
                          FadeIn(f3.bloques[k]), run_time=0.5)
                fc = nueva
            self.wait_until_bookmark("e")
            self.play(FadeOut(fc), FadeIn(MI), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un intercambio de columnas <bookmark mark='x'/> es una secuencia de transformaciones elementales. Así que hemos transformado la matriz en la identidad <bookmark mark='y'/> con una secuencia de transformaciones elementales.""",
                                    """An interchange of columns <bookmark mark='x'/> is a sequence of elementary operations. So we have turned the matrix into the identity <bookmark mark='y'/> with a sequence of elementary operations.""")) as tracker:
            self.wait_until_bookmark("x")
            antes = destaca(self, [f1], factor=1.25)
            self.wait(1.6)
            suelta(self, [f1], antes)
            self.wait_until_bookmark("y")
            self.play(Create(marco(M0)), Create(marco(MI)), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V04_E03_Teorema(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Siempre se llega a la identidad", "We always reach the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        e1 = Tex(tr("Si ", "If "), r"$\Mat{K}$", tr(" es cuadrada, pre-escalonada y sin columnas nulas,",
                                                    " is square and pre-echelon, with no zero columns,"), tex_template=myTemplate, font_size=34)
        e1[1].set_color(COLOR_MA)
        e2 = VGroup(Tex(tr("existen transformaciones elementales tales que", "there are elementary operations such that"),
                        tex_template=myTemplate, font_size=34), colorea(tx(Q0, font_size=40), K_Q0, 10)).arrange(RIGHT, buff=0.25)
        enun = VGroup(e1, e2).arrange(DOWN, buff=0.16).move_to([0, 2.3, 0])
        NS, ESQ, SIG = 4, 0.85, [2, 0, 1, 3]     # orden, escala y fila del pivote de cada columna (desde 0)
        ORD = sorted(range(NS), key=lambda j: SIG[j])   # las columnas, ordenadas por la fila de su pivote
        S = esq_matriz([[r"\ast"]*NS for _ in range(NS)], ESQ).move_to([-3.7, -1.0, 0])
        cel = {(i, j): S.get_rows()[i][j].set_color(GRAY_B) for i in range(NS) for j in range(NS)}
        tipo = {ij: "*" for ij in cel}
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        
        def pone(i, j, t, color=WHITE):
            """La componente (i, j) del esquema pasa a ser t: animaciones."""
            vieja = cel[(i, j)]
            cel[(i, j)] = MathTex(t, tex_template=myTemplate).scale(ESQ).set_color(color).move_to([xs[j], ys[i], 0])
            tipo[(i, j)] = {r"\blacksquare": "p", "0": "0"}.get(t, t)
            return [FadeOut(vieja), FadeIn(cel[(i, j)])]
        
        XD = 3.3
        pasos = [rotulo("1. Reordenar las columnas", "1. Reorder the columns", 34, WHITE),
                 rotulo("2. Anular a la izquierda de cada pivote", "2. Eliminate to the left of each pivot", 34, WHITE),
                 rotulo("3. Dividir cada columna por su pivote", "3. Divide each column by its pivot", 34, WHITE)]
        for r, y in zip(pasos, (-0.4, -1.2, -2.0)):
            r.move_to([XD, y, 0]).align_to([0.4, 0, 0], LEFT)
        d_gj = rotulo("Eliminación Gauss-Jordan", "Gauss-Jordan elimination", 36, COLOR_ESCALAR).move_to([XD, 0.5, 0]).align_to([0.4, 0, 0], LEFT)
        igI = tx(r"=\Mat{I}", WHITE, 52).next_to(S, RIGHT, buff=0.25)
        
        with self.voiceover(text=tr("""Lo que hemos hecho en el ejemplo se puede hacer siempre. <bookmark mark='e'/> Si una matriz cuadrada es pre-escalonada y no tiene columnas nulas, <bookmark mark='f'/> existe una secuencia de transformaciones elementales que la transforma en la identidad.""",
                                    """What we did in the example can always be done. <bookmark mark='e'/> If a square matrix is pre-echelon and has no zero columns, <bookmark mark='f'/> there is a sequence of elementary operations that turns it into the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(e1), run_time=0.7)
            self.wait_until_bookmark("f")
            self.play(FadeIn(e2), run_time=0.7)
        self.wait(1.0)
        
        # la matriz: un pivote en cada columna y ceros a su derecha
        with self.voiceover(text=tr("""Vamos a demostrarlo con el esquema de una matriz cualquiera de ese tipo. <bookmark mark='p'/> Como ninguna columna es nula, cada una tiene su pivote. <bookmark mark='z'/> Y a la derecha de cada pivote solo hay ceros.""",
                                    """Let us prove it on the sketch of an arbitrary matrix of that kind. <bookmark mark='p'/> Since no column is a zero column, each one has its pivot. <bookmark mark='z'/> And to the right of each pivot there are only zeros.""")) as tracker:
            self.play(FadeIn(S.get_brackets()), *[FadeIn(c) for c in cel.values()], run_time=0.8)
            self.wait_until_bookmark("p")
            anims = []
            for j in range(NS):
                anims += pone(SIG[j], j, r"\blacksquare", COLOR_PIVOTE)
                for i in range(SIG[j]):
                    anims += pone(i, j, "0")
            self.play(*anims, run_time=0.9)
            self.wait_until_bookmark("z")
            fv = [franja_derecha(S, SIG[j], j) for j in range(NS - 1)]
            anims = []
            for j in range(NS):
                for c in range(j + 1, NS):
                    if tipo[(SIG[j], c)] == "*":
                        anims += pone(SIG[j], c, "0")
            self.play(*[FadeIn(f) for f in fv], *anims, run_time=0.9)
        self.play(*[FadeOut(f) for f in fv], run_time=0.3)
        assert all(tipo[(SIG[j], j)] == "p" for j in range(NS)) and sum(t == "*" for t in tipo.values()) == 4
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ya vimos que en una matriz pre-escalonada cada pivote está en una fila distinta. <bookmark mark='h'/> Esta tiene tantos pivotes como columnas, y tantas filas como columnas. Por tanto, hay un pivote en cada fila.""",
                                    """We already saw that in a pre-echelon matrix each pivot is in a different row. <bookmark mark='h'/> This one has as many pivots as columns, and as many rows as columns. Therefore, there is a pivot in every row.""")) as tracker:
            self.wait_until_bookmark("h")
            ff = [franja_fila(S, SIG[j], COLOR_PIVOTE) for j in range(NS)]
            self.play(LaggedStart(*[FadeIn(f) for f in ff], lag_ratio=0.6), run_time=2.0)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.8)
        
        # paso 1: reordenar las columnas según la fila de su pivote
        with self.voiceover(text=tr("""Primero <bookmark mark='u'/> reordenamos las columnas según la fila de su pivote. <bookmark mark='r'/> Como hay un pivote en cada fila, los pivotes quedan en la diagonal. <bookmark mark='c'/> Y por encima de cada pivote solo hay ceros, porque el pivote es la primera componente no nula de su columna.""",
                                    """First <bookmark mark='u'/> we reorder the columns by the row of their pivot. <bookmark mark='r'/> Since there is a pivot in every row, the pivots end up on the diagonal. <bookmark mark='c'/> And above each pivot there are only zeros, because the pivot is the first nonzero component of its column.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(pasos[0]), run_time=0.4)
            anims = [cel[(i, j)].animate(path_arc=(-PI/2 if ORD.index(j) > j else 0)).set_x(xs[ORD.index(j)])
                     for i in range(NS) for j in range(NS) if ORD.index(j) != j]
            self.play(*anims, run_time=1.4)
            cel = {(i, ORD.index(j)): m for (i, j), m in cel.items()}
            tipo = {(i, ORD.index(j)): t for (i, j), t in tipo.items()}
            assert all(tipo[(k, k)] == "p" for k in range(NS)) and all(tipo[(i, j)] == "0" for i in range(NS) for j in range(i + 1, NS))
            self.wait_until_bookmark("r")
            diag = [cel[(k, k)] for k in range(NS)]; antes = destaca(self, diag, factor=1.3)
            self.wait_until_bookmark("c")
            suelta(self, diag, antes)
            arriba = [cel[(i, j)] for i in range(NS) for j in range(i + 1, NS)]; antes = senala(self, arriba, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, arriba, antes)
        self.wait(0.8)
        
        # paso 2: con cada pivote, anular las componentes de su izquierda
        with self.voiceover(text=tr("""Después, <bookmark mark='u'/> con cada pivote anulamos las componentes que tiene a su izquierda. <bookmark mark='s'/> A cada una de esas columnas le restamos un múltiplo de la columna del pivote.""",
                                    """Next, <bookmark mark='u'/> with each pivot we eliminate the components on its left. <bookmark mark='s'/> From each of those columns we subtract a multiple of the pivot's column.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(pasos[1]), run_time=0.4)
            self.wait_until_bookmark("s")
            for i in range(1, NS):
                quedan = [j for j in range(i) if tipo[(i, j)] == "*"]
                if not quedan:
                    continue
                fz = franja_izquierda(S, i, i)
                self.play(FadeIn(fz), run_time=0.3)
                anims = []
                for j in quedan:
                    anims += pone(i, j, "0")
                self.play(*anims, run_time=0.6)
                self.play(FadeOut(fz), run_time=0.3)
        assert all(t != "*" for t in tipo.values())
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Como la columna del pivote <bookmark mark='z'/> tiene ceros por encima de él, <bookmark mark='f'/> las filas de arriba no cambian.""",
                                    """Since the pivot's column <bookmark mark='z'/> has zeros above the pivot, <bookmark mark='f'/> the rows above do not change.""")) as tracker:
            fc = franja_columna(S, NS - 1, COLOR_PIVOTE)
            self.play(FadeIn(fc), run_time=0.4)
            self.wait_until_bookmark("z")
            arriba = [cel[(i, NS - 1)] for i in range(NS - 1)]; antes = senala(self, arriba, factor=1.25)
            self.wait_until_bookmark("f")
            suelta(self, arriba, antes)
            ff = [franja_fila(S, i, GRAY_B) for i in range(NS - 1)]
            self.play(FadeOut(fc), *[FadeIn(f) for f in ff], run_time=0.5)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.8)
        
        # paso 3: dividir cada columna por su pivote
        with self.voiceover(text=tr("""Por último <bookmark mark='u'/> dividimos cada columna por su pivote, <bookmark mark='n'/> y todos los pivotes pasan a ser unos. <bookmark mark='i'/> Hemos llegado a la matriz identidad.""",
                                    """Finally <bookmark mark='u'/> we divide each column by its pivot, <bookmark mark='n'/> and every pivot becomes a one. <bookmark mark='i'/> We have reached the identity matrix.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(pasos[2]), run_time=0.4)
            self.wait_until_bookmark("n")
            anims = []
            for k in range(NS):
                anims += pone(k, k, "1", COLOR_PIVOTE)
            self.play(*anims, run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(igI), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los tres pasos se hacen con transformaciones elementales: <bookmark mark='g'/> son los del método de eliminación Gauss-Jordan.""",
                                    """All three steps are carried out with elementary operations: <bookmark mark='g'/> they are the steps of Gauss-Jordan elimination.""")) as tracker:
            antes = destaca(self, pasos, factor=1.08)
            self.wait_until_bookmark("g")
            suelta(self, pasos, antes)
            self.play(FadeIn(d_gj), run_time=0.6)
        self.play(Create(marco(enun)), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V04_E04_Invertible(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La matriz es invertible", "The matrix is invertible"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        YS, XI, XD = [2.2, 1.2, 0.1, -0.95, -1.9], -2.6, 3.4
        G = [colorea(tx(t, font_size=50), k, n) for t, k, n in ((Q0, K_Q0, 10), (Q1, K_Q1, 13), (Q2, K_Q2, 4), (Q3, K_Q3, 10), (Q4, K_Q4, 5))]
        for g, ig, y in zip(G, (8, 11, 2, 5, 1), YS):   # alineadas por su signo igual
            g.move_to([0, y, 0])
            g.shift((XI - g[0][ig].get_x())*RIGHT)
        r1 = rotulo2(["transformar las columnas con una secuencia", "es multiplicar por la identidad transformada"],
                     ["operating on the columns with a sequence", "is multiplying by the transformed identity"], 30).move_to([XD, YS[1], 0])
        dE = colorea(tx(DE, font_size=46), K_DE, 10)
        r2 = rotulo("producto de matrices elementales", "product of elementary matrices", 30)
        gE = VGroup(dE, r2).arrange(DOWN, buff=0.14).move_to([XD, YS[2], 0])
        r3 = Tex(tr("multiplicamos los dos lados por ", "we multiply both sides by "), r"$\InvMat{E}$", tex_template=myTemplate,
                 font_size=30).set_color(GRAY_A).move_to([XD, YS[3], 0])
        r3[1].set_color(COLOR_TAU)
        fEI = colorea(tx(EI, font_size=46), K_EI, 16).move_to([XD, YS[4], 0])
        t_inv = Tex(r"$\Mat{K}$", tr(" es invertible", " is invertible"), tex_template=myTemplate, font_size=40)
        t_inv[0].set_color(COLOR_MA)
        fKI = colorea(tx(KI, font_size=50), K_KI, 14)
        VGroup(t_inv, fKI).arrange(RIGHT, buff=1.2).move_to([0, -3.05, 0])
        
        with self.voiceover(text=tr("""Acabamos de ver que existe una secuencia de transformaciones elementales <bookmark mark='a'/> que transforma la matriz en la identidad.""",
                                    """We have just seen that there is a sequence of elementary operations <bookmark mark='a'/> that turns the matrix into the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(G[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar una secuencia a las columnas de una matriz es multiplicarla, por la derecha, <bookmark mark='m'/> por la identidad transformada con esa secuencia.""",
                                    """Applying a sequence to the columns of a matrix is the same as multiplying it, on the right, <bookmark mark='m'/> by the identity transformed with that sequence.""")) as tracker:
            nace_eq(self, G[0], G[1], fijos=[(0, 0), (9, 12)], moviles=[(k, k + 2) for k in range(1, 8)], aparecen=[1, 2, 10, 11],
                    marca="m", extra=[FadeIn(r1)])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='d'/> es un producto de matrices elementales. <bookmark mark='n'/> Para abreviar, la escribimos con la letra E.""",
                                    """The transformed identity <bookmark mark='d'/> is a product of elementary matrices. <bookmark mark='n'/> For short, we write it with the letter 'E'.""")) as tracker:
            par = [VGroup(*G[1][0][1:11])]
            antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("d")
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("n")
            suelta(self, par, antes)
            self.play(FadeIn(dE), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así, el producto de las dos matrices <bookmark mark='p'/> es la identidad.""",
                                    """So the product of the two matrices <bookmark mark='p'/> is the identity.""")) as tracker:
            nace_eq(self, G[1], G[2], fijos=[(0, 0)], moviles=[(k, 1) for k in range(1, 11)] + [(12, 3)], aparecen=[2], marca="p")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya demostramos que todo producto de matrices elementales es invertible. <bookmark mark='m'/> Multiplicamos los dos lados de la igualdad, por la derecha, por su inversa.""",
                                    """We already proved that every product of elementary matrices is invertible. <bookmark mark='m'/> We multiply both sides of the equality, on the right, by its inverse.""")) as tracker:
            antes = destaca(self, [r2], factor=1.12)
            self.wait_until_bookmark("m")
            suelta(self, [r2], antes)
            nace_eq(self, G[2], G[3], fijos=[(0, 0), (1, 1), (3, 6)], aparecen=[2, 3, 4, 5, 7, 8, 9], extra=[FadeIn(r3)], t_fijos=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la izquierda, <bookmark mark='i'/> el producto de una matriz por su inversa es la identidad, <bookmark mark='k'/> y solo queda la primera matriz. <bookmark mark='d'/> A la derecha, la identidad por una matriz da esa misma matriz.""",
                                    """On the left, <bookmark mark='i'/> the product of a matrix and its inverse is the identity, <bookmark mark='k'/> and only the first matrix remains. <bookmark mark='d'/> On the right, the identity times a matrix gives that same matrix.""")) as tracker:
            g3, g4 = G[3][0], G[4][0]
            self.wait_until_bookmark("i")
            par = [VGroup(*g3[1:5])]; antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("k")
            suelta(self, par, antes)
            self.play(TransformFromCopy(g3[0], g4[0]), run_time=0.8)
            self.wait_until_bookmark("d")
            uno = [g3[6]]; antes = destaca(self, uno, factor=1.4)
            self.wait(1.0)
            suelta(self, uno, antes)
            self.play(FadeIn(g4[1]), *[TransformFromCopy(g3[k + 5], g4[k]) for k in (2, 3, 4)], run_time=0.9)
        entero(self, G[4])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, nuestra matriz es la inversa de un producto de matrices elementales, <bookmark mark='o'/> que es otro producto de matrices elementales: <bookmark mark='s'/> el de la secuencia inversa.""",
                                    """So our matrix is the inverse of a product of elementary matrices, <bookmark mark='o'/> which is another product of elementary matrices: <bookmark mark='s'/> the one given by the inverse sequence.""")) as tracker:
            self.play(Create(marco(G[4])), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(FadeIn(fEI), run_time=0.7)
            self.wait_until_bookmark("s")
            sub = [VGroup(*fEI[0][5:16])]; antes = destaca(self, sub, factor=1.2)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, sub, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, <bookmark mark='t'/> la matriz es invertible. Y como la inversa de la inversa es la matriz de partida, <bookmark mark='v'/> su inversa es la identidad transformada con esa misma secuencia.""",
                                    """Therefore, <bookmark mark='t'/> the matrix is invertible. And since the inverse of the inverse is the matrix we started with, <bookmark mark='v'/> its inverse is the identity transformed with that same sequence.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t_inv), run_time=0.6)
            self.wait_until_bookmark("v")
            self.play(FadeIn(fKI), run_time=0.7)
            self.play(Create(marco(fKI)), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V04_E05_InversaDelEjemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La inversa del ejemplo", "The inverse in the example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E5 = 0.7
        Ka, Ia, Ib = pinta_pivotes(matriz(K_COLS, escala=E5), K_COLS), matriz(identidad(3), escala=E5), matriz(identidad(3), escala=E5)
        Kb = matriz_q(KINV_COLS, E5)
        fa, fb = flecha_sec(), flecha_sec()
        esquema([Ka, fa, Ia], 1.45, x=-1.9)
        esquema([Ib, fb, Kb], -1.5)
        VGroup(Ib, fb, Kb).shift((Ka.get_x() - Ib.get_x())*RIGHT)
        nK = colorea(tx(r"\Mat{K}=", font_size=48), {0: COLOR_MA}, 2).next_to(Ka, LEFT, buff=0.2)
        nKi = colorea(tx(r"=\InvMat{K}", font_size=48), {1: COLOR_MA, 2: COLOR_MA, 3: COLOR_MA}, 4).next_to(Kb, RIGHT, buff=0.2)
        chk = colorea(tx(r"\Mat{K}\InvMat{K}=\Mat{I}", font_size=50), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA, 3: COLOR_MA}, 6).move_to([4.6, 1.45, 0])
        
        with self.voiceover(text=tr("""Volvamos al ejemplo. <bookmark mark='k'/> Una secuencia de transformaciones elementales <bookmark mark='f'/> transformaba esta matriz <bookmark mark='i'/> en la identidad.""",
                                    """Back to the example. <bookmark mark='k'/> A sequence of elementary operations <bookmark mark='f'/> turned this matrix <bookmark mark='i'/> into the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("k")
            self.play(FadeIn(nK), FadeIn(Ka), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(fa, shift=0.3*RIGHT), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(Ia), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si aplicamos esas mismas transformaciones <bookmark mark='j'/> a la matriz identidad, <bookmark mark='r'/> obtenemos esta matriz, <bookmark mark='n'/> que es la inversa.""",
                                    """If we apply those same operations <bookmark mark='j'/> to the identity matrix, <bookmark mark='r'/> we get this matrix, <bookmark mark='n'/> which is the inverse.""")) as tracker:
            self.play(TransformFromCopy(fa, fb), run_time=0.9)
            self.wait_until_bookmark("j")
            self.play(FadeIn(Ib), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(Kb), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(FadeIn(nKi), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Puede comprobarlo multiplicando las dos matrices: <bookmark mark='p'/> el producto es la identidad.""",
                                    """You can check it by multiplying the two matrices: <bookmark mark='p'/> the product is the identity.""")) as tracker:
            self.play(Create(marco(Ka)), Create(marco(Kb)), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(chk), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V04_E06_Equivalentes(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Tres propiedades equivalentes", "Three equivalent properties"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -5.5, [1.2, -0.15, -1.5]
        hip = Tex(r"$\Mat{K}$", tr(" pre-escalonada y cuadrada:", " pre-echelon and square:"), tex_template=myTemplate, font_size=36).set_color(GRAY_A)
        hip[0].set_color(COLOR_MA)
        hip.move_to([0, 2.3, 0]).align_to([XP, 0, 0], LEFT)
        frases = [tr(" no tiene columnas nulas", " has no zero columns"),
                  tr(" es un producto de matrices elementales", " is a product of elementary matrices"),
                  tr(" tiene inversa", " is invertible")]
        props = []
        for k, (f, y) in enumerate(zip(frases, YP)):
            p = Tex(rf"{k + 1}.\;", r"$\Mat{K}$", f, tex_template=myTemplate, font_size=38)
            p[0].set_color(COLOR_ESCALAR); p[1].set_color(COLOR_MA)
            props.append(p.move_to([0, y, 0]).align_to([XP, 0, 0], LEFT))
        baja = [tx(r"\Downarrow", COLOR_ESCALAR, 44).move_to([XP + 1.0, (YP[k] + YP[k + 1])/2, 0]) for k in (0, 1)]
        j1 = rotulo("lo acabamos de demostrar", "we have just proved it", 28).next_to(baja[0], RIGHT, buff=0.3)
        j2 = rotulo("todo producto de matrices elementales es invertible", "every product of elementary matrices is invertible", 28).next_to(baja[1], RIGHT, buff=0.3)
        vuelve = CurvedArrow(props[2].get_left() + 0.2*LEFT, props[0].get_left() + 0.2*LEFT, angle=-PI/2, color=COLOR_ESCALAR, stroke_width=4, tip_length=0.22)
        j3 = rotulo("con una columna nula sería singular", "with a zero column it would be singular", 28).move_to([0, -2.35, 0]).align_to([XP, 0, 0], LEFT)
        XE = 4.7
        Kx = pinta_pivotes(matriz(K_COLS, escala=0.6), K_COLS).move_to([XE, 1.35, 0])
        Nx = pinta_pivotes(matriz(N_COLS, escala=0.6), N_COLS).move_to([XE, -1.55, 0])
        ex1 = rotulo("tiene inversa", "invertible", 32, COLOR_PIVOTE).next_to(Kx, DOWN, buff=0.18)
        ex2 = rotulo("singular", "singular", 32, COLOR_NO).next_to(Nx, DOWN, buff=0.18)
        
        with self.voiceover(text=tr("""Reunamos lo que sabemos de una matriz pre-escalonada y cuadrada. <bookmark mark='a'/> Si no tiene columnas nulas, <bookmark mark='b'/> es un producto de matrices elementales: lo acabamos de demostrar.""",
                                    """Let us gather what we know about a square pre-echelon matrix. <bookmark mark='a'/> If it has no zero columns, <bookmark mark='b'/> it is a product of elementary matrices: we have just proved it.""")) as tracker:
            self.play(Write(cabecera), FadeIn(hip), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(props[0]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(baja[0]), FadeIn(props[1]), FadeIn(j1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si es un producto de matrices elementales, <bookmark mark='c'/> tiene inversa.""",
                                    """If it is a product of elementary matrices, <bookmark mark='c'/> it is invertible.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(baja[1]), FadeIn(props[2]), FadeIn(j2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si tiene inversa, <bookmark mark='v'/> no tiene columnas nulas, porque una matriz cuadrada con una columna nula es singular.""",
                                    """And if it is invertible, <bookmark mark='v'/> it has no zero columns, because a square matrix with a zero column is singular.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(Create(vuelve), FadeIn(j3), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada propiedad lleva a la siguiente, <bookmark mark='e'/> así que las tres son equivalentes: una matriz pre-escalonada y cuadrada que cumple una de ellas, cumple las tres.""",
                                    """Each property leads to the next one, <bookmark mark='e'/> so the three are equivalent: a square pre-echelon matrix that has one of them has all three.""")) as tracker:
            flechas = [baja[0], baja[1], vuelve]
            for f in flechas:
                self.play(f.animate.set_stroke(width=8), run_time=0.25)
                self.play(f.animate.set_stroke(width=4), run_time=0.25)
            self.wait_until_bookmark("e")
            self.play(*[p[0].animate.scale(1.3) for p in props], run_time=0.3)
            self.play(*[p[0].animate.scale(1/1.3) for p in props], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso basta mirar las columnas. <bookmark mark='k'/> La matriz del ejemplo no tiene columnas nulas, y tiene inversa. <bookmark mark='n'/> Esta otra también es pre-escalonada, <bookmark mark='z'/> pero su segunda columna es nula, <bookmark mark='s'/> así que es singular.""",
                                    """So it is enough to look at the columns. <bookmark mark='k'/> The matrix of the example has no zero columns, and it is invertible. <bookmark mark='n'/> This other one is also pre-echelon, <bookmark mark='z'/> but its second column is a zero column, <bookmark mark='s'/> so it is singular.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(Kx), run_time=0.6)
            for j in range(3):
                f = franja_columna(Kx, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.2)
                self.play(FadeOut(f), run_time=0.2)
            self.play(FadeIn(ex1), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(Nx), run_time=0.6)
            self.wait_until_bookmark("z")
            fn = franja_columna(Nx, 1, COLOR_NO)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(ex2), run_time=0.5)
        self.wait(1.5)   # entre escenas

class L05_V04_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        hip = Tex(r"$\Mat{K}$", tr(" pre-escalonada, cuadrada y sin columnas nulas:", " pre-echelon, square, with no zero columns:"),
                  tex_template=myTemplate, font_size=36).set_color(GRAY_A).move_to([0, 2.3, 0])
        hip[0].set_color(COLOR_MA)
        f1 = colorea(tx(Q0, font_size=50), K_Q0, 10).move_to([-3.6, 1.1, 0])
        f2 = colorea(tx(KI2, font_size=50), K_KI2, 12).move_to([-3.6, -0.3, 0])
        t1 = rotulo2(["se transforma en la identidad con", "una secuencia de transformaciones elementales"],
                     ["it is turned into the identity by", "a sequence of elementary operations"], 30).move_to([2.6, 1.1, 0])
        t2 = rotulo2(["su inversa es la identidad", "transformada con la misma secuencia"],
                     ["its inverse is the identity", "transformed with the same sequence"], 30).move_to([2.6, -0.3, 0])
        f3 = Tex(r"$\Mat{K}$", tr(r" pre-escalonada y cuadrada:\quad tiene inversa $\iff$ no tiene columnas nulas",
                                  r" pre-echelon and square:\quad invertible $\iff$ no zero columns"), tex_template=myTemplate, font_size=36)
        f3[0].set_color(COLOR_MA)
        f3.scale_to_fit_width(min(f3.width, 11.6)).move_to([0, -2.1, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una matriz pre-escalonada, cuadrada y sin columnas nulas <bookmark mark='a'/> se puede transformar en la identidad con una secuencia de transformaciones elementales.""",
                                    """Let us sum up. A square pre-echelon matrix with no zero columns <bookmark mark='a'/> can be turned into the identity with a sequence of elementary operations.""")) as tracker:
            self.play(Write(cabecera), FadeIn(hip), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(f1), FadeIn(t1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su inversa <bookmark mark='b'/> es la identidad transformada con esa misma secuencia.""",
                                    """Its inverse <bookmark mark='b'/> is the identity transformed with that same sequence.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(f2), FadeIn(t2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz pre-escalonada y cuadrada <bookmark mark='c'/> tiene inversa si no tiene columnas nulas, y solo en ese caso.""",
                                    """And a square pre-echelon matrix <bookmark mark='c'/> is invertible if it has no zero columns, and only in that case.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(f3), run_time=0.8)
            self.play(Create(marco(f3, buff=0.2)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo usaremos este resultado para caracterizar todas las matrices invertibles.""",
                                    """In the next video we will use this result to characterize all invertible matrices.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
