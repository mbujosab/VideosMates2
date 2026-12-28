from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Basta la inversa por un lado", "A one-sided inverse is enough")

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

# ---- propio de L05-V06 ----
COLOR_K = WHITE          # las formas pre-escalonadas: blancas (como en L05-V05)
COLOR_MB = PURPLE_A      # la matriz B: morado (colores de la tanda de las lecciones 3 a 5)
COLORES_LETRA = {r"$\Mat{A}$": COLOR_MA, r"$\MatT{A}$": COLOR_MA, r"$\InvMat{A}$": COLOR_MA,
                 r"$\Mat{B}$": COLOR_MB, r"$\MatT{B}$": COLOR_MB, r"$\InvMat{B}$": COLOR_MB,
                 r"$\Mat{E}$": COLOR_TAU, r"$\Mat{K}$": COLOR_K}
IMPLICA = r"$\quad\Rightarrow\quad$"


def frase(trozos, font_size=34, color=WHITE):
    """Un Tex hecho de trozos; los que son una letra de matriz (entre dólares) llevan su color (L05-V05)."""
    t = Tex(*trozos, tex_template=myTemplate, font_size=font_size).set_color(color)
    for k, z in enumerate(trozos):
        if z in COLORES_LETRA:
            t[k].set_color(COLORES_LETRA[z])
    return t


N_HIP = {1: 2, 2: 2, 3: 4}     # número de trozos de la hipótesis de cada parte (tras el número)


def parte(k, font_size=36):
    """La parte k (1, 2 o 3) de la proposición de la inversa por un lado, numerada (el número, trozo 0, en amarillo)."""
    A, B, sing = r"$\Mat{A}$", r"$\Mat{B}$", " singular"
    trozos = {1: [B, sing, IMPLICA, A, B, sing],
              2: [A, sing, IMPLICA, A, B, sing],
              3: [A, B, "${}={}$", r"$\Mat{I}$", IMPLICA, A, tr(" y ", " and "), B, tr(" invertibles, y ", " invertible, and "),
                  B, "${}={}$", r"$\InvMat{A}$"]}[k]
    p = frase([rf"{k}.\;"] + trozos, font_size)
    p[0].set_color(COLOR_ESCALAR)
    return p


def hipotesis(p, k):
    return VGroup(*p[1:1 + N_HIP[k]])


def conclusion(p, k):
    return VGroup(*p[1 + N_HIP[k]:])


def partes(font_size, xp, ys):
    """Las tres partes, alineadas por la izquierda en xp y a las alturas ys."""
    return [parte(k + 1, font_size).move_to([0, y, 0]).align_to([xp, 0, 0], LEFT) for k, y in enumerate(ys)]


# el ejemplo (transparencias de clase de la lección 5): filas (1,3) y (2,7); dos transformaciones de Tipo I la llevan a I
A_COLS = [[1, 2], [3, 7]]
PASOS_A = [(-3, 1, 2), (-2, 2, 1)]
KA_COLS = transforma(A_COLS, PASOS_A[:1])
assert KA_COLS == [[1, 2], [0, 1]] and es_preescalonada(KA_COLS) and len(pivotes(KA_COLS)) == 2
assert transforma(A_COLS, PASOS_A) == identidad(2)
B_COLS = transforma(identidad(2), PASOS_A)                     # la identidad con las mismas transformaciones
assert B_COLS == [[7, -2], [-3, 1]]                            # filas (7,-3) y (-2,1)
assert producto(A_COLS, B_COLS) == identidad(2) and producto(B_COLS, A_COLS) == identidad(2)
# la matriz singular (transparencias de clase): filas (1,3) y (2,6)
S_COLS = [[1, 2], [3, 6]]
KS_COLS = transforma(S_COLS, PASOS_A[:1])
assert KS_COLS == [[1, 2], [0, 0]] and es_preescalonada(KS_COLS)
AKS_COLS = producto(A_COLS, KS_COLS)
assert AKS_COLS == [[7, 16], [0, 0]]
# matrices no cuadradas (escena 7): una fila por una columna da [1]; en el otro orden, no da la identidad
F_COLS, C_COLS = [[1], [0]], [[1, 0]]
assert producto(F_COLS, C_COLS) == [[1]]
FC_COLS = producto(C_COLS, F_COLS)
assert FC_COLS == [[1, 0], [0, 0]] and FC_COLS != identidad(2)

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L05-V06/glifos.py)
DEF = r"\Mat{A}\Mat{B}=\Mat{B}\Mat{A}=\Mat{I}"                                          # 7 glifos
PREG = r"\Mat{B}\Mat{A}\overset{?}{=}\Mat{I}"                                           # 5
Q0 = r"\Mat{B}\Mat{E}=\Mat{K}"                                                          # 4
DE = r"\Mat{E}=\TrC{\Mat{I}}"                                                           # 10
Q1 = r"\Mat{A}\Mat{B}\Mat{E}=\Mat{A}\Mat{K}"                                            # 6
QC = r"\elemRp*{\MN{A}{K}}{j}=\Mat{A}\VectCpE*{K}{j}=\Mat{A}\Vect{0}=\Vect{0}"          # 18
KJ = r"\VectC{K}{j}=\Vect{0}"                                                           # 5
T1 = r"\MatTp{AB}=\MatT{B}\MatT{A}"                                                     # 10
R0 = r"\Mat{A}\Mat{B}=\Mat{I}"                                                          # 4
R1 = r"\InvMat{A}\Mat{A}\Mat{B}=\InvMat{A}\Mat{I}"                                      # 10
R2 = r"\Mat{B}=\InvMat{A}"                                                              # 5
R3 = r"\Mat{B}\Mat{A}=\InvMat{A}\Mat{A}=\Mat{I}"                                        # 9
R4 = r"\Mat{A}=\InvMat{B}"                                                              # 5
RB = r"\Mat{A}\Mat{B}=\Mat{I}\quad\Rightarrow\quad\Mat{B}\Mat{A}=\Mat{I}"               # 9
RS = r"\Mat{A}\Mat{B}=\Mat{I}\quad\Rightarrow\quad\Mat{B}=\InvMat{A},\quad\Mat{B}\Mat{A}=\Mat{I}"   # 15
S0 = r"\TrC{\Mat{A}}=\Mat{I}"                                                           # 10
S1 = r"\Mat{A}\TrCpE{\Mat{I}}=\Mat{I}"                                                  # 13
S2 = r"\InvMat{A}=\TrC{\Mat{I}}"                                                        # 12
S3 = r"\TrC{\Mat{A}}=\Mat{I}\quad\Rightarrow\quad\InvMat{A}=\TrC{\Mat{I}}"              # 23
K_DEF = {0: COLOR_MA, 1: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA}
K_PREG = {0: COLOR_MB, 1: COLOR_MA, 2: COLOR_ESCALAR}
K_Q0 = {0: COLOR_MB, 1: COLOR_TAU}
K_DE = {0: COLOR_TAU, 2: COLOR_TAU, **k_sec(3)}
K_Q1 = {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_TAU, 4: COLOR_MA}
K_QC = {1: COLOR_MA, 7: COLOR_MA, 14: COLOR_MA}
K_T1 = {1: COLOR_MA, 2: COLOR_MB, 6: COLOR_MB, 7: COLOR_MB, 8: COLOR_MA, 9: COLOR_MA}
K_R0 = {0: COLOR_MA, 1: COLOR_MB}
K_R1 = {**{k: COLOR_MA for k in (0, 1, 2, 3, 6, 7, 8)}, 4: COLOR_MB}
K_R2 = {0: COLOR_MB, 2: COLOR_MA, 3: COLOR_MA, 4: COLOR_MA}
K_R3 = {0: COLOR_MB, **{k: COLOR_MA for k in (1, 3, 4, 5, 6)}}
K_R4 = {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_MB, 4: COLOR_MB}
K_RB = {0: COLOR_MA, 1: COLOR_MB, 5: COLOR_MB, 6: COLOR_MA}
K_RS = {0: COLOR_MA, 1: COLOR_MB, 5: COLOR_MB, 7: COLOR_MA, 8: COLOR_MA, 9: COLOR_MA, 11: COLOR_MB, 12: COLOR_MA}
K_S0 = {0: COLOR_MA, **k_sec(1)}
K_S1 = {0: COLOR_MA, 2: COLOR_TAU, **k_sec(3)}
K_S2 = {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA, 4: COLOR_TAU, **k_sec(5)}
K_S3 = {**K_S0, 11: COLOR_MA, 12: COLOR_MA, 13: COLOR_MA, 15: COLOR_TAU, **k_sec(16)}

