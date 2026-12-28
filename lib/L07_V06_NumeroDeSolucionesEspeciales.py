from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Número de soluciones especiales", "Number of special solutions")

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

# ---- copia de L07-V05 ----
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


# ---- propio de L07-V06 ----
COLOR_P = COLOR_ESCALAR      # los parámetros: amarillo
# escena 2: una transformación más sobre la matriz apilada final (sumar la tercera columna a la cuarta)
PASO_D = [(1, 3, 4)]
K3_COLS, E3_COLS = transforma(K2_COLS, PASO_D), transforma(E2_COLS, PASO_D)
assert K3_COLS == K2_COLS and es_preescalonada(K3_COLS)                     # la parte superior no cambia
assert E3_COLS[:3] == E2_COLS[:3] and E3_COLS[3] == [1, -1, 1, 1] and E3_COLS[3] != E2_COLS[3]
assert producto(A7_COLS, E3_COLS) == K3_COLS and por(A7_COLS, E3_COLS[3]) == [0, 0, 0]
# el recuento del ejemplo: cuatro columnas, rango dos, dos columnas nulas
N_A, RANGO_A = len(A7_COLS), len(pivotes(K2_COLS))
assert (N_A, RANGO_A) == (4, 2) and sum(1 for c in K2_COLS if not any(c)) == N_A - RANGO_A == 2
assert len(A7_COLS[0]) == 3 < N_A                                           # más columnas que filas
# escena 4: unos parámetros y la solución que dan
P_EJ = [1, 2]
V_EJ = por([SOL_A, SOL_B], P_EJ)
assert V_EJ == [0, -1, 1, 2] and por(A7_COLS, V_EJ) == [0, 0, 0]
# escena 5: el segundo ejemplo de la Sección 7.2 del libro (la matriz de L07-V02 y L07-V03), de izquierda a derecha
PASO_E = [(-1, 1, 2), (2, 1, 3), (1, 2, 3)]
KC_COLS, EC_COLS = transforma(A_COLS, PASO_E), transforma(identidad(3), PASO_E)
assert A_COLS == [[1, 1, -2], [1, -2, 1], [-2, 1, 1]]
assert KC_COLS == [[1, 1, -2], [0, -3, 3], [0, 0, 0]] and es_preescalonada(KC_COLS) and pivotes(KC_COLS) == [(0, 0), (1, 1)]
assert EC_COLS == [[1, 0, 0], [-1, 1, 0], [1, 1, 1]] and producto(A_COLS, EC_COLS) == KC_COLS
assert por(A_COLS, EC_COLS[2]) == [0, 0, 0]

# las fórmulas del vídeo (glifos contados con tmp/glifos_L07-V06/glifos.py)
T_AMN = r"\Mat{A}\in\R[m\times n],\quad m<n"                                        # 10
T_PV = r"\Vect{p}=(1,\,2,)\;\Longrightarrow\;\Vect{v}=(0,\,-1,\,1,\,2,)"            # 23
K_AMN = {0: COLOR_MA}
K_PV = {0: COLOR_P, 3: COLOR_P, 5: COLOR_P, 10: COLOR_X, 13: COLOR_X, (15, 17): COLOR_X, 18: COLOR_X, 20: COLOR_X}


def con_rango(antes="", n_antes=0, despues="", n_despues=0, font_size=44):
    """Una fórmula con el rango de la matriz en medio; n_antes y n_despues, los glifos de lo que va delante y detrás.
    La matriz, en naranja."""
    return colorea(tx(antes + RG + r"(\Mat{A})" + despues, font_size=font_size), {n_antes + NRG + 1: COLOR_MA},
                   n_antes + NRG + 3 + n_despues)


def llave(izquierda=True, alto=1.6):
    """Una llave alta (la de un conjunto escrito con una matriz dentro), de la altura `alto`."""
    hueco = r"\vphantom{\begin{bmatrix}1\\1\\1\\1\end{bmatrix}}"
    m = tx((r"\left\{" + hueco + r"\right.") if izquierda else (r"\left." + hueco + r"\right\}"))
    return m.scale_to_fit_height(alto)


def numero_especiales(font_size=44):
    """«número de soluciones especiales = n - rg(A)»: el texto (atributo `texto`) y la fórmula (`formula`)."""
    r = rotulo("número de soluciones especiales $=$", "number of special solutions $=$", font_size - 8, WHITE)
    f = con_rango("n-", 2, font_size=font_size)
    g = fila([r, f], buff=0.25)
    g.texto, g.formula = r, f
    return g


def mas_incognitas(font_size=34):
    """El corolario, como lo dice la voz: más incógnitas que ecuaciones implica que hay soluciones no nulas."""
    return Tex(tr("más incógnitas que ecuaciones", "more unknowns than equations"), r"$\;\Longrightarrow\;$",
               tr("hay soluciones no nulas", "there are nonzero solutions"), tex_template=myTemplate, font_size=font_size)


def nombre_ecuaciones(es, en, resto_es, resto_en, font_size=32):
    """El nombre de un tipo de ecuaciones (en amarillo) y para qué sirven: [0] es el nombre y [1] el resto."""
    r = Tex(tr(es, en), tr(resto_es, resto_en), tex_template=myTemplate, font_size=font_size)
    r[0].set_color(COLOR_ESCALAR)
    return r

