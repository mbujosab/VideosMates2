from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Soluciones especiales", "Special solutions")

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

# ---- copia de L07-V04: el ejemplo del libro (Sección 7.4) ----
# filas (1,2,0,1), (0,1,1,0) y (1,2,0,1), dado por sus columnas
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

T_AI = apila_tex(r"\Mat{A}", r"\Mat{I}")                                            # 5 glifos
T_KE = apila_tex(r"\Mat{K}", r"\Mat{E}")                                            # 5
T_KJ = r"\VectC{K}{j}=\Mat{A}\VectCpE*{E}{j}"                                       # 10
K_AI = {1: COLOR_MA}
K_KE = {3: COLOR_TAU}
K_SOL = {4: COLOR_MA, 6: COLOR_TAU}


def letra(t, color=WHITE, font_size=40):
    """Una letra con su color, para las etiquetas de las partes de una matriz apilada."""
    return tx(t, color, font_size)


def nace_vector(escena, origen, v, extra=(), run_time=0.9):
    """El vector v (de vector_col) aparece con sus componentes viajando desde las de `origen` (una parte de una
    columna de la matriz apilada). Al acabar, v está en la escena como un solo objeto."""
    escena.play(*extra, FadeIn(v.get_brackets()), TransformFromCopy(origen, v.get_entries()), run_time=run_time)
    escena.add(v)


# ---- propio de L07-V05 ----
COLOR_Y = COLOR_ESCALAR      # el vector nuevo y sus componentes: amarillo
INC_Y = ["y_1", "y_2", "y_3", "y_4"]
# el caso sin columnas nulas (escena 5): las dos primeras columnas de la matriz del ejemplo
B7_COLS = A7_COLS[:2]
PASO_C = [(-2, 1, 2)]
KB_COLS, EB_COLS = transforma(B7_COLS, PASO_C), transforma(identidad(2), PASO_C)
assert KB_COLS == [[1, 0, 1], [0, 1, 0]] and es_preescalonada(KB_COLS) and pivotes(KB_COLS) == [(0, 0), (1, 1)]
assert EB_COLS == [[1, 0], [-2, 1]] and producto(B7_COLS, EB_COLS) == KB_COLS
# el cambio de variables en el ejemplo: x = Ey con y = (0, 0, y_3, y_4) es y_3 por una solución especial más y_4 por la otra
for _y3, _y4 in ((1, 0), (0, 1), (3, -2)):
    _y = [0, 0, _y3, _y4]
    assert por(K2_COLS, _y) == [0, 0, 0]
    assert por(E2_COLS, _y) == [_y3*a + _y4*b for a, b in zip(SOL_A, SOL_B)] and por(A7_COLS, por(E2_COLS, _y)) == [0, 0, 0]
assert por(K2_COLS, [1, 0, 5, 7]) != [0, 0, 0] and por(K2_COLS, [0, 1, 5, 7]) != [0, 0, 0]

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L07-V05/glifos.py)
T_XEY = r"\Vect{x}=\Mat{E}\Vect{y}"                                                 # 4
T_YEX = r"\Vect{y}=\InvMat{E}\Vect{x}"                                              # 6
T_CHK = r"\Mat{E}\Vect{y}=\Mat{E}\InvMat{E}\Vect{x}=\Vect{x}"                       # 10
T_CAD = r"\Mat{A}\Vect{x}=\Mat{A}\Mat{E}\Vect{y}=\Mat{K}\Vect{y}"                   # 9
T_EQV = r"\Mat{A}\Vect{x}=\Vect{0}\;\Longleftrightarrow\;\Mat{K}\Vect{y}=\Vect{0}"  # 10
T_KY0 = r"\Mat{K}\Vect{y}=\Vect{0}"                                                 # 4
T_FILA = r"\elemLP*{\Mat{K}\Vect{y}}{i}=\eleM{K}{i}{j}y_j\ne0"                      # 17
T_NA0 = r"\nulls{A}=\{\Vect{0}\}"                                                   # 8
T_Y0 = r"\Vect{y}=\Vect{0}"                                                         # 3
T_XE0 = r"\Vect{x}=\Mat{E}\Vect{0}=\Vect{0}"                                        # 6
K_XEY = {0: COLOR_X, 2: COLOR_TAU, 3: COLOR_Y}
K_YEX = {0: COLOR_Y, (2, 5): COLOR_TAU, 5: COLOR_X}
K_CHK = {0: COLOR_TAU, 1: COLOR_Y, (3, 7): COLOR_TAU, 7: COLOR_X, 9: COLOR_X}
K_CAD = {0: COLOR_MA, 1: COLOR_X, 3: COLOR_MA, 4: COLOR_TAU, 5: COLOR_Y, 8: COLOR_Y}
K_EQV = {0: COLOR_MA, 1: COLOR_X, 7: COLOR_Y}
K_KY0 = {1: COLOR_Y}
K_FILA = {4: COLOR_Y, (7, 12): COLOR_PIVOTE, (12, 14): COLOR_Y}
K_NA0 = {0: COLOR_CONJ, 2: COLOR_MA}
K_Y0 = {0: COLOR_Y}
K_XE0 = {0: COLOR_X, 2: COLOR_TAU}
RG = tr(r"\operatorname{rg}", r"\operatorname{rank}")    # el nombre del rango, como cada edición del libro (L05-V08)
NRG = len(tr("rg", "rank"))                              # y su número de glifos


def vector_y(letras, escala=0.8, v_buff=0.62):
    """Un vector en columna cuyas componentes son fórmulas: las incógnitas nuevas (empiezan por «y») en amarillo y
    lo demás (los ceros) en blanco."""
    v = Matrix([[x] for x in letras], v_buff=v_buff, left_bracket="(", right_bracket=")",
               element_to_mobject_config={"tex_template": myTemplate})
    for e, t in zip(v.get_entries(), letras):
        e.set_color(COLOR_Y if t.startswith("y") else WHITE)
    return v.scale(escala)


def comb_k(y, escala=0.7):
    """La combinación lineal de las columnas de la forma pre-escalonada del ejemplo, cada una con su incógnita a la
    derecha, igualada al vector nulo: (columnas, incógnitas, signos más, igual, vector)."""
    cols = [vector_col(c, escala=escala) for c in K2_COLS]
    ks = [tx(v, COLOR_Y, 44) for v in INC_Y]
    mas, ig, v0 = [tx("+", font_size=44) for _ in range(3)], tx("=", font_size=44), vector_col([0, 0, 0], escala=escala)
    piezas = [cols[0], ks[0], mas[0], cols[1], ks[1], mas[1], cols[2], ks[2], mas[2], cols[3], ks[3], ig, v0]
    fila(piezas, pegados=(0, 3, 6, 9)).move_to([0, y, 0])
    return cols, ks, mas, ig, v0