class L05_V06_InversaPorUnLado(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        t_def = frase([r"$\Mat{A}$", tr(" es invertible si existe ", " is invertible if there is a matrix "), r"$\Mat{B}$", tr(" tal que", " such that")], 34, GRAY_A)
        f_def = colorea(tx(DEF, font_size=50), K_DEF, 7)
        VGroup(t_def, f_def).arrange(RIGHT, buff=0.4).move_to([0, 1.9, 0])
        E1 = 0.75
        mA, mB, mI = matriz(A_COLS, escala=E1), matriz(B_COLS, escala=E1), matriz(identidad(2), escala=E1)
        ig = tx("=", font_size=50)
        VGroup(mA, mB, ig, mI).arrange(RIGHT, buff=0.25).move_to([0, -0.35, 0])
        la = tx(r"\Mat{A}", COLOR_MA, 44).next_to(mA, UP, buff=0.18)
        lb = tx(r"\Mat{B}", COLOR_MB, 44).next_to(mB, UP, buff=0.18)
        preg = colorea(tx(PREG, font_size=54), K_PREG, 5).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos que, si el producto de dos matrices cuadradas es la identidad, cada una es la inversa de la otra.""",
                                    """In this video we will see that, if the product of two square matrices is the identity, each one is the inverse of the other.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Recordemos la definición. Una matriz es invertible si existe otra matriz <bookmark mark='a'/> tal que el producto de las dos, <bookmark mark='b'/> con cualquiera de ellas a la izquierda, <bookmark mark='c'/> es la identidad.""",
                                    """Let us recall the definition. A matrix is invertible if there is another matrix <bookmark mark='a'/> such that the product of the two, <bookmark mark='b'/> with either of them on the left, <bookmark mark='c'/> is the identity.""")) as tracker:
            self.play(FadeIn(t_def), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(f_def[0][0:2]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(f_def[0][2:5]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(f_def[0][5:7]), run_time=0.5)
        entero(self, f_def)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices de orden dos. <bookmark mark='p'/> Su producto es la identidad.""",
                                    """Take these two matrices of order two. <bookmark mark='p'/> Their product is the identity.""")) as tracker:
            self.play(FadeIn(mA), FadeIn(la), FadeIn(mB), FadeIn(lb), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(ig), FadeIn(mI), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Según la definición, para asegurar que cada una es la inversa de la otra <bookmark mark='q'/> faltaría calcular el producto en el otro orden. Veremos que, con matrices cuadradas, no hace falta.""",
                                    """According to the definition, to be sure that each one is the inverse of the other <bookmark mark='q'/> we would still have to calculate the product in the other order. We will see that, with square matrices, there is no need.""")) as tracker:
            antes = destaca(self, [f_def], factor=1.12)
            self.wait_until_bookmark("q")
            suelta(self, [f_def], antes)
            self.play(FadeIn(preg), run_time=0.7)
        self.wait(1.3)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un resultado con tres partes", "A result in three parts"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -4.2, [0.9, -0.3, -1.5]
        hip = frase([r"$\Mat{A}$", tr(" y ", " and "), r"$\Mat{B}$", tr(" cuadradas, de orden $n$:", " square, of order $n$:")], 38, GRAY_A)
        hip.move_to([0, 2.1, 0]).align_to([XP, 0, 0], LEFT)
        ps = partes(40, XP, YP)
        r_sing = rotulo("matriz singular: matriz cuadrada que no tiene inversa", "singular matrix: a square matrix that has no inverse", 32).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""El resultado de este vídeo habla de dos matrices cuadradas del mismo orden, <bookmark mark='h'/> y tiene tres partes. <bookmark mark='a'/> La primera: si la segunda matriz es singular, el producto es singular. <bookmark mark='b'/> La segunda: si la primera matriz es singular, el producto también es singular. <bookmark mark='c'/> Y la tercera: si el producto es la identidad, las dos matrices son invertibles, y cada una es la inversa de la otra.""",
                                    """The result of this video is about two square matrices of the same order, <bookmark mark='h'/> and it has three parts. <bookmark mark='a'/> The first: if the second matrix is singular, the product is singular. <bookmark mark='b'/> The second: if the first matrix is singular, the product is also singular. <bookmark mark='c'/> And the third: if the product is the identity, both matrices are invertible, and each one is the inverse of the other.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("h")
            self.play(FadeIn(hip), run_time=0.6)
            for marca, p in zip("abc", ps):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(p, shift=0.2*RIGHT), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Recuerde que una matriz singular <bookmark mark='s'/> es una matriz cuadrada que no tiene inversa.""",
                                    """Recall that a singular matrix <bookmark mark='s'/> is a square matrix that has no inverse.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_sing), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demostraremos en este orden, <bookmark mark='x'/> porque cada una se apoya en las anteriores.""",
                                    """We will prove them in this order, <bookmark mark='x'/> because each one relies on the previous ones.""")) as tracker:
            self.wait_until_bookmark("x")
            for p in ps:
                self.play(p[0].animate.scale(1.4), run_time=0.25)
                self.play(p[0].animate.scale(1/1.4), run_time=0.25)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Si la segunda matriz es singular", "If the second matrix is singular"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p1 = parte(1, 36).move_to([0, 2.45, 0])
        E3, Y1, Y2 = 0.75, 0.75, -1.95
        mS, mK = matriz(S_COLS, escala=E3), matriz(KS_COLS, escala=E3)
        fl = flecha_su(-3, 1, 2, font_size=48, nl=2)
        esquema([mS, fl, mK], Y1, x=-0.9)
        d_pre = rotulo("forma pre-escalonada", "pre-echelon form", 30).next_to(mK, RIGHT, buff=0.4).shift(0.22*UP)
        d_nula = rotulo("con una columna nula", "with a zero column", 30, COLOR_NO).next_to(d_pre, DOWN, buff=0.12)
        d_sing = rotulo("singular", "singular", 32, COLOR_NO).next_to(mS, LEFT, buff=0.35)
        mA2, mK2, mP = matriz(A_COLS, escala=E3), matriz(KS_COLS, escala=E3), matriz(AKS_COLS, escala=E3)
        ig = tx("=", font_size=50)
        VGroup(mA2, mK2, ig, mP).arrange(RIGHT, buff=0.25).move_to([-0.9, Y2, 0])
        d_prod = rotulo("columna nula: singular", "zero column: singular", 30, COLOR_NO).next_to(mP, RIGHT, buff=0.4)
        
        with self.voiceover(text=tr("""Empecemos por la primera parte: si la segunda matriz es singular, <bookmark mark='e'/> el producto es singular.""",
                                    """Let us start with the first part: if the second matrix is singular, <bookmark mark='e'/> the product is singular.""")) as tracker:
            self.play(Write(cabecera), FadeIn(p1[0]), FadeIn(hipotesis(p1, 1)), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(conclusion(p1, 1)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veámoslo primero en este ejemplo. <bookmark mark='f'/> Con una transformación elemental obtenemos una forma pre-escalonada de esta matriz, <bookmark mark='z'/> y su segunda columna es nula.""",
                                    """Let us see it first in this example. <bookmark mark='f'/> With one elementary operation we get a pre-echelon form of this matrix, <bookmark mark='z'/> and its second column is a zero column.""")) as tracker:
            self.play(FadeIn(mS), run_time=0.7)
            self.wait_until_bookmark("f")
            self.play(FadeIn(fl, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(mK), FadeIn(d_pre), run_time=0.7)
            self.wait_until_bookmark("z")
            fn = franja_columna(mK, 1, COLOR_NO)
            self.play(FadeIn(fn), FadeIn(d_nula), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el vídeo anterior vimos que una matriz cuadrada es singular <bookmark mark='s'/> cuando sus formas pre-escalonadas tienen alguna columna nula.""",
                                    """In the previous video we saw that a square matrix is singular <bookmark mark='s'/> when its pre-echelon forms have a zero column.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(d_sing), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos ahora esta forma pre-escalonada, por la izquierda, <bookmark mark='a'/> por otra matriz de orden dos. <bookmark mark='c'/> La segunda columna del producto es esa matriz por un vector nulo, <bookmark mark='r'/> así que también es nula: <bookmark mark='p'/> el producto es singular.""",
                                    """Now let us multiply this pre-echelon form, on the left, <bookmark mark='a'/> by another matrix of order two. <bookmark mark='c'/> The second column of the product is that matrix times a zero vector, <bookmark mark='r'/> so it is also a zero column: <bookmark mark='p'/> the product is singular.""")) as tracker:
            self.play(TransformFromCopy(mK, mK2), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(mA2), run_time=0.6)
            self.wait_until_bookmark("c")
            fk = franja_columna(mK2, 1, COLOR_NO)
            self.play(FadeIn(fk), FadeIn(ig), FadeIn(mP.get_brackets()), FadeIn(mP.get_columns()[0]), run_time=0.7)
            self.wait_until_bookmark("r")
            fp = franja_columna(mP, 1, COLOR_NO)
            self.play(FadeIn(mP.get_columns()[1]), FadeIn(fp), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(d_prod), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Demostración de la primera parte", "Proof of the first part"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p1 = parte(1, 34).move_to([0, 2.5, 0])
        XI, XD, YS = -4.2, 3.7, [1.6, 0.4, -0.8]
        Q = [colorea(tx(Q0, font_size=50), K_Q0, 4), colorea(tx(Q1, font_size=50), K_Q1, 6)]
        for g, k_ig, y in zip(Q, (2, 3), YS):   # alineadas por su signo igual
            g.move_to([0, y, 0])
            g.shift((XI - g[0][k_ig].get_x())*RIGHT)
        dE = colorea(tx(DE, font_size=42), K_DE, 10).move_to([-0.9, YS[0], 0])
        rK = frase([r"$\Mat{K}$", tr(": forma pre-escalonada de ", ": a pre-echelon form of "), r"$\Mat{B}$"], 30, GRAY_A).move_to([XD, YS[0] + 0.3, 0])
        kj = tx(KJ, font_size=42).move_to([XD, YS[0] - 0.35, 0])
        r1 = frase([tr("multiplicamos los dos lados por ", "we multiply both sides by "), r"$\Mat{A}$"], 30, GRAY_A).move_to([XD - 0.5, YS[1], 0])
        qc = colorea(tx(QC, font_size=44), K_QC, 18)
        qc.move_to([0, YS[2], 0]).align_to([XI - 1.3, 0, 0], LEFT)
        r2 = rotulo("columna nula: singular", "zero column: singular", 30, COLOR_NO).move_to([XD, YS[2], 0])
        t1 = frase([r"$\Mat{A}$", r"$\Mat{B}$", r"$\Mat{E}$", tr(" es singular", " is singular")], 36).move_to([-3.2, -1.9, 0])
        tE = frase([r"$\Mat{E}$", tr(" es invertible", " is invertible")], 36).move_to([2.6, -1.9, 0])
        t_fin = frase([r"$\Mat{A}$", r"$\Mat{B}$", tr(" es singular", " is singular")], 40).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Vamos a demostrarlo. Supongamos <bookmark mark='h'/> que la segunda matriz es singular. <bookmark mark='k'/> Entonces sus formas pre-escalonadas tienen alguna columna nula.""",
                                    """Let us prove it. Suppose <bookmark mark='h'/> that the second matrix is singular. <bookmark mark='k'/> Then its pre-echelon forms have a zero column.""")) as tracker:
            self.play(Write(cabecera), FadeIn(p1), run_time=1.0)
            self.wait_until_bookmark("h")
            hp = [hipotesis(p1, 1)]; antes = destaca(self, hp, factor=1.2)
            self.wait_until_bookmark("k")
            suelta(self, hp, antes)
            self.play(FadeIn(rK), FadeIn(kj), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pre-escalonar una matriz es aplicar una secuencia de transformaciones elementales a sus columnas. <bookmark mark='e'/> Y eso es multiplicarla por la identidad transformada con esa secuencia, <bookmark mark='n'/> que escribimos con la letra E.""",
                                    """Bringing a matrix to pre-echelon form means applying a sequence of elementary operations to its columns. <bookmark mark='e'/> And that is the same as multiplying it by the identity transformed with that sequence, <bookmark mark='n'/> which we write with the letter 'E'.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(Q[0]), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(FadeIn(dE), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multiplicamos los dos lados de la igualdad, por la izquierda, <bookmark mark='m'/> por la primera matriz.""",
                                    """We multiply both sides of the equality, on the left, <bookmark mark='m'/> by the first matrix.""")) as tracker:
            nace_eq(self, Q[0], Q[1], fijos=[(0, 1), (1, 2), (3, 5)], aparecen=[0, 3, 4], marca="m", extra=[FadeIn(r1)], t_fijos=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la derecha, <bookmark mark='k'/> el segundo factor tiene una columna nula. <bookmark mark='c'/> Esa columna del producto es la primera matriz por la columna correspondiente del segundo factor, <bookmark mark='y'/> que es un vector nulo. <bookmark mark='z'/> Y una matriz por un vector nulo da el vector nulo.""",
                                    """On the right, <bookmark mark='k'/> the second factor has a zero column. <bookmark mark='c'/> That column of the product is the first matrix times the corresponding column of the second factor, <bookmark mark='y'/> which is a zero vector. <bookmark mark='z'/> And a matrix times a zero vector gives the zero vector.""")) as tracker:
            g = qc[0]
            self.wait_until_bookmark("k")
            kk = [Q[1][0][5], kj]; antes = destaca(self, kk, factor=1.25)
            self.wait_until_bookmark("c")
            suelta(self, kk, antes)
            self.play(FadeIn(g[0:6]), run_time=0.6)
            self.play(FadeIn(g[6:13]), run_time=0.7)
            self.wait_until_bookmark("y")
            self.play(FadeIn(g[13:16]), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(g[16:18]), run_time=0.6)
        entero(self, qc)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, el producto de la derecha <bookmark mark='s'/> tiene una columna nula, y ya demostramos que una matriz cuadrada con una columna nula es singular.""",
                                    """So the product on the right <bookmark mark='s'/> has a zero column, and we already proved that a square matrix with a zero column is singular.""")) as tracker:
            self.wait_until_bookmark("s")
            ak = [VGroup(*Q[1][0][4:6])]; antes = destaca(self, ak, factor=1.3)
            self.play(FadeIn(r2), run_time=0.6)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, ak, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los dos lados son la misma matriz. Por tanto, el producto de la izquierda <bookmark mark='i'/> también es singular.""",
                                    """The two sides are the same matrix. Therefore, the product on the left <bookmark mark='i'/> is also singular.""")) as tracker:
            self.wait_until_bookmark("i")
            abe = [VGroup(*Q[1][0][0:3])]; antes = destaca(self, abe, factor=1.3)
            self.play(FadeIn(t1), run_time=0.6)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, abe, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='q'/> es invertible. Si el producto de las dos primeras matrices <bookmark mark='w'/> también lo fuera, el producto de las tres sería invertible.""",
                                    """The transformed identity <bookmark mark='q'/> is invertible. If the product of the first two matrices <bookmark mark='w'/> were invertible too, the product of the three would be invertible.""")) as tracker:
            le = [Q[1][0][2]]; antes = destaca(self, le, factor=1.4)
            self.wait_until_bookmark("q")
            self.play(FadeIn(tE), run_time=0.6)
            self.wait_until_bookmark("w")
            suelta(self, le, antes)
            ab = [VGroup(*Q[1][0][0:2])]; antes = destaca(self, ab, factor=1.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, ab, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='t'/> el producto de las dos matrices es singular.""",
                                    """So <bookmark mark='t'/> the product of the two matrices is singular.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t_fin), run_time=0.6)
            self.play(Create(marco(t_fin, buff=0.15)), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Si la primera matriz es singular", "If the first matrix is singular"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p2 = parte(2, 36).move_to([0, 2.45, 0])
        tT = frase([r"$\Mat{A}$", " singular", r"$\quad\Longleftrightarrow\quad$", r"$\MatT{A}$", " singular"], 36).move_to([0, 1.35, 0])
        ft = colorea(tx(T1, font_size=58), K_T1, 10).move_to([0, 0.1, 0])
        gt = ft[0]
        s_at = rotulo("singular", "singular", 28, COLOR_NO).next_to(VGroup(gt[8], gt[9]), DOWN, buff=0.22)
        tS = frase([r"$\MatT{B}$", r"$\MatT{A}$", tr(" es singular", " is singular")], 36).move_to([-1.3, -1.55, 0])
        rS = rotulo("(primera parte)", "(first part)", 30).next_to(tS, RIGHT, buff=0.4)
        t_fin = frase([r"$\Mat{A}$", r"$\Mat{B}$", tr(" es singular", " is singular")], 40).move_to([0, -2.75, 0])
        
        with self.voiceover(text=tr("""Pasemos a la segunda parte: si la primera matriz es singular, <bookmark mark='e'/> el producto también es singular.""",
                                    """Let us move on to the second part: if the first matrix is singular, <bookmark mark='e'/> the product is also singular.""")) as tracker:
            self.play(Write(cabecera), FadeIn(p2[0]), FadeIn(hipotesis(p2, 2)), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(conclusion(p2, 2)), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Demuestre esta segunda parte.", "Prove this second part."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar esta segunda parte.",
                                                 "Pause the video and try to prove this second part."),
                               pista=tr("transponga el producto y use la primera parte.", "transpose the product and use the first part."),
                               pista_voz=tr("transponga el producto, y use la primera parte.",
                                            "transpose the product, and use the first part."))
        
        with self.voiceover(text=tr("""Ya vimos que la transpuesta de una matriz invertible es invertible. <bookmark mark='t'/> Así que una matriz y su transpuesta, o son las dos invertibles, o son las dos singulares.""",
                                    """We already saw that the transpose of an invertible matrix is invertible. <bookmark mark='t'/> So a matrix and its transpose are either both invertible or both singular.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(tT), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Transponemos el producto. <bookmark mark='p'/> Ya demostramos que la transpuesta de un producto es el producto de las transpuestas, <bookmark mark='o'/> en el orden contrario.""",
                                    """We transpose the product. <bookmark mark='p'/> We already proved that the transpose of a product is the product of the transposes, <bookmark mark='o'/> in the opposite order.""")) as tracker:
            self.play(FadeIn(gt[0:5]), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(gt[5]), run_time=0.4)
            self.wait_until_bookmark("o")
            self.play(TransformFromCopy(gt[2], gt[6], path_arc=-PI/3), TransformFromCopy(gt[1], gt[8], path_arc=-PI/3),
                      TransformFromCopy(gt[4], gt[7]), TransformFromCopy(gt[4], gt[9]), run_time=1.1)
        entero(self, ft)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La primera matriz es singular, <bookmark mark='s'/> así que su transpuesta también lo es, y ahora es el segundo factor. <bookmark mark='u'/> Por la primera parte, este producto es singular.""",
                                    """The first matrix is singular, <bookmark mark='s'/> so its transpose is singular too, and now it is the second factor. <bookmark mark='u'/> By the first part, this product is singular.""")) as tracker:
            hp = [hipotesis(p2, 2)]; antes = destaca(self, hp, factor=1.2)
            self.wait_until_bookmark("s")
            suelta(self, hp, antes)
            at = [VGroup(gt[8], gt[9])]; antes = destaca(self, at, factor=1.3)
            self.play(FadeIn(s_at), run_time=0.5)
            self.wait_until_bookmark("u")
            suelta(self, at, antes)
            self.play(FadeIn(tS), FadeIn(rS), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Este producto <bookmark mark='x'/> es la transpuesta del producto inicial. <bookmark mark='c'/> Por tanto, el producto inicial también es singular.""",
                                    """This product <bookmark mark='x'/> is the transpose of the initial product. <bookmark mark='c'/> Therefore, the initial product is also singular.""")) as tracker:
            self.wait_until_bookmark("x")
            tp = [VGroup(*gt[0:5])]; antes = destaca(self, tp, factor=1.25)
            self.wait_until_bookmark("c")
            suelta(self, tp, antes)
            self.play(FadeIn(t_fin), run_time=0.6)
            self.play(Create(marco(t_fin, buff=0.15)), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Si el producto es la identidad", "If the product is the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p3 = parte(3, 34).move_to([0, 2.5, 0])
        XI, XD, YS = -3.6, 3.5, [1.55, -0.55, -1.5]
        R = [colorea(tx(t, font_size=50), k, n) for t, k, n in ((R0, K_R0, 4), (R1, K_R1, 10), (R2, K_R2, 5))]
        for g, k_ig, y in zip(R, (2, 5, 1), YS):   # alineadas por su signo igual
            g.move_to([0, y, 0])
            g.shift((XI - g[0][k_ig].get_x())*RIGHT)
        rI = rotulo("la identidad es invertible", "the identity is invertible", 30).move_to([XD, YS[0], 0])
        ps = [parte(1, 28), parte(2, 28)]
        for p, y in zip(ps, (0.85, 0.4)):
            p.move_to([0, y, 0]).align_to([XD - 2.1, 0, 0], LEFT)
        tAB = frase([r"$\Mat{A}$", tr(" y ", " and "), r"$\Mat{B}$", tr(" son invertibles", " are invertible")], 36).move_to([XI + 0.2, 0.6, 0])
        r3 = frase([tr("multiplicamos los dos lados por ", "we multiply both sides by "), r"$\InvMat{A}$"], 30, GRAY_A).move_to([XD, YS[1], 0])
        f3 = colorea(tx(R3, font_size=48), K_R3, 9).move_to([-2.6, -2.75, 0])
        f4 = colorea(tx(R4, font_size=48), K_R4, 5).move_to([3.2, -2.75, 0])
        
        with self.voiceover(text=tr("""Veamos ya la tercera parte. Supongamos que el producto de las dos matrices <bookmark mark='p'/> es la identidad.""",
                                    """Now for the third part. Suppose that the product of the two matrices <bookmark mark='p'/> is the identity.""")) as tracker:
            self.play(Write(cabecera), FadeIn(p3), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(R[0]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La identidad es invertible, <bookmark mark='i'/> así que este producto no es singular. <bookmark mark='d'/> Por las dos primeras partes, ninguno de los dos factores puede ser singular: <bookmark mark='v'/> las dos matrices son invertibles.""",
                                    """The identity is invertible, <bookmark mark='i'/> so this product is not singular. <bookmark mark='d'/> By the first two parts, neither of the two factors can be singular: <bookmark mark='v'/> both matrices are invertible.""")) as tracker:
            li = [R[0][0][3]]; antes = destaca(self, li, factor=1.4)
            self.play(FadeIn(rI), run_time=0.5)
            self.wait_until_bookmark("i")
            suelta(self, li, antes)
            ab = [VGroup(*R[0][0][0:2])]; antes = destaca(self, ab, factor=1.3)
            self.wait_until_bookmark("d")
            suelta(self, ab, antes)
            self.play(FadeIn(ps[0]), FadeIn(ps[1]), run_time=0.7)
            self.wait_until_bookmark("v")
            self.play(FadeIn(tAB), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multiplicamos los dos lados de la igualdad, por la izquierda, <bookmark mark='m'/> por la inversa de la primera matriz.""",
                                    """We multiply both sides of the equality, on the left, <bookmark mark='m'/> by the inverse of the first matrix.""")) as tracker:
            nace_eq(self, R[0], R[1], fijos=[(0, 3), (1, 4), (3, 9)], aparecen=[0, 1, 2, 5, 6, 7, 8], marca="m", extra=[FadeIn(r3)], t_fijos=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la izquierda, <bookmark mark='i'/> la inversa por la matriz es la identidad, <bookmark mark='k'/> y solo queda la segunda matriz. <bookmark mark='d'/> A la derecha queda la inversa.""",
                                    """On the left, <bookmark mark='i'/> the inverse times the matrix is the identity, <bookmark mark='k'/> and only the second matrix remains. <bookmark mark='d'/> On the right we are left with the inverse.""")) as tracker:
            g1, g2 = R[1][0], R[2][0]
            self.wait_until_bookmark("i")
            par = [VGroup(*g1[0:4])]; antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("k")
            suelta(self, par, antes)
            self.play(TransformFromCopy(g1[4], g2[0]), TransformFromCopy(g1[5], g2[1]), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(*[TransformFromCopy(g1[k + 4], g2[k]) for k in (2, 3, 4)], run_time=0.8)
        entero(self, R[2])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, la segunda matriz es la inversa de la primera. <bookmark mark='o'/> Por eso el producto en el otro orden <bookmark mark='q'/> también es la identidad.""",
                                    """So the second matrix is the inverse of the first. <bookmark mark='o'/> That is why the product in the other order <bookmark mark='q'/> is also the identity.""")) as tracker:
            self.play(Create(marco(R[2], buff=0.14)), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(FadeIn(f3[0][0:2]), run_time=0.5)
            self.play(FadeIn(f3[0][2:7]), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(f3[0][7:9]), run_time=0.5)
        entero(self, f3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como la inversa de la inversa es la matriz de partida, <bookmark mark='a'/> la primera matriz es la inversa de la segunda.""",
                                    """And since the inverse of the inverse is the original matrix, <bookmark mark='a'/> the first matrix is the inverse of the second.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(f4), run_time=0.7)
            self.play(Create(marco(p3, buff=0.14)), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Basta un lado", "One side is enough"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        hip = frase([r"$\Mat{A}$", tr(" y ", " and "), r"$\Mat{B}$", tr(" cuadradas:", " square:")], 36, GRAY_A)
        rb = colorea(tx(RB, font_size=54), K_RB, 9)
        VGroup(hip, rb).arrange(RIGHT, buff=0.6).move_to([0, 2.2, 0])
        E7 = 0.7
        mA, mB, mI = matriz(A_COLS, escala=E7), matriz(B_COLS, escala=E7), matriz(identidad(2), escala=E7)
        ig = tx("=", font_size=48)
        VGroup(mA, mB, ig, mI).arrange(RIGHT, buff=0.25).move_to([-1.3, 0.25, 0])
        la = tx(r"\Mat{A}", COLOR_MA, 40).next_to(mA, UP, buff=0.15)
        lb = tx(r"\Mat{B}", COLOR_MB, 40).next_to(mB, UP, buff=0.15)
        inv = colorea(tx(R2, font_size=54), K_R2, 5).next_to(mI, RIGHT, buff=1.0)
        r_no = rotulo("con matrices no cuadradas:", "with non-square matrices:", 32).move_to([0, -1.2, 0])
        mF, mC, mU = matriz(F_COLS, escala=E7), matriz(C_COLS, escala=E7), matriz([[1]], escala=E7)
        ig1, esI = tx("=", font_size=48), tx(r"=\Mat{I}", font_size=48)
        VGroup(mF, mC, ig1, mU, esI).arrange(RIGHT, buff=0.22).move_to([-3.5, -2.45, 0])
        mC2, mF2, mM = matriz(C_COLS, escala=E7), matriz(F_COLS, escala=E7), matriz(FC_COLS, escala=E7)
        ig2, noI = tx("=", font_size=48), tx(r"\ne\Mat{I}", COLOR_NO, 48)
        VGroup(mC2, mF2, ig2, mM, noI).arrange(RIGHT, buff=0.22).move_to([3.0, -2.45, 0])
        
        with self.voiceover(text=tr("""Lo que hemos demostrado tiene una consecuencia práctica: para comprobar que una matriz cuadrada es la inversa de otra, <bookmark mark='r'/> basta calcular uno de los dos productos.""",
                                    """What we have proved has a practical consequence: to check that a square matrix is the inverse of another, <bookmark mark='r'/> it is enough to calculate one of the two products.""")) as tracker:
            self.play(Write(cabecera), FadeIn(hip), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(rb), run_time=0.7)
            self.play(Create(marco(rb, buff=0.18)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el ejemplo del principio <bookmark mark='e'/> habíamos visto que este producto es la identidad. <bookmark mark='i'/> Eso basta para asegurar que la segunda matriz es la inversa de la primera.""",
                                    """In the example at the beginning <bookmark mark='e'/> we had seen that this product is the identity. <bookmark mark='i'/> That is enough to be sure that the second matrix is the inverse of the first.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(mA), FadeIn(la), FadeIn(mB), FadeIn(lb), FadeIn(ig), FadeIn(mI), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(inv), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Con matrices que no son cuadradas no ocurre lo mismo. <bookmark mark='f'/> Esta matriz de una fila, por esta matriz de una columna, <bookmark mark='u'/> da la identidad de orden uno. <bookmark mark='o'/> En el otro orden, en cambio, <bookmark mark='n'/> el producto no es la identidad.""",
                                    """With matrices that are not square, this is not so. <bookmark mark='f'/> This one-row matrix, times this one-column matrix, <bookmark mark='u'/> gives the identity of order one. <bookmark mark='o'/> In the other order, however, <bookmark mark='n'/> the product is not the identity.""")) as tracker:
            self.play(FadeIn(r_no), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(mF), run_time=0.5)
            self.play(FadeIn(mC), run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(ig1), FadeIn(mU), FadeIn(esI), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(TransformFromCopy(mC, mC2, path_arc=-PI/5), TransformFromCopy(mF, mF2, path_arc=-PI/5), run_time=1.0)
            self.wait_until_bookmark("n")
            self.play(FadeIn(ig2), FadeIn(mM), FadeIn(noI), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La eliminación decide si hay inversa", "Elimination decides whether there is an inverse"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E8, Y1, Y2, Y3 = 0.62, 1.75, 0.0, -2.2
        mA, mK, mI = matriz(A_COLS, escala=E8), pinta_pivotes(matriz(KA_COLS, escala=E8), KA_COLS), matriz(identidad(2), escala=E8)
        f1 = flecha_su(*PASOS_A[0], font_size=44, nl=2)
        f2 = flecha_su(*PASOS_A[1], font_size=44, nl=2)
        esquema([mA, f1, mK, f2, mI], Y1, x=0.3)
        nA = colorea(tx(r"\Mat{A}=", font_size=46), {0: COLOR_MA}, 2).next_to(mA, LEFT, buff=0.2)
        d_pre = rotulo2(["pre-escalonada,", "sin columnas nulas"], ["pre-echelon,", "no zero columns"], 28).next_to(mK, DOWN, buff=0.12)
        s0, s1, s2 = colorea(tx(S0, font_size=48), K_S0, 10), colorea(tx(S1, font_size=48), K_S1, 13), colorea(tx(S2, font_size=48), K_S2, 12)
        imp1, imp2 = tx(r"\Rightarrow", GRAY_A, 44), tx(r"\Rightarrow", GRAY_A, 44)
        VGroup(s0, imp1, s1, imp2, s2).arrange(RIGHT, buff=0.55).move_to([0, Y2 - 0.15, 0])
        mI2, mB = matriz(identidad(2), escala=E8), matriz(B_COLS, escala=E8)
        fa = flecha_apilada([det_su(*p, nl=2) for p in PASOS_A], font_size=40)
        for b in fa.bloques:
            b[2:4].set_color(COLOR_ESCALAR)       # el número, -3 o -2, son dos glifos
        esquema([mI2, fa, mB], Y3, x=-3.9)
        nB = colorea(tx(r"=\InvMat{A}", font_size=44), {1: COLOR_MA, 2: COLOR_MA, 3: COLOR_MA}, 4).next_to(mB, RIGHT, buff=0.18)
        mS, mKs = matriz(S_COLS, escala=E8), matriz(KS_COLS, escala=E8)
        f3 = flecha_su(*PASOS_A[0], font_size=40, nl=2)
        esquema([mS, f3, mKs], Y3, x=3.6)
        d_sing = rotulo("singular", "singular", 30, COLOR_NO).next_to(mS, DOWN, buff=0.2)
        
        with self.voiceover(text=tr("""Con este resultado, el método de eliminación nos dice si una matriz cuadrada tiene inversa, y además la encuentra.""",
                                    """With this result, the elimination method tells us whether a square matrix is invertible, and it also finds the inverse.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos otra vez la primera matriz del ejemplo. <bookmark mark='f'/> Con una transformación elemental obtenemos una forma pre-escalonada <bookmark mark='z'/> sin columnas nulas. Ya vimos que entonces podemos seguir <bookmark mark='g'/> hasta la matriz identidad: aquí basta otra transformación.""",
                                    """Take again the first matrix of the example. <bookmark mark='f'/> With one elementary operation we get a pre-echelon form <bookmark mark='z'/> with no zero columns. We already saw that we can then go on <bookmark mark='g'/> to the identity matrix: here one more operation is enough.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(mA), run_time=0.7)
            self.wait_until_bookmark("f")
            self.play(FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(mK), run_time=0.6)
            self.wait_until_bookmark("z")
            for j in range(2):
                f = franja_columna(mK, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.2)
                self.play(FadeOut(f), run_time=0.2)
            self.play(FadeIn(d_pre), run_time=0.4)
            self.wait_until_bookmark("g")
            self.play(FadeIn(f2, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(mI), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, una secuencia de transformaciones elementales <bookmark mark='s'/> convierte la matriz en la identidad. <bookmark mark='m'/> Y aplicar una secuencia a las columnas de una matriz es multiplicarla por la identidad transformada con esa secuencia.""",
                                    """So a sequence of elementary operations <bookmark mark='s'/> turns the matrix into the identity. <bookmark mark='m'/> And applying a sequence to the columns of a matrix is the same as multiplying it by the identity transformed with that sequence.""")) as tracker:
            taus = [f1.op, f2.op]; antes = destaca(self, taus, factor=1.15)
            self.wait_until_bookmark("s")
            suelta(self, taus, antes)
            self.play(FadeIn(s0), run_time=0.7)
            self.wait_until_bookmark("m")
            g0, g1 = s0[0], s1[0]
            self.play(FadeIn(imp1), TransformFromCopy(g0[0], g1[0]), TransformFromCopy(g0[8], g1[11]), TransformFromCopy(g0[9], g1[12]), run_time=0.8)
            self.play(*[TransformFromCopy(g0[k], g1[k + 2]) for k in range(1, 8)], FadeIn(g1[1]), FadeIn(g1[2]), FadeIn(g1[10]), run_time=1.0)
        entero(self, s1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El producto de la matriz por esa identidad transformada <bookmark mark='p'/> es la identidad. <bookmark mark='r'/> Por lo que acabamos de demostrar, la identidad transformada es la inversa de la matriz.""",
                                    """The product of the matrix by that transformed identity <bookmark mark='p'/> is the identity. <bookmark mark='r'/> By what we have just proved, the transformed identity is the inverse of the matrix.""")) as tracker:
            pr = [VGroup(*s1[0][0:11])]; antes = destaca(self, pr, factor=1.15)
            self.wait_until_bookmark("p")
            suelta(self, pr, antes)
            fin = [s1[0][12]]; antes = destaca(self, fin, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, fin, antes)
            self.play(FadeIn(imp2), FadeIn(s2), run_time=0.7)
            self.play(Create(marco(s2, buff=0.15)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En este ejemplo, aplicamos las dos transformaciones <bookmark mark='t'/> a la matriz identidad, <bookmark mark='b'/> y obtenemos la inversa: la segunda matriz del principio.""",
                                    """In this example, we apply the two operations <bookmark mark='t'/> to the identity matrix, <bookmark mark='b'/> and we get the inverse: the second matrix from the beginning.""")) as tracker:
            self.play(FadeIn(mI2), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(fa, shift=0.3*RIGHT), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(mB), FadeIn(nB), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si la forma pre-escalonada tiene alguna columna nula, <bookmark mark='n'/> como la de esta otra matriz, <bookmark mark='s'/> la matriz es singular: no tiene inversa.""",
                                    """If the pre-echelon form has a zero column, <bookmark mark='n'/> like the one of this other matrix, <bookmark mark='s'/> the matrix is singular: it has no inverse.""")) as tracker:
            self.play(FadeIn(mS), run_time=0.6)
            self.wait_until_bookmark("n")
            fn = franja_columna(mKs, 1, COLOR_NO)
            self.play(FadeIn(f3, shift=0.3*RIGHT), FadeIn(mKs), run_time=0.7)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(d_sing), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        hip = frase([r"$\Mat{A}$", tr(" y ", " and "), r"$\Mat{B}$", tr(" cuadradas, del mismo orden", " square, of the same order")], 34, GRAY_A).move_to([0, 2.4, 0])
        t1 = frase([r"$\Mat{A}$", tr(" o ", " or "), r"$\Mat{B}$", " singular", IMPLICA, r"$\Mat{A}$", r"$\Mat{B}$", " singular"], 40).move_to([0, 1.4, 0])
        t2 = colorea(tx(RS, font_size=50), K_RS, 15).move_to([0, 0.0, 0])
        r2 = rotulo("basta comprobar un lado", "checking one side is enough", 32, COLOR_ESCALAR).move_to([0, -0.85, 0])
        t3 = colorea(tx(S3, font_size=50), K_S3, 23).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. Si uno de los factores de un producto de matrices cuadradas es singular, <bookmark mark='s'/> el producto es singular.""",
                                    """Let us sum up. If one of the factors of a product of square matrices is singular, <bookmark mark='s'/> the product is singular.""")) as tracker:
            self.play(Write(cabecera), FadeIn(hip), FadeIn(VGroup(*t1[0:4])), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*t1[4:])), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si el producto de dos matrices cuadradas es la identidad, <bookmark mark='i'/> cada una es la inversa de la otra: <bookmark mark='u'/> basta comprobar un lado.""",
                                    """If the product of two square matrices is the identity, <bookmark mark='i'/> each one is the inverse of the other: <bookmark mark='u'/> checking one side is enough.""")) as tracker:
            self.play(FadeIn(t2[0][0:4]), run_time=0.7)
            self.wait_until_bookmark("i")
            self.play(FadeIn(t2[0][4:15]), run_time=0.7)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r2), run_time=0.5)
        entero(self, t2)
        self.play(Create(marco(VGroup(t2, r2), buff=0.2)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si una secuencia de transformaciones elementales convierte una matriz en la identidad, <bookmark mark='t'/> la misma secuencia convierte la identidad en su inversa.""",
                                    """And if a sequence of elementary operations turns a matrix into the identity, <bookmark mark='t'/> the same sequence turns the identity into its inverse.""")) as tracker:
            self.play(FadeIn(t3[0][0:10]), run_time=0.7)
            self.wait_until_bookmark("t")
            self.play(FadeIn(t3[0][10:23]), run_time=0.7)
        entero(self, t3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo usaremos este resultado para calcular la inversa de una matriz, transformando a la vez la matriz y la identidad.""",
                                    """In the next video we will use this result to calculate the inverse of a matrix, transforming the matrix and the identity at the same time.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V06_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V06_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        t_def = frase([r"$\Mat{A}$", tr(" es invertible si existe ", " is invertible if there is a matrix "), r"$\Mat{B}$", tr(" tal que", " such that")], 34, GRAY_A)
        f_def = colorea(tx(DEF, font_size=50), K_DEF, 7)
        VGroup(t_def, f_def).arrange(RIGHT, buff=0.4).move_to([0, 1.9, 0])
        E1 = 0.75
        mA, mB, mI = matriz(A_COLS, escala=E1), matriz(B_COLS, escala=E1), matriz(identidad(2), escala=E1)
        ig = tx("=", font_size=50)
        VGroup(mA, mB, ig, mI).arrange(RIGHT, buff=0.25).move_to([0, -0.35, 0])
        la = tx(r"\Mat{A}", COLOR_MA, 44).next_to(mA, UP, buff=0.18)
        lb = tx(r"\Mat{B}", COLOR_MB, 44).next_to(mB, UP, buff=0.18)
        preg = colorea(tx(PREG, font_size=54), K_PREG, 5).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos que, si el producto de dos matrices cuadradas es la identidad, cada una es la inversa de la otra.""",
                                    """In this video we will see that, if the product of two square matrices is the identity, each one is the inverse of the other.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Recordemos la definición. Una matriz es invertible si existe otra matriz <bookmark mark='a'/> tal que el producto de las dos, <bookmark mark='b'/> con cualquiera de ellas a la izquierda, <bookmark mark='c'/> es la identidad.""",
                                    """Let us recall the definition. A matrix is invertible if there is another matrix <bookmark mark='a'/> such that the product of the two, <bookmark mark='b'/> with either of them on the left, <bookmark mark='c'/> is the identity.""")) as tracker:
            self.play(FadeIn(t_def), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(f_def[0][0:2]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(f_def[0][2:5]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(f_def[0][5:7]), run_time=0.5)
        entero(self, f_def)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices de orden dos. <bookmark mark='p'/> Su producto es la identidad.""",
                                    """Take these two matrices of order two. <bookmark mark='p'/> Their product is the identity.""")) as tracker:
            self.play(FadeIn(mA), FadeIn(la), FadeIn(mB), FadeIn(lb), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(ig), FadeIn(mI), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Según la definición, para asegurar que cada una es la inversa de la otra <bookmark mark='q'/> faltaría calcular el producto en el otro orden. Veremos que, con matrices cuadradas, no hace falta.""",
                                    """According to the definition, to be sure that each one is the inverse of the other <bookmark mark='q'/> we would still have to calculate the product in the other order. We will see that, with square matrices, there is no need.""")) as tracker:
            antes = destaca(self, [f_def], factor=1.12)
            self.wait_until_bookmark("q")
            suelta(self, [f_def], antes)
            self.play(FadeIn(preg), run_time=0.7)
        self.wait(1.3)   # entre escenas