class L07_V06_NumeroDeSolucionesEspeciales(MiEscenaConVoz):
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
        m3, m4 = marco(parte(S2, 2, False), COLOR_X, 0.1), marco(parte(S2, 3, False), COLOR_X, 0.1)
        r1 = rotulo(r"columnas de $\Mat{K}$: 4", r"columns of $\Mat{K}$: 4", 34, WHITE)
        r2 = rotulo("columnas con pivote: 2", "columns with a pivot: 2", 34, WHITE)
        r3 = rotulo("columnas nulas: $4-2=2$", "zero columns: $4-2=2$", 34, WHITE)
        VGroup(r1, r2, r3).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.3, 1.4, 0])
        r4 = rotulo("2 soluciones especiales", "2 special solutions", 36, COLOR_X).move_to([4.3, y_parte(S2, False), 0])
        na = na_comb(34).move_to([0, -2.95, 0])
        
        with self.voiceover(text=tr("""En este vídeo contaremos las soluciones especiales de un sistema homogéneo. Y veremos que un sistema homogéneo con más incógnitas que ecuaciones siempre tiene soluciones no nulas.""",
                                    """In this video we will count the special solutions of a homogeneous system. And we will see that a homogeneous system with more unknowns than equations always has nonzero solutions.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Recordemos el método con este ejemplo. <bookmark mark='a'/> Apilamos la matriz de coeficientes sobre la identidad, <bookmark mark='s'/> y pre-escalonamos la parte superior con transformaciones elementales de las columnas.""",
                                    """Let us recall the method with this example. <bookmark mark='a'/> We stack the coefficient matrix on top of the identity, <bookmark mark='s'/> and we reduce the upper part to pre-echelon form with elementary operations on the columns.""")) as tracker:
            self.play(FadeIn(M0), run_time=0.8)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S2), FadeIn(lK), FadeIn(lE), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las soluciones especiales <bookmark mark='e'/> son los vectores que quedan bajo <bookmark mark='n'/> las columnas nulas de la forma pre-escalonada. <bookmark mark='t'/> Y todas las soluciones del sistema son combinaciones lineales de ellas.""",
                                    """The special solutions <bookmark mark='e'/> are the vectors left below <bookmark mark='n'/> the zero columns of the pre-echelon form. <bookmark mark='t'/> And all the solutions of the system are linear combinations of them.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(parte(S2, 2, False).animate.set_color(COLOR_X), parte(S2, 3, False).animate.set_color(COLOR_X), Create(m3), Create(m4), run_time=0.6)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fns], run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(*[FadeOut(f) for f in fns], FadeIn(na), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Contemos las soluciones especiales. <bookmark mark='c'/> La forma pre-escalonada tiene cuatro columnas. <bookmark mark='p'/> Dos de ellas tienen pivote, <bookmark mark='z'/> y las otras dos son nulas. <bookmark mark='r'/> Bajo cada columna nula hay una solución especial: en total, dos.""",
                                    """Let us count the special solutions. <bookmark mark='c'/> The pre-echelon form has four columns. <bookmark mark='p'/> Two of them have a pivot, <bookmark mark='z'/> and the other two are zero columns. <bookmark mark='r'/> Below each zero column there is one special solution: two in all.""")) as tracker:
            self.wait_until_bookmark("c")
            gk = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gk), FadeIn(r1), run_time=0.4)
            self.wait_until_bookmark("p")
            self.play(FadeOut(gk), FadeIn(r2), run_time=0.3)
            pivs = [comp(S2, i, j) for i, j in pivotes(K2_COLS)]
            antes = destaca(self, pivs, factor=1.4)
            self.wait_until_bookmark("z")
            suelta(self, pivs, antes)
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fns], FadeIn(r3), run_time=0.4)
            self.wait_until_bookmark("r")
            fes = [franja_parte(S2, j, False, COLOR_X) for j in (2, 3)]
            self.play(*[FadeOut(f) for f in fns], *[FadeIn(f) for f in fes], FadeIn(r4), run_time=0.4)
        self.play(*[FadeOut(f) for f in fes], run_time=0.3)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Con otra secuencia", "With another sequence"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S2, S3 = apilada(K2_COLS, E2_COLS, 0.6, 1.0, 0.72), apilada(K3_COLS, E3_COLS, 0.6, 1.0, 0.72)
        pinta_pivotes(S2, K2_COLS); pinta_pivotes(S3, K3_COLS)
        ft = flecha_su(*PASO_D[0], font_size=44, nl=1)
        esquema([S2, ft, S3], 0.55, buff=0.3, x=-2.9)
        for j in (2, 3):
            parte(S2, j, False).set_color(COLOR_X)
        m3, m4 = marco(parte(S2, 2, False), COLOR_X, 0.1), marco(parte(S2, 3, False), COLOR_X, 0.1)
        n3, n4 = marco(parte(S3, 2, False), COLOR_X, 0.1), marco(parte(S3, 3, False), COLOR_X, 0.1)
        lK, lE = etiqueta_parte(S3, letra(r"\Mat{K}"), True, RIGHT, 0.15), etiqueta_parte(S3, letra(r"\Mat{E}", COLOR_TAU), False, RIGHT, 0.15)
        r_rg = rotulo2([r"rango de $\Mat{A}$: número de", r"columnas no nulas de $\Mat{K}$"],
                       [r"rank of $\Mat{A}$: number of", r"nonzero columns of $\Mat{K}$"], 30).move_to([4.3, 2.15, 0])
        q1 = rotulo(r"columnas de $\Mat{K}$: $n$", r"columns of $\Mat{K}$: $n$", 34, WHITE)
        q2 = rotulo(r"columnas no nulas: $" + RG + r"(\Mat{A})$", r"nonzero columns: $" + RG + r"(\Mat{A})$", 34, WHITE)
        q3 = rotulo(r"columnas nulas: $n-" + RG + r"(\Mat{A})$", r"zero columns: $n-" + RG + r"(\Mat{A})$", 34, WHITE)
        VGroup(q1, q2, q3).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.3, 0.55, 0])
        ej = tx("4-2=2", font_size=40).move_to([4.3, -1.0, 0])
        prop = numero_especiales(44).move_to([0, -2.3, 0])
        m_prop = marco(prop, buff=0.2)
        r_sec = rotulo("con cualquier secuencia de transformaciones que pre-escalone la matriz",
                       "for any sequence of operations that reduces the matrix to pre-echelon form", 28).move_to([0, -3.3, 0])
        
        with self.voiceover(text=tr("""Las soluciones especiales dependen de la secuencia de transformaciones. Apliquemos a esta matriz apilada una transformación más: <bookmark mark='t'/> sumemos la tercera columna <bookmark mark='c'/> a la cuarta.""",
                                    """The special solutions depend on the sequence of operations. Let us apply one more operation to this stacked matrix: <bookmark mark='t'/> let us add the third column <bookmark mark='c'/> to the fourth.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S2), FadeIn(m3), FadeIn(m4), run_time=1.0)
            self.wait_until_bookmark("t")
            f3 = franja_columna(S2, 2, COLOR_ESCALAR)
            self.play(FadeIn(ft, shift=0.3*RIGHT), FadeIn(f3), run_time=0.6)
            self.wait_until_bookmark("c")
            f4 = franja_columna(S2, 3, COLOR_TAU)
            self.play(FadeIn(f4), run_time=0.3)
        self.play(FadeIn(S3), run_time=0.8)
        self.play(FadeOut(f3), FadeOut(f4), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='k'/> no cambia, porque esas dos columnas son nulas: sigue siendo pre-escalonada. <bookmark mark='e'/> Pero bajo la cuarta columna ha quedado otro vector. <bookmark mark='s'/> Con esta secuencia, la segunda solución especial es distinta.""",
                                    """The upper part <bookmark mark='k'/> does not change, because those two columns are zero columns: it is still a pre-echelon matrix. <bookmark mark='e'/> But below the fourth column we now have another vector. <bookmark mark='s'/> With this sequence, the second special solution is different.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S3, None, True, GRAY_B)
            self.play(FadeIn(gk), FadeIn(lK), run_time=0.4)
            self.wait_until_bookmark("e")
            ge = franja_parte(S3, 3, False, COLOR_TAU)
            self.play(FadeOut(gk), FadeIn(ge), FadeIn(lE), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeOut(ge), parte(S3, 2, False).animate.set_color(COLOR_X), parte(S3, 3, False).animate.set_color(COLOR_X),
                      Create(n3), Create(n4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Lo que no cambia es su número. Recuerde que el rango de una matriz <bookmark mark='r'/> es el número de columnas no nulas de cualquiera de sus formas pre-escalonadas.""",
                                    """What does not change is how many there are. Remember that the rank of a matrix <bookmark mark='r'/> is the number of nonzero columns of any of its pre-echelon forms.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_rg), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La forma pre-escalonada <bookmark mark='n'/> tiene tantas columnas como la matriz. <bookmark mark='z'/> El rango dice cuántas de ellas no son nulas. <bookmark mark='q'/> Las demás son nulas, y bajo cada una hay una solución especial.""",
                                    """The pre-echelon form <bookmark mark='n'/> has as many columns as the matrix. <bookmark mark='z'/> The rank tells us how many of them are nonzero. <bookmark mark='q'/> The rest are zero columns, and below each of them there is one special solution.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(q1), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(FadeIn(q2), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(FadeIn(q3), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, el número de soluciones especiales <bookmark mark='p'/> es el número de columnas menos el rango, <bookmark mark='c'/> sea cual sea la secuencia de transformaciones.""",
                                    """So the number of special solutions <bookmark mark='p'/> is the number of columns minus the rank, <bookmark mark='c'/> whatever the sequence of operations.""")) as tracker:
            self.play(FadeIn(prop.texto), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(prop.formula), run_time=0.6)
            self.play(Create(m_prop), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_sec), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En este ejemplo la matriz tiene cuatro columnas y su rango es dos. <bookmark mark='e'/> Por eso hay dos soluciones especiales con las dos secuencias.""",
                                    """In this example the matrix has four columns and its rank is two. <bookmark mark='e'/> That is why there are two special solutions with both sequences.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(ej), run_time=0.5)
            cuatro = [m3, m4, n3, n4]
            antes = destaca(self, cuatro, factor=1.12)
        suelta(self, cuatro, antes)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Más incógnitas que ecuaciones", "More unknowns than equations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA, VX, IG, V0 = matriz(A7_COLS, escala=0.6), vector_inc(INC, 0.6), tx("=", font_size=40), vector_col([0, 0, 0], escala=0.6)
        fila([MA, VX, IG, V0], pegados=(0,)).move_to([-3.3, 1.95, 0])
        r_ec = rotulo("3 filas: 3 ecuaciones", "3 rows: 3 equations", 34, WHITE)
        r_in = rotulo("4 columnas: 4 incógnitas", "4 columns: 4 unknowns", 34, WHITE)
        r_so = rotulo("tiene soluciones no nulas", "it has nonzero solutions", 34, COLOR_X)
        VGroup(r_ec, r_in, r_so).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.2, 1.95, 0])
        amn = colorea(tx(T_AMN, font_size=44), K_AMN, 10).move_to([0, 0.3, 0])
        rg1 = con_rango("", 0, r"\leq m<n", 4, 44).move_to([0, -0.65, 0])
        r_ne = rotulo("soluciones especiales:", "special solutions:", 32, COLOR_X)
        rg2 = con_rango("n-", 2, r"\geq n-m>0", 6, 44)
        fila([r_ne, rg2], buff=0.35).move_to([0, -1.65, 0])
        enun = mas_incognitas(34).move_to([0, -2.95, 0])
        m_enun = marco(enun, buff=0.2)
        g1, g2 = rg1[0], rg2[0]
        
        with self.voiceover(text=tr("""Volvamos al sistema del ejemplo. <bookmark mark='f'/> Su matriz tiene tres filas, así que hay tres ecuaciones. <bookmark mark='c'/> Y tiene cuatro columnas, así que hay cuatro incógnitas. <bookmark mark='s'/> Hay más incógnitas que ecuaciones, y el sistema tiene soluciones no nulas.""",
                                    """Let us go back to the system of the example. <bookmark mark='f'/> Its matrix has three rows, so there are three equations. <bookmark mark='c'/> And it has four columns, so there are four unknowns. <bookmark mark='s'/> There are more unknowns than equations, and the system has nonzero solutions.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(V0), run_time=1.0)
            self.wait_until_bookmark("f")
            ffs = [franja_fila(MA, i, GRAY_B) for i in range(3)]
            self.play(LaggedStart(*[FadeIn(f) for f in ffs], lag_ratio=0.3), FadeIn(r_ec), run_time=0.7)
            self.wait_until_bookmark("c")
            fcs = [franja_columna(MA, j, GRAY_B) for j in range(4)]
            self.play(*[FadeOut(f) for f in ffs], LaggedStart(*[FadeIn(f) for f in fcs], lag_ratio=0.3), FadeIn(r_in), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(*[FadeOut(f) for f in fcs], FadeIn(r_so), run_time=0.6)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("¿Por qué hay soluciones no nulas si hay más incógnitas que ecuaciones?",
                                             "Why are there nonzero solutions when there are more unknowns than equations?"),
                               invitacion_voz=tr("Pause el vídeo e intente explicar por qué un sistema homogéneo con más incógnitas que ecuaciones tiene soluciones no nulas.",
                                                 "Pause the video and try to explain why a homogeneous system with more unknowns than equations has nonzero solutions."),
                               pista=tr("el rango no puede ser mayor que el número de filas", "the rank cannot be greater than the number of rows"),
                               pista_voz=tr("recuerde que el rango no puede ser mayor que el número de filas de la matriz.",
                                            "remember that the rank cannot be greater than the number of rows of the matrix."))
        
        with self.voiceover(text=tr("""Tomemos una matriz <bookmark mark='a'/> de orden 'm' por 'n', <bookmark mark='m'/> con más columnas que filas. <bookmark mark='r'/> Ya vimos que el rango no puede ser mayor que el número de filas: en una matriz pre-escalonada, cada pivote está en una fila distinta. <bookmark mark='n'/> Por tanto, el rango es menor que el número de columnas.""",
                                    """Take a matrix <bookmark mark='a'/> of order 'm' by 'n', <bookmark mark='m'/> with more columns than rows. <bookmark mark='r'/> We already saw that the rank cannot be greater than the number of rows: in a pre-echelon matrix, each pivot is in a different row. <bookmark mark='n'/> Therefore, the rank is less than the number of columns.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*amn[0][:7])), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(VGroup(*amn[0][7:])), run_time=0.5)
            entero(self, amn)
            self.wait_until_bookmark("r")
            self.play(FadeIn(VGroup(*g1[:NRG + 5])), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(*g1[NRG + 5:])), run_time=0.5)
            entero(self, rg1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El número de soluciones especiales <bookmark mark='s'/> es el número de columnas menos el rango. <bookmark mark='f'/> Es, como poco, el número de columnas menos el de filas, <bookmark mark='p'/> que es mayor que cero.""",
                                    """The number of special solutions <bookmark mark='s'/> is the number of columns minus the rank. <bookmark mark='f'/> It is at least the number of columns minus the number of rows, <bookmark mark='p'/> which is greater than zero.""")) as tracker:
            self.play(FadeIn(r_ne), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*g2[:NRG + 5])), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(VGroup(*g2[NRG + 5:NRG + 9])), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*g2[NRG + 9:])), run_time=0.5)
            entero(self, rg2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Hay, por tanto, al menos una solución especial. Y ya vimos que ninguna solución especial es el vector nulo. <bookmark mark='e'/> Así pues, un sistema homogéneo con más incógnitas que ecuaciones siempre tiene soluciones no nulas.""",
                                    """So there is at least one special solution. And we already saw that no special solution is the zero vector. <bookmark mark='e'/> Therefore, a homogeneous system with more unknowns than equations always has nonzero solutions.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(enun), run_time=0.7)
            self.play(Create(m_enun), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Ecuaciones paramétricas", "Parametric equations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MS = matriz([SOL_A, SOL_B], escala=0.6)
        MS.get_entries().set_color(COLOR_X)
        na_i = colorea(tx(r"\nulls{A}=", font_size=44), {0: COLOR_CONJ, 2: COLOR_MA}, 5)
        ll, lr = llave(True, MS.height + 0.15), llave(False, MS.height + 0.15)
        vr4 = colorea(tx(r"\Vect{v}\in\R[4]", font_size=44), {0: COLOR_X}, 4)
        barra = Line(0.5*MS.height*UP, 0.5*MS.height*DOWN, stroke_width=2.5)
        r_ex, r_tq = rotulo("existe", "there exists", 36, WHITE), rotulo("tal que", "such that", 36, WHITE)
        pr2 = colorea(tx(r"\Vect{p}\in\R[2]", font_size=44), {0: COLOR_P}, 4)
        veq = colorea(tx(r"\Vect{v}=", font_size=44), {0: COLOR_X}, 2)
        pp = tx(r"\Vect{p}", COLOR_P, 44)
        fila([na_i, ll, vr4, barra, r_ex, pr2, r_tq, veq, MS, pp, lr], pegados=(0, 8), buff=0.2).move_to([0, 1.95, 0])
        veq2 = colorea(tx(r"\Vect{v}=", font_size=44), {0: COLOR_X}, 2)
        s1, s2 = vector_col(SOL_A, COLOR_X, 0.6), vector_col(SOL_B, COLOR_X, 0.6)
        p1, p2, mas = tx("p_1", COLOR_P, 44), tx("p_2", COLOR_P, 44), tx("+", font_size=44)
        fila([veq2, s1, p1, mas, s2, p2], pegados=(1, 4)).move_to([0, 0.1, 0])
        r_par = nombre_ecuaciones("ecuaciones paramétricas", "parametric equations",
                                  ": para obtener vectores del conjunto", ": to get vectors of the set").move_to([0, -1.3, 0])
        pv = colorea(tx(T_PV, font_size=38), K_PV, 23).move_to([0, -2.05, 0])
        r_car = nombre_ecuaciones("ecuaciones cartesianas", "Cartesian equations",
                                  ": para comprobar si un vector es del conjunto", ": to check whether a vector is in the set")
        ax0 = colorea(tx(r"\Mat{A}\Vect{x}=\Vect{0}", font_size=38), {0: COLOR_MA, 1: COLOR_X}, 4)
        fila([r_car, ax0], buff=0.4).move_to([0, -3.1, 0])
        
        with self.voiceover(text=tr("""Volvamos al ejemplo, y escribamos su espacio nulo. <bookmark mark='m'/> Formamos una matriz con las dos soluciones especiales como columnas, <bookmark mark='p'/> y la multiplicamos por un vector de dos componentes. <bookmark mark='v'/> El resultado es un vector de cuatro componentes.""",
                                    """Let us go back to the example and write its null space. <bookmark mark='m'/> We form a matrix with the two special solutions as its columns, <bookmark mark='p'/> and we multiply it by a vector with two components. <bookmark mark='v'/> The result is a vector with four components.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(MS), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(pp), run_time=0.5)
            self.wait_until_bookmark("v")
            self.play(FadeIn(veq), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ese producto es una combinación lineal de las dos soluciones especiales: <bookmark mark='c'/> cada una, multiplicada por un número. <bookmark mark='n'/> A esos dos números los llamamos parámetros.""",
                                    """That product is a linear combination of the two special solutions: <bookmark mark='c'/> each one multiplied by a number. <bookmark mark='n'/> We call those two numbers parameters.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(veq2), FadeIn(mas), FadeIn(s1.get_brackets()), FadeIn(s2.get_brackets()),
                      TransformFromCopy(VGroup(*MS.get_columns()[0]), s1.get_entries()), TransformFromCopy(VGroup(*MS.get_columns()[1]), s2.get_entries()),
                      TransformFromCopy(pp, p1), TransformFromCopy(pp, p2), run_time=1.1)
            self.add(s1, s2)
            self.wait_until_bookmark("n")
            pars = [p1, p2, pp]
            antes = destaca(self, pars, factor=1.35)
        suelta(self, pars, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El espacio nulo de la matriz <bookmark mark='e'/> es el conjunto de los vectores de cuatro componentes que se pueden escribir así <bookmark mark='q'/> con algún vector de parámetros.""",
                                    """The null space of the matrix <bookmark mark='e'/> is the set of the vectors with four components that can be written like this <bookmark mark='q'/> with some vector of parameters.""")) as tracker:
            self.play(FadeIn(na_i), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ll), FadeIn(vr4), FadeIn(barra), FadeIn(lr), run_time=0.7)
            self.wait_until_bookmark("q")
            self.play(FadeIn(r_ex), FadeIn(pr2), FadeIn(r_tq), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esta manera de describir un conjunto <bookmark mark='n'/> se llama ecuaciones paramétricas. Con ellas es muy fácil obtener vectores del conjunto: basta elegir los parámetros. <bookmark mark='j'/> Por ejemplo, con un uno y un dos <bookmark mark='o'/> obtenemos esta solución.""",
                                    """This way of describing a set <bookmark mark='n'/> is called parametric equations. With them it is very easy to get vectors of the set: we just choose the parameters. <bookmark mark='j'/> For example, with a one and a two <bookmark mark='o'/> we get this solution.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_par), run_time=0.7)
            self.wait_until_bookmark("j")
            self.play(FadeIn(VGroup(*pv[0][:8])), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(FadeIn(VGroup(*pv[0][8:])), run_time=0.6)
            entero(self, pv)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En cambio, las ecuaciones cartesianas <bookmark mark='c'/> sirven para comprobar si un vector pertenece al conjunto: basta multiplicarlo por la matriz. Cada tipo de ecuaciones tiene su utilidad.""",
                                    """The Cartesian equations, in contrast, <bookmark mark='c'/> are used to check whether a vector belongs to the set: we just multiply it by the matrix. Each kind of equations has its own use.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_car), FadeIn(ax0), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El método completo", "The complete method"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        T0, T2 = apilada(A_COLS, identidad(3), 0.6, 1.0, 0.72), apilada(KC_COLS, EC_COLS, 0.6, 1.0, 0.72)
        pinta_pivotes(T2, KC_COLS)
        fs = flecha_sec(48)
        esquema([T0, fs, T2], 1.0, buff=0.3, x=-3.5)
        M0 = matriz_t(A_COLS, 0.6, 1.0, 0.72).move_to(T0)
        mE = marco(parte(T2, 2, False), COLOR_X, 0.1)
        r_rg = rotulo("pivotes: 2 (el rango)", "pivots: 2 (the rank)", 34, WHITE)
        r_cn = rotulo("columnas nulas: $3-2=1$", "zero columns: $3-2=1$", 34, WHITE)
        r_es = rotulo("1 solución especial", "1 special solution", 36, COLOR_X)
        VGroup(r_rg, r_cn, r_es).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.3, 1.75, 0])
        mul = tx(r"\nulls{A}=\{\text{" + tr("múltiplos de ", "multiples of ") + r"}(1,\,1,\,1,)\}", font_size=36)
        mul[0][0].set_color(COLOR_CONJ); mul[0][2].set_color(COLOR_MA)
        VGroup(*mul[0][-9:-1]).set_color(COLOR_X)
        mul.move_to([3.3, -0.2, 0])
        m_mul = marco(mul, buff=0.18)
        r_sin = rotulo("sin columnas nulas no hay soluciones especiales:", "with no zero columns there are no special solutions:", 32)
        na0 = colorea(tx(T_NA0, font_size=40), K_NA0, 8)
        fila([r_sin, na0], buff=0.35).move_to([0, -2.1, 0])
        r_id = rotulo("por ejemplo, con una matriz identidad:", "for example, with an identity matrix:", 32)
        ni0 = colorea(tx(r"\nulls{I}=\{\Vect{0}\}", font_size=40), {0: COLOR_CONJ}, 8)
        fila([r_id, ni0], buff=0.35).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Ya tenemos el método completo para resolver un sistema homogéneo. <bookmark mark='m'/> Apliquémoslo a esta otra matriz de coeficientes. <bookmark mark='a'/> La apilamos sobre la identidad, <bookmark mark='s'/> y pre-escalonamos la parte superior.""",
                                    """We now have the complete method for solving a homogeneous system. <bookmark mark='m'/> Let us apply it to this other coefficient matrix. <bookmark mark='a'/> We stack it on top of the identity, <bookmark mark='s'/> and we reduce the upper part to pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(M0), run_time=0.7)
            self.wait_until_bookmark("a")
            se_apila(self, M0, T0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(T2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La forma pre-escalonada <bookmark mark='p'/> tiene dos pivotes, así que el rango es dos. <bookmark mark='c'/> Hay tres columnas, y tres menos dos es uno. <bookmark mark='e'/> Así que hay una solución especial: el vector que queda bajo la columna nula.""",
                                    """The pre-echelon form <bookmark mark='p'/> has two pivots, so the rank is two. <bookmark mark='c'/> There are three columns, and three minus two is one. <bookmark mark='e'/> So there is one special solution: the vector left below the zero column.""")) as tracker:
            self.wait_until_bookmark("p")
            pivs = [comp(T2, i, j) for i, j in pivotes(KC_COLS)]
            self.play(FadeIn(r_rg), run_time=0.3)
            antes = destaca(self, pivs, factor=1.4)
            self.wait_until_bookmark("c")
            suelta(self, pivs, antes)
            self.play(FadeIn(r_cn), run_time=0.5)
            self.wait_until_bookmark("e")
            fn = franja_parte(T2, 2, True, GRAY_B)
            self.play(FadeIn(fn), FadeIn(r_es), parte(T2, 2, False).animate.set_color(COLOR_X), Create(mE), run_time=0.6)
        self.play(FadeOut(fn), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, el espacio nulo de esta matriz <bookmark mark='n'/> es el conjunto de los múltiplos de este vector.""",
                                    """Therefore, the null space of this matrix <bookmark mark='n'/> is the set of the multiples of this vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(mul), run_time=0.7)
            self.play(Create(m_mul), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y si la forma pre-escalonada no tiene columnas nulas, no hay soluciones especiales: <bookmark mark='z'/> la única solución es el vector nulo. <bookmark mark='i'/> Es lo que ocurre con una matriz identidad, que ya es pre-escalonada y tiene un pivote en cada columna.""",
                                    """And if the pre-echelon form has no zero columns, there are no special solutions: <bookmark mark='z'/> the only solution is the zero vector. <bookmark mark='i'/> That is what happens with an identity matrix, which is already a pre-echelon matrix and has a pivot in each column.""")) as tracker:
            self.play(FadeIn(r_sin), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(na0), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(r_id), FadeIn(ni0), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        prop = numero_especiales(44).move_to([0, 2.0, 0])
        m_prop = marco(prop, buff=0.2)
        r_sec = rotulo("con cualquier secuencia de transformaciones que pre-escalone la matriz",
                       "for any sequence of operations that reduces the matrix to pre-echelon form", 28).move_to([0, 1.15, 0])
        enun = mas_incognitas(36).move_to([0, -0.2, 0])
        na = na_comb(36).move_to([0, -1.75, 0])
        r_par = rotulo("ecuaciones paramétricas del espacio nulo", "parametric equations of the null space", 32, COLOR_ESCALAR).move_to([0, -2.55, 0])
        
        with self.voiceover(text=tr("""Resumamos. El número de soluciones especiales de un sistema homogéneo <bookmark mark='n'/> es el número de columnas de su matriz menos el rango. <bookmark mark='c'/> Y no depende de la secuencia de transformaciones.""",
                                    """Let us sum up. The number of special solutions of a homogeneous system <bookmark mark='n'/> is the number of columns of its matrix minus the rank. <bookmark mark='c'/> And it does not depend on the sequence of operations.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.play(FadeIn(prop.texto), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(prop.formula), run_time=0.6)
            self.play(Create(m_prop), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_sec), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, un sistema homogéneo con más incógnitas que ecuaciones <bookmark mark='m'/> siempre tiene soluciones no nulas.""",
                                    """That is why a homogeneous system with more unknowns than equations <bookmark mark='m'/> always has nonzero solutions.""")) as tracker:
            self.play(FadeIn(enun[0]), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(enun[1]), FadeIn(enun[2]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y las combinaciones lineales de las soluciones especiales <bookmark mark='p'/> describen el espacio nulo con unas ecuaciones paramétricas: cada elección de los parámetros da una solución.""",
                                    """And the linear combinations of the special solutions <bookmark mark='p'/> describe the null space with parametric equations: each choice of the parameters gives a solution.""")) as tracker:
            self.play(FadeIn(na), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(r_par), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la lección siete. En el próximo empezaremos la lección ocho. Veremos que el método de eliminación también sirve para resolver sistemas que no son homogéneos.""",
                                    """This video ends Lecture seven. In the next one we will start Lecture eight. We will see that the elimination method also works for solving systems that are not homogeneous.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L07_V06_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L07_V06_E01_CuantasHay(MiEscenaConVoz):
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
        m3, m4 = marco(parte(S2, 2, False), COLOR_X, 0.1), marco(parte(S2, 3, False), COLOR_X, 0.1)
        r1 = rotulo(r"columnas de $\Mat{K}$: 4", r"columns of $\Mat{K}$: 4", 34, WHITE)
        r2 = rotulo("columnas con pivote: 2", "columns with a pivot: 2", 34, WHITE)
        r3 = rotulo("columnas nulas: $4-2=2$", "zero columns: $4-2=2$", 34, WHITE)
        VGroup(r1, r2, r3).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.3, 1.4, 0])
        r4 = rotulo("2 soluciones especiales", "2 special solutions", 36, COLOR_X).move_to([4.3, y_parte(S2, False), 0])
        na = na_comb(34).move_to([0, -2.95, 0])
        
        with self.voiceover(text=tr("""En este vídeo contaremos las soluciones especiales de un sistema homogéneo. Y veremos que un sistema homogéneo con más incógnitas que ecuaciones siempre tiene soluciones no nulas.""",
                                    """In this video we will count the special solutions of a homogeneous system. And we will see that a homogeneous system with more unknowns than equations always has nonzero solutions.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Recordemos el método con este ejemplo. <bookmark mark='a'/> Apilamos la matriz de coeficientes sobre la identidad, <bookmark mark='s'/> y pre-escalonamos la parte superior con transformaciones elementales de las columnas.""",
                                    """Let us recall the method with this example. <bookmark mark='a'/> We stack the coefficient matrix on top of the identity, <bookmark mark='s'/> and we reduce the upper part to pre-echelon form with elementary operations on the columns.""")) as tracker:
            self.play(FadeIn(M0), run_time=0.8)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S2), FadeIn(lK), FadeIn(lE), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las soluciones especiales <bookmark mark='e'/> son los vectores que quedan bajo <bookmark mark='n'/> las columnas nulas de la forma pre-escalonada. <bookmark mark='t'/> Y todas las soluciones del sistema son combinaciones lineales de ellas.""",
                                    """The special solutions <bookmark mark='e'/> are the vectors left below <bookmark mark='n'/> the zero columns of the pre-echelon form. <bookmark mark='t'/> And all the solutions of the system are linear combinations of them.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(parte(S2, 2, False).animate.set_color(COLOR_X), parte(S2, 3, False).animate.set_color(COLOR_X), Create(m3), Create(m4), run_time=0.6)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fns], run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(*[FadeOut(f) for f in fns], FadeIn(na), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Contemos las soluciones especiales. <bookmark mark='c'/> La forma pre-escalonada tiene cuatro columnas. <bookmark mark='p'/> Dos de ellas tienen pivote, <bookmark mark='z'/> y las otras dos son nulas. <bookmark mark='r'/> Bajo cada columna nula hay una solución especial: en total, dos.""",
                                    """Let us count the special solutions. <bookmark mark='c'/> The pre-echelon form has four columns. <bookmark mark='p'/> Two of them have a pivot, <bookmark mark='z'/> and the other two are zero columns. <bookmark mark='r'/> Below each zero column there is one special solution: two in all.""")) as tracker:
            self.wait_until_bookmark("c")
            gk = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gk), FadeIn(r1), run_time=0.4)
            self.wait_until_bookmark("p")
            self.play(FadeOut(gk), FadeIn(r2), run_time=0.3)
            pivs = [comp(S2, i, j) for i, j in pivotes(K2_COLS)]
            antes = destaca(self, pivs, factor=1.4)
            self.wait_until_bookmark("z")
            suelta(self, pivs, antes)
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fns], FadeIn(r3), run_time=0.4)
            self.wait_until_bookmark("r")
            fes = [franja_parte(S2, j, False, COLOR_X) for j in (2, 3)]
            self.play(*[FadeOut(f) for f in fns], *[FadeIn(f) for f in fes], FadeIn(r4), run_time=0.4)
        self.play(*[FadeOut(f) for f in fes], run_time=0.3)
        self.wait(1.4)   # entre escenas