def franja_fila_comb(cols, i, x1, color=GRAY_B):
    """Franja translúcida sobre la fila i (desde 0) de los vectores de una combinación lineal, desde el primero
    hasta la abscisa x1."""
    e = cols[0].get_entries()[i]
    x0 = cols[0].get_left()[0] - 0.05
    return Rectangle(width=x1 - x0, height=e.height + 0.2, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([(x0 + x1)/2, e.get_y(), 0])


def na_comb(font_size=36):
    r"""N(A) = {combinaciones lineales de las soluciones especiales}, como el Corolario del libro."""
    m = tx(r"\nulls{A}=\{\text{" + tr("combinaciones lineales de las soluciones especiales",
                                      "linear combinations of the special solutions") + r"}\}", font_size=font_size)
    m[0][0].set_color(COLOR_CONJ); m[0][2].set_color(COLOR_MA)
    return m


def rango_tex(resto, font_size=40):
    """El rango de la matriz seguido de `resto` (dos glifos: < n, = n), con la matriz en naranja."""
    return colorea(tx(RG + r"(\Mat{A})" + resto, font_size=font_size), {NRG + 1: COLOR_MA}, NRG + 5)

class L07_V05_SolucionesEspeciales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        S0, S2 = apilada(A7_COLS, identidad(4), 0.6, 1.0, 0.72), apilada(K2_COLS, E2_COLS, 0.6, 1.0, 0.72)
        pinta_pivotes(S2, K2_COLS)
        fs = flecha_sec(48)
        esquema([S0, fs, S2], 0.55, buff=0.3, x=-2.35)
        M0 = matriz_t(A7_COLS, 0.6, 1.0, 0.72).move_to(S0)
        lA, lI = etiqueta_parte(S0, letra(r"\Mat{A}", COLOR_MA), True, LEFT, 0.15), etiqueta_parte(S0, letra(r"\Mat{I}"), False, LEFT, 0.15)
        lK, lE = etiqueta_parte(S2, letra(r"\Mat{K}"), True, RIGHT, 0.15), etiqueta_parte(S2, letra(r"\Mat{E}", COLOR_TAU), False, RIGHT, 0.15)
        kj = colorea(tx(T_KJ, font_size=40), K_SOL, 10).move_to([4.75, 1.75, 0])
        r_esp = rotulo2(["soluciones", "especiales"], ["special", "solutions"], 36, COLOR_X).move_to([4.75, y_parte(S2, False) + 0.2, 0])
        r_no0 = rotulo2(["ninguna es", "el vector nulo"], ["none of them is", "the zero vector"], 30).next_to(r_esp, DOWN, buff=0.3)
        pregunta = rotulo("¿Tiene el sistema más soluciones que sus combinaciones lineales?",
                          "Does the system have more solutions than their linear combinations?", 36, COLOR_ESCALAR).move_to([0, -2.95, 0])
        m3, m4 = marco(parte(S2, 2, False), COLOR_X, 0.1), marco(parte(S2, 3, False), COLOR_X, 0.1)
        
        with self.voiceover(text=tr("""En este vídeo demostraremos que el método de eliminación encuentra todas las soluciones de un sistema homogéneo.""",
                                    """In this video we will prove that the elimination method finds all the solutions of a homogeneous system.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos un sistema homogéneo con esta matriz de coeficientes. <bookmark mark='a'/> La apilamos sobre la identidad, <bookmark mark='s'/> y pre-escalonamos la parte superior con transformaciones elementales de las columnas.""",
                                    """Take a homogeneous system with this coefficient matrix. <bookmark mark='a'/> We stack it on top of the identity, <bookmark mark='s'/> and we reduce the upper part to pre-echelon form with elementary operations on the columns.""")) as tracker:
            self.play(FadeIn(M0), run_time=0.8)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='k'/> es una forma pre-escalonada de la matriz, <bookmark mark='e'/> y la parte inferior es la identidad transformada.""",
                                    """The upper part <bookmark mark='k'/> is a pre-echelon form of the matrix, <bookmark mark='e'/> and the lower part is the transformed identity.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gk), FadeIn(lK), run_time=0.4)
            self.wait_until_bookmark("e")
            ge = franja_parte(S2, None, False, COLOR_TAU)
            self.play(FadeOut(gk), FadeIn(ge), FadeIn(lE), run_time=0.4)
        self.play(FadeOut(ge), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cada columna, <bookmark mark='c'/> la parte superior es la matriz de coeficientes por la parte inferior. Así que los vectores que quedan <bookmark mark='n'/> bajo las columnas nulas son soluciones del sistema.""",
                                    """In each column, <bookmark mark='c'/> the upper part is the coefficient matrix times the lower part. So the vectors left <bookmark mark='n'/> below the zero columns are solutions of the system.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(kj), run_time=0.6)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fns], run_time=0.4)
            self.play(parte(S2, 2, False).animate.set_color(COLOR_X), parte(S2, 3, False).animate.set_color(COLOR_X), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A esos vectores los llamamos <bookmark mark='s'/> soluciones especiales del sistema.""",
                                    """We call those vectors <bookmark mark='s'/> the special solutions of the system.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_esp), Create(m3), Create(m4), run_time=0.7)
        self.play(*[FadeOut(f) for f in fns], run_time=0.3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='e'/> es invertible, y una matriz invertible no tiene columnas nulas. Por tanto, <bookmark mark='z'/> ninguna solución especial es el vector nulo.""",
                                    """The transformed identity <bookmark mark='e'/> is invertible, and an invertible matrix has no zero columns. Therefore, <bookmark mark='z'/> no special solution is the zero vector.""")) as tracker:
            self.wait_until_bookmark("e")
            ge = franja_parte(S2, None, False, COLOR_TAU)
            self.play(FadeIn(ge), run_time=0.3)
            self.wait_until_bookmark("z")
            self.play(FadeOut(ge), FadeIn(r_no0), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya vimos que las combinaciones lineales de soluciones también son soluciones. <bookmark mark='q'/> Falta demostrar que no hay más.""",
                                    """We already saw that linear combinations of solutions are also solutions. <bookmark mark='q'/> We still have to prove that there are no others.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(pregunta), run_time=0.6)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un cambio de variables", "A change of variables"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = apilada(K2_COLS, E2_COLS, 0.5, 1.0, 0.72).move_to([-4.6, 0.2, 0])
        pinta_pivotes(S, K2_COLS)
        lK, lE = etiqueta_parte(S, letra(r"\Mat{K}"), True, LEFT, 0.15), etiqueta_parte(S, letra(r"\Mat{E}", COLOR_TAU), False, LEFT, 0.15)
        xey = colorea(tx(T_XEY, font_size=52), K_XEY, 4).move_to([0.6, 2.1, 0])
        yex = colorea(tx(T_YEX, font_size=52), K_YEX, 6).move_to([4.4, 2.1, 0])
        chk = colorea(tx(T_CHK, font_size=40), K_CHK, 10).move_to([2.5, 1.0, 0])
        cad = colorea(tx(T_CAD, font_size=56), K_CAD, 9).move_to([2.5, -0.55, 0])
        eqv = colorea(tx(T_EQV, font_size=52), K_EQV, 10).move_to([2.5, -2.3, 0])
        m_eqv = marco(eqv, buff=0.22)
        gx, gc = xey[0], cad[0]
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='e'/> es invertible. Por eso, cualquier vector <bookmark mark='x'/> se puede escribir como el producto de la identidad transformada <bookmark mark='p'/> por otro vector.""",
                                    """The transformed identity <bookmark mark='e'/> is invertible. That is why any vector <bookmark mark='x'/> can be written as the product of the transformed identity <bookmark mark='p'/> by another vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), FadeIn(lK), FadeIn(lE), run_time=1.0)
            self.wait_until_bookmark("e")
            ge = franja_parte(S, None, False, COLOR_TAU)
            self.play(FadeIn(ge), run_time=0.3)
            self.wait_until_bookmark("x")
            self.play(FadeIn(gx[0]), run_time=0.4)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(gx[1], gx[2], gx[3])), run_time=0.6)
            entero(self, xey)
        self.play(FadeOut(ge), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Basta tomar como nuevo vector <bookmark mark='y'/> el producto de la inversa por el vector inicial. <bookmark mark='c'/> Así, la matriz por su inversa da la identidad, <bookmark mark='r'/> y recuperamos el vector inicial.""",
                                    """We just take as the new vector <bookmark mark='y'/> the product of the inverse by the initial vector. <bookmark mark='c'/> Then the matrix times its inverse gives the identity, <bookmark mark='r'/> and we get the initial vector back.""")) as tracker:
            self.wait_until_bookmark("y")
            self.play(FadeIn(yex), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(VGroup(*chk[0][:4])), TransformFromCopy(VGroup(*yex[0][2:6]), VGroup(*chk[0][4:8])), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(VGroup(chk[0][8], chk[0][9])), run_time=0.5)
            entero(self, chk)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multipliquemos ahora la matriz de coeficientes <bookmark mark='a'/> por el vector inicial. <bookmark mark='s'/> Sustituimos el vector por ese producto. <bookmark mark='k'/> Y como la matriz de coeficientes por la identidad transformada es la forma pre-escalonada, <bookmark mark='f'/> queda la forma pre-escalonada por el nuevo vector.""",
                                    """Now let us multiply the coefficient matrix <bookmark mark='a'/> by the initial vector. <bookmark mark='s'/> We replace the vector with that product. <bookmark mark='k'/> And since the coefficient matrix times the transformed identity is the pre-echelon form, <bookmark mark='f'/> we are left with the pre-echelon form times the new vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(gc[0], gc[1])), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(gc[2]), TransformFromCopy(gc[0], gc[3]), TransformFromCopy(VGroup(gx[2], gx[3]), VGroup(gc[4], gc[5])), run_time=1.0)
            self.wait_until_bookmark("k")
            ae = [gc[3], gc[4]]
            antes = destaca(self, ae, factor=1.25)
            self.wait_until_bookmark("f")
            suelta(self, ae, antes)
            self.play(FadeIn(gc[6]), TransformFromCopy(VGroup(gc[3], gc[4]), gc[7]), TransformFromCopy(gc[5], gc[8]), run_time=1.0)
            entero(self, cad)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Los dos productos <bookmark mark='d'/> son el mismo vector. <bookmark mark='q'/> Por tanto, el vector inicial es una solución del sistema exactamente cuando el nuevo vector <bookmark mark='n'/> es una solución del sistema de la forma pre-escalonada.""",
                                    """The two products <bookmark mark='d'/> are the same vector. <bookmark mark='q'/> Therefore, the initial vector is a solution of the system exactly when the new vector <bookmark mark='n'/> is a solution of the system of the pre-echelon form.""")) as tracker:
            self.wait_until_bookmark("d")
            extremos, medio = [VGroup(gc[0], gc[1]), VGroup(gc[7], gc[8])], [VGroup(gc[3], gc[4], gc[5])]
            antes = destaca(self, extremos, atenua=medio, factor=1.2)
            self.wait_until_bookmark("q")
            suelta(self, [*extremos, *medio], antes)
            self.play(FadeIn(VGroup(*eqv[0][:4])), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(*eqv[0][4:])), run_time=0.6)
            entero(self, eqv)
            self.play(Create(m_eqv), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que basta resolver ese otro sistema, que es mucho más sencillo.""",
                                    """So it is enough to solve that other system, which is much simpler.""")) as tracker:
            pass
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El sistema de la forma pre-escalonada", "The system of the pre-echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MK, VY, IG, V0 = matriz(K2_COLS, escala=0.6), vector_y(INC_Y, 0.6), tx("=", font_size=40), vector_col([0, 0, 0], escala=0.6)
        pinta_pivotes(MK, K2_COLS)
        fila([MK, VY, IG, V0], pegados=(0,)).move_to([-3.2, 2.05, 0])
        cols, ks, mas, ig, v0 = comb_k(0.2)
        VGroup(*cols, *ks, *mas, ig, v0).set_x(-1.6)
        for i, j in pivotes(K2_COLS):
            cols[j].get_entries()[i].set_color(COLOR_PIVOTE)
        x_fin = ks[3].get_right()[0] + 0.1
        res = [colorea(tx(rf"y_{k + 1}=0", font_size=36), {(0, 2): COLOR_Y}, 4) for k in range(2)]
        for k, r in enumerate(res):
            r.move_to([5.7, cols[0].get_entries()[k].get_y(), 0])
        yl, YS = colorea(tx(r"\Vect{y}=", font_size=44), {0: COLOR_Y}, 2), vector_y(["0", "0", "y_3", "y_4"], 0.6)
        fila([yl, YS]).move_to([4.2, 2.05, 0])
        lema = rotulo2([r"si $\Mat{K}$ es pre-escalonada, $\Mat{K}\Vect{y}=\Vect{0}$ exactamente cuando son cero",
                        r"las componentes de $\Vect{y}$ que multiplican a las columnas no nulas de $\Mat{K}$"],
                       [r"if $\Mat{K}$ is a pre-echelon matrix, $\Mat{K}\Vect{y}=\Vect{0}$ exactly when",
                        r"the components of $\Vect{y}$ that multiply the nonzero columns of $\Mat{K}$ are zero"], 32, WHITE).move_to([0, -1.85, 0])
        m_lema = marco(lema, buff=0.18)
        f_fila = colorea(tx(T_FILA, font_size=40), K_FILA, 17).move_to([0, -3.2, 0])
        
        with self.voiceover(text=tr("""Veámoslo primero en el ejemplo. <bookmark mark='k'/> Este es el sistema de la forma pre-escalonada, <bookmark mark='y'/> con cuatro incógnitas nuevas.""",
                                    """Let us see it first in the example. <bookmark mark='k'/> This is the system of the pre-echelon form, <bookmark mark='y'/> with four new unknowns.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("k")
            self.play(FadeIn(MK), FadeIn(VY), FadeIn(IG), FadeIn(V0), run_time=0.8)
            self.wait_until_bookmark("y")
            incs = list(VY.get_entries())
            antes = destaca(self, incs, factor=1.25)
        suelta(self, incs, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto es una combinación lineal de las columnas de la matriz. <bookmark mark='n'/> Las dos últimas columnas son nulas, y no aportan nada a la suma. <bookmark mark='l'/> Así que las dos últimas incógnitas pueden tomar cualquier valor.""",
                                    """The product is a linear combination of the columns of the matrix. <bookmark mark='n'/> The last two columns are zero columns, and they add nothing to the sum. <bookmark mark='l'/> So the last two unknowns can take any value.""")) as tracker:
            self.play(*[TransformFromCopy(VGroup(*MK.get_columns()[j]), cols[j].get_entries()) for j in range(4)],
                      *[FadeIn(c.get_brackets()) for c in cols],
                      *[TransformFromCopy(VY.get_entries()[j], ks[j]) for j in range(4)],
                      *[FadeIn(x) for x in (*mas, ig, v0)], run_time=1.2)
            self.add(*cols)
            self.wait_until_bookmark("n")
            fns = [franja(cols[2], GRAY_B, 0.06), franja(cols[3], GRAY_B, 0.06)]
            self.play(*[FadeIn(f) for f in fns], run_time=0.4)
            self.wait_until_bookmark("l")
            libres = [ks[2], ks[3]]
            antes = destaca(self, libres, factor=1.35)
            self.play(*[FadeOut(f) for f in fns], run_time=0.3)
        suelta(self, libres, antes)
        self.play(VGroup(mas[1], cols[2], ks[2], mas[2], cols[3], ks[3]).animate.set_opacity(0.35), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Fijémonos en la primera fila, <bookmark mark='f'/> la del pivote de la primera columna. A la derecha del pivote <bookmark mark='d'/> solo hay ceros. Por tanto, la primera componente de la suma <bookmark mark='r'/> es la primera incógnita, que debe ser cero.""",
                                    """Let us look at the first row, <bookmark mark='f'/> the row of the pivot of the first column. To the right of the pivot <bookmark mark='d'/> there are only zeros. Therefore, the first component of the sum <bookmark mark='r'/> is the first unknown, which must be zero.""")) as tracker:
            self.wait_until_bookmark("f")
            ff = franja_fila_comb(cols, 0, x_fin)
            self.play(FadeIn(ff), run_time=0.3)
            piv = [cols[0].get_entries()[0], comp(MK, 0, 0)]
            antes = destaca(self, piv, factor=1.4)
            self.wait_until_bookmark("d")
            suelta(self, piv, antes)
            fd = franja_derecha(MK, 0, 0)
            self.play(FadeIn(fd), run_time=0.3)
            self.wait_until_bookmark("r")
            self.play(FadeOut(fd), TransformFromCopy(ks[0], VGroup(res[0][0][0], res[0][0][1])), FadeIn(VGroup(res[0][0][2], res[0][0][3])), run_time=0.7)
            entero(self, res[0])
        self.play(FadeOut(ff), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda fila <bookmark mark='f'/> está el pivote de la segunda columna. Como la primera incógnita ya es cero, <bookmark mark='r'/> la segunda componente de la suma es la segunda incógnita, que también debe ser cero.""",
                                    """In the second row <bookmark mark='f'/> we find the pivot of the second column. Since the first unknown is already zero, <bookmark mark='r'/> the second component of the sum is the second unknown, which must also be zero.""")) as tracker:
            self.wait_until_bookmark("f")
            ff = franja_fila_comb(cols, 1, x_fin)
            self.play(FadeIn(ff), run_time=0.3)
            piv = [cols[1].get_entries()[1], comp(MK, 1, 1)]
            antes = destaca(self, piv, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, piv, antes)
            self.play(TransformFromCopy(ks[1], VGroup(res[1][0][0], res[1][0][1])), FadeIn(VGroup(res[1][0][2], res[1][0][3])), run_time=0.7)
            entero(self, res[1])
        self.play(FadeOut(ff), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que las soluciones de este sistema <bookmark mark='s'/> son los vectores cuyas dos primeras componentes son cero.""",
                                    """So the solutions of this system <bookmark mark='s'/> are the vectors whose first two components are zero.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(yl), FadeIn(YS), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con cualquier matriz pre-escalonada ocurre lo mismo. <bookmark mark='e'/> Un vector es solución de su sistema homogéneo exactamente cuando son cero las componentes que multiplican a las columnas no nulas.""",
                                    """The same happens with any pre-echelon matrix. <bookmark mark='e'/> A vector is a solution of its homogeneous system exactly when the components that multiply the nonzero columns are zero.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(lema), run_time=0.7)
            self.play(Create(m_lema), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El razonamiento es el mismo. Las columnas nulas no aportan nada. Y si alguna de las otras componentes no fuera cero, tomaríamos la primera de ellas. Los sumandos anteriores son nulos, y a la derecha de su pivote solo hay ceros. <bookmark mark='p'/> Así que, en la fila de su pivote, la suma se reduce al pivote por esa componente, <bookmark mark='n'/> que no es cero. Y el producto no sería el vector nulo.""",
                                    """The reasoning is the same. The zero columns add nothing. And if one of the other components were not zero, we would take the first of them. The earlier terms are zero, and to the right of its pivot there are only zeros. <bookmark mark='p'/> So, in the row of its pivot, the sum reduces to the pivot times that component, <bookmark mark='n'/> which is not zero. And the product would not be the zero vector.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*f_fila[0][:14])), run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(*f_fila[0][14:])), run_time=0.5)
            entero(self, f_fila)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Todas las soluciones", "All the solutions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        xl, ME, YS = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), matriz(E2_COLS, escala=0.6), vector_y(["0", "0", "y_3", "y_4"], 0.6)
        ig, mas = tx("=", font_size=44), tx("+", font_size=44)
        s3, s4 = vector_col(SOL_A, COLOR_X, 0.6), vector_col(SOL_B, COLOR_X, 0.6)
        k3, k4 = tx("y_3", COLOR_Y, 44), tx("y_4", COLOR_Y, 44)
        fila([xl, ME, YS, ig, s3, k3, mas, s4, k4], pegados=(1, 4, 7)).move_to([0, 1.55, 0])
        ME.get_entries().set_color(COLOR_TAU)
        m3, m4 = marco(s3, COLOR_X, 0.08), marco(s4, COLOR_X, 0.08)
        xey = colorea(tx(T_XEY, font_size=48), K_XEY, 4).move_to([-4.6, -0.75, 0])
        quedan = rotulo2([r"solo quedan las columnas de $\Mat{E}$ que están", r"bajo las columnas nulas de $\Mat{K}$: las soluciones especiales"],
                         [r"only the columns of $\Mat{E}$ that lie below", r"the zero columns of $\Mat{K}$ remain: the special solutions"], 32, WHITE).move_to([1.6, -0.75, 0])
        na = na_comb(36).move_to([0, -2.6, 0])
        m_na = marco(na, buff=0.22)
        
        with self.voiceover(text=tr("""Volvamos al vector inicial. <bookmark mark='e'/> Es la identidad transformada por el nuevo vector, <bookmark mark='c'/> cuyas dos primeras componentes son cero.""",
                                    """Let us go back to the initial vector. <bookmark mark='e'/> It is the transformed identity times the new vector, <bookmark mark='c'/> whose first two components are zero.""")) as tracker:
            self.play(Write(cabecera), FadeIn(xl), run_time=0.9)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ME), FadeIn(YS), run_time=0.8)
            self.wait_until_bookmark("c")
            ceros = [YS.get_entries()[0], YS.get_entries()[1]]
            antes = destaca(self, ceros, factor=1.4)
        suelta(self, ceros, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ese producto es una combinación lineal de las columnas de la identidad transformada. <bookmark mark='a'/> Las dos primeras se multiplican por cero y desaparecen. <bookmark mark='b'/> Solo quedan las dos últimas columnas, <bookmark mark='s'/> que son las soluciones especiales.""",
                                    """That product is a linear combination of the columns of the transformed identity. <bookmark mark='a'/> The first two are multiplied by zero and disappear. <bookmark mark='b'/> Only the last two columns remain, <bookmark mark='s'/> and they are the special solutions.""")) as tracker:
            self.wait_until_bookmark("a")
            fas = [franja_columna(ME, 0, GRAY_B), franja_columna(ME, 1, GRAY_B)]
            self.play(*[FadeIn(f) for f in fas], run_time=0.3)
            self.wait(0.6)
            self.play(*[FadeOut(f) for f in fas], VGroup(*ME.get_columns()[0], *ME.get_columns()[1]).animate.set_opacity(0.35), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(ig), FadeIn(mas), FadeIn(s3.get_brackets()), FadeIn(s4.get_brackets()),
                      TransformFromCopy(VGroup(*ME.get_columns()[2]), s3.get_entries()), TransformFromCopy(VGroup(*ME.get_columns()[3]), s4.get_entries()),
                      TransformFromCopy(YS.get_entries()[2], k3), TransformFromCopy(YS.get_entries()[3], k4), run_time=1.1)
            self.add(s3, s4)
            self.wait_until_bookmark("s")
            self.play(VGroup(*ME.get_columns()[2], *ME.get_columns()[3]).animate.set_color(COLOR_X), Create(m3), Create(m4), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, toda solución de este sistema es una combinación lineal de sus dos soluciones especiales.""",
                                    """So every solution of this system is a linear combination of its two special solutions.""")) as tracker:
            pass
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Con cualquier matriz ocurre lo mismo. <bookmark mark='x'/> El vector inicial es la identidad transformada por el nuevo vector. Y las componentes del nuevo vector que multiplican a las columnas no nulas de la forma pre-escalonada son cero. <bookmark mark='q'/> Así que solo quedan las columnas de la identidad transformada que están bajo las columnas nulas: las soluciones especiales.""",
                                    """The same happens with any matrix. <bookmark mark='x'/> The initial vector is the transformed identity times the new vector. And the components of the new vector that multiply the nonzero columns of the pre-echelon form are zero. <bookmark mark='q'/> So only the columns of the transformed identity that lie below the zero columns remain: the special solutions.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(xey), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(quedan), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya sabíamos que toda combinación lineal de soluciones es una solución. <bookmark mark='n'/> Así que el espacio nulo de la matriz es el conjunto de las combinaciones lineales de las soluciones especiales.""",
                                    """We already knew that every linear combination of solutions is a solution. <bookmark mark='n'/> So the null space of the matrix is the set of linear combinations of the special solutions.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(na), run_time=0.7)
            self.play(Create(m_na), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Si no hay columnas nulas", "When there are no zero columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        T0, T2 = apilada(B7_COLS, identidad(2), 0.6, 1.0, 0.72), apilada(KB_COLS, EB_COLS, 0.6, 1.0, 0.72)
        pinta_pivotes(T2, KB_COLS)
        ft = flecha_su(*PASO_C[0], font_size=44, nl=2)
        esquema([T0, ft, T2], 1.45, buff=0.25, x=-3.4)
        lK, lE = etiqueta_parte(T2, letra(r"\Mat{K}"), True, RIGHT, 0.15), etiqueta_parte(T2, letra(r"\Mat{E}", COLOR_TAU), False, RIGHT, 0.15)
        y0 = colorea(tx(T_Y0, font_size=48), K_Y0, 3).move_to([3.6, 2.3, 0])
        xe0 = colorea(tx(T_XE0, font_size=48), K_XE0, 6).move_to([3.6, 1.4, 0])
        na0 = colorea(tx(T_NA0, font_size=48), K_NA0, 8).move_to([3.6, 0.35, 0])
        m_na0 = marco(na0, buff=0.18)
        r_rg = rotulo2([r"rango de $\Mat{A}$: número de columnas no nulas de $\Mat{K}$", r"$n$: número de columnas de $\Mat{A}$"],
                       [r"rank of $\Mat{A}$: number of nonzero columns of $\Mat{K}$", r"$n$: number of columns of $\Mat{A}$"], 30).move_to([0, -0.85, 0])
        c1, i1, n1 = rango_tex("<n"), tx(r"\Longrightarrow", font_size=40), na_comb(32)
        c2, i2, n2 = rango_tex("=n"), tx(r"\Longrightarrow", font_size=40), colorea(tx(T_NA0, font_size=40), K_NA0, 8)
        fila([c1, i1, n1], buff=0.3).move_to([0, -2.0, 0])
        fila([c2, i2, n2], buff=0.3).move_to([0, -3.1, 0])
        VGroup(c2, i2, n2).shift((c1.get_left()[0] - c2.get_left()[0])*RIGHT)
        
        with self.voiceover(text=tr("""Queda el caso en que la forma pre-escalonada no tiene columnas nulas. <bookmark mark='m'/> Por ejemplo, con las dos primeras columnas de la matriz anterior, <bookmark mark='k'/> la forma pre-escalonada tiene un pivote en cada columna.""",
                                    """We are left with the case in which the pre-echelon form has no zero columns. <bookmark mark='m'/> For example, with the first two columns of the previous matrix, <bookmark mark='k'/> the pre-echelon form has a pivot in each column.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(T0), FadeIn(ft, shift=0.3*RIGHT), run_time=0.8)
            self.wait_until_bookmark("k")
            self.play(FadeIn(T2), FadeIn(lK), FadeIn(lE), run_time=0.7)
            pivs = [comp(T2, i, j) for i, j in pivotes(KB_COLS)]
            antes = destaca(self, pivs, factor=1.4)
        suelta(self, pivs, antes)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("¿Qué soluciones tiene el sistema si no hay columnas nulas?", "Which solutions does the system have if there are no zero columns?"),
                               invitacion_voz=tr("Pause el vídeo y piense qué soluciones tiene el sistema si la forma pre-escalonada no tiene columnas nulas.",
                                                 "Pause the video and think about which solutions the system has if the pre-echelon form has no zero columns."))
        
        with self.voiceover(text=tr("""Si no hay columnas nulas, tampoco hay soluciones especiales. Todas las componentes del nuevo vector <bookmark mark='y'/> deben ser cero. <bookmark mark='x'/> Y el vector inicial es la identidad transformada por el vector nulo, que es el vector nulo.""",
                                    """If there are no zero columns, there are no special solutions either. All the components of the new vector <bookmark mark='y'/> must be zero. <bookmark mark='x'/> And the initial vector is the transformed identity times the zero vector, which is the zero vector.""")) as tracker:
            self.wait_until_bookmark("y")
            self.play(FadeIn(y0), run_time=0.6)
            self.wait_until_bookmark("x")
            self.play(FadeIn(VGroup(*xe0[0][:4])), run_time=0.6)
            self.wait(max(0.2, tracker.get_remaining_duration() - 1.6))
            self.play(FadeIn(VGroup(xe0[0][4], xe0[0][5])), run_time=0.5)
            entero(self, xe0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La única solución del sistema <bookmark mark='n'/> es el vector nulo.""",
                                    """The only solution of the system <bookmark mark='n'/> is the zero vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(na0), run_time=0.6)
            self.play(Create(m_na0), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Podemos decir las dos cosas con el rango de la matriz. Recuerde que el rango <bookmark mark='r'/> es el número de columnas no nulas de cualquiera de sus formas pre-escalonadas.""",
                                    """We can state both results with the rank of the matrix. Remember that the rank <bookmark mark='r'/> is the number of nonzero columns of any of its pre-echelon forms.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_rg), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si el rango es menor que el número de columnas, <bookmark mark='b'/> el espacio nulo es el conjunto de las combinaciones lineales de las soluciones especiales. Y esto vale con cualquier secuencia de transformaciones que pre-escalone la matriz.""",
                                    """If the rank is less than the number of columns, <bookmark mark='b'/> the null space is the set of linear combinations of the special solutions. And this holds for any sequence of operations that reduces the matrix to pre-echelon form.""")) as tracker:
            self.play(FadeIn(c1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(i1), FadeIn(n1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si el rango es igual al número de columnas, <bookmark mark='c'/> el espacio nulo solo contiene al vector nulo.""",
                                    """And if the rank is equal to the number of columns, <bookmark mark='c'/> the null space contains only the zero vector.""")) as tracker:
            self.play(FadeIn(c2), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(i2), FadeIn(n2), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        g0, g1 = colorea(tx(T_AI, font_size=50), K_AI, 5), colorea(tx(T_KE, font_size=50), K_KE, 5)
        fs = flecha_sec(52)
        esquema([g0, fs, g1], 2.0, buff=0.35, x=-4.2)
        r_esp = rotulo2([r"soluciones especiales: las columnas de $\Mat{E}$", r"que quedan bajo las columnas nulas de $\Mat{K}$"],
                        [r"special solutions: the columns of $\Mat{E}$", r"left below the zero columns of $\Mat{K}$"], 32, COLOR_X).move_to([2.2, 2.0, 0])
        na = na_comb(36).move_to([0, 0.35, 0])
        m_na = marco(na, buff=0.22)
        r_sin = rotulo(r"si $\Mat{K}$ no tiene columnas nulas:", r"if $\Mat{K}$ has no zero columns:", 32)
        na0 = colorea(tx(T_NA0, font_size=40), K_NA0, 8)
        fila([r_sin, na0], buff=0.35).move_to([0, -1.0, 0])
        xey, ky0 = colorea(tx(T_XEY, font_size=44), K_XEY, 4), colorea(tx(T_KY0, font_size=44), K_KY0, 4)
        r_con = rotulo("con", "with", 32)
        fila([xey, r_con, ky0], buff=0.4).move_to([0, -2.5, 0])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='a'/> Apilamos la matriz de coeficientes sobre la identidad <bookmark mark='b'/> y pre-escalonamos la parte superior. <bookmark mark='s'/> Las soluciones especiales son las columnas de la parte inferior que quedan bajo las columnas nulas.""",
                                    """Let us sum up. <bookmark mark='a'/> We stack the coefficient matrix on top of the identity <bookmark mark='b'/> and we reduce the upper part to pre-echelon form. <bookmark mark='s'/> The special solutions are the columns of the lower part left below the zero columns.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(g0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.5)
            self.play(FadeIn(g1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_esp), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Todas las soluciones del sistema homogéneo <bookmark mark='n'/> son combinaciones lineales de las soluciones especiales. <bookmark mark='z'/> Y si no hay columnas nulas, la única solución es el vector nulo.""",
                                    """All the solutions of the homogeneous system <bookmark mark='n'/> are linear combinations of the special solutions. <bookmark mark='z'/> And if there are no zero columns, the only solution is the zero vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(na), run_time=0.7)
            self.play(Create(m_na), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(r_sin), FadeIn(na0), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las soluciones se leen en la parte inferior de la matriz apilada, y no en la forma pre-escalonada. <bookmark mark='x'/> Cada solución es la identidad transformada por una solución del sistema de la forma pre-escalonada.""",
                                    """The solutions are read in the lower part of the stacked matrix, and not in the pre-echelon form. <bookmark mark='x'/> Each solution is the transformed identity times a solution of the system of the pre-echelon form.""")) as tracker:
            antes = destaca(self, [g1[0][3]], factor=1.4)
            self.wait_until_bookmark("x")
            suelta(self, [g1[0][3]], antes)
            self.play(FadeIn(xey), run_time=0.6)
            self.play(FadeIn(r_con), FadeIn(ky0), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo contaremos las soluciones especiales, y veremos que un sistema homogéneo con más incógnitas que ecuaciones siempre tiene soluciones no nulas.""",
                                    """In the next video we will count the special solutions, and we will see that a homogeneous system with more unknowns than equations always has nonzero solutions.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L07_V05_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L07_V05_E01_Especiales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        S0, S2 = apilada(A7_COLS, identidad(4), 0.6, 1.0, 0.72), apilada(K2_COLS, E2_COLS, 0.6, 1.0, 0.72)
        pinta_pivotes(S2, K2_COLS)
        fs = flecha_sec(48)
        esquema([S0, fs, S2], 0.55, buff=0.3, x=-2.35)
        M0 = matriz_t(A7_COLS, 0.6, 1.0, 0.72).move_to(S0)
        lA, lI = etiqueta_parte(S0, letra(r"\Mat{A}", COLOR_MA), True, LEFT, 0.15), etiqueta_parte(S0, letra(r"\Mat{I}"), False, LEFT, 0.15)
        lK, lE = etiqueta_parte(S2, letra(r"\Mat{K}"), True, RIGHT, 0.15), etiqueta_parte(S2, letra(r"\Mat{E}", COLOR_TAU), False, RIGHT, 0.15)
        kj = colorea(tx(T_KJ, font_size=40), K_SOL, 10).move_to([4.75, 1.75, 0])
        r_esp = rotulo2(["soluciones", "especiales"], ["special", "solutions"], 36, COLOR_X).move_to([4.75, y_parte(S2, False) + 0.2, 0])
        r_no0 = rotulo2(["ninguna es", "el vector nulo"], ["none of them is", "the zero vector"], 30).next_to(r_esp, DOWN, buff=0.3)
        pregunta = rotulo("¿Tiene el sistema más soluciones que sus combinaciones lineales?",
                          "Does the system have more solutions than their linear combinations?", 36, COLOR_ESCALAR).move_to([0, -2.95, 0])
        m3, m4 = marco(parte(S2, 2, False), COLOR_X, 0.1), marco(parte(S2, 3, False), COLOR_X, 0.1)
        
        with self.voiceover(text=tr("""En este vídeo demostraremos que el método de eliminación encuentra todas las soluciones de un sistema homogéneo.""",
                                    """In this video we will prove that the elimination method finds all the solutions of a homogeneous system.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos un sistema homogéneo con esta matriz de coeficientes. <bookmark mark='a'/> La apilamos sobre la identidad, <bookmark mark='s'/> y pre-escalonamos la parte superior con transformaciones elementales de las columnas.""",
                                    """Take a homogeneous system with this coefficient matrix. <bookmark mark='a'/> We stack it on top of the identity, <bookmark mark='s'/> and we reduce the upper part to pre-echelon form with elementary operations on the columns.""")) as tracker:
            self.play(FadeIn(M0), run_time=0.8)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='k'/> es una forma pre-escalonada de la matriz, <bookmark mark='e'/> y la parte inferior es la identidad transformada.""",
                                    """The upper part <bookmark mark='k'/> is a pre-echelon form of the matrix, <bookmark mark='e'/> and the lower part is the transformed identity.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gk), FadeIn(lK), run_time=0.4)
            self.wait_until_bookmark("e")
            ge = franja_parte(S2, None, False, COLOR_TAU)
            self.play(FadeOut(gk), FadeIn(ge), FadeIn(lE), run_time=0.4)
        self.play(FadeOut(ge), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cada columna, <bookmark mark='c'/> la parte superior es la matriz de coeficientes por la parte inferior. Así que los vectores que quedan <bookmark mark='n'/> bajo las columnas nulas son soluciones del sistema.""",
                                    """In each column, <bookmark mark='c'/> the upper part is the coefficient matrix times the lower part. So the vectors left <bookmark mark='n'/> below the zero columns are solutions of the system.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(kj), run_time=0.6)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fns], run_time=0.4)
            self.play(parte(S2, 2, False).animate.set_color(COLOR_X), parte(S2, 3, False).animate.set_color(COLOR_X), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A esos vectores los llamamos <bookmark mark='s'/> soluciones especiales del sistema.""",
                                    """We call those vectors <bookmark mark='s'/> the special solutions of the system.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_esp), Create(m3), Create(m4), run_time=0.7)
        self.play(*[FadeOut(f) for f in fns], run_time=0.3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='e'/> es invertible, y una matriz invertible no tiene columnas nulas. Por tanto, <bookmark mark='z'/> ninguna solución especial es el vector nulo.""",
                                    """The transformed identity <bookmark mark='e'/> is invertible, and an invertible matrix has no zero columns. Therefore, <bookmark mark='z'/> no special solution is the zero vector.""")) as tracker:
            self.wait_until_bookmark("e")
            ge = franja_parte(S2, None, False, COLOR_TAU)
            self.play(FadeIn(ge), run_time=0.3)
            self.wait_until_bookmark("z")
            self.play(FadeOut(ge), FadeIn(r_no0), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya vimos que las combinaciones lineales de soluciones también son soluciones. <bookmark mark='q'/> Falta demostrar que no hay más.""",
                                    """We already saw that linear combinations of solutions are also solutions. <bookmark mark='q'/> We still have to prove that there are no others.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(pregunta), run_time=0.6)
        self.wait(1.4)   # entre escenas

class L07_V05_E02_CambioDeVariables(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un cambio de variables", "A change of variables"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = apilada(K2_COLS, E2_COLS, 0.5, 1.0, 0.72).move_to([-4.6, 0.2, 0])
        pinta_pivotes(S, K2_COLS)
        lK, lE = etiqueta_parte(S, letra(r"\Mat{K}"), True, LEFT, 0.15), etiqueta_parte(S, letra(r"\Mat{E}", COLOR_TAU), False, LEFT, 0.15)
        xey = colorea(tx(T_XEY, font_size=52), K_XEY, 4).move_to([0.6, 2.1, 0])
        yex = colorea(tx(T_YEX, font_size=52), K_YEX, 6).move_to([4.4, 2.1, 0])
        chk = colorea(tx(T_CHK, font_size=40), K_CHK, 10).move_to([2.5, 1.0, 0])
        cad = colorea(tx(T_CAD, font_size=56), K_CAD, 9).move_to([2.5, -0.55, 0])
        eqv = colorea(tx(T_EQV, font_size=52), K_EQV, 10).move_to([2.5, -2.3, 0])
        m_eqv = marco(eqv, buff=0.22)
        gx, gc = xey[0], cad[0]
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='e'/> es invertible. Por eso, cualquier vector <bookmark mark='x'/> se puede escribir como el producto de la identidad transformada <bookmark mark='p'/> por otro vector.""",
                                    """The transformed identity <bookmark mark='e'/> is invertible. That is why any vector <bookmark mark='x'/> can be written as the product of the transformed identity <bookmark mark='p'/> by another vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), FadeIn(lK), FadeIn(lE), run_time=1.0)
            self.wait_until_bookmark("e")
            ge = franja_parte(S, None, False, COLOR_TAU)
            self.play(FadeIn(ge), run_time=0.3)
            self.wait_until_bookmark("x")
            self.play(FadeIn(gx[0]), run_time=0.4)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(gx[1], gx[2], gx[3])), run_time=0.6)
            entero(self, xey)
        self.play(FadeOut(ge), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Basta tomar como nuevo vector <bookmark mark='y'/> el producto de la inversa por el vector inicial. <bookmark mark='c'/> Así, la matriz por su inversa da la identidad, <bookmark mark='r'/> y recuperamos el vector inicial.""",
                                    """We just take as the new vector <bookmark mark='y'/> the product of the inverse by the initial vector. <bookmark mark='c'/> Then the matrix times its inverse gives the identity, <bookmark mark='r'/> and we get the initial vector back.""")) as tracker:
            self.wait_until_bookmark("y")
            self.play(FadeIn(yex), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(VGroup(*chk[0][:4])), TransformFromCopy(VGroup(*yex[0][2:6]), VGroup(*chk[0][4:8])), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(VGroup(chk[0][8], chk[0][9])), run_time=0.5)
            entero(self, chk)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multipliquemos ahora la matriz de coeficientes <bookmark mark='a'/> por el vector inicial. <bookmark mark='s'/> Sustituimos el vector por ese producto. <bookmark mark='k'/> Y como la matriz de coeficientes por la identidad transformada es la forma pre-escalonada, <bookmark mark='f'/> queda la forma pre-escalonada por el nuevo vector.""",
                                    """Now let us multiply the coefficient matrix <bookmark mark='a'/> by the initial vector. <bookmark mark='s'/> We replace the vector with that product. <bookmark mark='k'/> And since the coefficient matrix times the transformed identity is the pre-echelon form, <bookmark mark='f'/> we are left with the pre-echelon form times the new vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(gc[0], gc[1])), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(gc[2]), TransformFromCopy(gc[0], gc[3]), TransformFromCopy(VGroup(gx[2], gx[3]), VGroup(gc[4], gc[5])), run_time=1.0)
            self.wait_until_bookmark("k")
            ae = [gc[3], gc[4]]
            antes = destaca(self, ae, factor=1.25)
            self.wait_until_bookmark("f")
            suelta(self, ae, antes)
            self.play(FadeIn(gc[6]), TransformFromCopy(VGroup(gc[3], gc[4]), gc[7]), TransformFromCopy(gc[5], gc[8]), run_time=1.0)
            entero(self, cad)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Los dos productos <bookmark mark='d'/> son el mismo vector. <bookmark mark='q'/> Por tanto, el vector inicial es una solución del sistema exactamente cuando el nuevo vector <bookmark mark='n'/> es una solución del sistema de la forma pre-escalonada.""",
                                    """The two products <bookmark mark='d'/> are the same vector. <bookmark mark='q'/> Therefore, the initial vector is a solution of the system exactly when the new vector <bookmark mark='n'/> is a solution of the system of the pre-echelon form.""")) as tracker:
            self.wait_until_bookmark("d")
            extremos, medio = [VGroup(gc[0], gc[1]), VGroup(gc[7], gc[8])], [VGroup(gc[3], gc[4], gc[5])]
            antes = destaca(self, extremos, atenua=medio, factor=1.2)
            self.wait_until_bookmark("q")
            suelta(self, [*extremos, *medio], antes)
            self.play(FadeIn(VGroup(*eqv[0][:4])), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(*eqv[0][4:])), run_time=0.6)
            entero(self, eqv)
            self.play(Create(m_eqv), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que basta resolver ese otro sistema, que es mucho más sencillo.""",
                                    """So it is enough to solve that other system, which is much simpler.""")) as tracker:
            pass
        self.wait(1.4)   # entre escenas

