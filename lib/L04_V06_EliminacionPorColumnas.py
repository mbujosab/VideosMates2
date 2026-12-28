from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Eliminación por columnas", "Column elimination")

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

COLOR_MA = COLOR_B                      # la matriz A, naranja (colores de la tanda de las lecciones 3 a 5)
COLOR_PIVOTE = ManimColor("#57E05A")    # los pivotes: verde vivo
COLOR_NO = RED_C                        # componentes no nulas a la derecha de un pivote (contraejemplo)


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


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


def aplica(cols, pasos):
    """Aplica a las columnas una lista de transformaciones de Tipo I, (l, i, j): suma l veces la columna i a la j."""
    for l, i, j in pasos:
        cols = suma_columna(cols, l, i, j)
    return cols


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


# el ejemplo de matriz pre-escalonada del libro (Sección 4.2): pivotes 3, 1 y 7; la segunda columna es nula
K_COLS = [[0, 0, 0, 3, 6], [0, 0, 0, 0, 0], [0, 0, 0, 0, 1], [0, 7, 6, 0, 0]]
assert pivotes(K_COLS) == [(3, 0), (4, 2), (1, 3)] and es_preescalonada(K_COLS)

# el ejemplo del método de eliminación del libro (Sección 4.2.1): tres transformaciones de Tipo I en dos pasos
A_COLS = [[0, 2, 2], [1, -2, -8], [1, 2, -4]]
PASO_1 = [(1, 1, 2), (-1, 1, 3)]      # con el pivote de la primera columna: suma la 1 a la 2 y resta la 1 de la 3
PASO_2 = [(-1, 2, 3)]                 # con el pivote de la segunda columna: resta la 2 de la 3
A1_COLS = aplica(A_COLS, PASO_1)
A2_COLS = aplica(A1_COLS, PASO_2)
assert A1_COLS == [[0, 2, 2], [1, 0, -6], [1, 0, -6]] and A2_COLS == [[0, 2, 2], [1, 0, -6], [0, 0, 0]]   # los del libro
assert not es_preescalonada(A_COLS) and not es_preescalonada(A1_COLS) and es_preescalonada(A2_COLS)
assert pivotes(A_COLS)[0] == (1, 0) and pivotes(A1_COLS)[:2] == [(1, 0), (0, 1)] and pivotes(A2_COLS) == [(1, 0), (0, 1)]
# cada número es el de la demostración: menos la componente que se anula, dividida por el pivote
assert all(l*A_COLS[0][1] == -A_COLS[j-1][1] for l, i, j in PASO_1) and PASO_2[0][0]*A1_COLS[1][0] == -A1_COLS[2][0]

# la transformación del paso de inducción (Teorema 4.2.1), con la fracción grande
T_IND = r"\OEsu{-\dfrac{\eleMM{A}{r}{j}}{\eleMM{A}{r}{q}}}{q}{j}"