class L07_V06_E02_OtraSecuencia(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Con otra secuencia", "With another sequence"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S2, S3 = apilada(K2_COLS, E2_COLS, 0.6, 1.0, 0.72), apilada(K3_COLS, E3_COLS, 0.6, 1.0, 0.72)
        pinta_pivotes(S2, K2_COLS); pinta_pivotes(S3, K3_COLS)
        ft = flecha_su(*PASO_D[0], font_size=44, nl=1)
        esquema([S2, ft, S3], 0.55, buff=0.3, x=-2.9)
        for j in (2, 3):
            parte(S2, j, False).set_color(COLOR_X)
        m3, m4 = marco(parte(S2, 2, False), COLOR_X, 0.1), marco(parte(S2, 3, False), COLOR_X, 0.1)
        n3, n4 = marco(parte(S3, 2, False), COLOR_X, 0.1), marco(parte(S3, 3, False), COLOR_X, 0.1)
        lK, lE = etiqueta_parte(S3, letra(r"\Mat{K}"), True, RIGHT, 0.15), etiqueta_parte(S3, letra(r"\Mat{E}", COLOR_TAU), False, RIGHT, 0.15)
        r_rg = rotulo2([r"rango de $\Mat{A}$: número de", r"columnas no nulas de $\Mat{K}$"],
                       [r"rank of $\Mat{A}$: number of", r"nonzero columns of $\Mat{K}$"], 30).move_to([4.3, 2.15, 0])
        q1 = rotulo(r"columnas de $\Mat{K}$: $n$", r"columns of $\Mat{K}$: $n$", 34, WHITE)
        q2 = rotulo(r"columnas no nulas: $" + RG + r"(\Mat{A})$", r"nonzero columns: $" + RG + r"(\Mat{A})$", 34, WHITE)
        q3 = rotulo(r"columnas nulas: $n-" + RG + r"(\Mat{A})$", r"zero columns: $n-" + RG + r"(\Mat{A})$", 34, WHITE)
        VGroup(q1, q2, q3).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.3, 0.55, 0])
        ej = tx("4-2=2", font_size=40).move_to([4.3, -1.0, 0])
        prop = numero_especiales(44).move_to([0, -2.3, 0])
        m_prop = marco(prop, buff=0.2)
        r_sec = rotulo("con cualquier secuencia de transformaciones que pre-escalone la matriz",
                       "for any sequence of operations that reduces the matrix to pre-echelon form", 28).move_to([0, -3.3, 0])
        
        with self.voiceover(text=tr("""Las soluciones especiales dependen de la secuencia de transformaciones. Apliquemos a esta matriz apilada una transformación más: <bookmark mark='t'/> sumemos la tercera columna <bookmark mark='c'/> a la cuarta.""",
                                    """The special solutions depend on the sequence of operations. Let us apply one more operation to this stacked matrix: <bookmark mark='t'/> let us add the third column <bookmark mark='c'/> to the fourth.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S2), FadeIn(m3), FadeIn(m4), run_time=1.0)
            self.wait_until_bookmark("t")
            f3 = franja_columna(S2, 2, COLOR_ESCALAR)
            self.play(FadeIn(ft, shift=0.3*RIGHT), FadeIn(f3), run_time=0.6)
            self.wait_until_bookmark("c")
            f4 = franja_columna(S2, 3, COLOR_TAU)
            self.play(FadeIn(f4), run_time=0.3)
        self.play(FadeIn(S3), run_time=0.8)
        self.play(FadeOut(f3), FadeOut(f4), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='k'/> no cambia, porque esas dos columnas son nulas: sigue siendo pre-escalonada. <bookmark mark='e'/> Pero bajo la cuarta columna ha quedado otro vector. <bookmark mark='s'/> Con esta secuencia, la segunda solución especial es distinta.""",
                                    """The upper part <bookmark mark='k'/> does not change, because those two columns are zero columns: it is still a pre-echelon matrix. <bookmark mark='e'/> But below the fourth column we now have another vector. <bookmark mark='s'/> With this sequence, the second special solution is different.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S3, None, True, GRAY_B)
            self.play(FadeIn(gk), FadeIn(lK), run_time=0.4)
            self.wait_until_bookmark("e")
            ge = franja_parte(S3, 3, False, COLOR_TAU)
            self.play(FadeOut(gk), FadeIn(ge), FadeIn(lE), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeOut(ge), parte(S3, 2, False).animate.set_color(COLOR_X), parte(S3, 3, False).animate.set_color(COLOR_X),
                      Create(n3), Create(n4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Lo que no cambia es su número. Recuerde que el rango de una matriz <bookmark mark='r'/> es el número de columnas no nulas de cualquiera de sus formas pre-escalonadas.""",
                                    """What does not change is how many there are. Remember that the rank of a matrix <bookmark mark='r'/> is the number of nonzero columns of any of its pre-echelon forms.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_rg), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La forma pre-escalonada <bookmark mark='n'/> tiene tantas columnas como la matriz. <bookmark mark='z'/> El rango dice cuántas de ellas no son nulas. <bookmark mark='q'/> Las demás son nulas, y bajo cada una hay una solución especial.""",
                                    """The pre-echelon form <bookmark mark='n'/> has as many columns as the matrix. <bookmark mark='z'/> The rank tells us how many of them are nonzero. <bookmark mark='q'/> The rest are zero columns, and below each of them there is one special solution.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(q1), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(FadeIn(q2), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(FadeIn(q3), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, el número de soluciones especiales <bookmark mark='p'/> es el número de columnas menos el rango, <bookmark mark='c'/> sea cual sea la secuencia de transformaciones.""",
                                    """So the number of special solutions <bookmark mark='p'/> is the number of columns minus the rank, <bookmark mark='c'/> whatever the sequence of operations.""")) as tracker:
            self.play(FadeIn(prop.texto), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(prop.formula), run_time=0.6)
            self.play(Create(m_prop), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_sec), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En este ejemplo la matriz tiene cuatro columnas y su rango es dos. <bookmark mark='e'/> Por eso hay dos soluciones especiales con las dos secuencias.""",
                                    """In this example the matrix has four columns and its rank is two. <bookmark mark='e'/> That is why there are two special solutions with both sequences.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(ej), run_time=0.5)
            cuatro = [m3, m4, n3, n4]
            antes = destaca(self, cuatro, factor=1.12)
        suelta(self, cuatro, antes)
        self.wait(1.4)   # entre escenas