class L07_V05_E03_SistemaPreEscalonado(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El sistema de la forma pre-escalonada", "The system of the pre-echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MK, VY, IG, V0 = matriz(K2_COLS, escala=0.6), vector_y(INC_Y, 0.6), tx("=", font_size=40), vector_col([0, 0, 0], escala=0.6)
        pinta_pivotes(MK, K2_COLS)
        fila([MK, VY, IG, V0], pegados=(0,)).move_to([-3.2, 2.05, 0])
        cols, ks, mas, ig, v0 = comb_k(0.2)
        VGroup(*cols, *ks, *mas, ig, v0).set_x(-1.6)
        for i, j in pivotes(K2_COLS):
            cols[j].get_entries()[i].set_color(COLOR_PIVOTE)
        x_fin = ks[3].get_right()[0] + 0.1
        res = [colorea(tx(rf"y_{k + 1}=0", font_size=36), {(0, 2): COLOR_Y}, 4) for k in range(2)]
        for k, r in enumerate(res):
            r.move_to([5.7, cols[0].get_entries()[k].get_y(), 0])
        yl, YS = colorea(tx(r"\Vect{y}=", font_size=44), {0: COLOR_Y}, 2), vector_y(["0", "0", "y_3", "y_4"], 0.6)
        fila([yl, YS]).move_to([4.2, 2.05, 0])
        lema = rotulo2([r"si $\Mat{K}$ es pre-escalonada, $\Mat{K}\Vect{y}=\Vect{0}$ exactamente cuando son cero",
                        r"las componentes de $\Vect{y}$ que multiplican a las columnas no nulas de $\Mat{K}$"],
                       [r"if $\Mat{K}$ is a pre-echelon matrix, $\Mat{K}\Vect{y}=\Vect{0}$ exactly when",
                        r"the components of $\Vect{y}$ that multiply the nonzero columns of $\Mat{K}$ are zero"], 32, WHITE).move_to([0, -1.85, 0])
        m_lema = marco(lema, buff=0.18)
        f_fila = colorea(tx(T_FILA, font_size=40), K_FILA, 17).move_to([0, -3.2, 0])
        
        with self.voiceover(text=tr("""Veámoslo primero en el ejemplo. <bookmark mark='k'/> Este es el sistema de la forma pre-escalonada, <bookmark mark='y'/> con cuatro incógnitas nuevas.""",
                                    """Let us see it first in the example. <bookmark mark='k'/> This is the system of the pre-echelon form, <bookmark mark='y'/> with four new unknowns.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("k")
            self.play(FadeIn(MK), FadeIn(VY), FadeIn(IG), FadeIn(V0), run_time=0.8)
            self.wait_until_bookmark("y")
            incs = list(VY.get_entries())
            antes = destaca(self, incs, factor=1.25)
        suelta(self, incs, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto es una combinación lineal de las columnas de la matriz. <bookmark mark='n'/> Las dos últimas columnas son nulas, y no aportan nada a la suma. <bookmark mark='l'/> Así que las dos últimas incógnitas pueden tomar cualquier valor.""",
                                    """The product is a linear combination of the columns of the matrix. <bookmark mark='n'/> The last two columns are zero columns, and they add nothing to the sum. <bookmark mark='l'/> So the last two unknowns can take any value.""")) as tracker:
            self.play(*[TransformFromCopy(VGroup(*MK.get_columns()[j]), cols[j].get_entries()) for j in range(4)],
                      *[FadeIn(c.get_brackets()) for c in cols],
                      *[TransformFromCopy(VY.get_entries()[j], ks[j]) for j in range(4)],
                      *[FadeIn(x) for x in (*mas, ig, v0)], run_time=1.2)
            self.add(*cols)
            self.wait_until_bookmark("n")
            fns = [franja(cols[2], GRAY_B, 0.06), franja(cols[3], GRAY_B, 0.06)]
            self.play(*[FadeIn(f) for f in fns], run_time=0.4)
            self.wait_until_bookmark("l")
            libres = [ks[2], ks[3]]
            antes = destaca(self, libres, factor=1.35)
            self.play(*[FadeOut(f) for f in fns], run_time=0.3)
        suelta(self, libres, antes)
        self.play(VGroup(mas[1], cols[2], ks[2], mas[2], cols[3], ks[3]).animate.set_opacity(0.35), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Fijémonos en la primera fila, <bookmark mark='f'/> la del pivote de la primera columna. A la derecha del pivote <bookmark mark='d'/> solo hay ceros. Por tanto, la primera componente de la suma <bookmark mark='r'/> es la primera incógnita, que debe ser cero.""",
                                    """Let us look at the first row, <bookmark mark='f'/> the row of the pivot of the first column. To the right of the pivot <bookmark mark='d'/> there are only zeros. Therefore, the first component of the sum <bookmark mark='r'/> is the first unknown, which must be zero.""")) as tracker:
            self.wait_until_bookmark("f")
            ff = franja_fila_comb(cols, 0, x_fin)
            self.play(FadeIn(ff), run_time=0.3)
            piv = [cols[0].get_entries()[0], comp(MK, 0, 0)]
            antes = destaca(self, piv, factor=1.4)
            self.wait_until_bookmark("d")
            suelta(self, piv, antes)
            fd = franja_derecha(MK, 0, 0)
            self.play(FadeIn(fd), run_time=0.3)
            self.wait_until_bookmark("r")
            self.play(FadeOut(fd), TransformFromCopy(ks[0], VGroup(res[0][0][0], res[0][0][1])), FadeIn(VGroup(res[0][0][2], res[0][0][3])), run_time=0.7)
            entero(self, res[0])
        self.play(FadeOut(ff), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda fila <bookmark mark='f'/> está el pivote de la segunda columna. Como la primera incógnita ya es cero, <bookmark mark='r'/> la segunda componente de la suma es la segunda incógnita, que también debe ser cero.""",
                                    """In the second row <bookmark mark='f'/> we find the pivot of the second column. Since the first unknown is already zero, <bookmark mark='r'/> the second component of the sum is the second unknown, which must also be zero.""")) as tracker:
            self.wait_until_bookmark("f")
            ff = franja_fila_comb(cols, 1, x_fin)
            self.play(FadeIn(ff), run_time=0.3)
            piv = [cols[1].get_entries()[1], comp(MK, 1, 1)]
            antes = destaca(self, piv, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, piv, antes)
            self.play(TransformFromCopy(ks[1], VGroup(res[1][0][0], res[1][0][1])), FadeIn(VGroup(res[1][0][2], res[1][0][3])), run_time=0.7)
            entero(self, res[1])
        self.play(FadeOut(ff), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que las soluciones de este sistema <bookmark mark='s'/> son los vectores cuyas dos primeras componentes son cero.""",
                                    """So the solutions of this system <bookmark mark='s'/> are the vectors whose first two components are zero.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(yl), FadeIn(YS), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con cualquier matriz pre-escalonada ocurre lo mismo. <bookmark mark='e'/> Un vector es solución de su sistema homogéneo exactamente cuando son cero las componentes que multiplican a las columnas no nulas.""",
                                    """The same happens with any pre-echelon matrix. <bookmark mark='e'/> A vector is a solution of its homogeneous system exactly when the components that multiply the nonzero columns are zero.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(lema), run_time=0.7)
            self.play(Create(m_lema), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El razonamiento es el mismo. Las columnas nulas no aportan nada. Y si alguna de las otras componentes no fuera cero, tomaríamos la primera de ellas. Los sumandos anteriores son nulos, y a la derecha de su pivote solo hay ceros. <bookmark mark='p'/> Así que, en la fila de su pivote, la suma se reduce al pivote por esa componente, <bookmark mark='n'/> que no es cero. Y el producto no sería el vector nulo.""",
                                    """The reasoning is the same. The zero columns add nothing. And if one of the other components were not zero, we would take the first of them. The earlier terms are zero, and to the right of its pivot there are only zeros. <bookmark mark='p'/> So, in the row of its pivot, the sum reduces to the pivot times that component, <bookmark mark='n'/> which is not zero. And the product would not be the zero vector.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*f_fila[0][:14])), run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(*f_fila[0][14:])), run_time=0.5)
            entero(self, f_fila)
        self.wait(1.5)   # entre escenas