def tau_induccion(font_size=60):
    """16 glifos: tau 0, [ 1, ( 2, - 3, a 4, r 5, j 6, raya 7, a 8, r 9, q 10, ) 11, q 12, + 13, j 14, ] 15. Todo
    celeste, la fracción amarilla (es el número de la transformación) y su denominador, el pivote, verde."""
    m = MathTex(T_IND, tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 16, (m.tex_string, len(m[0]))
    m[0].set_color(COLOR_TAU)
    m[0][3:8].set_color(COLOR_ESCALAR)
    m[0][8:11].set_color(COLOR_PIVOTE)
    m.fraccion, m.pivote = VGroup(*m[0][3:11]), VGroup(*m[0][8:11])
    return m


def esquema_eliminacion(y, escala=0.7, font_size=52, x=0, buff=0.3):
    """El ejemplo del libro entero: la matriz, la flecha del primer paso (dos transformaciones, con los detalles
    apilados), la matriz que resulta, la flecha del segundo paso y la matriz pre-escalonada. Los pivotes de la segunda
    y la tercera matriz, ya en verde; los de la primera se pintan cuando la voz los nombra (o con pinta_pivotes)."""
    M0, M1, M2 = [matriz(c, escala=escala) for c in (A_COLS, A1_COLS, A2_COLS)]
    comp(M1, 1, 0).set_color(COLOR_PIVOTE)
    pinta_pivotes(M2, A2_COLS)
    f1 = flecha_apilada([det_su(*PASO_1[0]), det_su(*PASO_1[1], nl=2)], font_size=font_size)
    f1.bloques[1][2:4].set_color(COLOR_ESCALAR)   # el número -1 son dos glifos
    f2 = flecha_su(*PASO_2[0], font_size=font_size, nl=2)
    esquema([M0, f1, M1, f2, M2], y, buff=buff, x=x)
    return M0, f1, M1, f2, M2

class L04_V06_EliminacionPorColumnas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        usos = VGroup(rotulo("matriz inversa", "inverse matrix", 44, WHITE),
                      rotulo("sistemas de ecuaciones lineales", "systems of linear equations", 44, WHITE),
                      rotulo("determinantes", "determinants", 44, WHITE)).arrange(DOWN, buff=0.6).move_to([0, -0.7, 0])
        elim = rotulo("Con la eliminación:", "With elimination:", 44, COLOR_ESCALAR).move_to([0, 1.3, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos el método de eliminación, que simplifica una matriz con transformaciones elementales de sus columnas. Definiremos el pivote de una columna y las matrices pre-escalonadas, y demostraremos que toda matriz se puede pre-escalonar.""",
                                    """In this video we will see the elimination method, which simplifies a matrix with elementary operations on its columns. We will define the pivot of a column and pre-echelon matrices, and we will prove that every matrix can be reduced to pre-echelon form.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con la eliminación resolveremos casi todos los problemas del curso: <bookmark mark='a'/> decidir si una matriz tiene inversa y calcularla, <bookmark mark='b'/> resolver sistemas de ecuaciones lineales <bookmark mark='c'/> y calcular determinantes.""",
                                    """With elimination we will solve almost every problem in the course: <bookmark mark='a'/> deciding whether a matrix has an inverse and finding it, <bookmark mark='b'/> solving systems of linear equations, <bookmark mark='c'/> and calculating determinants.""")) as tracker:
            self.play(FadeIn(elim), run_time=0.6)
            for marca, u in zip("abc", usos):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(u, shift=0.2*UP), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El pivote de una columna", "The pivot of a column"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        K = matriz(K_COLS, escala=0.75).move_to([-3.2, -0.4, 0])
        piv = pivotes(K_COLS)   # (3, 0), (4, 2), (1, 3)
        d_piv = rotulo2([r"\textbf{Pivote} de una columna no nula:", "su primera componente no nula"],
                        [r"\textbf{Pivot} of a nonzero column:", "its first nonzero component"], 36, WHITE).move_to([3.3, 1.55, 0])
        d_piv[0].set_color(COLOR_PIVOTE)
        d_nula = rotulo("Una columna nula no tiene pivote", "A zero column has no pivot", 36).move_to([3.3, -0.1, 0])
        d_pos = rotulo2([r"\textbf{Posición de pivote}:", "índice de la fila del pivote"],
                        [r"\textbf{Pivot position}:", "index of the pivot's row"], 36, WHITE).move_to([3.3, -1.75, 0])
        d_pos[0].set_color(COLOR_PIVOTE)
        num = [tx(str(i + 1), COLOR_PIVOTE, 40).next_to(K.get_brackets()[0], LEFT, buff=0.3).set_y(K.get_rows()[i].get_y())
               for i, j in piv]
        
        with self.voiceover(text=tr("""Tomemos esta matriz. <bookmark mark='c'/> Su primera columna empieza con tres ceros, <bookmark mark='p'/> y su primera componente no nula es este tres.""",
                                    """Take this matrix. <bookmark mark='c'/> Its first column starts with three zeros, <bookmark mark='p'/> and its first nonzero component is this three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(K), run_time=1.0)
            self.wait_until_bookmark("c")
            fc = franja_columna(K, 0)
            self.play(FadeIn(fc), run_time=0.4)
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(K, *piv[0]))
        self.wait(0.5)
        
        with self.voiceover(text=tr("""A la primera componente no nula de una columna <bookmark mark='r'/> la llamamos pivote de esa columna.""",
                                    """The first nonzero component of a column <bookmark mark='r'/> is called the pivot of that column.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_piv), run_time=0.6)
        self.play(FadeOut(fc), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El pivote de la tercera columna <bookmark mark='a'/> es este uno, <bookmark mark='b'/> y el de la cuarta es este siete.""",
                                    """The pivot of the third column <bookmark mark='a'/> is the one at the bottom, <bookmark mark='b'/> and the pivot of the fourth column is this seven.""")) as tracker:
            self.wait_until_bookmark("a")
            fc = franja_columna(K, 2)
            self.play(FadeIn(fc), run_time=0.3)
            nombra_pivote(self, comp(K, *piv[1]))
            self.wait_until_bookmark("b")
            fd = franja_columna(K, 3)
            self.play(FadeOut(fc), FadeIn(fd), run_time=0.3)
            nombra_pivote(self, comp(K, *piv[2]))
        self.play(FadeOut(fd), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La segunda columna <bookmark mark='n'/> es nula: todas sus componentes son cero. <bookmark mark='s'/> Una columna nula no tiene pivote.""",
                                    """The second column <bookmark mark='n'/> is a zero column: all its components are zero. <bookmark mark='s'/> A zero column has no pivot.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_columna(K, 1, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(d_nula), run_time=0.6)
        self.play(FadeOut(fn), run_time=0.3)
        self.wait(0.8)
        
        # la posición de pivote: la fila en la que está
        with self.voiceover(text=tr("""Llamamos posición de pivote <bookmark mark='r'/> al índice de la fila en la que está el pivote. <bookmark mark='a'/> El pivote de la primera columna está en la cuarta fila. <bookmark mark='b'/> El de la tercera columna está en la quinta, <bookmark mark='c'/> y el de la cuarta columna en la segunda.""",
                                    """The pivot position <bookmark mark='r'/> is the index of the row where the pivot is. <bookmark mark='a'/> The pivot of the first column is in the fourth row. <bookmark mark='b'/> The pivot of the third column is in the fifth, <bookmark mark='c'/> and the pivot of the fourth column is in the second.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_pos), run_time=0.6)
            ff = None
            for marca, (i, j), n in zip("abc", piv, num):
                self.wait_until_bookmark(marca)
                nueva = franja_fila(K, i, COLOR_PIVOTE)
                self.play(*([FadeOut(ff)] if ff is not None else []), FadeIn(nueva), FadeIn(n), run_time=0.4)
                ff = nueva
            self.wait(max(0.3, tracker.get_remaining_duration()))
        self.play(FadeOut(ff), run_time=0.3)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices pre-escalonadas", "Pre-echelon matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        K = pinta_pivotes(matriz(K_COLS, escala=0.75), K_COLS).move_to([-3.2, -0.4, 0])
        piv = pivotes(K_COLS)
        fr = [franja_derecha(K, i, j) for i, j in piv if j < len(K_COLS) - 1]
        ceros = [comp(K, i, k) for i, j in piv for k in range(j + 1, len(K_COLS))]
        d_pre = rotulo2([r"Matriz \textbf{pre-escalonada}:", "las componentes a la derecha", "de cada pivote son nulas"],
                        [r"\textbf{Pre-echelon} matrix:", "the components to the right", "of each pivot are zero"], 36, WHITE).move_to([3.3, 1.75, 0])
        d_pre[0].set_color(COLOR_ESCALAR)
        A = matriz(A_COLS, escala=0.75).move_to([3.3, -0.85, 0])
        fno = franja_derecha(A, 1, 0, COLOR_NO)
        d_no = rotulo("no es pre-escalonada", "not pre-echelon", 36, COLOR_NO).next_to(A, DOWN, buff=0.35)
        d_fila = rotulo2(["En una matriz pre-escalonada,", "cada pivote está en una fila distinta"],
                         ["In a pre-echelon matrix,", "each pivot is in a different row"], 36).move_to([3.3, -1.0, 0])
        
        with self.voiceover(text=tr("""Observe ahora las componentes que hay <bookmark mark='d'/> a la derecha de cada pivote, en su misma fila. <bookmark mark='z'/> En esta matriz todas son ceros.""",
                                    """Now look at the components <bookmark mark='d'/> to the right of each pivot, in its own row. <bookmark mark='z'/> In this matrix they are all zeros.""")) as tracker:
            self.play(Write(cabecera), FadeIn(K), run_time=1.0)
            self.wait_until_bookmark("d")
            for f in fr:
                self.play(FadeIn(f), run_time=0.4)
            self.wait_until_bookmark("z")
            antes = senala(self, ceros)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Decimos que una matriz es pre-escalonada <bookmark mark='r'/> si las componentes a la derecha de cada pivote son nulas.""",
                                    """We say that a matrix is pre-echelon <bookmark mark='r'/> if the components to the right of each pivot are zero.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_pre), run_time=0.6)
        self.wait(1.0)
        
        # un contraejemplo: la matriz que se pre-escalonará en la escena siguiente
        with self.voiceover(text=tr("""Esta otra matriz <bookmark mark='m'/> no es pre-escalonada. <bookmark mark='p'/> El pivote de su primera columna es este dos, <bookmark mark='x'/> y a su derecha hay dos componentes que no son cero.""",
                                    """This other matrix <bookmark mark='m'/> is not pre-echelon. <bookmark mark='p'/> The pivot of its first column is this two, <bookmark mark='x'/> and to its right there are two components that are not zero.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(A), run_time=0.6)
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(A, 1, 0))
            self.wait_until_bookmark("x")
            malas = [comp(A, 1, 1), comp(A, 1, 2)]
            self.play(FadeIn(fno), FadeIn(d_no), run_time=0.4)
            antes = destaca(self, malas, factor=1.35)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, malas, antes)
        self.wait(0.8)
        
        # cada pivote, en una fila distinta
        self.play(FadeOut(A), FadeOut(fno), FadeOut(d_no), *[FadeOut(f) for f in fr], run_time=0.5)
        with self.voiceover(text=tr("""En una matriz pre-escalonada <bookmark mark='f'/> cada pivote está en una fila distinta. Si dos pivotes estuvieran en la misma fila, el segundo sería una componente no nula a la derecha del primero.""",
                                    """In a pre-echelon matrix <bookmark mark='f'/> each pivot is in a different row. If two pivots were in the same row, the second would be a nonzero component to the right of the first.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(d_fila), run_time=0.5)
            ff = [franja_fila(K, i, COLOR_PIVOTE) for i, j in piv]
            for f in ff:
                self.play(FadeIn(f), run_time=0.4)
            self.wait(max(0.5, tracker.get_remaining_duration()))
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El método de eliminación", "The elimination method"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, f1, A1, f2, A2 = esquema_eliminacion(0.75, escala=0.8)
        d_pre = rotulo("pre-escalonada", "pre-echelon", 38, COLOR_ESCALAR).next_to(A2, DOWN, buff=0.4)
        
        with self.voiceover(text=tr("""El método de eliminación consiste en pre-escalonar una matriz con transformaciones elementales. <bookmark mark='a'/> Vamos a aplicarlo a esta matriz, <bookmark mark='r'/> recorriendo sus columnas de izquierda a derecha.""",
                                    """The elimination method consists in reducing a matrix to pre-echelon form with elementary operations. <bookmark mark='a'/> Let us apply it to this matrix, <bookmark mark='r'/> going through its columns from left to right.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), run_time=0.6)
            self.wait_until_bookmark("r")
            for j in range(3):
                f = franja_columna(A, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.25)
                self.play(FadeOut(f), run_time=0.25)
        self.wait(0.6)
        
        # primer paso: el pivote de la primera columna
        with self.voiceover(text=tr("""El pivote de la primera columna <bookmark mark='p'/> es este dos. <bookmark mark='d'/> A su derecha hay un menos dos y un dos, y queremos anularlos.""",
                                    """The pivot of the first column <bookmark mark='p'/> is this two. <bookmark mark='d'/> To its right there are a minus two and a two, and we want to turn them into zeros.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(A, 1, 0))
            self.wait_until_bookmark("d")
            fa = franja_derecha(A, 1, 0, COLOR_ESCALAR)
            self.play(FadeIn(fa), run_time=0.4)
            quedan = [comp(A, 1, 1), comp(A, 1, 2)]; antes = destaca(self, quedan, factor=1.35)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, quedan, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para anular el menos dos, <bookmark mark='s'/> sumamos la primera columna a la segunda.""",
                                    """To eliminate the minus two, <bookmark mark='s'/> we add the first column to the second.""")) as tracker:
            self.wait_until_bookmark("s")
            fi, fj = franja_columna(A, 0, COLOR_ESCALAR), franja_columna(A, 1, COLOR_TAU)
            self.play(FadeOut(fa), FadeIn(fi), FadeIn(fj), FadeIn(f1.asta), FadeIn(f1.tau), FadeIn(f1.bloques[0]), run_time=0.6)
            self.play(FadeIn(A1.get_brackets()), TransformFromCopy(A.get_columns()[0], A1.get_columns()[0]),
                      FadeIn(A1.get_columns()[1]), run_time=0.9)
        self.play(FadeOut(fj), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Y para anular el dos, <bookmark mark='s'/> restamos la primera columna de la tercera.""",
                                    """And to eliminate the two, <bookmark mark='s'/> we subtract the first column from the third.""")) as tracker:
            self.wait_until_bookmark("s")
            fj = franja_columna(A, 2, COLOR_TAU)
            self.play(FadeIn(fj), FadeIn(f1.bloques[1]), run_time=0.5)
            self.play(FadeIn(A1.get_columns()[2]), run_time=0.8)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con estas dos transformaciones de Tipo uno, <bookmark mark='z'/> a la derecha del primer pivote solo quedan ceros.""",
                                    """With these two Type one operations, <bookmark mark='z'/> only zeros remain to the right of the first pivot.""")) as tracker:
            antes = destaca(self, f1.bloques, factor=1.2)
            self.wait_until_bookmark("z")
            suelta(self, f1.bloques, antes)
            fv = franja_derecha(A1, 1, 0)
            self.play(FadeIn(fv), run_time=0.4)
            ceros = [comp(A1, 1, 1), comp(A1, 1, 2)]; antes = senala(self, ceros)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.play(FadeOut(fv), run_time=0.3)
        self.wait(0.8)
        
        # segundo paso: el pivote de la segunda columna
        with self.voiceover(text=tr("""Pasamos a la segunda columna. <bookmark mark='p'/> Su pivote es este uno, <bookmark mark='d'/> y a su derecha hay otro uno.""",
                                    """We move on to the second column. <bookmark mark='p'/> Its pivot is the number one at the top, <bookmark mark='d'/> and to its right there is another number one.""")) as tracker:
            fc = franja_columna(A1, 1, GRAY_B)
            self.play(FadeIn(fc), run_time=0.4)
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(A1, 0, 1))
            self.wait_until_bookmark("d")
            fa = franja_derecha(A1, 0, 1, COLOR_ESCALAR)
            self.play(FadeOut(fc), FadeIn(fa), run_time=0.4)
            otro = [comp(A1, 0, 2)]; antes = destaca(self, otro, factor=1.35)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, otro, antes)
        self.wait(0.4)
        
        self.pausa_para_pensar(invitacion=tr("Anule ese 1 con una transformación elemental.",
                                             "Eliminate that 1 with an elementary operation."),
                               invitacion_voz=tr("Pause el vídeo e intente anular ese uno con una transformación elemental de las columnas.",
                                                 "Pause the video and try to eliminate that number one with an elementary operation on the columns."))
        
        with self.voiceover(text=tr("""Para anularlo basta <bookmark mark='s'/> restar la segunda columna de la tercera.""",
                                    """To eliminate it, we just <bookmark mark='s'/> subtract the second column from the third.""")) as tracker:
            self.wait_until_bookmark("s")
            fi, fj = franja_columna(A1, 1, COLOR_ESCALAR), franja_columna(A1, 2, COLOR_TAU)
            self.play(FadeOut(fa), FadeIn(fi), FadeIn(fj), FadeIn(f2), run_time=0.6)
            self.play(FadeIn(A2.get_brackets()), FadeIn(A2.get_columns()[2]),
                      *[TransformFromCopy(A1.get_columns()[c], A2.get_columns()[c]) for c in (0, 1)], run_time=0.9)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Observe ahora que los ceros del primer paso <bookmark mark='z'/> siguen en su sitio. En esa fila las dos columnas tenían un cero, y al restarlas vuelve a salir cero.""",
                                    """Notice that the zeros from the first step <bookmark mark='z'/> are still in place. In that row both columns had a zero, and subtracting them gives zero again.""")) as tracker:
            self.wait_until_bookmark("z")
            fv1 = franja_derecha(A2, 1, 0)
            self.play(FadeIn(fv1), run_time=0.4)
            ceros = [comp(A2, 1, 1), comp(A2, 1, 2)]; antes = senala(self, ceros)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La tercera columna <bookmark mark='n'/> ha quedado nula, así que no tiene pivote. <bookmark mark='f'/> A la derecha de cada pivote solo hay ceros, <bookmark mark='r'/> así que esta matriz es pre-escalonada.""",
                                    """The third column <bookmark mark='n'/> has become a zero column, so it has no pivot. <bookmark mark='f'/> To the right of each pivot there are only zeros, <bookmark mark='r'/> so this matrix is pre-echelon.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_columna(A2, 2, GRAY_B)
            self.play(FadeOut(fv1), FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("f")
            fv = [franja_derecha(A2, i, j) for i, j in pivotes(A2_COLS)]
            self.play(FadeOut(fn), *[FadeIn(f) for f in fv], run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_pre), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Toda matriz se puede pre-escalonar", "Every matrix has a pre-echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L1 = Tex(tr("Para toda matriz ", "For every matrix "), r"$\Mat{A}$", tr(" existe una secuencia ", " there is a sequence "),
                 r"$\OEg[1]\cdots\OEg[k]$", tex_template=myTemplate, font_size=42)
        L2 = Tex(tr("tal que ", "such that "), r"$\SITEC{1}{k}{\Mat{A}}$", tr(" es pre-escalonada", " is pre-echelon"),
                 tex_template=myTemplate, font_size=42)
        assert len(L1[1]) == 1 and len(L1[3]) == 7 and len(L2[1]) == 8
        L1[1].set_color(COLOR_MA); L1[3].set_color(COLOR_TAU); L2[1][0].set_color(COLOR_MA); L2[1][1:].set_color(COLOR_TAU)
        teorema = VGroup(L1, L2).arrange(DOWN, buff=0.3).move_to([0, 1.75, 0])
        caja = marco(teorema, buff=0.25)
        d_ind = rotulo("Demostración por inducción", "Proof by induction", 38, COLOR_ESCALAR).move_to([0, 0.15, 0])
        d_base = rotulo(r"\textbf{Base de inducción}: el resultado es cierto para $1$",
                        r"\textbf{Base case}: the result is true for $1$", 36, WHITE).move_to([0, -0.65, 0])
        d_paso = rotulo(r"\textbf{Paso de inducción}: si es cierto para $n-1$, también lo es para $n$",
                        r"\textbf{Induction step}: if it is true for $n-1$, it is also true for $n$", 36, WHITE).move_to([0, -1.4, 0])
        cad = colorea(tx(r"1\;\Rightarrow\;2\;\Rightarrow\;3\;\Rightarrow\;\cdots", font_size=60), {}, 9).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Lo que hemos hecho en el ejemplo se puede hacer con cualquier matriz. <bookmark mark='t'/> Para toda matriz existe una secuencia de transformaciones elementales que la pre-escalona.""",
                                    """What we did in the example can be done with any matrix. <bookmark mark='t'/> For every matrix there is a sequence of elementary operations that reduces it to pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(teorema), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Casi todo el resto del curso descansa sobre este teorema.""",
                                    """Almost all the rest of the course rests on this theorem.""")) as tracker:
            self.play(Create(caja), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Lo demostraremos por inducción. <bookmark mark='b'/> Primero se demuestra el resultado para el número uno: es la base de inducción. <bookmark mark='p'/> Después se demuestra que, si es cierto para un número, también lo es para el siguiente: es el paso de inducción.""",
                                    """We will prove it by induction. <bookmark mark='b'/> First we prove the result for the number one: that is the base case. <bookmark mark='p'/> Then we prove that, if it is true for a number, it is also true for the next one: that is the induction step.""")) as tracker:
            self.play(FadeIn(d_ind), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(d_base), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(d_paso), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las dos partes, el resultado es cierto para cualquier número. <bookmark mark='a'/> Como es cierto para uno, <bookmark mark='b'/> el paso dice que lo es para dos. <bookmark mark='c'/> Como lo es para dos, lo es para tres. <bookmark mark='d'/> Y del mismo modo se llega a cualquier número.""",
                                    """With both parts, the result is true for any number. <bookmark mark='a'/> Since it is true for one, <bookmark mark='b'/> the step says it is true for two. <bookmark mark='c'/> Since it is true for two, it is true for three. <bookmark mark='d'/> And in the same way we reach any number.""")) as tracker:
            for marca, glifos in zip("abcd", (cad[0][0:1], cad[0][1:3], cad[0][3:5], cad[0][5:9])):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(glifos), run_time=0.5)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Demostración por inducción", "Proof by induction"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        NF, NC, Q, R, ESC = 4, 5, 2, 1, 0.85     # filas, columnas, columna nueva del paso (desde 0) y fila de su pivote
        S = esq_matriz([[r"\ast"]*NC for _ in range(NF)], ESC).move_to([-3.3, -0.55, 0])
        cel = {(i, j): S.get_rows()[i][j].set_color(GRAY_B) for i in range(NF) for j in range(NC)}
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        paso = xs[1] - xs[0]
        
        def cambia(i, j, t, color=WHITE):
            """La componente (i, j) del esquema pasa a ser t: animaciones."""
            vieja = cel[(i, j)]
            cel[(i, j)] = MathTex(t, tex_template=myTemplate).scale(ESC).set_color(color).move_to([xs[j], ys[i], 0])
            return [FadeOut(vieja), FadeIn(cel[(i, j)])]
        
        def llave(j0, es, en):
            """Llave bajo las columnas j0 en adelante, con su rótulo."""
            yb = S.get_bottom()[1]
            b = Brace(Line([xs[j0] - paso/2 + 0.08, yb, 0], [xs[-1] + paso/2 - 0.08, yb, 0]), DOWN, buff=0.12)
            return VGroup(b, Tex(tr(es, en), tex_template=myTemplate, font_size=32).next_to(b, DOWN, buff=0.12))
        
        def atenua(j0):
            """Las columnas anteriores a la j0, atenuadas; las demás, enteras."""
            return [cel[(i, j)].animate.set_opacity(0.3 if j < j0 else 1) for i in range(NF) for j in range(NC)]
        
        llN = llave(Q, r"las $n$ últimas columnas", r"the last $n$ columns")
        llT = llave(0, "todas las columnas", "all the columns")
        ll1 = llave(NC - 1, r"$n=1$", r"$n=1$")
        llN1 = llave(Q + 1, r"las $n-1$ últimas", r"the last $n-1$")
        enun = rotulo2(["Existe una secuencia de transformaciones elementales que opera solo",
                        r"con las $n$ últimas columnas de la matriz y las pre-escalona"],
                       ["There is a sequence of elementary operations that works only",
                        r"on the last $n$ columns of the matrix and reduces them to pre-echelon form"], 32, WHITE).move_to([0, 2.45, 0])
        nomA = tx(r"\Mat{A}", COLOR_MA, 52).next_to(S, LEFT, buff=0.75)
        XD = 3.4   # centro de la mitad derecha
        e_base = rotulo("Base de inducción", "Base case", 40, COLOR_ESCALAR).move_to([XD, 1.15, 0])
        e_paso = rotulo("Paso de inducción", "Induction step", 40, COLOR_ESCALAR).move_to([XD, 1.15, 0])
        e_hip = rotulo("Hipótesis de inducción", "Induction hypothesis", 40, COLOR_TAU).move_to([XD, 1.15, 0])
        t_base = rotulo2(["multiplicar la última columna por 1", "no cambia la matriz"],
                         ["multiplying the last column by 1", "does not change the matrix"], 34).move_to([XD, -0.2, 0])
        T = tau_induccion(60).move_to([XD, -0.45, 0])
        t_todo = rotulo(r"para todo $j>q$", r"for every $j>q$", 36).next_to(T, DOWN, buff=0.3)
        t_cero = tx(r"0+\lambda\,0=0", WHITE, 48).move_to([XD, -2.9, 0])
        assert len(t_cero[0]) == 6
        t_cero[0][2].set_color(COLOR_ESCALAR)
        qlab = tx("q", WHITE, 38).move_to([xs[Q], S.get_top()[1] + 0.3, 0])
        rlab = tx("r", WHITE, 38).move_to([S.get_left()[0] - 0.3, ys[R], 0])
        
        # el enunciado que se demuestra por inducción: sobre las n últimas columnas
        with self.voiceover(text=tr("""Vamos a demostrar algo más preciso sobre las últimas columnas de una matriz, <bookmark mark='m'/> sean cuantas sean. <bookmark mark='e'/> Existe una secuencia de transformaciones elementales que opera solo con esas columnas y las pre-escalona.""",
                                    """We will prove something more precise about the last columns of a matrix, <bookmark mark='m'/> however many they are. <bookmark mark='e'/> There is a sequence of elementary operations that works only on those columns and reduces them to pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S.get_brackets()), *[FadeIn(c) for c in cel.values()], FadeIn(nomA), run_time=1.0)
            self.wait_until_bookmark("m")
            self.play(FadeIn(llN), *atenua(Q), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(enun), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cuando esas columnas son todas las de la matriz, <bookmark mark='t'/> la matriz queda pre-escalonada, que es lo que dice el teorema.""",
                                    """When those columns are all the columns of the matrix, <bookmark mark='t'/> the matrix becomes pre-echelon, which is what the theorem says.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeOut(llN), FadeIn(llT), *atenua(0), run_time=0.7)
        self.wait(1.0)
        
        # base de inducción: una sola columna, la última
        with self.voiceover(text=tr("""Empezamos por la base de la inducción: <bookmark mark='u'/> una sola columna, la última. A su derecha no hay ninguna componente, así que no hay nada que eliminar.""",
                                    """We start with the base case: <bookmark mark='u'/> a single column, the last one. There are no components to its right, so there is nothing to eliminate.""")) as tracker:
            self.play(FadeIn(e_base), run_time=0.5)
            self.wait_until_bookmark("u")
            fu = Rectangle(width=paso*0.8, height=S.get_brackets()[0].height, stroke_width=0, fill_color=COLOR_ESCALAR,
                           fill_opacity=0.25).move_to([xs[-1], S.get_y(), 0])
            self.play(FadeOut(llT), FadeIn(ll1), FadeIn(fu), *atenua(NC - 1), run_time=0.7)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Basta una transformación que no cambie la matriz, como <bookmark mark='m'/> multiplicar la última columna por uno.""",
                                    """All we need is an operation that does not change the matrix, such as <bookmark mark='m'/> multiplying the last column by one.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(t_base), run_time=0.6)
        self.wait(1.0)
        
        # paso de inducción: de n-1 columnas a n
        self.play(FadeOut(e_base), FadeOut(t_base), FadeOut(fu), FadeOut(ll1), run_time=0.5)
        with self.voiceover(text=tr("""Veamos ahora el paso de inducción. <bookmark mark='h'/> Suponemos que el resultado es cierto para estas columnas de la derecha, <bookmark mark='n'/> y añadimos una columna más por su izquierda.""",
                                    """Now for the induction step. <bookmark mark='h'/> We assume the result is true for these columns on the right, <bookmark mark='n'/> and we add one more column on their left.""")) as tracker:
            self.play(FadeIn(e_paso), run_time=0.5)
            self.wait_until_bookmark("h")
            self.play(FadeIn(llN1), *atenua(Q + 1), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeOut(llN1), FadeIn(llN), FadeIn(qlab), *atenua(Q), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si la columna nueva es nula, <bookmark mark='z'/> no hacemos nada.""",
                                    """If the new column is a zero column, <bookmark mark='z'/> we do nothing.""")) as tracker:
            nula = [MathTex("0", tex_template=myTemplate).scale(ESC).move_to([xs[Q], ys[i], 0]) for i in range(NF)]
            self.play(*[FadeOut(cel[(i, Q)]) for i in range(NF)], *[FadeIn(z) for z in nula], run_time=0.5)
            self.wait_until_bookmark("z")
            self.wait(max(0.6, tracker.get_remaining_duration()))
        self.play(*[FadeIn(cel[(i, Q)]) for i in range(NF)], *[FadeOut(z) for z in nula], run_time=0.5)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Si no es nula, <bookmark mark='p'/> tiene un pivote. <bookmark mark='d'/> A cada columna de su derecha le restamos la columna del pivote, <bookmark mark='c'/> multiplicada por el cociente entre la componente que queremos eliminar y el pivote.""",
                                    """If it is not, <bookmark mark='p'/> it has a pivot. <bookmark mark='d'/> From each column to its right we subtract the pivot's column, <bookmark mark='c'/> multiplied by the quotient of the component we want to eliminate and the pivot.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(*[a for i in range(R) for a in cambia(i, Q, "0")], *cambia(R, Q, r"\blacksquare", COLOR_PIVOTE), FadeIn(rlab), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(T), FadeIn(t_todo), run_time=0.7)
            self.wait_until_bookmark("c")
            antes = destaca(self, [T.fraccion], factor=1.2)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, [T.fraccion], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con esas transformaciones de Tipo uno, <bookmark mark='z'/> a la derecha del pivote solo quedan ceros. Y solo han cambiado las columnas de la derecha.""",
                                    """With these Type one operations, <bookmark mark='z'/> only zeros remain to the right of the pivot. And only the columns on the right have changed.""")) as tracker:
            self.wait_until_bookmark("z")
            fv = franja_derecha(S, R, Q)
            self.play(*[a for j in range(Q + 1, NC) for a in cambia(R, j, "0")], FadeIn(fv), FadeOut(nomA), run_time=0.7)
        self.play(FadeOut(fv), run_time=0.3)
        self.wait(0.8)
        
        # la hipótesis de inducción, para las n-1 columnas que quedan a la derecha
        with self.voiceover(text=tr("""Ahora usamos la hipótesis de inducción. <bookmark mark='h'/> Las columnas que quedan a la derecha se pueden pre-escalonar <bookmark mark='o'/> operando solo con ellas.""",
                                    """Now we use the induction hypothesis. <bookmark mark='h'/> The remaining columns on the right can be reduced to pre-echelon form <bookmark mark='o'/> working only on them.""")) as tracker:
            self.play(FadeOut(e_paso), FadeIn(e_hip), FadeOut(T), FadeOut(t_todo), run_time=0.5)
            self.wait_until_bookmark("h")
            caja = Rectangle(width=2*paso - 0.1, height=S.get_brackets()[0].height + 0.1, color=COLOR_TAU,
                             stroke_width=3).move_to([(xs[Q + 1] + xs[-1])/2, S.get_y(), 0])
            self.play(Create(caja), run_time=0.6)
            self.wait_until_bookmark("o")
            # las dos últimas columnas, pre-escalonadas: (pivote, 0, *, *) y (0, 0, pivote, *)
            self.play(*cambia(0, Q + 1, r"\blacksquare", COLOR_PIVOTE), *cambia(0, Q + 2, "0"),
                      *cambia(2, Q + 2, r"\blacksquare", COLOR_PIVOTE), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esas transformaciones no tocan la columna del pivote. <bookmark mark='c'/> Y los ceros de su derecha siguen siendo ceros. Sumar a un cero un múltiplo de otro cero da cero, y multiplicar un cero por un número, también.""",
                                    """Those operations do not touch the pivot's column. <bookmark mark='c'/> And the zeros to its right remain zeros. Adding a multiple of a zero to a zero gives zero, and so does multiplying a zero by a number.""")) as tracker:
            fq = Rectangle(width=paso*0.8, height=S.get_brackets()[0].height, stroke_width=0, fill_color=GRAY_B,
                           fill_opacity=0.25).move_to([xs[Q], S.get_y(), 0])
            self.play(FadeIn(fq), run_time=0.4)
            self.wait_until_bookmark("c")
            fv = franja_derecha(S, R, Q)
            self.play(FadeOut(fq), FadeIn(fv), FadeIn(t_cero), run_time=0.5)
            ceros = [cel[(R, j)] for j in range(Q + 1, NC)]; antes = senala(self, ceros)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='f'/> hemos pre-escalonado una columna más, operando solo con esas columnas. Con esto el teorema queda demostrado.""",
                                    """So <bookmark mark='f'/> we have reduced one more column to pre-echelon form, working only on those columns. This proves the theorem.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeOut(caja), FadeOut(e_hip), FadeOut(t_cero), llN.animate.set_color(COLOR_ESCALAR), run_time=0.6)
            self.play(Create(marco(enun, buff=0.15)), run_time=0.8)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, f1, A1, f2, A2 = esquema_eliminacion(1.75, escala=0.55, font_size=44)
        comp(A, 1, 0).set_color(COLOR_PIVOTE)
        r_piv = rotulo(r"\textbf{Pivote} de una columna no nula: su primera componente no nula",
                       r"\textbf{Pivot} of a nonzero column: its first nonzero component", 34, WHITE).move_to([0, 0.3, 0])
        r_pre = rotulo(r"\textbf{Pre-escalonada}: a la derecha de cada pivote solo hay ceros",
                       r"\textbf{Pre-echelon}: only zeros to the right of each pivot", 34, WHITE).move_to([0, -0.4, 0])
        r_met = rotulo(r"\textbf{Eliminación}: de izquierda a derecha, con transformaciones de Tipo I",
                       r"\textbf{Elimination}: from left to right, with Type I operations", 34, WHITE).move_to([0, -1.1, 0])
        r_teo = rotulo("Toda matriz se puede pre-escalonar", "Every matrix can be reduced to pre-echelon form", 40, COLOR_ESCALAR).move_to([0, -2.0, 0])
        r_for = rotulo("La matriz que resulta: una forma pre-escalonada de la matriz inicial",
                       "The resulting matrix: a pre-echelon form of the initial matrix", 34).move_to([0, -3.0, 0])
        piv = [comp(A, 1, 0), comp(A1, 1, 0), comp(A1, 0, 1), comp(A2, 1, 0), comp(A2, 0, 1)]
        comp(A1, 0, 1).set_color(COLOR_PIVOTE)
        
        with self.voiceover(text=tr("""Resumamos. El pivote de una columna no nula <bookmark mark='p'/> es su primera componente no nula.""",
                                    """Let us sum up. The pivot of a nonzero column <bookmark mark='p'/> is its first nonzero component.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, f1, A1, f2, A2)], run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(r_piv), run_time=0.5)
            antes = destaca(self, piv, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, piv, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Una matriz es pre-escalonada <bookmark mark='r'/> si las componentes a la derecha de cada pivote son nulas.""",
                                    """A matrix is pre-echelon <bookmark mark='r'/> if the components to the right of each pivot are zero.""")) as tracker:
            self.wait_until_bookmark("r")
            fv = [franja_derecha(A2, i, j) for i, j in pivotes(A2_COLS)]
            self.play(FadeIn(r_pre), *[FadeIn(f) for f in fv], run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El método de eliminación recorre las columnas <bookmark mark='e'/> de izquierda a derecha, y usa cada pivote para anular las componentes de su derecha. <bookmark mark='t'/> Le bastan transformaciones de Tipo uno, que suman a una columna un múltiplo de otra situada a su izquierda.""",
                                    """The elimination method goes through the columns <bookmark mark='e'/> from left to right, and uses each pivot to eliminate the components to its right. <bookmark mark='t'/> Type one operations are enough: they add to a column a multiple of another column on its left.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(r_met), *[FadeOut(f) for f in fv], run_time=0.6)
            self.wait_until_bookmark("t")
            ops = [*f1.bloques, f2.op]; antes = destaca(self, ops, factor=1.25)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, ops, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Toda matriz se puede pre-escalonar de este modo. <bookmark mark='f'/> A la matriz que resulta la llamamos una forma pre-escalonada de la matriz inicial.""",
                                    """Every matrix can be reduced to pre-echelon form in this way. <bookmark mark='f'/> The matrix we get is called a pre-echelon form of the initial matrix.""")) as tracker:
            self.play(FadeIn(r_teo), run_time=0.5)
            self.play(Create(marco(r_teo, buff=0.18)), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(Create(marco(A2, COLOR_PIVOTE, buff=0.1)), FadeIn(r_for), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las matrices escalonadas y el método de eliminación gaussiana.""",
                                    """In the next video we will see echelon matrices and the method of Gaussian elimination.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L04_V06_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L04_V06_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        usos = VGroup(rotulo("matriz inversa", "inverse matrix", 44, WHITE),
                      rotulo("sistemas de ecuaciones lineales", "systems of linear equations", 44, WHITE),
                      rotulo("determinantes", "determinants", 44, WHITE)).arrange(DOWN, buff=0.6).move_to([0, -0.7, 0])
        elim = rotulo("Con la eliminación:", "With elimination:", 44, COLOR_ESCALAR).move_to([0, 1.3, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos el método de eliminación, que simplifica una matriz con transformaciones elementales de sus columnas. Definiremos el pivote de una columna y las matrices pre-escalonadas, y demostraremos que toda matriz se puede pre-escalonar.""",
                                    """In this video we will see the elimination method, which simplifies a matrix with elementary operations on its columns. We will define the pivot of a column and pre-echelon matrices, and we will prove that every matrix can be reduced to pre-echelon form.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con la eliminación resolveremos casi todos los problemas del curso: <bookmark mark='a'/> decidir si una matriz tiene inversa y calcularla, <bookmark mark='b'/> resolver sistemas de ecuaciones lineales <bookmark mark='c'/> y calcular determinantes.""",
                                    """With elimination we will solve almost every problem in the course: <bookmark mark='a'/> deciding whether a matrix has an inverse and finding it, <bookmark mark='b'/> solving systems of linear equations, <bookmark mark='c'/> and calculating determinants.""")) as tracker:
            self.play(FadeIn(elim), run_time=0.6)
            for marca, u in zip("abc", usos):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(u, shift=0.2*UP), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V06_E02_Pivote(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El pivote de una columna", "The pivot of a column"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        K = matriz(K_COLS, escala=0.75).move_to([-3.2, -0.4, 0])
        piv = pivotes(K_COLS)   # (3, 0), (4, 2), (1, 3)
        d_piv = rotulo2([r"\textbf{Pivote} de una columna no nula:", "su primera componente no nula"],
                        [r"\textbf{Pivot} of a nonzero column:", "its first nonzero component"], 36, WHITE).move_to([3.3, 1.55, 0])
        d_piv[0].set_color(COLOR_PIVOTE)
        d_nula = rotulo("Una columna nula no tiene pivote", "A zero column has no pivot", 36).move_to([3.3, -0.1, 0])
        d_pos = rotulo2([r"\textbf{Posición de pivote}:", "índice de la fila del pivote"],
                        [r"\textbf{Pivot position}:", "index of the pivot's row"], 36, WHITE).move_to([3.3, -1.75, 0])
        d_pos[0].set_color(COLOR_PIVOTE)
        num = [tx(str(i + 1), COLOR_PIVOTE, 40).next_to(K.get_brackets()[0], LEFT, buff=0.3).set_y(K.get_rows()[i].get_y())
               for i, j in piv]
        
        with self.voiceover(text=tr("""Tomemos esta matriz. <bookmark mark='c'/> Su primera columna empieza con tres ceros, <bookmark mark='p'/> y su primera componente no nula es este tres.""",
                                    """Take this matrix. <bookmark mark='c'/> Its first column starts with three zeros, <bookmark mark='p'/> and its first nonzero component is this three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(K), run_time=1.0)
            self.wait_until_bookmark("c")
            fc = franja_columna(K, 0)
            self.play(FadeIn(fc), run_time=0.4)
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(K, *piv[0]))
        self.wait(0.5)
        
        with self.voiceover(text=tr("""A la primera componente no nula de una columna <bookmark mark='r'/> la llamamos pivote de esa columna.""",
                                    """The first nonzero component of a column <bookmark mark='r'/> is called the pivot of that column.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_piv), run_time=0.6)
        self.play(FadeOut(fc), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El pivote de la tercera columna <bookmark mark='a'/> es este uno, <bookmark mark='b'/> y el de la cuarta es este siete.""",
                                    """The pivot of the third column <bookmark mark='a'/> is the one at the bottom, <bookmark mark='b'/> and the pivot of the fourth column is this seven.""")) as tracker:
            self.wait_until_bookmark("a")
            fc = franja_columna(K, 2)
            self.play(FadeIn(fc), run_time=0.3)
            nombra_pivote(self, comp(K, *piv[1]))
            self.wait_until_bookmark("b")
            fd = franja_columna(K, 3)
            self.play(FadeOut(fc), FadeIn(fd), run_time=0.3)
            nombra_pivote(self, comp(K, *piv[2]))
        self.play(FadeOut(fd), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La segunda columna <bookmark mark='n'/> es nula: todas sus componentes son cero. <bookmark mark='s'/> Una columna nula no tiene pivote.""",
                                    """The second column <bookmark mark='n'/> is a zero column: all its components are zero. <bookmark mark='s'/> A zero column has no pivot.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_columna(K, 1, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(d_nula), run_time=0.6)
        self.play(FadeOut(fn), run_time=0.3)
        self.wait(0.8)
        
        # la posición de pivote: la fila en la que está
        with self.voiceover(text=tr("""Llamamos posición de pivote <bookmark mark='r'/> al índice de la fila en la que está el pivote. <bookmark mark='a'/> El pivote de la primera columna está en la cuarta fila. <bookmark mark='b'/> El de la tercera columna está en la quinta, <bookmark mark='c'/> y el de la cuarta columna en la segunda.""",
                                    """The pivot position <bookmark mark='r'/> is the index of the row where the pivot is. <bookmark mark='a'/> The pivot of the first column is in the fourth row. <bookmark mark='b'/> The pivot of the third column is in the fifth, <bookmark mark='c'/> and the pivot of the fourth column is in the second.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_pos), run_time=0.6)
            ff = None
            for marca, (i, j), n in zip("abc", piv, num):
                self.wait_until_bookmark(marca)
                nueva = franja_fila(K, i, COLOR_PIVOTE)
                self.play(*([FadeOut(ff)] if ff is not None else []), FadeIn(nueva), FadeIn(n), run_time=0.4)
                ff = nueva
            self.wait(max(0.3, tracker.get_remaining_duration()))
        self.play(FadeOut(ff), run_time=0.3)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V06_E03_PreEscalonada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices pre-escalonadas", "Pre-echelon matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        K = pinta_pivotes(matriz(K_COLS, escala=0.75), K_COLS).move_to([-3.2, -0.4, 0])
        piv = pivotes(K_COLS)
        fr = [franja_derecha(K, i, j) for i, j in piv if j < len(K_COLS) - 1]
        ceros = [comp(K, i, k) for i, j in piv for k in range(j + 1, len(K_COLS))]
        d_pre = rotulo2([r"Matriz \textbf{pre-escalonada}:", "las componentes a la derecha", "de cada pivote son nulas"],
                        [r"\textbf{Pre-echelon} matrix:", "the components to the right", "of each pivot are zero"], 36, WHITE).move_to([3.3, 1.75, 0])
        d_pre[0].set_color(COLOR_ESCALAR)
        A = matriz(A_COLS, escala=0.75).move_to([3.3, -0.85, 0])
        fno = franja_derecha(A, 1, 0, COLOR_NO)
        d_no = rotulo("no es pre-escalonada", "not pre-echelon", 36, COLOR_NO).next_to(A, DOWN, buff=0.35)
        d_fila = rotulo2(["En una matriz pre-escalonada,", "cada pivote está en una fila distinta"],
                         ["In a pre-echelon matrix,", "each pivot is in a different row"], 36).move_to([3.3, -1.0, 0])
        
        with self.voiceover(text=tr("""Observe ahora las componentes que hay <bookmark mark='d'/> a la derecha de cada pivote, en su misma fila. <bookmark mark='z'/> En esta matriz todas son ceros.""",
                                    """Now look at the components <bookmark mark='d'/> to the right of each pivot, in its own row. <bookmark mark='z'/> In this matrix they are all zeros.""")) as tracker:
            self.play(Write(cabecera), FadeIn(K), run_time=1.0)
            self.wait_until_bookmark("d")
            for f in fr:
                self.play(FadeIn(f), run_time=0.4)
            self.wait_until_bookmark("z")
            antes = senala(self, ceros)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Decimos que una matriz es pre-escalonada <bookmark mark='r'/> si las componentes a la derecha de cada pivote son nulas.""",
                                    """We say that a matrix is pre-echelon <bookmark mark='r'/> if the components to the right of each pivot are zero.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_pre), run_time=0.6)
        self.wait(1.0)
        
        # un contraejemplo: la matriz que se pre-escalonará en la escena siguiente
        with self.voiceover(text=tr("""Esta otra matriz <bookmark mark='m'/> no es pre-escalonada. <bookmark mark='p'/> El pivote de su primera columna es este dos, <bookmark mark='x'/> y a su derecha hay dos componentes que no son cero.""",
                                    """This other matrix <bookmark mark='m'/> is not pre-echelon. <bookmark mark='p'/> The pivot of its first column is this two, <bookmark mark='x'/> and to its right there are two components that are not zero.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(A), run_time=0.6)
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(A, 1, 0))
            self.wait_until_bookmark("x")
            malas = [comp(A, 1, 1), comp(A, 1, 2)]
            self.play(FadeIn(fno), FadeIn(d_no), run_time=0.4)
            antes = destaca(self, malas, factor=1.35)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, malas, antes)
        self.wait(0.8)
        
        # cada pivote, en una fila distinta
        self.play(FadeOut(A), FadeOut(fno), FadeOut(d_no), *[FadeOut(f) for f in fr], run_time=0.5)
        with self.voiceover(text=tr("""En una matriz pre-escalonada <bookmark mark='f'/> cada pivote está en una fila distinta. Si dos pivotes estuvieran en la misma fila, el segundo sería una componente no nula a la derecha del primero.""",
                                    """In a pre-echelon matrix <bookmark mark='f'/> each pivot is in a different row. If two pivots were in the same row, the second would be a nonzero component to the right of the first.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(d_fila), run_time=0.5)
            ff = [franja_fila(K, i, COLOR_PIVOTE) for i, j in piv]
            for f in ff:
                self.play(FadeIn(f), run_time=0.4)
            self.wait(max(0.5, tracker.get_remaining_duration()))
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V06_E04_Metodo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El método de eliminación", "The elimination method"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, f1, A1, f2, A2 = esquema_eliminacion(0.75, escala=0.8)
        d_pre = rotulo("pre-escalonada", "pre-echelon", 38, COLOR_ESCALAR).next_to(A2, DOWN, buff=0.4)
        
        with self.voiceover(text=tr("""El método de eliminación consiste en pre-escalonar una matriz con transformaciones elementales. <bookmark mark='a'/> Vamos a aplicarlo a esta matriz, <bookmark mark='r'/> recorriendo sus columnas de izquierda a derecha.""",
                                    """The elimination method consists in reducing a matrix to pre-echelon form with elementary operations. <bookmark mark='a'/> Let us apply it to this matrix, <bookmark mark='r'/> going through its columns from left to right.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), run_time=0.6)
            self.wait_until_bookmark("r")
            for j in range(3):
                f = franja_columna(A, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.25)
                self.play(FadeOut(f), run_time=0.25)
        self.wait(0.6)
        
        # primer paso: el pivote de la primera columna
        with self.voiceover(text=tr("""El pivote de la primera columna <bookmark mark='p'/> es este dos. <bookmark mark='d'/> A su derecha hay un menos dos y un dos, y queremos anularlos.""",
                                    """The pivot of the first column <bookmark mark='p'/> is this two. <bookmark mark='d'/> To its right there are a minus two and a two, and we want to turn them into zeros.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(A, 1, 0))
            self.wait_until_bookmark("d")
            fa = franja_derecha(A, 1, 0, COLOR_ESCALAR)
            self.play(FadeIn(fa), run_time=0.4)
            quedan = [comp(A, 1, 1), comp(A, 1, 2)]; antes = destaca(self, quedan, factor=1.35)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, quedan, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para anular el menos dos, <bookmark mark='s'/> sumamos la primera columna a la segunda.""",
                                    """To eliminate the minus two, <bookmark mark='s'/> we add the first column to the second.""")) as tracker:
            self.wait_until_bookmark("s")
            fi, fj = franja_columna(A, 0, COLOR_ESCALAR), franja_columna(A, 1, COLOR_TAU)
            self.play(FadeOut(fa), FadeIn(fi), FadeIn(fj), FadeIn(f1.asta), FadeIn(f1.tau), FadeIn(f1.bloques[0]), run_time=0.6)
            self.play(FadeIn(A1.get_brackets()), TransformFromCopy(A.get_columns()[0], A1.get_columns()[0]),
                      FadeIn(A1.get_columns()[1]), run_time=0.9)
        self.play(FadeOut(fj), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Y para anular el dos, <bookmark mark='s'/> restamos la primera columna de la tercera.""",
                                    """And to eliminate the two, <bookmark mark='s'/> we subtract the first column from the third.""")) as tracker:
            self.wait_until_bookmark("s")
            fj = franja_columna(A, 2, COLOR_TAU)
            self.play(FadeIn(fj), FadeIn(f1.bloques[1]), run_time=0.5)
            self.play(FadeIn(A1.get_columns()[2]), run_time=0.8)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con estas dos transformaciones de Tipo uno, <bookmark mark='z'/> a la derecha del primer pivote solo quedan ceros.""",
                                    """With these two Type one operations, <bookmark mark='z'/> only zeros remain to the right of the first pivot.""")) as tracker:
            antes = destaca(self, f1.bloques, factor=1.2)
            self.wait_until_bookmark("z")
            suelta(self, f1.bloques, antes)
            fv = franja_derecha(A1, 1, 0)
            self.play(FadeIn(fv), run_time=0.4)
            ceros = [comp(A1, 1, 1), comp(A1, 1, 2)]; antes = senala(self, ceros)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.play(FadeOut(fv), run_time=0.3)
        self.wait(0.8)
        
        # segundo paso: el pivote de la segunda columna
        with self.voiceover(text=tr("""Pasamos a la segunda columna. <bookmark mark='p'/> Su pivote es este uno, <bookmark mark='d'/> y a su derecha hay otro uno.""",
                                    """We move on to the second column. <bookmark mark='p'/> Its pivot is the number one at the top, <bookmark mark='d'/> and to its right there is another number one.""")) as tracker:
            fc = franja_columna(A1, 1, GRAY_B)
            self.play(FadeIn(fc), run_time=0.4)
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(A1, 0, 1))
            self.wait_until_bookmark("d")
            fa = franja_derecha(A1, 0, 1, COLOR_ESCALAR)
            self.play(FadeOut(fc), FadeIn(fa), run_time=0.4)
            otro = [comp(A1, 0, 2)]; antes = destaca(self, otro, factor=1.35)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, otro, antes)
        self.wait(0.4)
        
        self.pausa_para_pensar(invitacion=tr("Anule ese 1 con una transformación elemental.",
                                             "Eliminate that 1 with an elementary operation."),
                               invitacion_voz=tr("Pause el vídeo e intente anular ese uno con una transformación elemental de las columnas.",
                                                 "Pause the video and try to eliminate that number one with an elementary operation on the columns."))
        
        with self.voiceover(text=tr("""Para anularlo basta <bookmark mark='s'/> restar la segunda columna de la tercera.""",
                                    """To eliminate it, we just <bookmark mark='s'/> subtract the second column from the third.""")) as tracker:
            self.wait_until_bookmark("s")
            fi, fj = franja_columna(A1, 1, COLOR_ESCALAR), franja_columna(A1, 2, COLOR_TAU)
            self.play(FadeOut(fa), FadeIn(fi), FadeIn(fj), FadeIn(f2), run_time=0.6)
            self.play(FadeIn(A2.get_brackets()), FadeIn(A2.get_columns()[2]),
                      *[TransformFromCopy(A1.get_columns()[c], A2.get_columns()[c]) for c in (0, 1)], run_time=0.9)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Observe ahora que los ceros del primer paso <bookmark mark='z'/> siguen en su sitio. En esa fila las dos columnas tenían un cero, y al restarlas vuelve a salir cero.""",
                                    """Notice that the zeros from the first step <bookmark mark='z'/> are still in place. In that row both columns had a zero, and subtracting them gives zero again.""")) as tracker:
            self.wait_until_bookmark("z")
            fv1 = franja_derecha(A2, 1, 0)
            self.play(FadeIn(fv1), run_time=0.4)
            ceros = [comp(A2, 1, 1), comp(A2, 1, 2)]; antes = senala(self, ceros)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La tercera columna <bookmark mark='n'/> ha quedado nula, así que no tiene pivote. <bookmark mark='f'/> A la derecha de cada pivote solo hay ceros, <bookmark mark='r'/> así que esta matriz es pre-escalonada.""",
                                    """The third column <bookmark mark='n'/> has become a zero column, so it has no pivot. <bookmark mark='f'/> To the right of each pivot there are only zeros, <bookmark mark='r'/> so this matrix is pre-echelon.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_columna(A2, 2, GRAY_B)
            self.play(FadeOut(fv1), FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("f")
            fv = [franja_derecha(A2, i, j) for i, j in pivotes(A2_COLS)]
            self.play(FadeOut(fn), *[FadeIn(f) for f in fv], run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_pre), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L04_V06_E05_Teorema(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Toda matriz se puede pre-escalonar", "Every matrix has a pre-echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L1 = Tex(tr("Para toda matriz ", "For every matrix "), r"$\Mat{A}$", tr(" existe una secuencia ", " there is a sequence "),
                 r"$\OEg[1]\cdots\OEg[k]$", tex_template=myTemplate, font_size=42)
        L2 = Tex(tr("tal que ", "such that "), r"$\SITEC{1}{k}{\Mat{A}}$", tr(" es pre-escalonada", " is pre-echelon"),
                 tex_template=myTemplate, font_size=42)
        assert len(L1[1]) == 1 and len(L1[3]) == 7 and len(L2[1]) == 8
        L1[1].set_color(COLOR_MA); L1[3].set_color(COLOR_TAU); L2[1][0].set_color(COLOR_MA); L2[1][1:].set_color(COLOR_TAU)
        teorema = VGroup(L1, L2).arrange(DOWN, buff=0.3).move_to([0, 1.75, 0])
        caja = marco(teorema, buff=0.25)
        d_ind = rotulo("Demostración por inducción", "Proof by induction", 38, COLOR_ESCALAR).move_to([0, 0.15, 0])
        d_base = rotulo(r"\textbf{Base de inducción}: el resultado es cierto para $1$",
                        r"\textbf{Base case}: the result is true for $1$", 36, WHITE).move_to([0, -0.65, 0])
        d_paso = rotulo(r"\textbf{Paso de inducción}: si es cierto para $n-1$, también lo es para $n$",
                        r"\textbf{Induction step}: if it is true for $n-1$, it is also true for $n$", 36, WHITE).move_to([0, -1.4, 0])
        cad = colorea(tx(r"1\;\Rightarrow\;2\;\Rightarrow\;3\;\Rightarrow\;\cdots", font_size=60), {}, 9).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Lo que hemos hecho en el ejemplo se puede hacer con cualquier matriz. <bookmark mark='t'/> Para toda matriz existe una secuencia de transformaciones elementales que la pre-escalona.""",
                                    """What we did in the example can be done with any matrix. <bookmark mark='t'/> For every matrix there is a sequence of elementary operations that reduces it to pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(teorema), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Casi todo el resto del curso descansa sobre este teorema.""",
                                    """Almost all the rest of the course rests on this theorem.""")) as tracker:
            self.play(Create(caja), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Lo demostraremos por inducción. <bookmark mark='b'/> Primero se demuestra el resultado para el número uno: es la base de inducción. <bookmark mark='p'/> Después se demuestra que, si es cierto para un número, también lo es para el siguiente: es el paso de inducción.""",
                                    """We will prove it by induction. <bookmark mark='b'/> First we prove the result for the number one: that is the base case. <bookmark mark='p'/> Then we prove that, if it is true for a number, it is also true for the next one: that is the induction step.""")) as tracker:
            self.play(FadeIn(d_ind), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(d_base), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(d_paso), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las dos partes, el resultado es cierto para cualquier número. <bookmark mark='a'/> Como es cierto para uno, <bookmark mark='b'/> el paso dice que lo es para dos. <bookmark mark='c'/> Como lo es para dos, lo es para tres. <bookmark mark='d'/> Y del mismo modo se llega a cualquier número.""",
                                    """With both parts, the result is true for any number. <bookmark mark='a'/> Since it is true for one, <bookmark mark='b'/> the step says it is true for two. <bookmark mark='c'/> Since it is true for two, it is true for three. <bookmark mark='d'/> And in the same way we reach any number.""")) as tracker:
            for marca, glifos in zip("abcd", (cad[0][0:1], cad[0][1:3], cad[0][3:5], cad[0][5:9])):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(glifos), run_time=0.5)
        self.wait(1.5)   # entre escenas

class L04_V06_E06_Demostracion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Demostración por inducción", "Proof by induction"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        NF, NC, Q, R, ESC = 4, 5, 2, 1, 0.85     # filas, columnas, columna nueva del paso (desde 0) y fila de su pivote
        S = esq_matriz([[r"\ast"]*NC for _ in range(NF)], ESC).move_to([-3.3, -0.55, 0])
        cel = {(i, j): S.get_rows()[i][j].set_color(GRAY_B) for i in range(NF) for j in range(NC)}
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        paso = xs[1] - xs[0]
        
        def cambia(i, j, t, color=WHITE):
            """La componente (i, j) del esquema pasa a ser t: animaciones."""
            vieja = cel[(i, j)]
            cel[(i, j)] = MathTex(t, tex_template=myTemplate).scale(ESC).set_color(color).move_to([xs[j], ys[i], 0])
            return [FadeOut(vieja), FadeIn(cel[(i, j)])]
        
        def llave(j0, es, en):
            """Llave bajo las columnas j0 en adelante, con su rótulo."""
            yb = S.get_bottom()[1]
            b = Brace(Line([xs[j0] - paso/2 + 0.08, yb, 0], [xs[-1] + paso/2 - 0.08, yb, 0]), DOWN, buff=0.12)
            return VGroup(b, Tex(tr(es, en), tex_template=myTemplate, font_size=32).next_to(b, DOWN, buff=0.12))
        
        def atenua(j0):
            """Las columnas anteriores a la j0, atenuadas; las demás, enteras."""
            return [cel[(i, j)].animate.set_opacity(0.3 if j < j0 else 1) for i in range(NF) for j in range(NC)]
        
        llN = llave(Q, r"las $n$ últimas columnas", r"the last $n$ columns")
        llT = llave(0, "todas las columnas", "all the columns")
        ll1 = llave(NC - 1, r"$n=1$", r"$n=1$")
        llN1 = llave(Q + 1, r"las $n-1$ últimas", r"the last $n-1$")
        enun = rotulo2(["Existe una secuencia de transformaciones elementales que opera solo",
                        r"con las $n$ últimas columnas de la matriz y las pre-escalona"],
                       ["There is a sequence of elementary operations that works only",
                        r"on the last $n$ columns of the matrix and reduces them to pre-echelon form"], 32, WHITE).move_to([0, 2.45, 0])
        nomA = tx(r"\Mat{A}", COLOR_MA, 52).next_to(S, LEFT, buff=0.75)
        XD = 3.4   # centro de la mitad derecha
        e_base = rotulo("Base de inducción", "Base case", 40, COLOR_ESCALAR).move_to([XD, 1.15, 0])
        e_paso = rotulo("Paso de inducción", "Induction step", 40, COLOR_ESCALAR).move_to([XD, 1.15, 0])
        e_hip = rotulo("Hipótesis de inducción", "Induction hypothesis", 40, COLOR_TAU).move_to([XD, 1.15, 0])
        t_base = rotulo2(["multiplicar la última columna por 1", "no cambia la matriz"],
                         ["multiplying the last column by 1", "does not change the matrix"], 34).move_to([XD, -0.2, 0])
        T = tau_induccion(60).move_to([XD, -0.45, 0])
        t_todo = rotulo(r"para todo $j>q$", r"for every $j>q$", 36).next_to(T, DOWN, buff=0.3)
        t_cero = tx(r"0+\lambda\,0=0", WHITE, 48).move_to([XD, -2.9, 0])
        assert len(t_cero[0]) == 6
        t_cero[0][2].set_color(COLOR_ESCALAR)
        qlab = tx("q", WHITE, 38).move_to([xs[Q], S.get_top()[1] + 0.3, 0])
        rlab = tx("r", WHITE, 38).move_to([S.get_left()[0] - 0.3, ys[R], 0])
        
        # el enunciado que se demuestra por inducción: sobre las n últimas columnas
        with self.voiceover(text=tr("""Vamos a demostrar algo más preciso sobre las últimas columnas de una matriz, <bookmark mark='m'/> sean cuantas sean. <bookmark mark='e'/> Existe una secuencia de transformaciones elementales que opera solo con esas columnas y las pre-escalona.""",
                                    """We will prove something more precise about the last columns of a matrix, <bookmark mark='m'/> however many they are. <bookmark mark='e'/> There is a sequence of elementary operations that works only on those columns and reduces them to pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S.get_brackets()), *[FadeIn(c) for c in cel.values()], FadeIn(nomA), run_time=1.0)
            self.wait_until_bookmark("m")
            self.play(FadeIn(llN), *atenua(Q), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(enun), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cuando esas columnas son todas las de la matriz, <bookmark mark='t'/> la matriz queda pre-escalonada, que es lo que dice el teorema.""",
                                    """When those columns are all the columns of the matrix, <bookmark mark='t'/> the matrix becomes pre-echelon, which is what the theorem says.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeOut(llN), FadeIn(llT), *atenua(0), run_time=0.7)
        self.wait(1.0)
        
        # base de inducción: una sola columna, la última
        with self.voiceover(text=tr("""Empezamos por la base de la inducción: <bookmark mark='u'/> una sola columna, la última. A su derecha no hay ninguna componente, así que no hay nada que eliminar.""",
                                    """We start with the base case: <bookmark mark='u'/> a single column, the last one. There are no components to its right, so there is nothing to eliminate.""")) as tracker:
            self.play(FadeIn(e_base), run_time=0.5)
            self.wait_until_bookmark("u")
            fu = Rectangle(width=paso*0.8, height=S.get_brackets()[0].height, stroke_width=0, fill_color=COLOR_ESCALAR,
                           fill_opacity=0.25).move_to([xs[-1], S.get_y(), 0])
            self.play(FadeOut(llT), FadeIn(ll1), FadeIn(fu), *atenua(NC - 1), run_time=0.7)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Basta una transformación que no cambie la matriz, como <bookmark mark='m'/> multiplicar la última columna por uno.""",
                                    """All we need is an operation that does not change the matrix, such as <bookmark mark='m'/> multiplying the last column by one.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(t_base), run_time=0.6)
        self.wait(1.0)
        
        # paso de inducción: de n-1 columnas a n
        self.play(FadeOut(e_base), FadeOut(t_base), FadeOut(fu), FadeOut(ll1), run_time=0.5)
        with self.voiceover(text=tr("""Veamos ahora el paso de inducción. <bookmark mark='h'/> Suponemos que el resultado es cierto para estas columnas de la derecha, <bookmark mark='n'/> y añadimos una columna más por su izquierda.""",
                                    """Now for the induction step. <bookmark mark='h'/> We assume the result is true for these columns on the right, <bookmark mark='n'/> and we add one more column on their left.""")) as tracker:
            self.play(FadeIn(e_paso), run_time=0.5)
            self.wait_until_bookmark("h")
            self.play(FadeIn(llN1), *atenua(Q + 1), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeOut(llN1), FadeIn(llN), FadeIn(qlab), *atenua(Q), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si la columna nueva es nula, <bookmark mark='z'/> no hacemos nada.""",
                                    """If the new column is a zero column, <bookmark mark='z'/> we do nothing.""")) as tracker:
            nula = [MathTex("0", tex_template=myTemplate).scale(ESC).move_to([xs[Q], ys[i], 0]) for i in range(NF)]
            self.play(*[FadeOut(cel[(i, Q)]) for i in range(NF)], *[FadeIn(z) for z in nula], run_time=0.5)
            self.wait_until_bookmark("z")
            self.wait(max(0.6, tracker.get_remaining_duration()))
        self.play(*[FadeIn(cel[(i, Q)]) for i in range(NF)], *[FadeOut(z) for z in nula], run_time=0.5)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Si no es nula, <bookmark mark='p'/> tiene un pivote. <bookmark mark='d'/> A cada columna de su derecha le restamos la columna del pivote, <bookmark mark='c'/> multiplicada por el cociente entre la componente que queremos eliminar y el pivote.""",
                                    """If it is not, <bookmark mark='p'/> it has a pivot. <bookmark mark='d'/> From each column to its right we subtract the pivot's column, <bookmark mark='c'/> multiplied by the quotient of the component we want to eliminate and the pivot.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(*[a for i in range(R) for a in cambia(i, Q, "0")], *cambia(R, Q, r"\blacksquare", COLOR_PIVOTE), FadeIn(rlab), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(T), FadeIn(t_todo), run_time=0.7)
            self.wait_until_bookmark("c")
            antes = destaca(self, [T.fraccion], factor=1.2)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, [T.fraccion], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con esas transformaciones de Tipo uno, <bookmark mark='z'/> a la derecha del pivote solo quedan ceros. Y solo han cambiado las columnas de la derecha.""",
                                    """With these Type one operations, <bookmark mark='z'/> only zeros remain to the right of the pivot. And only the columns on the right have changed.""")) as tracker:
            self.wait_until_bookmark("z")
            fv = franja_derecha(S, R, Q)
            self.play(*[a for j in range(Q + 1, NC) for a in cambia(R, j, "0")], FadeIn(fv), FadeOut(nomA), run_time=0.7)
        self.play(FadeOut(fv), run_time=0.3)
        self.wait(0.8)
        
        # la hipótesis de inducción, para las n-1 columnas que quedan a la derecha
        with self.voiceover(text=tr("""Ahora usamos la hipótesis de inducción. <bookmark mark='h'/> Las columnas que quedan a la derecha se pueden pre-escalonar <bookmark mark='o'/> operando solo con ellas.""",
                                    """Now we use the induction hypothesis. <bookmark mark='h'/> The remaining columns on the right can be reduced to pre-echelon form <bookmark mark='o'/> working only on them.""")) as tracker:
            self.play(FadeOut(e_paso), FadeIn(e_hip), FadeOut(T), FadeOut(t_todo), run_time=0.5)
            self.wait_until_bookmark("h")
            caja = Rectangle(width=2*paso - 0.1, height=S.get_brackets()[0].height + 0.1, color=COLOR_TAU,
                             stroke_width=3).move_to([(xs[Q + 1] + xs[-1])/2, S.get_y(), 0])
            self.play(Create(caja), run_time=0.6)
            self.wait_until_bookmark("o")
            # las dos últimas columnas, pre-escalonadas: (pivote, 0, *, *) y (0, 0, pivote, *)
            self.play(*cambia(0, Q + 1, r"\blacksquare", COLOR_PIVOTE), *cambia(0, Q + 2, "0"),
                      *cambia(2, Q + 2, r"\blacksquare", COLOR_PIVOTE), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esas transformaciones no tocan la columna del pivote. <bookmark mark='c'/> Y los ceros de su derecha siguen siendo ceros. Sumar a un cero un múltiplo de otro cero da cero, y multiplicar un cero por un número, también.""",
                                    """Those operations do not touch the pivot's column. <bookmark mark='c'/> And the zeros to its right remain zeros. Adding a multiple of a zero to a zero gives zero, and so does multiplying a zero by a number.""")) as tracker:
            fq = Rectangle(width=paso*0.8, height=S.get_brackets()[0].height, stroke_width=0, fill_color=GRAY_B,
                           fill_opacity=0.25).move_to([xs[Q], S.get_y(), 0])
            self.play(FadeIn(fq), run_time=0.4)
            self.wait_until_bookmark("c")
            fv = franja_derecha(S, R, Q)
            self.play(FadeOut(fq), FadeIn(fv), FadeIn(t_cero), run_time=0.5)
            ceros = [cel[(R, j)] for j in range(Q + 1, NC)]; antes = senala(self, ceros)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='f'/> hemos pre-escalonado una columna más, operando solo con esas columnas. Con esto el teorema queda demostrado.""",
                                    """So <bookmark mark='f'/> we have reduced one more column to pre-echelon form, working only on those columns. This proves the theorem.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeOut(caja), FadeOut(e_hip), FadeOut(t_cero), llN.animate.set_color(COLOR_ESCALAR), run_time=0.6)
            self.play(Create(marco(enun, buff=0.15)), run_time=0.8)
        self.wait(1.5)   # entre escenas