class L07_V06_E03_MasIncognitas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Más incógnitas que ecuaciones", "More unknowns than equations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA, VX, IG, V0 = matriz(A7_COLS, escala=0.6), vector_inc(INC, 0.6), tx("=", font_size=40), vector_col([0, 0, 0], escala=0.6)
        fila([MA, VX, IG, V0], pegados=(0,)).move_to([-3.3, 1.95, 0])
        r_ec = rotulo("3 filas: 3 ecuaciones", "3 rows: 3 equations", 34, WHITE)
        r_in = rotulo("4 columnas: 4 incógnitas", "4 columns: 4 unknowns", 34, WHITE)
        r_so = rotulo("tiene soluciones no nulas", "it has nonzero solutions", 34, COLOR_X)
        VGroup(r_ec, r_in, r_so).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.2, 1.95, 0])
        amn = colorea(tx(T_AMN, font_size=44), K_AMN, 10).move_to([0, 0.3, 0])
        rg1 = con_rango("", 0, r"\leq m<n", 4, 44).move_to([0, -0.65, 0])
        r_ne = rotulo("soluciones especiales:", "special solutions:", 32, COLOR_X)
        rg2 = con_rango("n-", 2, r"\geq n-m>0", 6, 44)
        fila([r_ne, rg2], buff=0.35).move_to([0, -1.65, 0])
        enun = mas_incognitas(34).move_to([0, -2.95, 0])
        m_enun = marco(enun, buff=0.2)
        g1, g2 = rg1[0], rg2[0]
        
        with self.voiceover(text=tr("""Volvamos al sistema del ejemplo. <bookmark mark='f'/> Su matriz tiene tres filas, así que hay tres ecuaciones. <bookmark mark='c'/> Y tiene cuatro columnas, así que hay cuatro incógnitas. <bookmark mark='s'/> Hay más incógnitas que ecuaciones, y el sistema tiene soluciones no nulas.""",
                                    """Let us go back to the system of the example. <bookmark mark='f'/> Its matrix has three rows, so there are three equations. <bookmark mark='c'/> And it has four columns, so there are four unknowns. <bookmark mark='s'/> There are more unknowns than equations, and the system has nonzero solutions.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(V0), run_time=1.0)
            self.wait_until_bookmark("f")
            ffs = [franja_fila(MA, i, GRAY_B) for i in range(3)]
            self.play(LaggedStart(*[FadeIn(f) for f in ffs], lag_ratio=0.3), FadeIn(r_ec), run_time=0.7)
            self.wait_until_bookmark("c")
            fcs = [franja_columna(MA, j, GRAY_B) for j in range(4)]
            self.play(*[FadeOut(f) for f in ffs], LaggedStart(*[FadeIn(f) for f in fcs], lag_ratio=0.3), FadeIn(r_in), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(*[FadeOut(f) for f in fcs], FadeIn(r_so), run_time=0.6)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("¿Por qué hay soluciones no nulas si hay más incógnitas que ecuaciones?",
                                             "Why are there nonzero solutions when there are more unknowns than equations?"),
                               invitacion_voz=tr("Pause el vídeo e intente explicar por qué un sistema homogéneo con más incógnitas que ecuaciones tiene soluciones no nulas.",
                                                 "Pause the video and try to explain why a homogeneous system with more unknowns than equations has nonzero solutions."),
                               pista=tr("el rango no puede ser mayor que el número de filas", "the rank cannot be greater than the number of rows"),
                               pista_voz=tr("recuerde que el rango no puede ser mayor que el número de filas de la matriz.",
                                            "remember that the rank cannot be greater than the number of rows of the matrix."))
        
        with self.voiceover(text=tr("""Tomemos una matriz <bookmark mark='a'/> de orden 'm' por 'n', <bookmark mark='m'/> con más columnas que filas. <bookmark mark='r'/> Ya vimos que el rango no puede ser mayor que el número de filas: en una matriz pre-escalonada, cada pivote está en una fila distinta. <bookmark mark='n'/> Por tanto, el rango es menor que el número de columnas.""",
                                    """Take a matrix <bookmark mark='a'/> of order 'm' by 'n', <bookmark mark='m'/> with more columns than rows. <bookmark mark='r'/> We already saw that the rank cannot be greater than the number of rows: in a pre-echelon matrix, each pivot is in a different row. <bookmark mark='n'/> Therefore, the rank is less than the number of columns.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*amn[0][:7])), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(VGroup(*amn[0][7:])), run_time=0.5)
            entero(self, amn)
            self.wait_until_bookmark("r")
            self.play(FadeIn(VGroup(*g1[:NRG + 5])), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(*g1[NRG + 5:])), run_time=0.5)
            entero(self, rg1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El número de soluciones especiales <bookmark mark='s'/> es el número de columnas menos el rango. <bookmark mark='f'/> Es, como poco, el número de columnas menos el de filas, <bookmark mark='p'/> que es mayor que cero.""",
                                    """The number of special solutions <bookmark mark='s'/> is the number of columns minus the rank. <bookmark mark='f'/> It is at least the number of columns minus the number of rows, <bookmark mark='p'/> which is greater than zero.""")) as tracker:
            self.play(FadeIn(r_ne), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*g2[:NRG + 5])), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(VGroup(*g2[NRG + 5:NRG + 9])), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*g2[NRG + 9:])), run_time=0.5)
            entero(self, rg2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Hay, por tanto, al menos una solución especial. Y ya vimos que ninguna solución especial es el vector nulo. <bookmark mark='e'/> Así pues, un sistema homogéneo con más incógnitas que ecuaciones siempre tiene soluciones no nulas.""",
                                    """So there is at least one special solution. And we already saw that no special solution is the zero vector. <bookmark mark='e'/> Therefore, a homogeneous system with more unknowns than equations always has nonzero solutions.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(enun), run_time=0.7)
            self.play(Create(m_enun), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L07_V06_E04_Parametricas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Ecuaciones paramétricas", "Parametric equations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MS = matriz([SOL_A, SOL_B], escala=0.6)
        MS.get_entries().set_color(COLOR_X)
        na_i = colorea(tx(r"\nulls{A}=", font_size=44), {0: COLOR_CONJ, 2: COLOR_MA}, 5)
        ll, lr = llave(True, MS.height + 0.15), llave(False, MS.height + 0.15)
        vr4 = colorea(tx(r"\Vect{v}\in\R[4]", font_size=44), {0: COLOR_X}, 4)
        barra = Line(0.5*MS.height*UP, 0.5*MS.height*DOWN, stroke_width=2.5)
        r_ex, r_tq = rotulo("existe", "there exists", 36, WHITE), rotulo("tal que", "such that", 36, WHITE)
        pr2 = colorea(tx(r"\Vect{p}\in\R[2]", font_size=44), {0: COLOR_P}, 4)
        veq = colorea(tx(r"\Vect{v}=", font_size=44), {0: COLOR_X}, 2)
        pp = tx(r"\Vect{p}", COLOR_P, 44)
        fila([na_i, ll, vr4, barra, r_ex, pr2, r_tq, veq, MS, pp, lr], pegados=(0, 8), buff=0.2).move_to([0, 1.95, 0])
        veq2 = colorea(tx(r"\Vect{v}=", font_size=44), {0: COLOR_X}, 2)
        s1, s2 = vector_col(SOL_A, COLOR_X, 0.6), vector_col(SOL_B, COLOR_X, 0.6)
        p1, p2, mas = tx("p_1", COLOR_P, 44), tx("p_2", COLOR_P, 44), tx("+", font_size=44)
        fila([veq2, s1, p1, mas, s2, p2], pegados=(1, 4)).move_to([0, 0.1, 0])
        r_par = nombre_ecuaciones("ecuaciones paramétricas", "parametric equations",
                                  ": para obtener vectores del conjunto", ": to get vectors of the set").move_to([0, -1.3, 0])
        pv = colorea(tx(T_PV, font_size=38), K_PV, 23).move_to([0, -2.05, 0])
        r_car = nombre_ecuaciones("ecuaciones cartesianas", "Cartesian equations",
                                  ": para comprobar si un vector es del conjunto", ": to check whether a vector is in the set")
        ax0 = colorea(tx(r"\Mat{A}\Vect{x}=\Vect{0}", font_size=38), {0: COLOR_MA, 1: COLOR_X}, 4)
        fila([r_car, ax0], buff=0.4).move_to([0, -3.1, 0])
        
        with self.voiceover(text=tr("""Volvamos al ejemplo, y escribamos su espacio nulo. <bookmark mark='m'/> Formamos una matriz con las dos soluciones especiales como columnas, <bookmark mark='p'/> y la multiplicamos por un vector de dos componentes. <bookmark mark='v'/> El resultado es un vector de cuatro componentes.""",
                                    """Let us go back to the example and write its null space. <bookmark mark='m'/> We form a matrix with the two special solutions as its columns, <bookmark mark='p'/> and we multiply it by a vector with two components. <bookmark mark='v'/> The result is a vector with four components.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(MS), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(pp), run_time=0.5)
            self.wait_until_bookmark("v")
            self.play(FadeIn(veq), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ese producto es una combinación lineal de las dos soluciones especiales: <bookmark mark='c'/> cada una, multiplicada por un número. <bookmark mark='n'/> A esos dos números los llamamos parámetros.""",
                                    """That product is a linear combination of the two special solutions: <bookmark mark='c'/> each one multiplied by a number. <bookmark mark='n'/> We call those two numbers parameters.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(veq2), FadeIn(mas), FadeIn(s1.get_brackets()), FadeIn(s2.get_brackets()),
                      TransformFromCopy(VGroup(*MS.get_columns()[0]), s1.get_entries()), TransformFromCopy(VGroup(*MS.get_columns()[1]), s2.get_entries()),
                      TransformFromCopy(pp, p1), TransformFromCopy(pp, p2), run_time=1.1)
            self.add(s1, s2)
            self.wait_until_bookmark("n")
            pars = [p1, p2, pp]
            antes = destaca(self, pars, factor=1.35)
        suelta(self, pars, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El espacio nulo de la matriz <bookmark mark='e'/> es el conjunto de los vectores de cuatro componentes que se pueden escribir así <bookmark mark='q'/> con algún vector de parámetros.""",
                                    """The null space of the matrix <bookmark mark='e'/> is the set of the vectors with four components that can be written like this <bookmark mark='q'/> with some vector of parameters.""")) as tracker:
            self.play(FadeIn(na_i), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ll), FadeIn(vr4), FadeIn(barra), FadeIn(lr), run_time=0.7)
            self.wait_until_bookmark("q")
            self.play(FadeIn(r_ex), FadeIn(pr2), FadeIn(r_tq), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esta manera de describir un conjunto <bookmark mark='n'/> se llama ecuaciones paramétricas. Con ellas es muy fácil obtener vectores del conjunto: basta elegir los parámetros. <bookmark mark='j'/> Por ejemplo, con un uno y un dos <bookmark mark='o'/> obtenemos esta solución.""",
                                    """This way of describing a set <bookmark mark='n'/> is called parametric equations. With them it is very easy to get vectors of the set: we just choose the parameters. <bookmark mark='j'/> For example, with a one and a two <bookmark mark='o'/> we get this solution.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_par), run_time=0.7)
            self.wait_until_bookmark("j")
            self.play(FadeIn(VGroup(*pv[0][:8])), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(FadeIn(VGroup(*pv[0][8:])), run_time=0.6)
            entero(self, pv)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En cambio, las ecuaciones cartesianas <bookmark mark='c'/> sirven para comprobar si un vector pertenece al conjunto: basta multiplicarlo por la matriz. Cada tipo de ecuaciones tiene su utilidad.""",
                                    """The Cartesian equations, in contrast, <bookmark mark='c'/> are used to check whether a vector belongs to the set: we just multiply it by the matrix. Each kind of equations has its own use.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_car), FadeIn(ax0), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L07_V06_E05_MetodoCompleto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El método completo", "The complete method"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        T0, T2 = apilada(A_COLS, identidad(3), 0.6, 1.0, 0.72), apilada(KC_COLS, EC_COLS, 0.6, 1.0, 0.72)
        pinta_pivotes(T2, KC_COLS)
        fs = flecha_sec(48)
        esquema([T0, fs, T2], 1.0, buff=0.3, x=-3.5)
        M0 = matriz_t(A_COLS, 0.6, 1.0, 0.72).move_to(T0)
        mE = marco(parte(T2, 2, False), COLOR_X, 0.1)
        r_rg = rotulo("pivotes: 2 (el rango)", "pivots: 2 (the rank)", 34, WHITE)
        r_cn = rotulo("columnas nulas: $3-2=1$", "zero columns: $3-2=1$", 34, WHITE)
        r_es = rotulo("1 solución especial", "1 special solution", 36, COLOR_X)
        VGroup(r_rg, r_cn, r_es).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.3, 1.75, 0])
        mul = tx(r"\nulls{A}=\{\text{" + tr("múltiplos de ", "multiples of ") + r"}(1,\,1,\,1,)\}", font_size=36)
        mul[0][0].set_color(COLOR_CONJ); mul[0][2].set_color(COLOR_MA)
        VGroup(*mul[0][-9:-1]).set_color(COLOR_X)
        mul.move_to([3.3, -0.2, 0])
        m_mul = marco(mul, buff=0.18)
        r_sin = rotulo("sin columnas nulas no hay soluciones especiales:", "with no zero columns there are no special solutions:", 32)
        na0 = colorea(tx(T_NA0, font_size=40), K_NA0, 8)
        fila([r_sin, na0], buff=0.35).move_to([0, -2.1, 0])
        r_id = rotulo("por ejemplo, con una matriz identidad:", "for example, with an identity matrix:", 32)
        ni0 = colorea(tx(r"\nulls{I}=\{\Vect{0}\}", font_size=40), {0: COLOR_CONJ}, 8)
        fila([r_id, ni0], buff=0.35).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Ya tenemos el método completo para resolver un sistema homogéneo. <bookmark mark='m'/> Apliquémoslo a esta otra matriz de coeficientes. <bookmark mark='a'/> La apilamos sobre la identidad, <bookmark mark='s'/> y pre-escalonamos la parte superior.""",
                                    """We now have the complete method for solving a homogeneous system. <bookmark mark='m'/> Let us apply it to this other coefficient matrix. <bookmark mark='a'/> We stack it on top of the identity, <bookmark mark='s'/> and we reduce the upper part to pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(M0), run_time=0.7)
            self.wait_until_bookmark("a")
            se_apila(self, M0, T0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(T2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La forma pre-escalonada <bookmark mark='p'/> tiene dos pivotes, así que el rango es dos. <bookmark mark='c'/> Hay tres columnas, y tres menos dos es uno. <bookmark mark='e'/> Así que hay una solución especial: el vector que queda bajo la columna nula.""",
                                    """The pre-echelon form <bookmark mark='p'/> has two pivots, so the rank is two. <bookmark mark='c'/> There are three columns, and three minus two is one. <bookmark mark='e'/> So there is one special solution: the vector left below the zero column.""")) as tracker:
            self.wait_until_bookmark("p")
            pivs = [comp(T2, i, j) for i, j in pivotes(KC_COLS)]
            self.play(FadeIn(r_rg), run_time=0.3)
            antes = destaca(self, pivs, factor=1.4)
            self.wait_until_bookmark("c")
            suelta(self, pivs, antes)
            self.play(FadeIn(r_cn), run_time=0.5)
            self.wait_until_bookmark("e")
            fn = franja_parte(T2, 2, True, GRAY_B)
            self.play(FadeIn(fn), FadeIn(r_es), parte(T2, 2, False).animate.set_color(COLOR_X), Create(mE), run_time=0.6)
        self.play(FadeOut(fn), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, el espacio nulo de esta matriz <bookmark mark='n'/> es el conjunto de los múltiplos de este vector.""",
                                    """Therefore, the null space of this matrix <bookmark mark='n'/> is the set of the multiples of this vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(mul), run_time=0.7)
            self.play(Create(m_mul), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y si la forma pre-escalonada no tiene columnas nulas, no hay soluciones especiales: <bookmark mark='z'/> la única solución es el vector nulo. <bookmark mark='i'/> Es lo que ocurre con una matriz identidad, que ya es pre-escalonada y tiene un pivote en cada columna.""",
                                    """And if the pre-echelon form has no zero columns, there are no special solutions: <bookmark mark='z'/> the only solution is the zero vector. <bookmark mark='i'/> That is what happens with an identity matrix, which is already a pre-echelon matrix and has a pivot in each column.""")) as tracker:
            self.play(FadeIn(r_sin), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(na0), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(r_id), FadeIn(ni0), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L07_V06_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        prop = numero_especiales(44).move_to([0, 2.0, 0])
        m_prop = marco(prop, buff=0.2)
        r_sec = rotulo("con cualquier secuencia de transformaciones que pre-escalone la matriz",
                       "for any sequence of operations that reduces the matrix to pre-echelon form", 28).move_to([0, 1.15, 0])
        enun = mas_incognitas(36).move_to([0, -0.2, 0])
        na = na_comb(36).move_to([0, -1.75, 0])
        r_par = rotulo("ecuaciones paramétricas del espacio nulo", "parametric equations of the null space", 32, COLOR_ESCALAR).move_to([0, -2.55, 0])
        
        with self.voiceover(text=tr("""Resumamos. El número de soluciones especiales de un sistema homogéneo <bookmark mark='n'/> es el número de columnas de su matriz menos el rango. <bookmark mark='c'/> Y no depende de la secuencia de transformaciones.""",
                                    """Let us sum up. The number of special solutions of a homogeneous system <bookmark mark='n'/> is the number of columns of its matrix minus the rank. <bookmark mark='c'/> And it does not depend on the sequence of operations.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.play(FadeIn(prop.texto), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(prop.formula), run_time=0.6)
            self.play(Create(m_prop), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_sec), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, un sistema homogéneo con más incógnitas que ecuaciones <bookmark mark='m'/> siempre tiene soluciones no nulas.""",
                                    """That is why a homogeneous system with more unknowns than equations <bookmark mark='m'/> always has nonzero solutions.""")) as tracker:
            self.play(FadeIn(enun[0]), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(enun[1]), FadeIn(enun[2]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y las combinaciones lineales de las soluciones especiales <bookmark mark='p'/> describen el espacio nulo con unas ecuaciones paramétricas: cada elección de los parámetros da una solución.""",
                                    """And the linear combinations of the special solutions <bookmark mark='p'/> describe the null space with parametric equations: each choice of the parameters gives a solution.""")) as tracker:
            self.play(FadeIn(na), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(r_par), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la lección siete. En el próximo empezaremos la lección ocho. Veremos que el método de eliminación también sirve para resolver sistemas que no son homogéneos.""",
                                    """This video ends Lecture seven. In the next one we will start Lecture eight. We will see that the elimination method also works for solving systems that are not homogeneous.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