class L05_V06_E02_Enunciado(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un resultado con tres partes", "A result in three parts"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -4.2, [0.9, -0.3, -1.5]
        hip = frase([r"$\Mat{A}$", tr(" y ", " and "), r"$\Mat{B}$", tr(" cuadradas, de orden $n$:", " square, of order $n$:")], 38, GRAY_A)
        hip.move_to([0, 2.1, 0]).align_to([XP, 0, 0], LEFT)
        ps = partes(40, XP, YP)
        r_sing = rotulo("matriz singular: matriz cuadrada que no tiene inversa", "singular matrix: a square matrix that has no inverse", 32).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""El resultado de este vídeo habla de dos matrices cuadradas del mismo orden, <bookmark mark='h'/> y tiene tres partes. <bookmark mark='a'/> La primera: si la segunda matriz es singular, el producto es singular. <bookmark mark='b'/> La segunda: si la primera matriz es singular, el producto también es singular. <bookmark mark='c'/> Y la tercera: si el producto es la identidad, las dos matrices son invertibles, y cada una es la inversa de la otra.""",
                                    """The result of this video is about two square matrices of the same order, <bookmark mark='h'/> and it has three parts. <bookmark mark='a'/> The first: if the second matrix is singular, the product is singular. <bookmark mark='b'/> The second: if the first matrix is singular, the product is also singular. <bookmark mark='c'/> And the third: if the product is the identity, both matrices are invertible, and each one is the inverse of the other.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("h")
            self.play(FadeIn(hip), run_time=0.6)
            for marca, p in zip("abc", ps):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(p, shift=0.2*RIGHT), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Recuerde que una matriz singular <bookmark mark='s'/> es una matriz cuadrada que no tiene inversa.""",
                                    """Recall that a singular matrix <bookmark mark='s'/> is a square matrix that has no inverse.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_sing), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demostraremos en este orden, <bookmark mark='x'/> porque cada una se apoya en las anteriores.""",
                                    """We will prove them in this order, <bookmark mark='x'/> because each one relies on the previous ones.""")) as tracker:
            self.wait_until_bookmark("x")
            for p in ps:
                self.play(p[0].animate.scale(1.4), run_time=0.25)
                self.play(p[0].animate.scale(1/1.4), run_time=0.25)
        self.wait(1.5)   # entre escenas

class L05_V06_E03_EjemploSingular(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Si la segunda matriz es singular", "If the second matrix is singular"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p1 = parte(1, 36).move_to([0, 2.45, 0])
        E3, Y1, Y2 = 0.75, 0.75, -1.95
        mS, mK = matriz(S_COLS, escala=E3), matriz(KS_COLS, escala=E3)
        fl = flecha_su(-3, 1, 2, font_size=48, nl=2)
        esquema([mS, fl, mK], Y1, x=-0.9)
        d_pre = rotulo("forma pre-escalonada", "pre-echelon form", 30).next_to(mK, RIGHT, buff=0.4).shift(0.22*UP)
        d_nula = rotulo("con una columna nula", "with a zero column", 30, COLOR_NO).next_to(d_pre, DOWN, buff=0.12)
        d_sing = rotulo("singular", "singular", 32, COLOR_NO).next_to(mS, LEFT, buff=0.35)
        mA2, mK2, mP = matriz(A_COLS, escala=E3), matriz(KS_COLS, escala=E3), matriz(AKS_COLS, escala=E3)
        ig = tx("=", font_size=50)
        VGroup(mA2, mK2, ig, mP).arrange(RIGHT, buff=0.25).move_to([-0.9, Y2, 0])
        d_prod = rotulo("columna nula: singular", "zero column: singular", 30, COLOR_NO).next_to(mP, RIGHT, buff=0.4)
        
        with self.voiceover(text=tr("""Empecemos por la primera parte: si la segunda matriz es singular, <bookmark mark='e'/> el producto es singular.""",
                                    """Let us start with the first part: if the second matrix is singular, <bookmark mark='e'/> the product is singular.""")) as tracker:
            self.play(Write(cabecera), FadeIn(p1[0]), FadeIn(hipotesis(p1, 1)), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(conclusion(p1, 1)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veámoslo primero en este ejemplo. <bookmark mark='f'/> Con una transformación elemental obtenemos una forma pre-escalonada de esta matriz, <bookmark mark='z'/> y su segunda columna es nula.""",
                                    """Let us see it first in this example. <bookmark mark='f'/> With one elementary operation we get a pre-echelon form of this matrix, <bookmark mark='z'/> and its second column is a zero column.""")) as tracker:
            self.play(FadeIn(mS), run_time=0.7)
            self.wait_until_bookmark("f")
            self.play(FadeIn(fl, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(mK), FadeIn(d_pre), run_time=0.7)
            self.wait_until_bookmark("z")
            fn = franja_columna(mK, 1, COLOR_NO)
            self.play(FadeIn(fn), FadeIn(d_nula), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el vídeo anterior vimos que una matriz cuadrada es singular <bookmark mark='s'/> cuando sus formas pre-escalonadas tienen alguna columna nula.""",
                                    """In the previous video we saw that a square matrix is singular <bookmark mark='s'/> when its pre-echelon forms have a zero column.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(d_sing), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos ahora esta forma pre-escalonada, por la izquierda, <bookmark mark='a'/> por otra matriz de orden dos. <bookmark mark='c'/> La segunda columna del producto es esa matriz por un vector nulo, <bookmark mark='r'/> así que también es nula: <bookmark mark='p'/> el producto es singular.""",
                                    """Now let us multiply this pre-echelon form, on the left, <bookmark mark='a'/> by another matrix of order two. <bookmark mark='c'/> The second column of the product is that matrix times a zero vector, <bookmark mark='r'/> so it is also a zero column: <bookmark mark='p'/> the product is singular.""")) as tracker:
            self.play(TransformFromCopy(mK, mK2), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(mA2), run_time=0.6)
            self.wait_until_bookmark("c")
            fk = franja_columna(mK2, 1, COLOR_NO)
            self.play(FadeIn(fk), FadeIn(ig), FadeIn(mP.get_brackets()), FadeIn(mP.get_columns()[0]), run_time=0.7)
            self.wait_until_bookmark("r")
            fp = franja_columna(mP, 1, COLOR_NO)
            self.play(FadeIn(mP.get_columns()[1]), FadeIn(fp), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(d_prod), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V06_E04_PrimeraParte(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Demostración de la primera parte", "Proof of the first part"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p1 = parte(1, 34).move_to([0, 2.5, 0])
        XI, XD, YS = -4.2, 3.7, [1.6, 0.4, -0.8]
        Q = [colorea(tx(Q0, font_size=50), K_Q0, 4), colorea(tx(Q1, font_size=50), K_Q1, 6)]
        for g, k_ig, y in zip(Q, (2, 3), YS):   # alineadas por su signo igual
            g.move_to([0, y, 0])
            g.shift((XI - g[0][k_ig].get_x())*RIGHT)
        dE = colorea(tx(DE, font_size=42), K_DE, 10).move_to([-0.9, YS[0], 0])
        rK = frase([r"$\Mat{K}$", tr(": forma pre-escalonada de ", ": a pre-echelon form of "), r"$\Mat{B}$"], 30, GRAY_A).move_to([XD, YS[0] + 0.3, 0])
        kj = tx(KJ, font_size=42).move_to([XD, YS[0] - 0.35, 0])
        r1 = frase([tr("multiplicamos los dos lados por ", "we multiply both sides by "), r"$\Mat{A}$"], 30, GRAY_A).move_to([XD - 0.5, YS[1], 0])
        qc = colorea(tx(QC, font_size=44), K_QC, 18)
        qc.move_to([0, YS[2], 0]).align_to([XI - 1.3, 0, 0], LEFT)
        r2 = rotulo("columna nula: singular", "zero column: singular", 30, COLOR_NO).move_to([XD, YS[2], 0])
        t1 = frase([r"$\Mat{A}$", r"$\Mat{B}$", r"$\Mat{E}$", tr(" es singular", " is singular")], 36).move_to([-3.2, -1.9, 0])
        tE = frase([r"$\Mat{E}$", tr(" es invertible", " is invertible")], 36).move_to([2.6, -1.9, 0])
        t_fin = frase([r"$\Mat{A}$", r"$\Mat{B}$", tr(" es singular", " is singular")], 40).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Vamos a demostrarlo. Supongamos <bookmark mark='h'/> que la segunda matriz es singular. <bookmark mark='k'/> Entonces sus formas pre-escalonadas tienen alguna columna nula.""",
                                    """Let us prove it. Suppose <bookmark mark='h'/> that the second matrix is singular. <bookmark mark='k'/> Then its pre-echelon forms have a zero column.""")) as tracker:
            self.play(Write(cabecera), FadeIn(p1), run_time=1.0)
            self.wait_until_bookmark("h")
            hp = [hipotesis(p1, 1)]; antes = destaca(self, hp, factor=1.2)
            self.wait_until_bookmark("k")
            suelta(self, hp, antes)
            self.play(FadeIn(rK), FadeIn(kj), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pre-escalonar una matriz es aplicar una secuencia de transformaciones elementales a sus columnas. <bookmark mark='e'/> Y eso es multiplicarla por la identidad transformada con esa secuencia, <bookmark mark='n'/> que escribimos con la letra E.""",
                                    """Bringing a matrix to pre-echelon form means applying a sequence of elementary operations to its columns. <bookmark mark='e'/> And that is the same as multiplying it by the identity transformed with that sequence, <bookmark mark='n'/> which we write with the letter 'E'.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(Q[0]), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(FadeIn(dE), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multiplicamos los dos lados de la igualdad, por la izquierda, <bookmark mark='m'/> por la primera matriz.""",
                                    """We multiply both sides of the equality, on the left, <bookmark mark='m'/> by the first matrix.""")) as tracker:
            nace_eq(self, Q[0], Q[1], fijos=[(0, 1), (1, 2), (3, 5)], aparecen=[0, 3, 4], marca="m", extra=[FadeIn(r1)], t_fijos=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la derecha, <bookmark mark='k'/> el segundo factor tiene una columna nula. <bookmark mark='c'/> Esa columna del producto es la primera matriz por la columna correspondiente del segundo factor, <bookmark mark='y'/> que es un vector nulo. <bookmark mark='z'/> Y una matriz por un vector nulo da el vector nulo.""",
                                    """On the right, <bookmark mark='k'/> the second factor has a zero column. <bookmark mark='c'/> That column of the product is the first matrix times the corresponding column of the second factor, <bookmark mark='y'/> which is a zero vector. <bookmark mark='z'/> And a matrix times a zero vector gives the zero vector.""")) as tracker:
            g = qc[0]
            self.wait_until_bookmark("k")
            kk = [Q[1][0][5], kj]; antes = destaca(self, kk, factor=1.25)
            self.wait_until_bookmark("c")
            suelta(self, kk, antes)
            self.play(FadeIn(g[0:6]), run_time=0.6)
            self.play(FadeIn(g[6:13]), run_time=0.7)
            self.wait_until_bookmark("y")
            self.play(FadeIn(g[13:16]), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(g[16:18]), run_time=0.6)
        entero(self, qc)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, el producto de la derecha <bookmark mark='s'/> tiene una columna nula, y ya demostramos que una matriz cuadrada con una columna nula es singular.""",
                                    """So the product on the right <bookmark mark='s'/> has a zero column, and we already proved that a square matrix with a zero column is singular.""")) as tracker:
            self.wait_until_bookmark("s")
            ak = [VGroup(*Q[1][0][4:6])]; antes = destaca(self, ak, factor=1.3)
            self.play(FadeIn(r2), run_time=0.6)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, ak, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los dos lados son la misma matriz. Por tanto, el producto de la izquierda <bookmark mark='i'/> también es singular.""",
                                    """The two sides are the same matrix. Therefore, the product on the left <bookmark mark='i'/> is also singular.""")) as tracker:
            self.wait_until_bookmark("i")
            abe = [VGroup(*Q[1][0][0:3])]; antes = destaca(self, abe, factor=1.3)
            self.play(FadeIn(t1), run_time=0.6)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, abe, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='q'/> es invertible. Si el producto de las dos primeras matrices <bookmark mark='w'/> también lo fuera, el producto de las tres sería invertible.""",
                                    """The transformed identity <bookmark mark='q'/> is invertible. If the product of the first two matrices <bookmark mark='w'/> were invertible too, the product of the three would be invertible.""")) as tracker:
            le = [Q[1][0][2]]; antes = destaca(self, le, factor=1.4)
            self.wait_until_bookmark("q")
            self.play(FadeIn(tE), run_time=0.6)
            self.wait_until_bookmark("w")
            suelta(self, le, antes)
            ab = [VGroup(*Q[1][0][0:2])]; antes = destaca(self, ab, factor=1.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, ab, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='t'/> el producto de las dos matrices es singular.""",
                                    """So <bookmark mark='t'/> the product of the two matrices is singular.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t_fin), run_time=0.6)
            self.play(Create(marco(t_fin, buff=0.15)), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V06_E05_SegundaParte(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Si la primera matriz es singular", "If the first matrix is singular"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p2 = parte(2, 36).move_to([0, 2.45, 0])
        tT = frase([r"$\Mat{A}$", " singular", r"$\quad\Longleftrightarrow\quad$", r"$\MatT{A}$", " singular"], 36).move_to([0, 1.35, 0])
        ft = colorea(tx(T1, font_size=58), K_T1, 10).move_to([0, 0.1, 0])
        gt = ft[0]
        s_at = rotulo("singular", "singular", 28, COLOR_NO).next_to(VGroup(gt[8], gt[9]), DOWN, buff=0.22)
        tS = frase([r"$\MatT{B}$", r"$\MatT{A}$", tr(" es singular", " is singular")], 36).move_to([-1.3, -1.55, 0])
        rS = rotulo("(primera parte)", "(first part)", 30).next_to(tS, RIGHT, buff=0.4)
        t_fin = frase([r"$\Mat{A}$", r"$\Mat{B}$", tr(" es singular", " is singular")], 40).move_to([0, -2.75, 0])
        
        with self.voiceover(text=tr("""Pasemos a la segunda parte: si la primera matriz es singular, <bookmark mark='e'/> el producto también es singular.""",
                                    """Let us move on to the second part: if the first matrix is singular, <bookmark mark='e'/> the product is also singular.""")) as tracker:
            self.play(Write(cabecera), FadeIn(p2[0]), FadeIn(hipotesis(p2, 2)), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(conclusion(p2, 2)), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Demuestre esta segunda parte.", "Prove this second part."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar esta segunda parte.",
                                                 "Pause the video and try to prove this second part."),
                               pista=tr("transponga el producto y use la primera parte.", "transpose the product and use the first part."),
                               pista_voz=tr("transponga el producto, y use la primera parte.",
                                            "transpose the product, and use the first part."))
        
        with self.voiceover(text=tr("""Ya vimos que la transpuesta de una matriz invertible es invertible. <bookmark mark='t'/> Así que una matriz y su transpuesta, o son las dos invertibles, o son las dos singulares.""",
                                    """We already saw that the transpose of an invertible matrix is invertible. <bookmark mark='t'/> So a matrix and its transpose are either both invertible or both singular.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(tT), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Transponemos el producto. <bookmark mark='p'/> Ya demostramos que la transpuesta de un producto es el producto de las transpuestas, <bookmark mark='o'/> en el orden contrario.""",
                                    """We transpose the product. <bookmark mark='p'/> We already proved that the transpose of a product is the product of the transposes, <bookmark mark='o'/> in the opposite order.""")) as tracker:
            self.play(FadeIn(gt[0:5]), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(gt[5]), run_time=0.4)
            self.wait_until_bookmark("o")
            self.play(TransformFromCopy(gt[2], gt[6], path_arc=-PI/3), TransformFromCopy(gt[1], gt[8], path_arc=-PI/3),
                      TransformFromCopy(gt[4], gt[7]), TransformFromCopy(gt[4], gt[9]), run_time=1.1)
        entero(self, ft)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La primera matriz es singular, <bookmark mark='s'/> así que su transpuesta también lo es, y ahora es el segundo factor. <bookmark mark='u'/> Por la primera parte, este producto es singular.""",
                                    """The first matrix is singular, <bookmark mark='s'/> so its transpose is singular too, and now it is the second factor. <bookmark mark='u'/> By the first part, this product is singular.""")) as tracker:
            hp = [hipotesis(p2, 2)]; antes = destaca(self, hp, factor=1.2)
            self.wait_until_bookmark("s")
            suelta(self, hp, antes)
            at = [VGroup(gt[8], gt[9])]; antes = destaca(self, at, factor=1.3)
            self.play(FadeIn(s_at), run_time=0.5)
            self.wait_until_bookmark("u")
            suelta(self, at, antes)
            self.play(FadeIn(tS), FadeIn(rS), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Este producto <bookmark mark='x'/> es la transpuesta del producto inicial. <bookmark mark='c'/> Por tanto, el producto inicial también es singular.""",
                                    """This product <bookmark mark='x'/> is the transpose of the initial product. <bookmark mark='c'/> Therefore, the initial product is also singular.""")) as tracker:
            self.wait_until_bookmark("x")
            tp = [VGroup(*gt[0:5])]; antes = destaca(self, tp, factor=1.25)
            self.wait_until_bookmark("c")
            suelta(self, tp, antes)
            self.play(FadeIn(t_fin), run_time=0.6)
            self.play(Create(marco(t_fin, buff=0.15)), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V06_E06_TerceraParte(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Si el producto es la identidad", "If the product is the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p3 = parte(3, 34).move_to([0, 2.5, 0])
        XI, XD, YS = -3.6, 3.5, [1.55, -0.55, -1.5]
        R = [colorea(tx(t, font_size=50), k, n) for t, k, n in ((R0, K_R0, 4), (R1, K_R1, 10), (R2, K_R2, 5))]
        for g, k_ig, y in zip(R, (2, 5, 1), YS):   # alineadas por su signo igual
            g.move_to([0, y, 0])
            g.shift((XI - g[0][k_ig].get_x())*RIGHT)
        rI = rotulo("la identidad es invertible", "the identity is invertible", 30).move_to([XD, YS[0], 0])
        ps = [parte(1, 28), parte(2, 28)]
        for p, y in zip(ps, (0.85, 0.4)):
            p.move_to([0, y, 0]).align_to([XD - 2.1, 0, 0], LEFT)
        tAB = frase([r"$\Mat{A}$", tr(" y ", " and "), r"$\Mat{B}$", tr(" son invertibles", " are invertible")], 36).move_to([XI + 0.2, 0.6, 0])
        r3 = frase([tr("multiplicamos los dos lados por ", "we multiply both sides by "), r"$\InvMat{A}$"], 30, GRAY_A).move_to([XD, YS[1], 0])
        f3 = colorea(tx(R3, font_size=48), K_R3, 9).move_to([-2.6, -2.75, 0])
        f4 = colorea(tx(R4, font_size=48), K_R4, 5).move_to([3.2, -2.75, 0])
        
        with self.voiceover(text=tr("""Veamos ya la tercera parte. Supongamos que el producto de las dos matrices <bookmark mark='p'/> es la identidad.""",
                                    """Now for the third part. Suppose that the product of the two matrices <bookmark mark='p'/> is the identity.""")) as tracker:
            self.play(Write(cabecera), FadeIn(p3), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(R[0]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La identidad es invertible, <bookmark mark='i'/> así que este producto no es singular. <bookmark mark='d'/> Por las dos primeras partes, ninguno de los dos factores puede ser singular: <bookmark mark='v'/> las dos matrices son invertibles.""",
                                    """The identity is invertible, <bookmark mark='i'/> so this product is not singular. <bookmark mark='d'/> By the first two parts, neither of the two factors can be singular: <bookmark mark='v'/> both matrices are invertible.""")) as tracker:
            li = [R[0][0][3]]; antes = destaca(self, li, factor=1.4)
            self.play(FadeIn(rI), run_time=0.5)
            self.wait_until_bookmark("i")
            suelta(self, li, antes)
            ab = [VGroup(*R[0][0][0:2])]; antes = destaca(self, ab, factor=1.3)
            self.wait_until_bookmark("d")
            suelta(self, ab, antes)
            self.play(FadeIn(ps[0]), FadeIn(ps[1]), run_time=0.7)
            self.wait_until_bookmark("v")
            self.play(FadeIn(tAB), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multiplicamos los dos lados de la igualdad, por la izquierda, <bookmark mark='m'/> por la inversa de la primera matriz.""",
                                    """We multiply both sides of the equality, on the left, <bookmark mark='m'/> by the inverse of the first matrix.""")) as tracker:
            nace_eq(self, R[0], R[1], fijos=[(0, 3), (1, 4), (3, 9)], aparecen=[0, 1, 2, 5, 6, 7, 8], marca="m", extra=[FadeIn(r3)], t_fijos=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la izquierda, <bookmark mark='i'/> la inversa por la matriz es la identidad, <bookmark mark='k'/> y solo queda la segunda matriz. <bookmark mark='d'/> A la derecha queda la inversa.""",
                                    """On the left, <bookmark mark='i'/> the inverse times the matrix is the identity, <bookmark mark='k'/> and only the second matrix remains. <bookmark mark='d'/> On the right we are left with the inverse.""")) as tracker:
            g1, g2 = R[1][0], R[2][0]
            self.wait_until_bookmark("i")
            par = [VGroup(*g1[0:4])]; antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("k")
            suelta(self, par, antes)
            self.play(TransformFromCopy(g1[4], g2[0]), TransformFromCopy(g1[5], g2[1]), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(*[TransformFromCopy(g1[k + 4], g2[k]) for k in (2, 3, 4)], run_time=0.8)
        entero(self, R[2])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, la segunda matriz es la inversa de la primera. <bookmark mark='o'/> Por eso el producto en el otro orden <bookmark mark='q'/> también es la identidad.""",
                                    """So the second matrix is the inverse of the first. <bookmark mark='o'/> That is why the product in the other order <bookmark mark='q'/> is also the identity.""")) as tracker:
            self.play(Create(marco(R[2], buff=0.14)), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(FadeIn(f3[0][0:2]), run_time=0.5)
            self.play(FadeIn(f3[0][2:7]), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(f3[0][7:9]), run_time=0.5)
        entero(self, f3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como la inversa de la inversa es la matriz de partida, <bookmark mark='a'/> la primera matriz es la inversa de la segunda.""",
                                    """And since the inverse of the inverse is the original matrix, <bookmark mark='a'/> the first matrix is the inverse of the second.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(f4), run_time=0.7)
            self.play(Create(marco(p3, buff=0.14)), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V06_E07_BastaUnLado(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Basta un lado", "One side is enough"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        hip = frase([r"$\Mat{A}$", tr(" y ", " and "), r"$\Mat{B}$", tr(" cuadradas:", " square:")], 36, GRAY_A)
        rb = colorea(tx(RB, font_size=54), K_RB, 9)
        VGroup(hip, rb).arrange(RIGHT, buff=0.6).move_to([0, 2.2, 0])
        E7 = 0.7
        mA, mB, mI = matriz(A_COLS, escala=E7), matriz(B_COLS, escala=E7), matriz(identidad(2), escala=E7)
        ig = tx("=", font_size=48)
        VGroup(mA, mB, ig, mI).arrange(RIGHT, buff=0.25).move_to([-1.3, 0.25, 0])
        la = tx(r"\Mat{A}", COLOR_MA, 40).next_to(mA, UP, buff=0.15)
        lb = tx(r"\Mat{B}", COLOR_MB, 40).next_to(mB, UP, buff=0.15)
        inv = colorea(tx(R2, font_size=54), K_R2, 5).next_to(mI, RIGHT, buff=1.0)
        r_no = rotulo("con matrices no cuadradas:", "with non-square matrices:", 32).move_to([0, -1.2, 0])
        mF, mC, mU = matriz(F_COLS, escala=E7), matriz(C_COLS, escala=E7), matriz([[1]], escala=E7)
        ig1, esI = tx("=", font_size=48), tx(r"=\Mat{I}", font_size=48)
        VGroup(mF, mC, ig1, mU, esI).arrange(RIGHT, buff=0.22).move_to([-3.5, -2.45, 0])
        mC2, mF2, mM = matriz(C_COLS, escala=E7), matriz(F_COLS, escala=E7), matriz(FC_COLS, escala=E7)
        ig2, noI = tx("=", font_size=48), tx(r"\ne\Mat{I}", COLOR_NO, 48)
        VGroup(mC2, mF2, ig2, mM, noI).arrange(RIGHT, buff=0.22).move_to([3.0, -2.45, 0])
        
        with self.voiceover(text=tr("""Lo que hemos demostrado tiene una consecuencia práctica: para comprobar que una matriz cuadrada es la inversa de otra, <bookmark mark='r'/> basta calcular uno de los dos productos.""",
                                    """What we have proved has a practical consequence: to check that a square matrix is the inverse of another, <bookmark mark='r'/> it is enough to calculate one of the two products.""")) as tracker:
            self.play(Write(cabecera), FadeIn(hip), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(rb), run_time=0.7)
            self.play(Create(marco(rb, buff=0.18)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el ejemplo del principio <bookmark mark='e'/> habíamos visto que este producto es la identidad. <bookmark mark='i'/> Eso basta para asegurar que la segunda matriz es la inversa de la primera.""",
                                    """In the example at the beginning <bookmark mark='e'/> we had seen that this product is the identity. <bookmark mark='i'/> That is enough to be sure that the second matrix is the inverse of the first.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(mA), FadeIn(la), FadeIn(mB), FadeIn(lb), FadeIn(ig), FadeIn(mI), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(inv), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Con matrices que no son cuadradas no ocurre lo mismo. <bookmark mark='f'/> Esta matriz de una fila, por esta matriz de una columna, <bookmark mark='u'/> da la identidad de orden uno. <bookmark mark='o'/> En el otro orden, en cambio, <bookmark mark='n'/> el producto no es la identidad.""",
                                    """With matrices that are not square, this is not so. <bookmark mark='f'/> This one-row matrix, times this one-column matrix, <bookmark mark='u'/> gives the identity of order one. <bookmark mark='o'/> In the other order, however, <bookmark mark='n'/> the product is not the identity.""")) as tracker:
            self.play(FadeIn(r_no), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(mF), run_time=0.5)
            self.play(FadeIn(mC), run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(ig1), FadeIn(mU), FadeIn(esI), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(TransformFromCopy(mC, mC2, path_arc=-PI/5), TransformFromCopy(mF, mF2, path_arc=-PI/5), run_time=1.0)
            self.wait_until_bookmark("n")
            self.play(FadeIn(ig2), FadeIn(mM), FadeIn(noI), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V06_E08_LaEliminacionDecide(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La eliminación decide si hay inversa", "Elimination decides whether there is an inverse"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E8, Y1, Y2, Y3 = 0.62, 1.75, 0.0, -2.2
        mA, mK, mI = matriz(A_COLS, escala=E8), pinta_pivotes(matriz(KA_COLS, escala=E8), KA_COLS), matriz(identidad(2), escala=E8)
        f1 = flecha_su(*PASOS_A[0], font_size=44, nl=2)
        f2 = flecha_su(*PASOS_A[1], font_size=44, nl=2)
        esquema([mA, f1, mK, f2, mI], Y1, x=0.3)
        nA = colorea(tx(r"\Mat{A}=", font_size=46), {0: COLOR_MA}, 2).next_to(mA, LEFT, buff=0.2)
        d_pre = rotulo2(["pre-escalonada,", "sin columnas nulas"], ["pre-echelon,", "no zero columns"], 28).next_to(mK, DOWN, buff=0.12)
        s0, s1, s2 = colorea(tx(S0, font_size=48), K_S0, 10), colorea(tx(S1, font_size=48), K_S1, 13), colorea(tx(S2, font_size=48), K_S2, 12)
        imp1, imp2 = tx(r"\Rightarrow", GRAY_A, 44), tx(r"\Rightarrow", GRAY_A, 44)
        VGroup(s0, imp1, s1, imp2, s2).arrange(RIGHT, buff=0.55).move_to([0, Y2 - 0.15, 0])
        mI2, mB = matriz(identidad(2), escala=E8), matriz(B_COLS, escala=E8)
        fa = flecha_apilada([det_su(*p, nl=2) for p in PASOS_A], font_size=40)
        for b in fa.bloques:
            b[2:4].set_color(COLOR_ESCALAR)       # el número, -3 o -2, son dos glifos
        esquema([mI2, fa, mB], Y3, x=-3.9)
        nB = colorea(tx(r"=\InvMat{A}", font_size=44), {1: COLOR_MA, 2: COLOR_MA, 3: COLOR_MA}, 4).next_to(mB, RIGHT, buff=0.18)
        mS, mKs = matriz(S_COLS, escala=E8), matriz(KS_COLS, escala=E8)
        f3 = flecha_su(*PASOS_A[0], font_size=40, nl=2)
        esquema([mS, f3, mKs], Y3, x=3.6)
        d_sing = rotulo("singular", "singular", 30, COLOR_NO).next_to(mS, DOWN, buff=0.2)
        
        with self.voiceover(text=tr("""Con este resultado, el método de eliminación nos dice si una matriz cuadrada tiene inversa, y además la encuentra.""",
                                    """With this result, the elimination method tells us whether a square matrix is invertible, and it also finds the inverse.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos otra vez la primera matriz del ejemplo. <bookmark mark='f'/> Con una transformación elemental obtenemos una forma pre-escalonada <bookmark mark='z'/> sin columnas nulas. Ya vimos que entonces podemos seguir <bookmark mark='g'/> hasta la matriz identidad: aquí basta otra transformación.""",
                                    """Take again the first matrix of the example. <bookmark mark='f'/> With one elementary operation we get a pre-echelon form <bookmark mark='z'/> with no zero columns. We already saw that we can then go on <bookmark mark='g'/> to the identity matrix: here one more operation is enough.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(mA), run_time=0.7)
            self.wait_until_bookmark("f")
            self.play(FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(mK), run_time=0.6)
            self.wait_until_bookmark("z")
            for j in range(2):
                f = franja_columna(mK, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.2)
                self.play(FadeOut(f), run_time=0.2)
            self.play(FadeIn(d_pre), run_time=0.4)
            self.wait_until_bookmark("g")
            self.play(FadeIn(f2, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(mI), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, una secuencia de transformaciones elementales <bookmark mark='s'/> convierte la matriz en la identidad. <bookmark mark='m'/> Y aplicar una secuencia a las columnas de una matriz es multiplicarla por la identidad transformada con esa secuencia.""",
                                    """So a sequence of elementary operations <bookmark mark='s'/> turns the matrix into the identity. <bookmark mark='m'/> And applying a sequence to the columns of a matrix is the same as multiplying it by the identity transformed with that sequence.""")) as tracker:
            taus = [f1.op, f2.op]; antes = destaca(self, taus, factor=1.15)
            self.wait_until_bookmark("s")
            suelta(self, taus, antes)
            self.play(FadeIn(s0), run_time=0.7)
            self.wait_until_bookmark("m")
            g0, g1 = s0[0], s1[0]
            self.play(FadeIn(imp1), TransformFromCopy(g0[0], g1[0]), TransformFromCopy(g0[8], g1[11]), TransformFromCopy(g0[9], g1[12]), run_time=0.8)
            self.play(*[TransformFromCopy(g0[k], g1[k + 2]) for k in range(1, 8)], FadeIn(g1[1]), FadeIn(g1[2]), FadeIn(g1[10]), run_time=1.0)
        entero(self, s1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El producto de la matriz por esa identidad transformada <bookmark mark='p'/> es la identidad. <bookmark mark='r'/> Por lo que acabamos de demostrar, la identidad transformada es la inversa de la matriz.""",
                                    """The product of the matrix by that transformed identity <bookmark mark='p'/> is the identity. <bookmark mark='r'/> By what we have just proved, the transformed identity is the inverse of the matrix.""")) as tracker:
            pr = [VGroup(*s1[0][0:11])]; antes = destaca(self, pr, factor=1.15)
            self.wait_until_bookmark("p")
            suelta(self, pr, antes)
            fin = [s1[0][12]]; antes = destaca(self, fin, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, fin, antes)
            self.play(FadeIn(imp2), FadeIn(s2), run_time=0.7)
            self.play(Create(marco(s2, buff=0.15)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En este ejemplo, aplicamos las dos transformaciones <bookmark mark='t'/> a la matriz identidad, <bookmark mark='b'/> y obtenemos la inversa: la segunda matriz del principio.""",
                                    """In this example, we apply the two operations <bookmark mark='t'/> to the identity matrix, <bookmark mark='b'/> and we get the inverse: the second matrix from the beginning.""")) as tracker:
            self.play(FadeIn(mI2), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(fa, shift=0.3*RIGHT), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(mB), FadeIn(nB), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si la forma pre-escalonada tiene alguna columna nula, <bookmark mark='n'/> como la de esta otra matriz, <bookmark mark='s'/> la matriz es singular: no tiene inversa.""",
                                    """If the pre-echelon form has a zero column, <bookmark mark='n'/> like the one of this other matrix, <bookmark mark='s'/> the matrix is singular: it has no inverse.""")) as tracker:
            self.play(FadeIn(mS), run_time=0.6)
            self.wait_until_bookmark("n")
            fn = franja_columna(mKs, 1, COLOR_NO)
            self.play(FadeIn(f3, shift=0.3*RIGHT), FadeIn(mKs), run_time=0.7)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(d_sing), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V06_E09_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        hip = frase([r"$\Mat{A}$", tr(" y ", " and "), r"$\Mat{B}$", tr(" cuadradas, del mismo orden", " square, of the same order")], 34, GRAY_A).move_to([0, 2.4, 0])
        t1 = frase([r"$\Mat{A}$", tr(" o ", " or "), r"$\Mat{B}$", " singular", IMPLICA, r"$\Mat{A}$", r"$\Mat{B}$", " singular"], 40).move_to([0, 1.4, 0])
        t2 = colorea(tx(RS, font_size=50), K_RS, 15).move_to([0, 0.0, 0])
        r2 = rotulo("basta comprobar un lado", "checking one side is enough", 32, COLOR_ESCALAR).move_to([0, -0.85, 0])
        t3 = colorea(tx(S3, font_size=50), K_S3, 23).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. Si uno de los factores de un producto de matrices cuadradas es singular, <bookmark mark='s'/> el producto es singular.""",
                                    """Let us sum up. If one of the factors of a product of square matrices is singular, <bookmark mark='s'/> the product is singular.""")) as tracker:
            self.play(Write(cabecera), FadeIn(hip), FadeIn(VGroup(*t1[0:4])), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*t1[4:])), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si el producto de dos matrices cuadradas es la identidad, <bookmark mark='i'/> cada una es la inversa de la otra: <bookmark mark='u'/> basta comprobar un lado.""",
                                    """If the product of two square matrices is the identity, <bookmark mark='i'/> each one is the inverse of the other: <bookmark mark='u'/> checking one side is enough.""")) as tracker:
            self.play(FadeIn(t2[0][0:4]), run_time=0.7)
            self.wait_until_bookmark("i")
            self.play(FadeIn(t2[0][4:15]), run_time=0.7)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r2), run_time=0.5)
        entero(self, t2)
        self.play(Create(marco(VGroup(t2, r2), buff=0.2)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si una secuencia de transformaciones elementales convierte una matriz en la identidad, <bookmark mark='t'/> la misma secuencia convierte la identidad en su inversa.""",
                                    """And if a sequence of elementary operations turns a matrix into the identity, <bookmark mark='t'/> the same sequence turns the identity into its inverse.""")) as tracker:
            self.play(FadeIn(t3[0][0:10]), run_time=0.7)
            self.wait_until_bookmark("t")
            self.play(FadeIn(t3[0][10:23]), run_time=0.7)
        entero(self, t3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo usaremos este resultado para calcular la inversa de una matriz, transformando a la vez la matriz y la identidad.""",
                                    """In the next video we will use this result to calculate the inverse of a matrix, transforming the matrix and the identity at the same time.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