class L07_V05_E04_TodasLasSoluciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Todas las soluciones", "All the solutions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        xl, ME, YS = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), matriz(E2_COLS, escala=0.6), vector_y(["0", "0", "y_3", "y_4"], 0.6)
        ig, mas = tx("=", font_size=44), tx("+", font_size=44)
        s3, s4 = vector_col(SOL_A, COLOR_X, 0.6), vector_col(SOL_B, COLOR_X, 0.6)
        k3, k4 = tx("y_3", COLOR_Y, 44), tx("y_4", COLOR_Y, 44)
        fila([xl, ME, YS, ig, s3, k3, mas, s4, k4], pegados=(1, 4, 7)).move_to([0, 1.55, 0])
        ME.get_entries().set_color(COLOR_TAU)
        m3, m4 = marco(s3, COLOR_X, 0.08), marco(s4, COLOR_X, 0.08)
        xey = colorea(tx(T_XEY, font_size=48), K_XEY, 4).move_to([-4.6, -0.75, 0])
        quedan = rotulo2([r"solo quedan las columnas de $\Mat{E}$ que están", r"bajo las columnas nulas de $\Mat{K}$: las soluciones especiales"],
                         [r"only the columns of $\Mat{E}$ that lie below", r"the zero columns of $\Mat{K}$ remain: the special solutions"], 32, WHITE).move_to([1.6, -0.75, 0])
        na = na_comb(36).move_to([0, -2.6, 0])
        m_na = marco(na, buff=0.22)
        
        with self.voiceover(text=tr("""Volvamos al vector inicial. <bookmark mark='e'/> Es la identidad transformada por el nuevo vector, <bookmark mark='c'/> cuyas dos primeras componentes son cero.""",
                                    """Let us go back to the initial vector. <bookmark mark='e'/> It is the transformed identity times the new vector, <bookmark mark='c'/> whose first two components are zero.""")) as tracker:
            self.play(Write(cabecera), FadeIn(xl), run_time=0.9)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ME), FadeIn(YS), run_time=0.8)
            self.wait_until_bookmark("c")
            ceros = [YS.get_entries()[0], YS.get_entries()[1]]
            antes = destaca(self, ceros, factor=1.4)
        suelta(self, ceros, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ese producto es una combinación lineal de las columnas de la identidad transformada. <bookmark mark='a'/> Las dos primeras se multiplican por cero y desaparecen. <bookmark mark='b'/> Solo quedan las dos últimas columnas, <bookmark mark='s'/> que son las soluciones especiales.""",
                                    """That product is a linear combination of the columns of the transformed identity. <bookmark mark='a'/> The first two are multiplied by zero and disappear. <bookmark mark='b'/> Only the last two columns remain, <bookmark mark='s'/> and they are the special solutions.""")) as tracker:
            self.wait_until_bookmark("a")
            fas = [franja_columna(ME, 0, GRAY_B), franja_columna(ME, 1, GRAY_B)]
            self.play(*[FadeIn(f) for f in fas], run_time=0.3)
            self.wait(0.6)
            self.play(*[FadeOut(f) for f in fas], VGroup(*ME.get_columns()[0], *ME.get_columns()[1]).animate.set_opacity(0.35), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(ig), FadeIn(mas), FadeIn(s3.get_brackets()), FadeIn(s4.get_brackets()),
                      TransformFromCopy(VGroup(*ME.get_columns()[2]), s3.get_entries()), TransformFromCopy(VGroup(*ME.get_columns()[3]), s4.get_entries()),
                      TransformFromCopy(YS.get_entries()[2], k3), TransformFromCopy(YS.get_entries()[3], k4), run_time=1.1)
            self.add(s3, s4)
            self.wait_until_bookmark("s")
            self.play(VGroup(*ME.get_columns()[2], *ME.get_columns()[3]).animate.set_color(COLOR_X), Create(m3), Create(m4), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, toda solución de este sistema es una combinación lineal de sus dos soluciones especiales.""",
                                    """So every solution of this system is a linear combination of its two special solutions.""")) as tracker:
            pass
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Con cualquier matriz ocurre lo mismo. <bookmark mark='x'/> El vector inicial es la identidad transformada por el nuevo vector. Y las componentes del nuevo vector que multiplican a las columnas no nulas de la forma pre-escalonada son cero. <bookmark mark='q'/> Así que solo quedan las columnas de la identidad transformada que están bajo las columnas nulas: las soluciones especiales.""",
                                    """The same happens with any matrix. <bookmark mark='x'/> The initial vector is the transformed identity times the new vector. And the components of the new vector that multiply the nonzero columns of the pre-echelon form are zero. <bookmark mark='q'/> So only the columns of the transformed identity that lie below the zero columns remain: the special solutions.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(xey), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(quedan), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya sabíamos que toda combinación lineal de soluciones es una solución. <bookmark mark='n'/> Así que el espacio nulo de la matriz es el conjunto de las combinaciones lineales de las soluciones especiales.""",
                                    """We already knew that every linear combination of solutions is a solution. <bookmark mark='n'/> So the null space of the matrix is the set of linear combinations of the special solutions.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(na), run_time=0.7)
            self.play(Create(m_na), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L07_V05_E05_SinColumnasNulas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Si no hay columnas nulas", "When there are no zero columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        T0, T2 = apilada(B7_COLS, identidad(2), 0.6, 1.0, 0.72), apilada(KB_COLS, EB_COLS, 0.6, 1.0, 0.72)
        pinta_pivotes(T2, KB_COLS)
        ft = flecha_su(*PASO_C[0], font_size=44, nl=2)
        esquema([T0, ft, T2], 1.45, buff=0.25, x=-3.4)
        lK, lE = etiqueta_parte(T2, letra(r"\Mat{K}"), True, RIGHT, 0.15), etiqueta_parte(T2, letra(r"\Mat{E}", COLOR_TAU), False, RIGHT, 0.15)
        y0 = colorea(tx(T_Y0, font_size=48), K_Y0, 3).move_to([3.6, 2.3, 0])
        xe0 = colorea(tx(T_XE0, font_size=48), K_XE0, 6).move_to([3.6, 1.4, 0])
        na0 = colorea(tx(T_NA0, font_size=48), K_NA0, 8).move_to([3.6, 0.35, 0])
        m_na0 = marco(na0, buff=0.18)
        r_rg = rotulo2([r"rango de $\Mat{A}$: número de columnas no nulas de $\Mat{K}$", r"$n$: número de columnas de $\Mat{A}$"],
                       [r"rank of $\Mat{A}$: number of nonzero columns of $\Mat{K}$", r"$n$: number of columns of $\Mat{A}$"], 30).move_to([0, -0.85, 0])
        c1, i1, n1 = rango_tex("<n"), tx(r"\Longrightarrow", font_size=40), na_comb(32)
        c2, i2, n2 = rango_tex("=n"), tx(r"\Longrightarrow", font_size=40), colorea(tx(T_NA0, font_size=40), K_NA0, 8)
        fila([c1, i1, n1], buff=0.3).move_to([0, -2.0, 0])
        fila([c2, i2, n2], buff=0.3).move_to([0, -3.1, 0])
        VGroup(c2, i2, n2).shift((c1.get_left()[0] - c2.get_left()[0])*RIGHT)
        
        with self.voiceover(text=tr("""Queda el caso en que la forma pre-escalonada no tiene columnas nulas. <bookmark mark='m'/> Por ejemplo, con las dos primeras columnas de la matriz anterior, <bookmark mark='k'/> la forma pre-escalonada tiene un pivote en cada columna.""",
                                    """We are left with the case in which the pre-echelon form has no zero columns. <bookmark mark='m'/> For example, with the first two columns of the previous matrix, <bookmark mark='k'/> the pre-echelon form has a pivot in each column.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(T0), FadeIn(ft, shift=0.3*RIGHT), run_time=0.8)
            self.wait_until_bookmark("k")
            self.play(FadeIn(T2), FadeIn(lK), FadeIn(lE), run_time=0.7)
            pivs = [comp(T2, i, j) for i, j in pivotes(KB_COLS)]
            antes = destaca(self, pivs, factor=1.4)
        suelta(self, pivs, antes)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("¿Qué soluciones tiene el sistema si no hay columnas nulas?", "Which solutions does the system have if there are no zero columns?"),
                               invitacion_voz=tr("Pause el vídeo y piense qué soluciones tiene el sistema si la forma pre-escalonada no tiene columnas nulas.",
                                                 "Pause the video and think about which solutions the system has if the pre-echelon form has no zero columns."))
        
        with self.voiceover(text=tr("""Si no hay columnas nulas, tampoco hay soluciones especiales. Todas las componentes del nuevo vector <bookmark mark='y'/> deben ser cero. <bookmark mark='x'/> Y el vector inicial es la identidad transformada por el vector nulo, que es el vector nulo.""",
                                    """If there are no zero columns, there are no special solutions either. All the components of the new vector <bookmark mark='y'/> must be zero. <bookmark mark='x'/> And the initial vector is the transformed identity times the zero vector, which is the zero vector.""")) as tracker:
            self.wait_until_bookmark("y")
            self.play(FadeIn(y0), run_time=0.6)
            self.wait_until_bookmark("x")
            self.play(FadeIn(VGroup(*xe0[0][:4])), run_time=0.6)
            self.wait(max(0.2, tracker.get_remaining_duration() - 1.6))
            self.play(FadeIn(VGroup(xe0[0][4], xe0[0][5])), run_time=0.5)
            entero(self, xe0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La única solución del sistema <bookmark mark='n'/> es el vector nulo.""",
                                    """The only solution of the system <bookmark mark='n'/> is the zero vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(na0), run_time=0.6)
            self.play(Create(m_na0), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Podemos decir las dos cosas con el rango de la matriz. Recuerde que el rango <bookmark mark='r'/> es el número de columnas no nulas de cualquiera de sus formas pre-escalonadas.""",
                                    """We can state both results with the rank of the matrix. Remember that the rank <bookmark mark='r'/> is the number of nonzero columns of any of its pre-echelon forms.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_rg), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si el rango es menor que el número de columnas, <bookmark mark='b'/> el espacio nulo es el conjunto de las combinaciones lineales de las soluciones especiales. Y esto vale con cualquier secuencia de transformaciones que pre-escalone la matriz.""",
                                    """If the rank is less than the number of columns, <bookmark mark='b'/> the null space is the set of linear combinations of the special solutions. And this holds for any sequence of operations that reduces the matrix to pre-echelon form.""")) as tracker:
            self.play(FadeIn(c1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(i1), FadeIn(n1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si el rango es igual al número de columnas, <bookmark mark='c'/> el espacio nulo solo contiene al vector nulo.""",
                                    """And if the rank is equal to the number of columns, <bookmark mark='c'/> the null space contains only the zero vector.""")) as tracker:
            self.play(FadeIn(c2), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(i2), FadeIn(n2), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L07_V05_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        g0, g1 = colorea(tx(T_AI, font_size=50), K_AI, 5), colorea(tx(T_KE, font_size=50), K_KE, 5)
        fs = flecha_sec(52)
        esquema([g0, fs, g1], 2.0, buff=0.35, x=-4.2)
        r_esp = rotulo2([r"soluciones especiales: las columnas de $\Mat{E}$", r"que quedan bajo las columnas nulas de $\Mat{K}$"],
                        [r"special solutions: the columns of $\Mat{E}$", r"left below the zero columns of $\Mat{K}$"], 32, COLOR_X).move_to([2.2, 2.0, 0])
        na = na_comb(36).move_to([0, 0.35, 0])
        m_na = marco(na, buff=0.22)
        r_sin = rotulo(r"si $\Mat{K}$ no tiene columnas nulas:", r"if $\Mat{K}$ has no zero columns:", 32)
        na0 = colorea(tx(T_NA0, font_size=40), K_NA0, 8)
        fila([r_sin, na0], buff=0.35).move_to([0, -1.0, 0])
        xey, ky0 = colorea(tx(T_XEY, font_size=44), K_XEY, 4), colorea(tx(T_KY0, font_size=44), K_KY0, 4)
        r_con = rotulo("con", "with", 32)
        fila([xey, r_con, ky0], buff=0.4).move_to([0, -2.5, 0])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='a'/> Apilamos la matriz de coeficientes sobre la identidad <bookmark mark='b'/> y pre-escalonamos la parte superior. <bookmark mark='s'/> Las soluciones especiales son las columnas de la parte inferior que quedan bajo las columnas nulas.""",
                                    """Let us sum up. <bookmark mark='a'/> We stack the coefficient matrix on top of the identity <bookmark mark='b'/> and we reduce the upper part to pre-echelon form. <bookmark mark='s'/> The special solutions are the columns of the lower part left below the zero columns.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(g0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.5)
            self.play(FadeIn(g1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_esp), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Todas las soluciones del sistema homogéneo <bookmark mark='n'/> son combinaciones lineales de las soluciones especiales. <bookmark mark='z'/> Y si no hay columnas nulas, la única solución es el vector nulo.""",
                                    """All the solutions of the homogeneous system <bookmark mark='n'/> are linear combinations of the special solutions. <bookmark mark='z'/> And if there are no zero columns, the only solution is the zero vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(na), run_time=0.7)
            self.play(Create(m_na), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(r_sin), FadeIn(na0), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las soluciones se leen en la parte inferior de la matriz apilada, y no en la forma pre-escalonada. <bookmark mark='x'/> Cada solución es la identidad transformada por una solución del sistema de la forma pre-escalonada.""",
                                    """The solutions are read in the lower part of the stacked matrix, and not in the pre-echelon form. <bookmark mark='x'/> Each solution is the transformed identity times a solution of the system of the pre-echelon form.""")) as tracker:
            antes = destaca(self, [g1[0][3]], factor=1.4)
            self.wait_until_bookmark("x")
            suelta(self, [g1[0][3]], antes)
            self.play(FadeIn(xey), run_time=0.6)
            self.play(FadeIn(r_con), FadeIn(ky0), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo contaremos las soluciones especiales, y veremos que un sistema homogéneo con más incógnitas que ecuaciones siempre tiene soluciones no nulas.""",
                                    """In the next video we will count the special solutions, and we will see that a homogeneous system with more unknowns than equations always has nonzero solutions.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