class L04_V06_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, f1, A1, f2, A2 = esquema_eliminacion(1.75, escala=0.55, font_size=44)
        comp(A, 1, 0).set_color(COLOR_PIVOTE)
        r_piv = rotulo(r"\textbf{Pivote} de una columna no nula: su primera componente no nula",
                       r"\textbf{Pivot} of a nonzero column: its first nonzero component", 34, WHITE).move_to([0, 0.3, 0])
        r_pre = rotulo(r"\textbf{Pre-escalonada}: a la derecha de cada pivote solo hay ceros",
                       r"\textbf{Pre-echelon}: only zeros to the right of each pivot", 34, WHITE).move_to([0, -0.4, 0])
        r_met = rotulo(r"\textbf{Eliminación}: de izquierda a derecha, con transformaciones de Tipo I",
                       r"\textbf{Elimination}: from left to right, with Type I operations", 34, WHITE).move_to([0, -1.1, 0])
        r_teo = rotulo("Toda matriz se puede pre-escalonar", "Every matrix can be reduced to pre-echelon form", 40, COLOR_ESCALAR).move_to([0, -2.0, 0])
        r_for = rotulo("La matriz que resulta: una forma pre-escalonada de la matriz inicial",
                       "The resulting matrix: a pre-echelon form of the initial matrix", 34).move_to([0, -3.0, 0])
        piv = [comp(A, 1, 0), comp(A1, 1, 0), comp(A1, 0, 1), comp(A2, 1, 0), comp(A2, 0, 1)]
        comp(A1, 0, 1).set_color(COLOR_PIVOTE)
        
        with self.voiceover(text=tr("""Resumamos. El pivote de una columna no nula <bookmark mark='p'/> es su primera componente no nula.""",
                                    """Let us sum up. The pivot of a nonzero column <bookmark mark='p'/> is its first nonzero component.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, f1, A1, f2, A2)], run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(r_piv), run_time=0.5)
            antes = destaca(self, piv, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, piv, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Una matriz es pre-escalonada <bookmark mark='r'/> si las componentes a la derecha de cada pivote son nulas.""",
                                    """A matrix is pre-echelon <bookmark mark='r'/> if the components to the right of each pivot are zero.""")) as tracker:
            self.wait_until_bookmark("r")
            fv = [franja_derecha(A2, i, j) for i, j in pivotes(A2_COLS)]
            self.play(FadeIn(r_pre), *[FadeIn(f) for f in fv], run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El método de eliminación recorre las columnas <bookmark mark='e'/> de izquierda a derecha, y usa cada pivote para anular las componentes de su derecha. <bookmark mark='t'/> Le bastan transformaciones de Tipo uno, que suman a una columna un múltiplo de otra situada a su izquierda.""",
                                    """The elimination method goes through the columns <bookmark mark='e'/> from left to right, and uses each pivot to eliminate the components to its right. <bookmark mark='t'/> Type one operations are enough: they add to a column a multiple of another column on its left.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(r_met), *[FadeOut(f) for f in fv], run_time=0.6)
            self.wait_until_bookmark("t")
            ops = [*f1.bloques, f2.op]; antes = destaca(self, ops, factor=1.25)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, ops, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Toda matriz se puede pre-escalonar de este modo. <bookmark mark='f'/> A la matriz que resulta la llamamos una forma pre-escalonada de la matriz inicial.""",
                                    """Every matrix can be reduced to pre-echelon form in this way. <bookmark mark='f'/> The matrix we get is called a pre-echelon form of the initial matrix.""")) as tracker:
            self.play(FadeIn(r_teo), run_time=0.5)
            self.play(Create(marco(r_teo, buff=0.18)), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(Create(marco(A2, COLOR_PIVOTE, buff=0.1)), FadeIn(r_for), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las matrices escalonadas y el método de eliminación gaussiana.""",
                                    """In the next video we will see echelon matrices and the method of Gaussian elimination.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
