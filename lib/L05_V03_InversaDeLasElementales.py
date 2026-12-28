from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("La inversa de las matrices elementales", "The inverse of elementary matrices")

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

COLOR_MA = COLOR_B     # la matriz A, naranja (colores de la tanda de las lecciones 3 a 5)

A_COLS = [[1, 2], [0, 1], [1, 1]]      # la matriz del ejemplo de L04-V01, de orden 2 por 3
OP1, OP1I = (2, 1, 3), (-2, 1, 3)      # Tipo I (el ejemplo del libro): suma 2 veces la columna 1 a la 3; su inversa
OP2 = (5, 2)                           # Tipo II (el ejemplo del libro): multiplica por 5 la columna 2; su inversa, por 1/5
S_COLS = [[1, 2], [1, 0]]              # escena 5: una matriz de orden 2
SQ1, SQ2 = (2, 1, 2), (3, 2)           # y dos transformaciones que no conmutan
P_COLS = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]   # escena 7: la matriz de permutación del final de la Sección 4.1.6 del libro
ESC = 0.72                             # escala de las matrices numéricas


def _k(tau=(), a=(), esc=(), v=()):
    """Colores por glifo: índices de lo celeste (tau, detalles, matrices elementales), de la matriz A, de los
    escalares y de los vectores."""
    return {**{k: COLOR_TAU for k in tau}, **{k: COLOR_MA for k in a}, **{k: COLOR_ESCALAR for k in esc}, **{k: COLOR_A for k in v}}


# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L05-V03/glifos.py)
EN1 = r"\TrC[\OEsu{\lambda}{i}{j}\OEsu{-\lambda}{i}{j}]{\Mat{A}}=\Mat{A}"                 # 22 glifos
EN1B = r"\TrC[\OEsu{-\lambda}{i}{j}\OEsu{\lambda}{i}{j}]{\Mat{A}}=\Mat{A}"                # 22
EN2 = r"\TrC[\OEpr{\alpha}{i}\OEpr{\frac{1}{\alpha}}{i}]{\Mat{A}}=\Mat{A}"                # 19
EN2B = r"\TrC[\OEpr{\frac{1}{\alpha}}{i}\OEpr{\alpha}{i}]{\Mat{A}}=\Mat{A}"               # 19
INV1 = r"\Inv{\big(\OEsu{\lambda}{i}{j}\big)}=\OEsu{-\lambda}{i}{j}"                      # 24
INV2 = r"\Inv{\big(\OEpr{\alpha}{i}\big)}=\OEpr{\frac{1}{\alpha}}{i}"                     # 21
G1 = r"\TrC[\OEg\InvOEg]{\Mat{A}}=\TrC[\InvOEg\OEg]{\Mat{A}}=\Mat{A}"                     # 13
G2 = r"\Mat{A}\TECpE{\Mat{I}}\TrCpE[\InvOEg]{\Mat{I}}=\Mat{A}\TrCpE[\InvOEg]{\Mat{I}}\TECpE{\Mat{I}}=\Mat{A}"   # 25
G3 = r"\TECpE{\Mat{I}}\TrCpE[\InvOEg]{\Mat{I}}=\TrCpE[\InvOEg]{\Mat{I}}\TECpE{\Mat{I}}=\Mat{I}"                 # 23
G4 = r"\Inv{\TECpE{\Mat{I}}}=\TrC[\InvOEg]{\Mat{I}}"                                      # 11
SEQ = r"\Inv{\big(\SOEg\big)}=\InvOEg[k]\cdots\InvOEg[1]"                                 # 23
PE0 = r"\Mat{E}=\TrC{\Mat{I}}=\TECpE[1]{\Mat{I}}\cdots\TECpE[k]{\Mat{I}}"                 # 24
PE1 = r"\InvMat{E}=\Inv{\TECpE[k]{\Mat{I}}}\cdots\Inv{\TECpE[1]{\Mat{I}}}"                # 21
PE2 = r"=\TrCpE[\InvOEg[k]]{\Mat{I}}\cdots\TrCpE[\InvOEg[1]]{\Mat{I}}"                    # 18
PE3 = r"=\TrC[\InvOEg[k]\cdots\InvOEg[1]]{\Mat{I}}"                                       # 13
PD = r"\MP=\Mat[1]{E}\cdots\Mat[k]{E}"                                                    # 13
EI = r"\InvMat[i]{E}=\Mat[i]{E}=\MatT[i]{E}"                                              # 11
ENP = r"\Inv{\MP}=\MP^\T"                                                                 # 14

K_EN1 = {0: COLOR_MA, **k_tau(1), **k_tau(10, 2), 21: COLOR_MA}
K_EN1B = {0: COLOR_MA, **k_tau(1, 2), **k_tau(11), 21: COLOR_MA}
K_EN2 = {0: COLOR_MA, **k_tau2(1), **k_tau2(8, 3), 18: COLOR_MA}
K_EN2B = {0: COLOR_MA, **k_tau2(1, 3), **k_tau2(10), 18: COLOR_MA}
K_INV1 = {**k_tau(1), **k_tau(14, 2)}
K_INV2 = {**k_tau2(1), **k_tau2(12, 3)}
K_G1 = _k(tau=[1, 2, 3, 4, 7, 8, 9, 10], a=[0, 6, 12])
K_G2 = _k(tau=[2, 3, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21], a=[0, 12, 24])
K_G3 = _k(tau=[1, 2, 5, 6, 7, 8, 12, 13, 14, 15, 18, 19])
K_G4 = _k(tau=[1, 2, 7, 8, 9, 10])
K_SEQ = _k(tau=[1, 2, 6, 7, 12, 13, 14, 15, 19, 20, 21, 22])
K_PE0 = _k(tau=[0, *range(2, 10), 12, 13, 14, 20, 21, 22])
K_PE1 = _k(tau=[0, 1, 2, 5, 6, 7, 15, 16, 17])
K_PE2 = _k(tau=[2, 3, 4, 5, 6, 12, 13, 14, 15, 16])
K_PE3 = _k(tau=range(1, 13))
K_PD = _k(tau=[0, 1, 2, 3, 4, 6, 7, 11, 12])
K_EI = _k(tau=[0, 1, 2, 3, 5, 6, 8, 9, 10])
K_ENP = _k(tau=[*range(0, 7), *range(8, 14)])


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda."""
    return [por(A_cols, b) for b in B_cols]


def transpuesta(cols):
    """Las columnas de la transpuesta: las filas de la matriz."""
    return [list(f) for f in zip(*cols)]


def matriz(columnas, escala=ESC, h_buff=0.95, v_buff=0.62):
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


def con_nombre(tex, mob, colores, n, pos, font_size=42, ig=None):
    """«P = » delante de una matriz, con las letras en su color, centrado en pos. El rótulo es [0] y sus glifos
    [0][0]; el objeto, [1]. `ig`: el glifo del igual, que se pone a la altura del centro de la matriz (para los rótulos
    con un subíndice alto, cuyo centro no está a la altura de la letra)."""
    g = VGroup(colorea(tx(tex, font_size=font_size), colores, n), mob).arrange(RIGHT, buff=0.2).move_to(pos)
    if ig is not None:
        g[0].shift((mob.get_y() - g[0][0][ig].get_y())*UP)
    return g


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25, borde=None):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color (desde su centro, o desde el borde dado, para
    no pisar lo que tiene al otro lado), y lo de `atenua` se apaga mientras tanto. Devuelve copias del estado anterior;
    se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    k = {} if borde is None else {"about_edge": borde}
    escena.play(*[x.animate.scale(factor, **k) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_columna(m, j, color=COLOR_TAU):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def flecha_tau(op_tex, colores, n_op, font_size=60):
    """Un paso del esquema: una flecha con la transformación encima. Los n_op primeros glifos son la transformación
    (atributo `op`); el último, la punta de la flecha (atributo `punta`). Copia de L04-V04."""
    m = MathTex(r"\xrightarrow{" + op_tex + "}", tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) >= n_op + 2, (m.tex_string, len(m[0]))
    for k, c in colores.items():
        m[0][k].set_color(c)
    m.op, m.punta = VGroup(*m[0][:n_op]), m[0][-1]
    return m


def flecha_pr(a, i, font_size=60, nl=1):
    """El paso de una transformación de Tipo II. Copia de L04-V04."""
    return flecha_tau(t_pr(a, i), k_tau2(0, nl), 6 + nl, font_size)


def flecha_su(l, i, j, font_size=60, nl=1):
    """El paso de una transformación de Tipo I. Copia de L04-V04."""
    return flecha_tau(t_su(l, i, j), k_tau(0, nl), 8 + nl, font_size)


def esquema(piezas, y, buff=0.3, x=0):
    """Coloca en fila, centradas en x, las piezas de un esquema: matrices (su centro, a la altura y) y flechas de
    flecha_tau (su punta, a la altura y). Copia de L04-V04."""
    for k, pz in enumerate(piezas):
        if k:
            pz.next_to(piezas[k-1], RIGHT, buff=buff)
        ref = getattr(pz, "punta", pz)
        pz.shift([0, y - ref.get_y(), 0])
    VGroup(*piezas).set_x(x)
    return piezas


def viaja(escena, go, gd, pares, aparecen=(), arco=0, run_time=1.0, extra=(), todos=True):
    """Una fórmula nace de otra, glifo a glifo: pares = [(glifo de origen, glifo de destino)] (índices de go y gd);
    los glifos de `aparecen` surgen. Si dos glifos de origen van al mismo destino, el segundo viaja como copia y se
    retira. Con todos=True comprueba que cada glifo del destino tiene origen o aparece."""
    cubiertos = sorted({j for _, j in pares} | set(aparecen))
    assert not todos or cubiertos == list(range(len(gd))), (cubiertos, len(gd))
    vistos, sobran, anims = set(), [], []
    for i, j in pares:
        if j in vistos:
            viajero = go[i].copy(); sobran.append(viajero)
            anims.append(Transform(viajero, gd[j].copy(), path_arc=arco))
        else:
            vistos.add(j); anims.append(TransformFromCopy(go[i], gd[j], path_arc=arco))
    escena.play(*anims, *[FadeIn(gd[j]) for j in aparecen], *extra, run_time=run_time)
    escena.remove(*sobran)


def entero(escena, m):
    """Tras nacer glifo a glifo, la fórmula m (una MathTex) vuelve a estar en la escena como un solo objeto."""
    escena.remove(*m[0]); escena.add(m)


class Linea:
    """Una línea de cadena: una sola MathTex con sus colores por glifo. Si empieza por «=», su igual es el glifo 0."""
    def __init__(self, tex, colores, n, font_size=44):
        self.tex = colorea(tx(tex, font_size=font_size), colores, n)
        self.g = self.tex[0]
        self.igual = [0] if tex.startswith("=") else []


def nace_l(escena, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=0.9, tenue=False,
           con_moviles=(), arco=0):
    """Una línea nace de la anterior (L02-V02 y L02-V07). Índices de glifos de lo y ld. Primero lo que no cambia
    (fijos), que baja atenuado si tenue=True; en la marca viaja lo que el paso mueve (moviles, en arco si se da) y surge
    lo nuevo (aparecen). El igual llega con lo que el paso mueve, salvo que haya fijos sin atenuar. con_moviles:
    animaciones que van a la vez que lo que el paso mueve. Comprueba que cada glifo del destino tiene origen o aparece."""
    destino = list(range(len(ld.g)))
    igual = ld.igual
    cubiertos = sorted({j for _, j in fijos} | {j for _, j in moviles} | set(aparecen) | set(igual))
    assert cubiertos == destino, (sorted(set(destino) - set(cubiertos)), sorted(set(cubiertos) - set(destino)))
    if tenue:
        for _, j in fijos:
            ld.g[j].set_opacity(0.3)
    igual_ya = bool(fijos) and not tenue
    antes_ = [*extra, *[FadeIn(ld.g[j]) for j in (igual if igual_ya else [])],
              *[TransformFromCopy(lo.g[i], ld.g[j]) for i, j in fijos]]
    if antes_:
        escena.play(*antes_, run_time=t_fijos)
    enciende = ([] if igual_ya else [FadeIn(ld.g[j]) for j in igual]) + ([ld.g[j].animate.set_opacity(1) for _, j in fijos] if tenue else [])
    if marca is not None:
        escena.wait_until_bookmark(marca)
    vistos, sobran, anims = {j for _, j in fijos}, [], []
    for i, j in moviles:
        if j in vistos:   # dos glifos de origen se reúnen en uno: el segundo viaja como copia y se retira
            viajero = lo.g[i].copy(); sobran.append(viajero)
            anims.append(Transform(viajero, ld.g[j].copy(), path_arc=arco))
        else:
            vistos.add(j); anims.append(TransformFromCopy(lo.g[i], ld.g[j], path_arc=arco))
    escena.play(*anims, *enciende, *con_moviles, *[FadeIn(ld.g[j]) for j in aparecen], run_time=t_moviles)
    escena.remove(*sobran)


def entera(escena, linea):
    """Tras nacer glifo a glifo, la línea vuelve a estar en la escena como un solo objeto."""
    escena.remove(*linea.g); escena.add(linea.tex)


def coloca_cadena(lineas, y_sup=0.15, salto=0.7, sangria=0.6, x_izq=None):
    """La primera línea arriba y las siguientes (que empiezan por «=») sangradas. Centrada, o con el borde izquierdo
    en x_izq."""
    ancho = max(max(l.tex.width for l in lineas[1:]) + sangria, lineas[0].tex.width)
    x0 = -ancho/2 if x_izq is None else x_izq
    for k, l in enumerate(lineas):
        l.tex.move_to([0, y_sup - k*salto, 0]).align_to([x0 + (sangria if k else 0), 0, 0], LEFT)


def apila(lineas, refs, x_igual, ys):
    """Líneas que empiezan por «=», alineadas por su igual (en x_igual), cada una con la base de su glifo de referencia
    (una letra mayúscula: refs[k]) en la altura ys[k]. Para cadenas con subíndices altos, en las que el centro de la
    línea no está a la altura de las letras."""
    for l, r, y in zip(lineas, refs, ys):
        l.tex.shift([x_igual - l.g[0].get_x(), y - l.g[r].get_bottom()[1], 0])


def rotulo(t, linea, x, font_size=30):
    """El nombre de la regla de un paso, en gris, a la altura de la línea que nace con él y centrado en x."""
    return texto(t, font_size=font_size).move_to([x, linea.tex.get_y(), 0])


def paso_r(escena, lo, ld, rot, fijos=(), moviles=(), aparecen=(), marca=None, t_moviles=1.0, arco=0, extra=()):
    """Un paso con rótulo: al nombrar la regla aparece su rótulo y baja atenuado lo que no cambia; en la marca viaja
    lo que el paso mueve y llega el igual."""
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, extra=[FadeIn(rot), *extra], t_moviles=t_moviles,
           tenue=True, arco=arco)
    entera(escena, ld)

class L05_V03_InversaDeLasElementales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A1_COLS = suma_columna(A_COLS, *OP1)
        B1_COLS = multiplica_columna(A_COLS, *OP2)
        assert suma_columna(A1_COLS, *OP1I) == A_COLS and A1_COLS != A_COLS
        assert [[x//5 if c == 1 else x for x in col] for c, col in enumerate(B1_COLS)] == A_COLS and B1_COLS != A_COLS
        M = [matriz(c) for c in (A_COLS, A1_COLS, A_COLS)]
        N = [matriz(c) for c in (A_COLS, B1_COLS, A_COLS)]
        fl = [flecha_su(*OP1), flecha_su(*OP1I, nl=2), flecha_pr(*OP2), flecha_pr(r"\frac{1}{5}", 2, nl=3)]
        esquema([M[0], fl[0], M[1], fl[1], M[2]], 0.9)
        esquema([N[0], fl[2], N[1], fl[3], N[2]], -1.9)
        
        with self.voiceover(text=tr("""En este vídeo veremos que toda transformación elemental se puede deshacer con otra transformación elemental. De ahí deduciremos que las matrices elementales son invertibles, y también sus productos.""",
                                    """In this video we will see that every elementary operation can be undone by another elementary operation. From that we will deduce that elementary matrices are invertible, and so are their products.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz, y apliquemos una transformación elemental de Tipo uno: <bookmark mark='p'/> sumamos dos veces la primera columna <bookmark mark='r'/> a la tercera.""",
                                    """Take this matrix, and apply an elementary operation of Type one: <bookmark mark='p'/> we add twice the first column <bookmark mark='r'/> to the third.""")) as tracker:
            self.play(FadeIn(M[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            f1 = franja_columna(M[0], 0, COLOR_ESCALAR)
            self.play(FadeIn(fl[0], shift=0.3*RIGHT), FadeIn(f1), run_time=0.7)
            self.wait_until_bookmark("r")
            f3 = franja_columna(M[1], 2)
            self.play(FadeIn(M[1]), FadeIn(f3), run_time=0.7)
        self.play(FadeOut(f1), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para deshacer el cambio, <bookmark mark='p'/> sumamos ahora menos dos veces la primera columna a la tercera, <bookmark mark='r'/> y recuperamos la matriz inicial.""",
                                    """To undo the change, <bookmark mark='p'/> we now add minus twice the first column to the third, <bookmark mark='r'/> and we recover the original matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(fl[1], shift=0.3*RIGHT), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(FadeIn(M[2]), FadeOut(f3), run_time=0.7)
            self.play(Create(marco(M[0])), Create(marco(M[2])), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las transformaciones de Tipo dos multiplican una columna por un número distinto de cero. Si multiplicamos <bookmark mark='p'/> la segunda columna por cinco, <bookmark mark='q'/> basta multiplicarla después por un quinto <bookmark mark='r'/> para recuperar la matriz.""",
                                    """Operations of Type two multiply a column by a nonzero number. If we multiply <bookmark mark='p'/> the second column by five, <bookmark mark='q'/> it is enough to multiply it afterwards by one fifth <bookmark mark='r'/> to recover the matrix.""")) as tracker:
            self.play(FadeIn(N[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            f2 = franja_columna(N[1], 1)
            self.play(FadeIn(fl[2], shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(N[1]), FadeIn(f2), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(fl[3], shift=0.3*RIGHT), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(FadeIn(N[2]), FadeOut(f2), run_time=0.7)
            self.play(Create(marco(N[0])), Create(marco(N[2])), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Deshacer una transformación de Tipo I", "Undoing a Type I operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EN1, font_size=56), K_EN1, 22).move_to([-3.6, 2.05, 0])
        Eb = colorea(tx(EN1B, font_size=56), K_EN1B, 22).move_to([3.6, 2.05, 0])
        cond = tx(r"(j\ne i)", GRAY_A, 34).move_to([0, 2.05, 0])
        T0 = Linea(r"\VectC{A}{j}+\lambda\VectC{A}{i}+(-\lambda)\VectC{A}{i}", _k(a=[0, 5, 13], esc=[4, 10, 11]), 16)
        T1 = Linea(r"=\VectC{A}{j}+\big(\lambda+(-\lambda)\big)\VectC{A}{i}", _k(a=[1, 13], esc=[6, 9, 10]), 16)
        T2 = Linea(r"=\VectC{A}{j}+0\VectC{A}{i}", _k(a=[1, 6], esc=[5]), 9)
        T3 = Linea(r"=\VectC{A}{j}+\Vect{0}", _k(a=[1], v=[5]), 6)
        T4 = Linea(r"=\VectC{A}{j}", _k(a=[1]), 4)
        coloca_cadena([T0, T1, T2, T3, T4], y_sup=0.75, salto=0.75, x_izq=-6.3)
        XR = 3.3   # la columna de los rótulos
        r1 = rotulo(tr("distributiva respecto a la suma de escalares", "distributive property over scalar addition"), T1, XR)
        r2 = rotulo(tr("un número más su opuesto es cero", "a number plus its opposite is zero"), T2, XR).set_color(COLOR_REGLA)
        r3 = rotulo(tr("cero por un vector es el vector nulo", "zero times a vector is the zero vector"), T3, XR)
        r4 = rotulo(tr("sumar el vector nulo no cambia el vector", "adding the zero vector does not change the vector"), T4, XR)
        # T0 -> T1 (distributiva): la columna j se queda; los dos números se reúnen entre paréntesis y las dos columnas i, en una
        f01 = [(0, 1), (1, 2), (2, 3), (3, 4)]
        m01 = [(4, 6), (8, 7), (9, 8), (10, 9), (11, 10), (12, 11), (5, 13), (6, 14), (7, 15), (13, 13), (14, 14), (15, 15)]
        # T1 -> T2 (un número más su opuesto): lo de dentro de los paréntesis se funde en el cero
        f12, m12 = [(1, 1), (2, 2), (3, 3), (4, 4), (13, 6), (14, 7), (15, 8)], [(k, 5) for k in range(5, 13)]
        # T2 -> T3 (cero por un vector): el cero y la columna se funden en el vector nulo
        f23, m23 = [(1, 1), (2, 2), (3, 3), (4, 4)], [(5, 5), (6, 5), (7, 5), (8, 5)]
        # T3 -> T4 (sumar el vector nulo): la columna j baja sola
        f34 = [(1, 1), (2, 2), (3, 3)]
        
        with self.voiceover(text=tr("""Vamos a demostrar que toda transformación de Tipo uno se deshace así. Si aplicamos a una matriz <bookmark mark='u'/> una transformación de Tipo uno, <bookmark mark='d'/> y después la misma con el número opuesto, <bookmark mark='a'/> recuperamos la matriz.""",
                                    """We are going to prove that every operation of Type one is undone this way. If we apply to a matrix <bookmark mark='u'/> an operation of Type one, <bookmark mark='d'/> and then the same one with the opposite number, <bookmark mark='a'/> we recover the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("u")
            self.play(FadeIn(VGroup(*E[0][0:10])), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*E[0][10:20])), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*E[0][20:22])), FadeIn(cond), run_time=0.6)
        entero(self, E)
        self.wait(0.8)
        
        # la columna j-ésima tras las dos transformaciones, pieza a pieza
        with self.voiceover(text=tr("""La única columna que cambia es <bookmark mark='c'/> la del último índice. <bookmark mark='p'/> La primera transformación le suma un múltiplo de otra columna. <bookmark mark='s'/> La segunda le suma la misma columna, que no ha cambiado, multiplicada por el número opuesto.""",
                                    """The only column that changes is <bookmark mark='c'/> the one with the last index. <bookmark mark='p'/> The first operation adds to it a multiple of another column. <bookmark mark='s'/> The second adds to it the same column, which has not changed, multiplied by the opposite number.""")) as tracker:
            self.wait_until_bookmark("c")
            js = [E[0][8], E[0][18]]
            antes = destaca(self, js, factor=1.6)
            self.play(FadeIn(VGroup(*T0.g[0:3])), run_time=0.5)
            self.wait_until_bookmark("p")
            suelta(self, js, antes)
            self.play(FadeIn(VGroup(*T0.g[3:8])), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*T0.g[8:16])), run_time=0.6)
        entera(self, T0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad distributiva respecto a la suma de escalares, <bookmark mark='l1'/> podemos sacar la columna como factor común.""",
                                    """By the distributive property over scalar addition, <bookmark mark='l1'/> we can factor out the column.""")) as tracker:
            paso_r(self, T0, T1, r1, f01, m01, [5, 12], marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Sumar un número y su opuesto <bookmark mark='l2'/> da cero.""",
                                    """Adding a number and its opposite <bookmark mark='l2'/> gives zero.""")) as tracker:
            paso_r(self, T1, T2, r2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un vector multiplicado por cero <bookmark mark='l3'/> es el vector nulo, y sumar el vector nulo <bookmark mark='l4'/> no cambia la columna.""",
                                    """A vector multiplied by zero <bookmark mark='l3'/> is the zero vector, and adding the zero vector <bookmark mark='l4'/> does not change the column.""")) as tracker:
            paso_r(self, T2, T3, r3, f23, m23, marca="l3")
            paso_r(self, T3, T4, r4, f34, [], marca="l4")
        self.wait(1.0)
        
        # los dos extremos de la cadena y, sin pausa, la conclusión; el enunciado se destaca en su palabra
        ext = [VGroup(*T0.g[0:3]), VGroup(*T4.g[1:4])]
        antes = destaca(self, ext, factor=1.25)
        with self.voiceover(text=tr("""La columna vuelve a ser la del principio, <bookmark mark='e'/> así que las dos transformaciones, una tras otra, dejan la matriz como estaba. <bookmark mark='o'/> En el otro orden ocurre lo mismo: basta cambiar el número por su opuesto.""",
                                    """The column is again the one we started with, <bookmark mark='e'/> so the two operations, one after the other, leave the matrix as it was. <bookmark mark='o'/> In the other order the same thing happens: we just replace the number with its opposite.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(E)), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(FadeIn(Eb), run_time=0.7)
            self.play(Create(marco(Eb)), run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Deshacer una transformación de Tipo II", "Undoing a Type II operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EN2, font_size=56), K_EN2, 19).move_to([-3.6, 2.0, 0])
        Eb = colorea(tx(EN2B, font_size=56), K_EN2B, 19).move_to([3.6, 2.0, 0])
        cond = tx(r"(\alpha\ne 0)", GRAY_A, 34).move_to([0, 2.0, 0])
        U0 = Linea(r"\tfrac{1}{\alpha}\big(\alpha\VectC{A}{i}\big)", _k(a=[5], esc=[0, 1, 2, 4]), 9, 48)
        U1 = Linea(r"=\big(\tfrac{1}{\alpha}\alpha\big)\VectC{A}{i}", _k(a=[7], esc=[2, 3, 4, 5]), 10, 48)
        U2 = Linea(r"=1\VectC{A}{i}", _k(a=[2], esc=[1]), 5, 48)
        U3 = Linea(r"=\VectC{A}{i}", _k(a=[1]), 4, 48)
        coloca_cadena([U0, U1, U2, U3], y_sup=0.6, salto=0.8, x_izq=-5.6)
        XR = 2.6
        r1 = rotulo(tr("asociativa del producto por escalares", "associative property of scalar multiplication"), U1, XR)
        r2 = rotulo(tr("un número por su inverso es uno", "a number times its inverse is one"), U2, XR).set_color(COLOR_REGLA)
        r3 = rotulo(tr("multiplicar por uno no cambia el vector", "multiplying by one does not change the vector"), U3, XR)
        # U0 -> U1 (asociativa): solo se desplazan los paréntesis
        f01, m01 = [(0, 2), (1, 3), (2, 4), (4, 5), (5, 7), (6, 8), (7, 9)], [(3, 1), (8, 6)]
        # U1 -> U2 (un número por su inverso): lo de dentro de los paréntesis se funde en el uno
        f12, m12 = [(7, 2), (8, 3), (9, 4)], [(k, 1) for k in range(1, 7)]
        # U2 -> U3 (multiplicar por uno): la columna baja sola
        f23 = [(2, 1), (3, 2), (4, 3)]
        
        with self.voiceover(text=tr("""Las transformaciones de Tipo dos se deshacen de forma parecida. Si multiplicamos <bookmark mark='u'/> una columna por un número distinto de cero, <bookmark mark='d'/> y después por su inverso, <bookmark mark='a'/> recuperamos la matriz.""",
                                    """Operations of Type two are undone in a similar way. If we multiply <bookmark mark='u'/> a column by a nonzero number, <bookmark mark='d'/> and then by its inverse, <bookmark mark='a'/> we recover the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("u")
            self.play(FadeIn(VGroup(*E[0][0:8])), FadeIn(cond), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*E[0][8:17])), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*E[0][17:19])), run_time=0.6)
        entero(self, E)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Solo cambia esa columna. <bookmark mark='p'/> La primera transformación la multiplica por el número, <bookmark mark='s'/> y la segunda multiplica el resultado por su inverso.""",
                                    """Only that column changes. <bookmark mark='p'/> The first operation multiplies it by the number, <bookmark mark='s'/> and the second multiplies the result by its inverse.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*U0.g[4:8])), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*U0.g[0:4], U0.g[8])), run_time=0.6)
        entera(self, U0)
        self.wait(0.8)
        
        # la expresión ya está en pantalla: una sola pausa, sin pista
        caja = marco(U0.tex)
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\tfrac{1}{\alpha}\big(\alpha\VectC{A}{i}\big)=\VectC{A}{i}$.",
                                             r"Prove that $\tfrac{1}{\alpha}\big(\alpha\VectC{A}{i}\big)=\VectC{A}{i}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el resultado es la columna inicial.",
                                                 "Pause the video and try to prove that the result is the original column."),
                               al_invitar=lambda: self.play(Create(caja), run_time=0.8))
        self.play(FadeOut(caja), run_time=0.5)
        
        with self.voiceover(text=tr("""Por la propiedad asociativa del producto por escalares <bookmark mark='l1'/> podemos desplazar los paréntesis.""",
                                    """By the associative property of scalar multiplication <bookmark mark='l1'/> we can move the parentheses.""")) as tracker:
            paso_r(self, U0, U1, r1, f01, m01, marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un número por su inverso <bookmark mark='l2'/> es uno, y multiplicar por uno <bookmark mark='l3'/> no cambia el vector.""",
                                    """A number times its inverse <bookmark mark='l2'/> is one, and multiplying by one <bookmark mark='l3'/> does not change the vector.""")) as tracker:
            paso_r(self, U1, U2, r2, f12, m12, marca="l2")
            paso_r(self, U2, U3, r3, f23, [], marca="l3")
        self.wait(1.0)
        
        ext = [VGroup(*U0.g[5:8]), VGroup(*U3.g[1:4])]
        antes = destaca(self, ext, factor=1.25)
        with self.voiceover(text=tr("""Recuperamos la columna, <bookmark mark='e'/> y con ella la matriz. <bookmark mark='o'/> En el otro orden ocurre lo mismo.""",
                                    """We recover the column, <bookmark mark='e'/> and with it the matrix. <bookmark mark='o'/> In the other order the same thing happens.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(E)), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(FadeIn(Eb), run_time=0.6)
            self.play(Create(marco(Eb)), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multiplicar una columna por cero, en cambio, no se puede deshacer: el cero no tiene inverso. Por eso las transformaciones de Tipo dos <bookmark mark='c'/> excluyen el cero.""",
                                    """Multiplying a column by zero, on the other hand, cannot be undone: zero has no inverse. That is why operations of Type two <bookmark mark='c'/> exclude zero.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(cond.animate.set_color(COLOR_ESCALAR).scale(1.5), run_time=0.4)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La transformación inversa", "The inverse operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        TI = tx(r"\InvOEg", COLOR_TAU, 60).move_to([0.4, 2.1, 0])
        I1 = colorea(tx(INV1, font_size=42), K_INV1, 24).move_to([-3.9, 2.0, 0])
        I2 = colorea(tx(INV2, font_size=42), K_INV2, 21).move_to([4.2, 2.0, 0])
        L1 = colorea(tx(G1, font_size=54), K_G1, 13).move_to([0, 0.65, 0])
        L2 = colorea(tx(G2, font_size=46), K_G2, 25).move_to([0, -0.5, 0])
        L3 = colorea(tx(G3, font_size=46), K_G3, 23).move_to([0, -1.6, 0])
        L4 = colorea(tx(G4, font_size=54), K_G4, 11).move_to([0, -2.85, 0])
        # L1 -> L2: cada letra baja a su sitio; los paréntesis y las identidades de las matrices elementales surgen
        p12 = [(0, 0), (1, 3), (2, 7), (3, 8), (4, 9), (5, 11), (6, 12), (7, 15), (8, 16), (9, 17), (10, 21), (11, 23), (12, 24)]
        a12 = [1, 2, 4, 5, 6, 10, 13, 14, 18, 19, 20, 22]
        # L2 -> L3 (la matriz es la identidad): los dos productos bajan sin la matriz; la del final se convierte en la identidad
        p23 = [*[(1 + d, d) for d in range(10)], (11, 10), *[(13 + d, 11 + d) for d in range(10)], (23, 21), (24, 22)]
        # L3 -> L4: la primera matriz elemental recibe el exponente; la segunda pierde los paréntesis
        p34, a34 = [(0, 0), (1, 1), (2, 2), (3, 3), (5, 7), (6, 8), (7, 9), (8, 10)], [4, 5, 6]
        # el ejemplo: las matrices elementales de las dos transformaciones de la escena 1
        E1_COLS, E2_COLS = suma_columna(identidad(3), *OP1), suma_columna(identidad(3), *OP1I)
        assert producto(E1_COLS, E2_COLS) == identidad(3) == producto(E2_COLS, E1_COLS)
        N1, N2, N3, ig = matriz(E1_COLS, 0.6), matriz(E2_COLS, 0.6), matriz(identidad(3), 0.6), tx("=")
        VGroup(N1, N2, ig, N3).arrange(RIGHT, buff=0.3).move_to([0, 0.2, 0])
        N1.get_columns()[2][0].set_color(COLOR_ESCALAR); N2.get_columns()[2][0].set_color(COLOR_ESCALAR)
        n1 = elem_su(*OP1, font_size=38).next_to(N1, DOWN, buff=0.2)
        n2 = elem_su(*OP1I, font_size=38, nl=2).next_to(N2, DOWN, buff=0.2)
        
        with self.voiceover(text=tr("""Así pues, toda transformación elemental tiene otra que la deshace. La llamamos su transformación inversa, <bookmark mark='n'/> y la escribimos con el exponente menos uno. <bookmark mark='u'/> La inversa de una transformación de Tipo uno tiene el número opuesto, <bookmark mark='d'/> y la de una de Tipo dos, el número inverso.""",
                                    """So every elementary operation has another one that undoes it. We call it its inverse operation, <bookmark mark='n'/> and we write it with the exponent minus one. <bookmark mark='u'/> The inverse of an operation of Type one has the opposite number, <bookmark mark='d'/> and the inverse of one of Type two has the inverse number.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("n")
            self.play(FadeIn(TI, scale=1.3), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(I1), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(I2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Aplicar a una matriz una transformación y después su inversa, <bookmark mark='p'/> o primero la inversa y después la transformación, <bookmark mark='a'/> deja la matriz como estaba.""",
                                    """Applying to a matrix an operation and then its inverse, <bookmark mark='p'/> or first the inverse and then the operation, <bookmark mark='a'/> leaves the matrix as it was.""")) as tracker:
            self.play(FadeIn(VGroup(*L1[0][0:5])), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*L1[0][5:11])), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*L1[0][11:13])), run_time=0.5)
        entero(self, L1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya sabemos que transformar las columnas de una matriz <bookmark mark='m'/> es multiplicarla, por la derecha, por matrices elementales: una por cada transformación.""",
                                    """We already know that operating on the columns of a matrix <bookmark mark='m'/> is the same as multiplying it, on the right, by elementary matrices: one for each operation.""")) as tracker:
            self.wait_until_bookmark("m")
            viaja(self, L1[0], L2[0], p12, a12, run_time=1.3)
        entero(self, L2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si esa matriz es la identidad, <bookmark mark='i'/> nos queda que el producto de las dos matrices elementales, en cualquier orden, es la identidad.""",
                                    """If that matrix is the identity, <bookmark mark='i'/> we are left with this: the product of the two elementary matrices, in either order, is the identity.""")) as tracker:
            las_A = [L2[0][0], L2[0][12], L2[0][24]]
            antes = destaca(self, las_A, factor=1.3)
            self.wait_until_bookmark("i")
            suelta(self, las_A, antes)
            viaja(self, L2[0], L3[0], p23, run_time=1.2)
        entero(self, L3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Eso es justo la definición de matriz inversa. Por tanto, toda matriz elemental es invertible, <bookmark mark='f'/> y su inversa es la matriz elemental de la transformación inversa.""",
                                    """That is exactly the definition of the inverse matrix. Therefore every elementary matrix is invertible, <bookmark mark='f'/> and its inverse is the elementary matrix of the inverse operation.""")) as tracker:
            self.wait_until_bookmark("f")
            viaja(self, L3[0], L4[0], p34, a34, run_time=1.0)
            entero(self, L4)
            self.play(Create(marco(L4)), run_time=0.6)
        self.wait(1.2)
        self.play(*[FadeOut(x) for x in (L1, L2, L3)], run_time=0.6)
        
        # el ejemplo: las dos matrices elementales de la escena 1
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='u'/> la matriz elemental de la primera transformación de este vídeo, <bookmark mark='d'/> y la de su transformación inversa, <bookmark mark='i'/> son inversas una de la otra: su producto es la identidad.""",
                                    """For example, <bookmark mark='u'/> the elementary matrix of the first operation in this video, <bookmark mark='d'/> and that of its inverse operation, <bookmark mark='i'/> are inverses of each other: their product is the identity.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(N1), FadeIn(n1), run_time=0.7)
            self.wait_until_bookmark("d")
            self.play(FadeIn(N2), FadeIn(n2), run_time=0.7)
            self.wait_until_bookmark("i")
            self.play(FadeIn(ig), FadeIn(N3), run_time=0.7)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Deshacer una secuencia", "Undoing a sequence"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S1_COLS = suma_columna(S_COLS, *SQ1)
        S2_COLS = multiplica_columna(S1_COLS, *SQ2)
        assert [[x//3 if c == 1 else x for x in col] for c, col in enumerate(S2_COLS)] == S1_COLS and suma_columna(S1_COLS, -2, 1, 2) == S_COLS
        T0, T1, T2 = [matriz(c) for c in (S_COLS, S1_COLS, S2_COLS)]
        B2, B1, B0 = [matriz(c) for c in (S2_COLS, S1_COLS, S_COLS)]
        f1, f2 = flecha_su(*SQ1), flecha_pr(*SQ2)
        f3, f4 = flecha_pr(r"\frac{1}{3}", 2, nl=3), flecha_su(-2, 1, 2, nl=2)
        esquema([T0, f1, T1, f2, T2], 1.55)      # la ida
        esquema([B2, f3, B1, f4, B0], -0.8)      # la vuelta: empieza en la última matriz de la ida
        F = colorea(tx(SEQ, font_size=54), K_SEQ, 23).move_to([0, -2.75, 0])
        
        with self.voiceover(text=tr("""Veamos ahora la manera de deshacer varias transformaciones seguidas. Tomemos <bookmark mark='m'/> esta matriz. <bookmark mark='u'/> Primero sumamos dos veces la primera columna a la segunda, <bookmark mark='d'/> y después multiplicamos la segunda columna por tres.""",
                                    """Now let us see how to undo several operations in a row. Take <bookmark mark='m'/> this matrix. <bookmark mark='u'/> First we add twice the first column to the second, <bookmark mark='d'/> and then we multiply the second column by three.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("m")
            self.play(FadeIn(T0), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(T1), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(f2, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(T2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para volver atrás, <bookmark mark='u'/> deshacemos primero la última transformación: multiplicamos la segunda columna por un tercio. <bookmark mark='d'/> Después deshacemos la primera, <bookmark mark='r'/> y recuperamos la matriz inicial.""",
                                    """To go back, <bookmark mark='u'/> we first undo the last operation: we multiply the second column by one third. <bookmark mark='d'/> Then we undo the first one, <bookmark mark='r'/> and we recover the original matrix.""")) as tracker:
            self.play(TransformFromCopy(T2, B2), run_time=0.8)
            self.wait_until_bookmark("u")
            antes = destaca(self, [f2.op], factor=1.25)
            self.play(FadeIn(f3, shift=0.3*RIGHT), run_time=0.7)
            self.play(FadeIn(B1), run_time=0.5)
            suelta(self, [f2.op], antes)
            self.wait_until_bookmark("d")
            antes = destaca(self, [f1.op], factor=1.25)
            self.play(FadeIn(f4, shift=0.3*RIGHT), run_time=0.7)
            self.play(FadeIn(B0), run_time=0.5)
            suelta(self, [f1.op], antes)
            self.wait_until_bookmark("r")
            self.play(Create(marco(T0)), Create(marco(B0)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las transformaciones se deshacen en el orden contrario al que se hicieron. <bookmark mark='f'/> Así, la inversa de una secuencia de transformaciones es la secuencia de las inversas, en el orden contrario.""",
                                    """Operations are undone in the reverse of the order in which they were done. <bookmark mark='f'/> So the inverse of a sequence of operations is the sequence of the inverses, in reverse order.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(VGroup(*F[0][0:11])), run_time=0.7)
            viaja(self, F[0], F[0], [(6, 12), (7, 15), (9, 13), (10, 14), (3, 16), (4, 17), (5, 18), (1, 19), (2, 22), (9, 20), (10, 21)],
                  [11], arco=-PI/2, run_time=1.3, todos=False)
        entero(self, F)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Producto de matrices elementales", "Product of elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        P0 = colorea(tx(PE0, font_size=46), K_PE0, 24).move_to([0, 1.9, 0]).align_to([-6.3, 0, 0], LEFT)
        P1 = colorea(tx(PE1, font_size=46), K_PE1, 21).move_to([0, 0.55, 0]).align_to([-6.3, 0, 0], LEFT)
        P2 = colorea(tx(PE2, font_size=46), K_PE2, 18).move_to([0, -0.55, 0])
        P3 = colorea(tx(PE3, font_size=46), K_PE3, 13).move_to([0, -1.6, 0])
        for p in (P2, P3):   # alineadas por el igual con la línea anterior
            p.shift((P1[0][3].get_x() - p[0][0].get_x())*RIGHT)
        XR = 3.5
        r1 = texto(tr("inversa de un producto", "inverse of a product"), 30).move_to([XR, P1.get_y(), 0])
        r2 = texto(tr("inversa de una matriz elemental", "inverse of an elementary matrix"), 30).move_to([XR, P2.get_y(), 0])
        r3 = texto(tr("producto de matrices elementales", "product of elementary matrices"), 30).move_to([XR, P3.get_y(), 0])
        FIN = texto(tr("Todo producto de matrices elementales es invertible, y su inversa es otro producto de matrices elementales.",
                       "Every product of elementary matrices is invertible, and its inverse is another product of elementary matrices."), 34, WHITE)
        FIN.scale_to_fit_width(min(FIN.width, 12.6)).move_to([0, -2.95, 0])
        # P0 -> P1 (inversa de un producto): los factores se cruzan y cada uno recibe el exponente
        p01 = [(0, 0), *[(19 + d, 4 + d) for d in range(5)], *[(16 + d, 11 + d) for d in range(3)], *[(11 + d, 14 + d) for d in range(5)]]
        a01 = [1, 2, 3, 9, 10, 19, 20]
        # P1 -> P2 (inversa de una matriz elemental): el exponente de cada factor pasa a su transformación
        p12 = [(4, 1), (5, 2), (6, 3), (9, 4), (10, 5), (7, 6), (8, 7), (11, 8), (12, 9), (13, 10),
               (14, 11), (15, 12), (16, 13), (19, 14), (20, 15), (17, 16), (18, 17)]
        # P2 -> P3 (producto de matrices elementales): una sola identidad con la secuencia de las inversas
        p23 = [(2, 1), (12, 1), (3, 2), (4, 3), (5, 4), (6, 5), (8, 6), (9, 7), (10, 8), (13, 9), (14, 10), (15, 11), (16, 12)]
        
        with self.voiceover(text=tr("""Aplicar una secuencia de transformaciones elementales <bookmark mark='i'/> a la matriz identidad <bookmark mark='p'/> da un producto de matrices elementales: una por cada transformación.""",
                                    """Applying a sequence of elementary operations <bookmark mark='i'/> to the identity matrix <bookmark mark='p'/> gives a product of elementary matrices: one for each operation.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(*P0[0][0:10])), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*P0[0][10:24])), run_time=0.7)
        entero(self, P0)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Cada matriz elemental es invertible. Y ya demostramos que un producto de matrices invertibles <bookmark mark='l1'/> es invertible, y que su inversa es el producto de las inversas en el orden contrario.""",
                                    """Each elementary matrix is invertible. And we have already proved that a product of invertible matrices <bookmark mark='l1'/> is invertible, and that its inverse is the product of the inverses in reverse order.""")) as tracker:
            factores = [VGroup(*P0[0][11:16]), VGroup(*P0[0][19:24])]
            antes = destaca(self, factores, factor=1.15)
            self.wait(1.2)
            suelta(self, factores, antes)
            self.wait_until_bookmark("l1")
            self.play(FadeIn(r1), run_time=0.4)
            viaja(self, P0[0], P1[0], p01, a01, arco=-PI/2, run_time=1.4)
        entero(self, P1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La inversa de cada matriz elemental <bookmark mark='l2'/> es la matriz elemental de la transformación inversa.""",
                                    """The inverse of each elementary matrix <bookmark mark='l2'/> is the elementary matrix of the inverse operation.""")) as tracker:
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("l2")
            viaja(self, P1[0], P2[0], p12, [0], run_time=1.2)
        entero(self, P2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y ese producto <bookmark mark='l3'/> es la matriz que se obtiene al aplicar a la identidad la secuencia inversa.""",
                                    """And that product <bookmark mark='l3'/> is the matrix we get by applying the inverse sequence to the identity.""")) as tracker:
            self.play(FadeIn(r3), run_time=0.5)
            self.wait_until_bookmark("l3")
            viaja(self, P2[0], P3[0], p23, [0], run_time=1.2)
        entero(self, P3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, todo producto de matrices elementales es invertible, <bookmark mark='t'/> y su inversa es otro producto de matrices elementales.""",
                                    """So every product of elementary matrices is invertible, <bookmark mark='t'/> and its inverse is another product of elementary matrices.""")) as tracker:
            self.play(FadeIn(FIN), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(Create(marco(FIN)), run_time=0.7)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices de permutación", "Permutation matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        Pt_COLS = transpuesta(P_COLS)
        assert producto(P_COLS, Pt_COLS) == identidad(3) == producto(Pt_COLS, P_COLS) and Pt_COLS != P_COLS
        assert sorted(P_COLS) == sorted(identidad(3))   # es la identidad con las columnas reordenadas
        nP = con_nombre(r"\MP=", matriz(P_COLS, 0.6), _k(tau=range(5)), 6, [-3.4, 1.2, 0], ig=5)
        nPt = con_nombre(r"\MP^\T=", matriz(Pt_COLS, 0.6), _k(tau=range(6)), 7, [3.4, 1.2, 0], ig=6)
        nPr = con_nombre(r"\MP\,\MP^\T=", matriz(identidad(3), 0.6), _k(tau=range(11)), 12, [0, -1.5, 0], ig=11)
        gP, gPt = nP[0][0], nPt[0][0]
        E = colorea(tx(ENP, font_size=52), K_ENP, 14).move_to([0, 2.3, 0])
        D = colorea(tx(PD, font_size=44), K_PD, 13).move_to([-3.5, 1.1, 0])
        S = colorea(tx(EI, font_size=44), K_EI, 11).move_to([3.5, 1.1, 0])
        Z0 = Linea(r"\Inv{\MP}", _k(tau=range(7)), 7)
        Z1 = Linea(r"=\Invp{\Mat[1]{E}\cdots\Mat[k]{E}}", _k(tau=[2, 3, 7, 8]), 12)
        Z2 = Linea(r"=\InvMat[k]{E}\cdots\InvMat[1]{E}", _k(tau=[1, 2, 3, 4, 8, 9, 10, 11]), 12)
        Z3 = Linea(r"=\MatT[k]{E}\cdots\MatT[1]{E}", _k(tau=[1, 2, 3, 7, 8, 9]), 10)
        Z4 = Linea(r"=\big(\Mat[1]{E}\cdots\Mat[k]{E}\big)^\T", _k(tau=[2, 3, 7, 8]), 11)
        Z5 = Linea(r"=\MP^\T", _k(tau=range(1, 7)), 7)
        YS = [-0.15 - 0.72*k for k in range(5)]   # la base de las letras de cada línea
        X_IG = -3.9
        apila([Z1, Z2, Z3, Z4, Z5], [2, 1, 1, 2, 1], X_IG, YS)
        Z0.tex.shift([X_IG - 0.45 - Z0.tex.get_right()[0], YS[0] - Z0.g[0].get_bottom()[1], 0])
        XR = 3.0
        r1 = rotulo(tr("producto de matrices de intercambio", "product of interchange matrices"), Z1, XR)
        r2 = rotulo(tr("inversa de un producto", "inverse of a product"), Z2, XR)
        r3 = rotulo(tr("la inversa de cada una es su transpuesta", "the inverse of each one is its transpose"), Z3, XR)
        r4 = rotulo(tr("transpuesta de un producto", "transpose of a product"), Z4, XR)
        r5 = rotulo(tr("producto de matrices de intercambio", "product of interchange matrices"), Z5, XR)
        # Z1 -> Z2 (inversa de un producto): los factores se cruzan y cada uno recibe el exponente; los paréntesis no bajan
        m12 = [(2, 8), (3, 11), (4, 5), (5, 6), (6, 7), (7, 1), (8, 4), (10, 2), (11, 3), (10, 9), (11, 10)]
        # Z2 -> Z3 (la inversa de cada una es su transpuesta): las letras se quedan; cada exponente se convierte en una T
        f23, m23 = [(1, 1), (4, 3), (5, 4), (6, 5), (7, 6), (8, 7), (11, 9)], [(2, 2), (3, 2), (9, 8), (10, 8)]
        # Z3 -> Z4 (transpuesta de un producto): los factores se cruzan otra vez; las dos T se reúnen fuera de los paréntesis
        m34 = [(1, 7), (3, 8), (4, 4), (5, 5), (6, 6), (7, 2), (9, 3), (2, 10), (8, 10)]
        # Z4 -> Z5 (producto de matrices de intercambio): el producto se funde en la matriz de permutación; la T se queda
        f45, m45 = [(10, 6)], [(2, 1), (7, 2), (3, 3), (4, 4), (5, 4), (6, 4), (8, 5)]
        
        with self.voiceover(text=tr("""Hay matrices cuya inversa se conoce sin hacer ninguna cuenta: las matrices de permutación. <bookmark mark='p'/> Una matriz de permutación es la matriz identidad con las columnas reordenadas. <bookmark mark='t'/> Esta es su transpuesta, <bookmark mark='i'/> y el producto de las dos es la identidad.""",
                                    """There are matrices whose inverse is known without doing any computation: permutation matrices. <bookmark mark='p'/> A permutation matrix is the identity matrix with its columns reordered. <bookmark mark='t'/> This is its transpose, <bookmark mark='i'/> and the product of the two is the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("p")
            self.play(FadeIn(nP), run_time=0.7)
            self.wait_until_bookmark("t")
            self.play(*[TransformFromCopy(gP[k], gPt[k]) for k in range(5)], FadeIn(gPt[5]), FadeIn(gPt[6]), FadeIn(nPt[1]), run_time=0.8)
            self.wait_until_bookmark("i")
            gPr = nPr[0][0]
            self.play(*[TransformFromCopy(gP[k], gPr[k]) for k in range(5)], *[TransformFromCopy(gPt[k], gPr[5 + k]) for k in range(6)],
                      FadeIn(gPr[11]), run_time=0.8)
            self.play(FadeIn(nPr[1]), run_time=0.6)
        self.wait(1.2)
        self.play(*[FadeOut(x) for x in (nP, nPt, nPr)], run_time=0.6)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre siempre: <bookmark mark='e'/> la inversa de una matriz de permutación es su transpuesta.""",
                                    """We are going to prove that this always happens: <bookmark mark='e'/> the inverse of a permutation matrix is its transpose.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Reordenar las columnas es hacer varios intercambios seguidos, así que una matriz de permutación <bookmark mark='d'/> es un producto de matrices de intercambio.""",
                                    """Reordering the columns means doing several interchanges in a row, so a permutation matrix <bookmark mark='d'/> is a product of interchange matrices.""")) as tracker:
            self.play(FadeIn(VGroup(*D[0][0:5])), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*D[0][5:13])), run_time=0.7)
        entero(self, D)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Intercambiar dos veces las mismas columnas nos deja como al principio. Por tanto, <bookmark mark='v'/> la inversa de una matriz de intercambio es ella misma. <bookmark mark='s'/> Además es simétrica: coincide con su transpuesta.""",
                                    """Interchanging the same two columns twice leaves the matrix as it was at the start. Therefore <bookmark mark='v'/> the inverse of an interchange matrix is the matrix itself. <bookmark mark='s'/> It is also symmetric: it is equal to its transpose.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(VGroup(*S[0][0:7])), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*S[0][7:11])), run_time=0.7)
        entero(self, S)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Partimos <bookmark mark='z'/> de la inversa de la matriz de permutación, <bookmark mark='l1'/> que es la inversa de un producto de matrices de intercambio.""",
                                    """We start <bookmark mark='z'/> from the inverse of the permutation matrix, <bookmark mark='l1'/> which is the inverse of a product of interchange matrices.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(*[TransformFromCopy(E[0][k], Z0.g[k]) for k in range(7)], run_time=0.8)
            entera(self, Z0)
            self.wait_until_bookmark("l1")
            self.play(FadeIn(r1), *[TransformFromCopy(D[0][6 + k], Z1.g[2 + k]) for k in range(7)],
                      TransformFromCopy(Z0.g[5], Z1.g[10]), TransformFromCopy(Z0.g[6], Z1.g[11]),
                      *[FadeIn(Z1.g[k]) for k in (0, 1, 9)], run_time=1.1)
            entera(self, Z1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La inversa de un producto <bookmark mark='l2'/> es el producto de las inversas, en el orden contrario.""",
                                    """The inverse of a product <bookmark mark='l2'/> is the product of the inverses, in reverse order.""")) as tracker:
            paso_r(self, Z1, Z2, r2, [], m12, marca="l2", t_moviles=1.3, arco=-PI/2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La inversa de cada matriz de intercambio <bookmark mark='l3'/> es su transpuesta.""",
                                    """The inverse of each interchange matrix <bookmark mark='l3'/> is its transpose.""")) as tracker:
            paso_r(self, Z2, Z3, r3, f23, m23, marca="l3", extra=[Indicate(S, color=None, scale_factor=1.12)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el producto de las transpuestas <bookmark mark='l4'/> es la transpuesta del producto, otra vez en el orden contrario.""",
                                    """And the product of the transposes <bookmark mark='l4'/> is the transpose of the product, again in reverse order.""")) as tracker:
            paso_r(self, Z3, Z4, r4, [], m34, [1, 9], marca="l4", t_moviles=1.3, arco=-PI/2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Dentro de los paréntesis vuelve a estar <bookmark mark='l5'/> la matriz de permutación.""",
                                    """Inside the parentheses we have, once again, <bookmark mark='l5'/> the permutation matrix.""")) as tracker:
            paso_r(self, Z4, Z5, r5, f45, m45, marca="l5", extra=[Indicate(D, color=None, scale_factor=1.12)])
        self.wait(1.0)
        
        # los dos extremos de la cadena y, sin pausa, la conclusión
        ext = [Z0.tex, VGroup(*Z5.g[1:7])]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Así pues, <bookmark mark='e'/> la inversa de una matriz de permutación es su transpuesta.""",
                                    """So <bookmark mark='e'/> the inverse of a permutation matrix is its transpose.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = colorea(tx(INV1, font_size=42), K_INV1, 24)
        f2 = colorea(tx(INV2, font_size=42), K_INV2, 21)
        f3 = colorea(tx(G4, font_size=46), K_G4, 11)
        f4 = colorea(tx(SEQ, font_size=46), K_SEQ, 23)
        f5 = colorea(tx(ENP, font_size=46), K_ENP, 14)
        rotulos = [tr("inversa de una transformación de Tipo I: el número opuesto", "inverse of a Type I operation: the opposite number"),
                   tr("inversa de una transformación de Tipo II: el número inverso", "inverse of a Type II operation: the inverse number"),
                   tr("la inversa de una matriz elemental es otra matriz elemental", "the inverse of an elementary matrix is another elementary matrix"),
                   tr("una secuencia se deshace en el orden contrario", "a sequence is undone in reverse order"),
                   tr("la inversa de una matriz de permutación es su transpuesta", "the inverse of a permutation matrix is its transpose")]
        filas = []
        for f, r, y in zip((f1, f2, f3, f4, f5), rotulos, (2.2, 1.1, 0.0, -1.1, -2.2)):
            f.move_to([-3.7, y, 0])
            t = texto(r, font_size=30)
            t.scale_to_fit_width(min(t.width, 6.0)).move_to([3.2, y, 0])
            filas.append(VGroup(f, t))
        
        with self.voiceover(text=tr("""Resumamos. Toda transformación elemental tiene una inversa, que la deshace: <bookmark mark='a'/> la de Tipo uno, con el número opuesto, <bookmark mark='a2'/> y la de Tipo dos, con el número inverso.""",
                                    """Let us sum up. Every elementary operation has an inverse, which undoes it: <bookmark mark='a'/> for Type one, with the opposite number, <bookmark mark='a2'/> and for Type two, with the inverse number.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.7)
            self.wait_until_bookmark("a2")
            self.play(FadeIn(filas[1]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Toda matriz elemental es invertible, <bookmark mark='b'/> y su inversa es la matriz elemental de la transformación inversa.""",
                                    """Every elementary matrix is invertible, <bookmark mark='b'/> and its inverse is the elementary matrix of the inverse operation.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una secuencia de transformaciones <bookmark mark='c'/> se deshace en el orden contrario. Por tanto, todo producto de matrices elementales es invertible.""",
                                    """A sequence of operations <bookmark mark='c'/> is undone in reverse order. Therefore every product of elementary matrices is invertible.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[3]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la inversa de una matriz de permutación <bookmark mark='d'/> es su transpuesta.""",
                                    """And the inverse of a permutation matrix <bookmark mark='d'/> is its transpose.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(filas[4]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que una matriz pre-escalonada, cuadrada y sin columnas nulas, es invertible.""",
                                    """In the next video we will see that a square pre-echelon matrix with no zero columns is invertible.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V03_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V03_E01_Deshacer(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A1_COLS = suma_columna(A_COLS, *OP1)
        B1_COLS = multiplica_columna(A_COLS, *OP2)
        assert suma_columna(A1_COLS, *OP1I) == A_COLS and A1_COLS != A_COLS
        assert [[x//5 if c == 1 else x for x in col] for c, col in enumerate(B1_COLS)] == A_COLS and B1_COLS != A_COLS
        M = [matriz(c) for c in (A_COLS, A1_COLS, A_COLS)]
        N = [matriz(c) for c in (A_COLS, B1_COLS, A_COLS)]
        fl = [flecha_su(*OP1), flecha_su(*OP1I, nl=2), flecha_pr(*OP2), flecha_pr(r"\frac{1}{5}", 2, nl=3)]
        esquema([M[0], fl[0], M[1], fl[1], M[2]], 0.9)
        esquema([N[0], fl[2], N[1], fl[3], N[2]], -1.9)
        
        with self.voiceover(text=tr("""En este vídeo veremos que toda transformación elemental se puede deshacer con otra transformación elemental. De ahí deduciremos que las matrices elementales son invertibles, y también sus productos.""",
                                    """In this video we will see that every elementary operation can be undone by another elementary operation. From that we will deduce that elementary matrices are invertible, and so are their products.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz, y apliquemos una transformación elemental de Tipo uno: <bookmark mark='p'/> sumamos dos veces la primera columna <bookmark mark='r'/> a la tercera.""",
                                    """Take this matrix, and apply an elementary operation of Type one: <bookmark mark='p'/> we add twice the first column <bookmark mark='r'/> to the third.""")) as tracker:
            self.play(FadeIn(M[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            f1 = franja_columna(M[0], 0, COLOR_ESCALAR)
            self.play(FadeIn(fl[0], shift=0.3*RIGHT), FadeIn(f1), run_time=0.7)
            self.wait_until_bookmark("r")
            f3 = franja_columna(M[1], 2)
            self.play(FadeIn(M[1]), FadeIn(f3), run_time=0.7)
        self.play(FadeOut(f1), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para deshacer el cambio, <bookmark mark='p'/> sumamos ahora menos dos veces la primera columna a la tercera, <bookmark mark='r'/> y recuperamos la matriz inicial.""",
                                    """To undo the change, <bookmark mark='p'/> we now add minus twice the first column to the third, <bookmark mark='r'/> and we recover the original matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(fl[1], shift=0.3*RIGHT), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(FadeIn(M[2]), FadeOut(f3), run_time=0.7)
            self.play(Create(marco(M[0])), Create(marco(M[2])), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las transformaciones de Tipo dos multiplican una columna por un número distinto de cero. Si multiplicamos <bookmark mark='p'/> la segunda columna por cinco, <bookmark mark='q'/> basta multiplicarla después por un quinto <bookmark mark='r'/> para recuperar la matriz.""",
                                    """Operations of Type two multiply a column by a nonzero number. If we multiply <bookmark mark='p'/> the second column by five, <bookmark mark='q'/> it is enough to multiply it afterwards by one fifth <bookmark mark='r'/> to recover the matrix.""")) as tracker:
            self.play(FadeIn(N[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            f2 = franja_columna(N[1], 1)
            self.play(FadeIn(fl[2], shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(N[1]), FadeIn(f2), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(fl[3], shift=0.3*RIGHT), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(FadeIn(N[2]), FadeOut(f2), run_time=0.7)
            self.play(Create(marco(N[0])), Create(marco(N[2])), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V03_E02_TipoI(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Deshacer una transformación de Tipo I", "Undoing a Type I operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EN1, font_size=56), K_EN1, 22).move_to([-3.6, 2.05, 0])
        Eb = colorea(tx(EN1B, font_size=56), K_EN1B, 22).move_to([3.6, 2.05, 0])
        cond = tx(r"(j\ne i)", GRAY_A, 34).move_to([0, 2.05, 0])
        T0 = Linea(r"\VectC{A}{j}+\lambda\VectC{A}{i}+(-\lambda)\VectC{A}{i}", _k(a=[0, 5, 13], esc=[4, 10, 11]), 16)
        T1 = Linea(r"=\VectC{A}{j}+\big(\lambda+(-\lambda)\big)\VectC{A}{i}", _k(a=[1, 13], esc=[6, 9, 10]), 16)
        T2 = Linea(r"=\VectC{A}{j}+0\VectC{A}{i}", _k(a=[1, 6], esc=[5]), 9)
        T3 = Linea(r"=\VectC{A}{j}+\Vect{0}", _k(a=[1], v=[5]), 6)
        T4 = Linea(r"=\VectC{A}{j}", _k(a=[1]), 4)
        coloca_cadena([T0, T1, T2, T3, T4], y_sup=0.75, salto=0.75, x_izq=-6.3)
        XR = 3.3   # la columna de los rótulos
        r1 = rotulo(tr("distributiva respecto a la suma de escalares", "distributive property over scalar addition"), T1, XR)
        r2 = rotulo(tr("un número más su opuesto es cero", "a number plus its opposite is zero"), T2, XR).set_color(COLOR_REGLA)
        r3 = rotulo(tr("cero por un vector es el vector nulo", "zero times a vector is the zero vector"), T3, XR)
        r4 = rotulo(tr("sumar el vector nulo no cambia el vector", "adding the zero vector does not change the vector"), T4, XR)
        # T0 -> T1 (distributiva): la columna j se queda; los dos números se reúnen entre paréntesis y las dos columnas i, en una
        f01 = [(0, 1), (1, 2), (2, 3), (3, 4)]
        m01 = [(4, 6), (8, 7), (9, 8), (10, 9), (11, 10), (12, 11), (5, 13), (6, 14), (7, 15), (13, 13), (14, 14), (15, 15)]
        # T1 -> T2 (un número más su opuesto): lo de dentro de los paréntesis se funde en el cero
        f12, m12 = [(1, 1), (2, 2), (3, 3), (4, 4), (13, 6), (14, 7), (15, 8)], [(k, 5) for k in range(5, 13)]
        # T2 -> T3 (cero por un vector): el cero y la columna se funden en el vector nulo
        f23, m23 = [(1, 1), (2, 2), (3, 3), (4, 4)], [(5, 5), (6, 5), (7, 5), (8, 5)]
        # T3 -> T4 (sumar el vector nulo): la columna j baja sola
        f34 = [(1, 1), (2, 2), (3, 3)]
        
        with self.voiceover(text=tr("""Vamos a demostrar que toda transformación de Tipo uno se deshace así. Si aplicamos a una matriz <bookmark mark='u'/> una transformación de Tipo uno, <bookmark mark='d'/> y después la misma con el número opuesto, <bookmark mark='a'/> recuperamos la matriz.""",
                                    """We are going to prove that every operation of Type one is undone this way. If we apply to a matrix <bookmark mark='u'/> an operation of Type one, <bookmark mark='d'/> and then the same one with the opposite number, <bookmark mark='a'/> we recover the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("u")
            self.play(FadeIn(VGroup(*E[0][0:10])), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*E[0][10:20])), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*E[0][20:22])), FadeIn(cond), run_time=0.6)
        entero(self, E)
        self.wait(0.8)
        
        # la columna j-ésima tras las dos transformaciones, pieza a pieza
        with self.voiceover(text=tr("""La única columna que cambia es <bookmark mark='c'/> la del último índice. <bookmark mark='p'/> La primera transformación le suma un múltiplo de otra columna. <bookmark mark='s'/> La segunda le suma la misma columna, que no ha cambiado, multiplicada por el número opuesto.""",
                                    """The only column that changes is <bookmark mark='c'/> the one with the last index. <bookmark mark='p'/> The first operation adds to it a multiple of another column. <bookmark mark='s'/> The second adds to it the same column, which has not changed, multiplied by the opposite number.""")) as tracker:
            self.wait_until_bookmark("c")
            js = [E[0][8], E[0][18]]
            antes = destaca(self, js, factor=1.6)
            self.play(FadeIn(VGroup(*T0.g[0:3])), run_time=0.5)
            self.wait_until_bookmark("p")
            suelta(self, js, antes)
            self.play(FadeIn(VGroup(*T0.g[3:8])), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*T0.g[8:16])), run_time=0.6)
        entera(self, T0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad distributiva respecto a la suma de escalares, <bookmark mark='l1'/> podemos sacar la columna como factor común.""",
                                    """By the distributive property over scalar addition, <bookmark mark='l1'/> we can factor out the column.""")) as tracker:
            paso_r(self, T0, T1, r1, f01, m01, [5, 12], marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Sumar un número y su opuesto <bookmark mark='l2'/> da cero.""",
                                    """Adding a number and its opposite <bookmark mark='l2'/> gives zero.""")) as tracker:
            paso_r(self, T1, T2, r2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un vector multiplicado por cero <bookmark mark='l3'/> es el vector nulo, y sumar el vector nulo <bookmark mark='l4'/> no cambia la columna.""",
                                    """A vector multiplied by zero <bookmark mark='l3'/> is the zero vector, and adding the zero vector <bookmark mark='l4'/> does not change the column.""")) as tracker:
            paso_r(self, T2, T3, r3, f23, m23, marca="l3")
            paso_r(self, T3, T4, r4, f34, [], marca="l4")
        self.wait(1.0)
        
        # los dos extremos de la cadena y, sin pausa, la conclusión; el enunciado se destaca en su palabra
        ext = [VGroup(*T0.g[0:3]), VGroup(*T4.g[1:4])]
        antes = destaca(self, ext, factor=1.25)
        with self.voiceover(text=tr("""La columna vuelve a ser la del principio, <bookmark mark='e'/> así que las dos transformaciones, una tras otra, dejan la matriz como estaba. <bookmark mark='o'/> En el otro orden ocurre lo mismo: basta cambiar el número por su opuesto.""",
                                    """The column is again the one we started with, <bookmark mark='e'/> so the two operations, one after the other, leave the matrix as it was. <bookmark mark='o'/> In the other order the same thing happens: we just replace the number with its opposite.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(E)), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(FadeIn(Eb), run_time=0.7)
            self.play(Create(marco(Eb)), run_time=0.6)
        self.wait(1.5)

class L05_V03_E03_TipoII(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Deshacer una transformación de Tipo II", "Undoing a Type II operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EN2, font_size=56), K_EN2, 19).move_to([-3.6, 2.0, 0])
        Eb = colorea(tx(EN2B, font_size=56), K_EN2B, 19).move_to([3.6, 2.0, 0])
        cond = tx(r"(\alpha\ne 0)", GRAY_A, 34).move_to([0, 2.0, 0])
        U0 = Linea(r"\tfrac{1}{\alpha}\big(\alpha\VectC{A}{i}\big)", _k(a=[5], esc=[0, 1, 2, 4]), 9, 48)
        U1 = Linea(r"=\big(\tfrac{1}{\alpha}\alpha\big)\VectC{A}{i}", _k(a=[7], esc=[2, 3, 4, 5]), 10, 48)
        U2 = Linea(r"=1\VectC{A}{i}", _k(a=[2], esc=[1]), 5, 48)
        U3 = Linea(r"=\VectC{A}{i}", _k(a=[1]), 4, 48)
        coloca_cadena([U0, U1, U2, U3], y_sup=0.6, salto=0.8, x_izq=-5.6)
        XR = 2.6
        r1 = rotulo(tr("asociativa del producto por escalares", "associative property of scalar multiplication"), U1, XR)
        r2 = rotulo(tr("un número por su inverso es uno", "a number times its inverse is one"), U2, XR).set_color(COLOR_REGLA)
        r3 = rotulo(tr("multiplicar por uno no cambia el vector", "multiplying by one does not change the vector"), U3, XR)
        # U0 -> U1 (asociativa): solo se desplazan los paréntesis
        f01, m01 = [(0, 2), (1, 3), (2, 4), (4, 5), (5, 7), (6, 8), (7, 9)], [(3, 1), (8, 6)]
        # U1 -> U2 (un número por su inverso): lo de dentro de los paréntesis se funde en el uno
        f12, m12 = [(7, 2), (8, 3), (9, 4)], [(k, 1) for k in range(1, 7)]
        # U2 -> U3 (multiplicar por uno): la columna baja sola
        f23 = [(2, 1), (3, 2), (4, 3)]
        
        with self.voiceover(text=tr("""Las transformaciones de Tipo dos se deshacen de forma parecida. Si multiplicamos <bookmark mark='u'/> una columna por un número distinto de cero, <bookmark mark='d'/> y después por su inverso, <bookmark mark='a'/> recuperamos la matriz.""",
                                    """Operations of Type two are undone in a similar way. If we multiply <bookmark mark='u'/> a column by a nonzero number, <bookmark mark='d'/> and then by its inverse, <bookmark mark='a'/> we recover the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("u")
            self.play(FadeIn(VGroup(*E[0][0:8])), FadeIn(cond), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*E[0][8:17])), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*E[0][17:19])), run_time=0.6)
        entero(self, E)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Solo cambia esa columna. <bookmark mark='p'/> La primera transformación la multiplica por el número, <bookmark mark='s'/> y la segunda multiplica el resultado por su inverso.""",
                                    """Only that column changes. <bookmark mark='p'/> The first operation multiplies it by the number, <bookmark mark='s'/> and the second multiplies the result by its inverse.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*U0.g[4:8])), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*U0.g[0:4], U0.g[8])), run_time=0.6)
        entera(self, U0)
        self.wait(0.8)
        
        # la expresión ya está en pantalla: una sola pausa, sin pista
        caja = marco(U0.tex)
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\tfrac{1}{\alpha}\big(\alpha\VectC{A}{i}\big)=\VectC{A}{i}$.",
                                             r"Prove that $\tfrac{1}{\alpha}\big(\alpha\VectC{A}{i}\big)=\VectC{A}{i}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el resultado es la columna inicial.",
                                                 "Pause the video and try to prove that the result is the original column."),
                               al_invitar=lambda: self.play(Create(caja), run_time=0.8))
        self.play(FadeOut(caja), run_time=0.5)
        
        with self.voiceover(text=tr("""Por la propiedad asociativa del producto por escalares <bookmark mark='l1'/> podemos desplazar los paréntesis.""",
                                    """By the associative property of scalar multiplication <bookmark mark='l1'/> we can move the parentheses.""")) as tracker:
            paso_r(self, U0, U1, r1, f01, m01, marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un número por su inverso <bookmark mark='l2'/> es uno, y multiplicar por uno <bookmark mark='l3'/> no cambia el vector.""",
                                    """A number times its inverse <bookmark mark='l2'/> is one, and multiplying by one <bookmark mark='l3'/> does not change the vector.""")) as tracker:
            paso_r(self, U1, U2, r2, f12, m12, marca="l2")
            paso_r(self, U2, U3, r3, f23, [], marca="l3")
        self.wait(1.0)
        
        ext = [VGroup(*U0.g[5:8]), VGroup(*U3.g[1:4])]
        antes = destaca(self, ext, factor=1.25)
        with self.voiceover(text=tr("""Recuperamos la columna, <bookmark mark='e'/> y con ella la matriz. <bookmark mark='o'/> En el otro orden ocurre lo mismo.""",
                                    """We recover the column, <bookmark mark='e'/> and with it the matrix. <bookmark mark='o'/> In the other order the same thing happens.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(E)), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(FadeIn(Eb), run_time=0.6)
            self.play(Create(marco(Eb)), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multiplicar una columna por cero, en cambio, no se puede deshacer: el cero no tiene inverso. Por eso las transformaciones de Tipo dos <bookmark mark='c'/> excluyen el cero.""",
                                    """Multiplying a column by zero, on the other hand, cannot be undone: zero has no inverse. That is why operations of Type two <bookmark mark='c'/> exclude zero.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(cond.animate.set_color(COLOR_ESCALAR).scale(1.5), run_time=0.4)
        self.wait(1.5)

class L05_V03_E04_Inversa(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La transformación inversa", "The inverse operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        TI = tx(r"\InvOEg", COLOR_TAU, 60).move_to([0.4, 2.1, 0])
        I1 = colorea(tx(INV1, font_size=42), K_INV1, 24).move_to([-3.9, 2.0, 0])
        I2 = colorea(tx(INV2, font_size=42), K_INV2, 21).move_to([4.2, 2.0, 0])
        L1 = colorea(tx(G1, font_size=54), K_G1, 13).move_to([0, 0.65, 0])
        L2 = colorea(tx(G2, font_size=46), K_G2, 25).move_to([0, -0.5, 0])
        L3 = colorea(tx(G3, font_size=46), K_G3, 23).move_to([0, -1.6, 0])
        L4 = colorea(tx(G4, font_size=54), K_G4, 11).move_to([0, -2.85, 0])
        # L1 -> L2: cada letra baja a su sitio; los paréntesis y las identidades de las matrices elementales surgen
        p12 = [(0, 0), (1, 3), (2, 7), (3, 8), (4, 9), (5, 11), (6, 12), (7, 15), (8, 16), (9, 17), (10, 21), (11, 23), (12, 24)]
        a12 = [1, 2, 4, 5, 6, 10, 13, 14, 18, 19, 20, 22]
        # L2 -> L3 (la matriz es la identidad): los dos productos bajan sin la matriz; la del final se convierte en la identidad
        p23 = [*[(1 + d, d) for d in range(10)], (11, 10), *[(13 + d, 11 + d) for d in range(10)], (23, 21), (24, 22)]
        # L3 -> L4: la primera matriz elemental recibe el exponente; la segunda pierde los paréntesis
        p34, a34 = [(0, 0), (1, 1), (2, 2), (3, 3), (5, 7), (6, 8), (7, 9), (8, 10)], [4, 5, 6]
        # el ejemplo: las matrices elementales de las dos transformaciones de la escena 1
        E1_COLS, E2_COLS = suma_columna(identidad(3), *OP1), suma_columna(identidad(3), *OP1I)
        assert producto(E1_COLS, E2_COLS) == identidad(3) == producto(E2_COLS, E1_COLS)
        N1, N2, N3, ig = matriz(E1_COLS, 0.6), matriz(E2_COLS, 0.6), matriz(identidad(3), 0.6), tx("=")
        VGroup(N1, N2, ig, N3).arrange(RIGHT, buff=0.3).move_to([0, 0.2, 0])
        N1.get_columns()[2][0].set_color(COLOR_ESCALAR); N2.get_columns()[2][0].set_color(COLOR_ESCALAR)
        n1 = elem_su(*OP1, font_size=38).next_to(N1, DOWN, buff=0.2)
        n2 = elem_su(*OP1I, font_size=38, nl=2).next_to(N2, DOWN, buff=0.2)
        
        with self.voiceover(text=tr("""Así pues, toda transformación elemental tiene otra que la deshace. La llamamos su transformación inversa, <bookmark mark='n'/> y la escribimos con el exponente menos uno. <bookmark mark='u'/> La inversa de una transformación de Tipo uno tiene el número opuesto, <bookmark mark='d'/> y la de una de Tipo dos, el número inverso.""",
                                    """So every elementary operation has another one that undoes it. We call it its inverse operation, <bookmark mark='n'/> and we write it with the exponent minus one. <bookmark mark='u'/> The inverse of an operation of Type one has the opposite number, <bookmark mark='d'/> and the inverse of one of Type two has the inverse number.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("n")
            self.play(FadeIn(TI, scale=1.3), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(I1), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(I2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Aplicar a una matriz una transformación y después su inversa, <bookmark mark='p'/> o primero la inversa y después la transformación, <bookmark mark='a'/> deja la matriz como estaba.""",
                                    """Applying to a matrix an operation and then its inverse, <bookmark mark='p'/> or first the inverse and then the operation, <bookmark mark='a'/> leaves the matrix as it was.""")) as tracker:
            self.play(FadeIn(VGroup(*L1[0][0:5])), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*L1[0][5:11])), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*L1[0][11:13])), run_time=0.5)
        entero(self, L1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya sabemos que transformar las columnas de una matriz <bookmark mark='m'/> es multiplicarla, por la derecha, por matrices elementales: una por cada transformación.""",
                                    """We already know that operating on the columns of a matrix <bookmark mark='m'/> is the same as multiplying it, on the right, by elementary matrices: one for each operation.""")) as tracker:
            self.wait_until_bookmark("m")
            viaja(self, L1[0], L2[0], p12, a12, run_time=1.3)
        entero(self, L2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si esa matriz es la identidad, <bookmark mark='i'/> nos queda que el producto de las dos matrices elementales, en cualquier orden, es la identidad.""",
                                    """If that matrix is the identity, <bookmark mark='i'/> we are left with this: the product of the two elementary matrices, in either order, is the identity.""")) as tracker:
            las_A = [L2[0][0], L2[0][12], L2[0][24]]
            antes = destaca(self, las_A, factor=1.3)
            self.wait_until_bookmark("i")
            suelta(self, las_A, antes)
            viaja(self, L2[0], L3[0], p23, run_time=1.2)
        entero(self, L3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Eso es justo la definición de matriz inversa. Por tanto, toda matriz elemental es invertible, <bookmark mark='f'/> y su inversa es la matriz elemental de la transformación inversa.""",
                                    """That is exactly the definition of the inverse matrix. Therefore every elementary matrix is invertible, <bookmark mark='f'/> and its inverse is the elementary matrix of the inverse operation.""")) as tracker:
            self.wait_until_bookmark("f")
            viaja(self, L3[0], L4[0], p34, a34, run_time=1.0)
            entero(self, L4)
            self.play(Create(marco(L4)), run_time=0.6)
        self.wait(1.2)
        self.play(*[FadeOut(x) for x in (L1, L2, L3)], run_time=0.6)
        
        # el ejemplo: las dos matrices elementales de la escena 1
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='u'/> la matriz elemental de la primera transformación de este vídeo, <bookmark mark='d'/> y la de su transformación inversa, <bookmark mark='i'/> son inversas una de la otra: su producto es la identidad.""",
                                    """For example, <bookmark mark='u'/> the elementary matrix of the first operation in this video, <bookmark mark='d'/> and that of its inverse operation, <bookmark mark='i'/> are inverses of each other: their product is the identity.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(N1), FadeIn(n1), run_time=0.7)
            self.wait_until_bookmark("d")
            self.play(FadeIn(N2), FadeIn(n2), run_time=0.7)
            self.wait_until_bookmark("i")
            self.play(FadeIn(ig), FadeIn(N3), run_time=0.7)
        self.wait(1.5)

class L05_V03_E05_Secuencia(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Deshacer una secuencia", "Undoing a sequence"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S1_COLS = suma_columna(S_COLS, *SQ1)
        S2_COLS = multiplica_columna(S1_COLS, *SQ2)
        assert [[x//3 if c == 1 else x for x in col] for c, col in enumerate(S2_COLS)] == S1_COLS and suma_columna(S1_COLS, -2, 1, 2) == S_COLS
        T0, T1, T2 = [matriz(c) for c in (S_COLS, S1_COLS, S2_COLS)]
        B2, B1, B0 = [matriz(c) for c in (S2_COLS, S1_COLS, S_COLS)]
        f1, f2 = flecha_su(*SQ1), flecha_pr(*SQ2)
        f3, f4 = flecha_pr(r"\frac{1}{3}", 2, nl=3), flecha_su(-2, 1, 2, nl=2)
        esquema([T0, f1, T1, f2, T2], 1.55)      # la ida
        esquema([B2, f3, B1, f4, B0], -0.8)      # la vuelta: empieza en la última matriz de la ida
        F = colorea(tx(SEQ, font_size=54), K_SEQ, 23).move_to([0, -2.75, 0])
        
        with self.voiceover(text=tr("""Veamos ahora la manera de deshacer varias transformaciones seguidas. Tomemos <bookmark mark='m'/> esta matriz. <bookmark mark='u'/> Primero sumamos dos veces la primera columna a la segunda, <bookmark mark='d'/> y después multiplicamos la segunda columna por tres.""",
                                    """Now let us see how to undo several operations in a row. Take <bookmark mark='m'/> this matrix. <bookmark mark='u'/> First we add twice the first column to the second, <bookmark mark='d'/> and then we multiply the second column by three.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("m")
            self.play(FadeIn(T0), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(T1), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(f2, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(T2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para volver atrás, <bookmark mark='u'/> deshacemos primero la última transformación: multiplicamos la segunda columna por un tercio. <bookmark mark='d'/> Después deshacemos la primera, <bookmark mark='r'/> y recuperamos la matriz inicial.""",
                                    """To go back, <bookmark mark='u'/> we first undo the last operation: we multiply the second column by one third. <bookmark mark='d'/> Then we undo the first one, <bookmark mark='r'/> and we recover the original matrix.""")) as tracker:
            self.play(TransformFromCopy(T2, B2), run_time=0.8)
            self.wait_until_bookmark("u")
            antes = destaca(self, [f2.op], factor=1.25)
            self.play(FadeIn(f3, shift=0.3*RIGHT), run_time=0.7)
            self.play(FadeIn(B1), run_time=0.5)
            suelta(self, [f2.op], antes)
            self.wait_until_bookmark("d")
            antes = destaca(self, [f1.op], factor=1.25)
            self.play(FadeIn(f4, shift=0.3*RIGHT), run_time=0.7)
            self.play(FadeIn(B0), run_time=0.5)
            suelta(self, [f1.op], antes)
            self.wait_until_bookmark("r")
            self.play(Create(marco(T0)), Create(marco(B0)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las transformaciones se deshacen en el orden contrario al que se hicieron. <bookmark mark='f'/> Así, la inversa de una secuencia de transformaciones es la secuencia de las inversas, en el orden contrario.""",
                                    """Operations are undone in the reverse of the order in which they were done. <bookmark mark='f'/> So the inverse of a sequence of operations is the sequence of the inverses, in reverse order.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(VGroup(*F[0][0:11])), run_time=0.7)
            viaja(self, F[0], F[0], [(6, 12), (7, 15), (9, 13), (10, 14), (3, 16), (4, 17), (5, 18), (1, 19), (2, 22), (9, 20), (10, 21)],
                  [11], arco=-PI/2, run_time=1.3, todos=False)
        entero(self, F)
        self.wait(1.5)

class L05_V03_E06_Producto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Producto de matrices elementales", "Product of elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        P0 = colorea(tx(PE0, font_size=46), K_PE0, 24).move_to([0, 1.9, 0]).align_to([-6.3, 0, 0], LEFT)
        P1 = colorea(tx(PE1, font_size=46), K_PE1, 21).move_to([0, 0.55, 0]).align_to([-6.3, 0, 0], LEFT)
        P2 = colorea(tx(PE2, font_size=46), K_PE2, 18).move_to([0, -0.55, 0])
        P3 = colorea(tx(PE3, font_size=46), K_PE3, 13).move_to([0, -1.6, 0])
        for p in (P2, P3):   # alineadas por el igual con la línea anterior
            p.shift((P1[0][3].get_x() - p[0][0].get_x())*RIGHT)
        XR = 3.5
        r1 = texto(tr("inversa de un producto", "inverse of a product"), 30).move_to([XR, P1.get_y(), 0])
        r2 = texto(tr("inversa de una matriz elemental", "inverse of an elementary matrix"), 30).move_to([XR, P2.get_y(), 0])
        r3 = texto(tr("producto de matrices elementales", "product of elementary matrices"), 30).move_to([XR, P3.get_y(), 0])
        FIN = texto(tr("Todo producto de matrices elementales es invertible, y su inversa es otro producto de matrices elementales.",
                       "Every product of elementary matrices is invertible, and its inverse is another product of elementary matrices."), 34, WHITE)
        FIN.scale_to_fit_width(min(FIN.width, 12.6)).move_to([0, -2.95, 0])
        # P0 -> P1 (inversa de un producto): los factores se cruzan y cada uno recibe el exponente
        p01 = [(0, 0), *[(19 + d, 4 + d) for d in range(5)], *[(16 + d, 11 + d) for d in range(3)], *[(11 + d, 14 + d) for d in range(5)]]
        a01 = [1, 2, 3, 9, 10, 19, 20]
        # P1 -> P2 (inversa de una matriz elemental): el exponente de cada factor pasa a su transformación
        p12 = [(4, 1), (5, 2), (6, 3), (9, 4), (10, 5), (7, 6), (8, 7), (11, 8), (12, 9), (13, 10),
               (14, 11), (15, 12), (16, 13), (19, 14), (20, 15), (17, 16), (18, 17)]
        # P2 -> P3 (producto de matrices elementales): una sola identidad con la secuencia de las inversas
        p23 = [(2, 1), (12, 1), (3, 2), (4, 3), (5, 4), (6, 5), (8, 6), (9, 7), (10, 8), (13, 9), (14, 10), (15, 11), (16, 12)]
        
        with self.voiceover(text=tr("""Aplicar una secuencia de transformaciones elementales <bookmark mark='i'/> a la matriz identidad <bookmark mark='p'/> da un producto de matrices elementales: una por cada transformación.""",
                                    """Applying a sequence of elementary operations <bookmark mark='i'/> to the identity matrix <bookmark mark='p'/> gives a product of elementary matrices: one for each operation.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(*P0[0][0:10])), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(VGroup(*P0[0][10:24])), run_time=0.7)
        entero(self, P0)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Cada matriz elemental es invertible. Y ya demostramos que un producto de matrices invertibles <bookmark mark='l1'/> es invertible, y que su inversa es el producto de las inversas en el orden contrario.""",
                                    """Each elementary matrix is invertible. And we have already proved that a product of invertible matrices <bookmark mark='l1'/> is invertible, and that its inverse is the product of the inverses in reverse order.""")) as tracker:
            factores = [VGroup(*P0[0][11:16]), VGroup(*P0[0][19:24])]
            antes = destaca(self, factores, factor=1.15)
            self.wait(1.2)
            suelta(self, factores, antes)
            self.wait_until_bookmark("l1")
            self.play(FadeIn(r1), run_time=0.4)
            viaja(self, P0[0], P1[0], p01, a01, arco=-PI/2, run_time=1.4)
        entero(self, P1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La inversa de cada matriz elemental <bookmark mark='l2'/> es la matriz elemental de la transformación inversa.""",
                                    """The inverse of each elementary matrix <bookmark mark='l2'/> is the elementary matrix of the inverse operation.""")) as tracker:
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("l2")
            viaja(self, P1[0], P2[0], p12, [0], run_time=1.2)
        entero(self, P2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y ese producto <bookmark mark='l3'/> es la matriz que se obtiene al aplicar a la identidad la secuencia inversa.""",
                                    """And that product <bookmark mark='l3'/> is the matrix we get by applying the inverse sequence to the identity.""")) as tracker:
            self.play(FadeIn(r3), run_time=0.5)
            self.wait_until_bookmark("l3")
            viaja(self, P2[0], P3[0], p23, [0], run_time=1.2)
        entero(self, P3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, todo producto de matrices elementales es invertible, <bookmark mark='t'/> y su inversa es otro producto de matrices elementales.""",
                                    """So every product of elementary matrices is invertible, <bookmark mark='t'/> and its inverse is another product of elementary matrices.""")) as tracker:
            self.play(FadeIn(FIN), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(Create(marco(FIN)), run_time=0.7)
        self.wait(1.5)

class L05_V03_E07_Permutacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices de permutación", "Permutation matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        Pt_COLS = transpuesta(P_COLS)
        assert producto(P_COLS, Pt_COLS) == identidad(3) == producto(Pt_COLS, P_COLS) and Pt_COLS != P_COLS
        assert sorted(P_COLS) == sorted(identidad(3))   # es la identidad con las columnas reordenadas
        nP = con_nombre(r"\MP=", matriz(P_COLS, 0.6), _k(tau=range(5)), 6, [-3.4, 1.2, 0], ig=5)
        nPt = con_nombre(r"\MP^\T=", matriz(Pt_COLS, 0.6), _k(tau=range(6)), 7, [3.4, 1.2, 0], ig=6)
        nPr = con_nombre(r"\MP\,\MP^\T=", matriz(identidad(3), 0.6), _k(tau=range(11)), 12, [0, -1.5, 0], ig=11)
        gP, gPt = nP[0][0], nPt[0][0]
        E = colorea(tx(ENP, font_size=52), K_ENP, 14).move_to([0, 2.3, 0])
        D = colorea(tx(PD, font_size=44), K_PD, 13).move_to([-3.5, 1.1, 0])
        S = colorea(tx(EI, font_size=44), K_EI, 11).move_to([3.5, 1.1, 0])
        Z0 = Linea(r"\Inv{\MP}", _k(tau=range(7)), 7)
        Z1 = Linea(r"=\Invp{\Mat[1]{E}\cdots\Mat[k]{E}}", _k(tau=[2, 3, 7, 8]), 12)
        Z2 = Linea(r"=\InvMat[k]{E}\cdots\InvMat[1]{E}", _k(tau=[1, 2, 3, 4, 8, 9, 10, 11]), 12)
        Z3 = Linea(r"=\MatT[k]{E}\cdots\MatT[1]{E}", _k(tau=[1, 2, 3, 7, 8, 9]), 10)
        Z4 = Linea(r"=\big(\Mat[1]{E}\cdots\Mat[k]{E}\big)^\T", _k(tau=[2, 3, 7, 8]), 11)
        Z5 = Linea(r"=\MP^\T", _k(tau=range(1, 7)), 7)
        YS = [-0.15 - 0.72*k for k in range(5)]   # la base de las letras de cada línea
        X_IG = -3.9
        apila([Z1, Z2, Z3, Z4, Z5], [2, 1, 1, 2, 1], X_IG, YS)
        Z0.tex.shift([X_IG - 0.45 - Z0.tex.get_right()[0], YS[0] - Z0.g[0].get_bottom()[1], 0])
        XR = 3.0
        r1 = rotulo(tr("producto de matrices de intercambio", "product of interchange matrices"), Z1, XR)
        r2 = rotulo(tr("inversa de un producto", "inverse of a product"), Z2, XR)
        r3 = rotulo(tr("la inversa de cada una es su transpuesta", "the inverse of each one is its transpose"), Z3, XR)
        r4 = rotulo(tr("transpuesta de un producto", "transpose of a product"), Z4, XR)
        r5 = rotulo(tr("producto de matrices de intercambio", "product of interchange matrices"), Z5, XR)
        # Z1 -> Z2 (inversa de un producto): los factores se cruzan y cada uno recibe el exponente; los paréntesis no bajan
        m12 = [(2, 8), (3, 11), (4, 5), (5, 6), (6, 7), (7, 1), (8, 4), (10, 2), (11, 3), (10, 9), (11, 10)]
        # Z2 -> Z3 (la inversa de cada una es su transpuesta): las letras se quedan; cada exponente se convierte en una T
        f23, m23 = [(1, 1), (4, 3), (5, 4), (6, 5), (7, 6), (8, 7), (11, 9)], [(2, 2), (3, 2), (9, 8), (10, 8)]
        # Z3 -> Z4 (transpuesta de un producto): los factores se cruzan otra vez; las dos T se reúnen fuera de los paréntesis
        m34 = [(1, 7), (3, 8), (4, 4), (5, 5), (6, 6), (7, 2), (9, 3), (2, 10), (8, 10)]
        # Z4 -> Z5 (producto de matrices de intercambio): el producto se funde en la matriz de permutación; la T se queda
        f45, m45 = [(10, 6)], [(2, 1), (7, 2), (3, 3), (4, 4), (5, 4), (6, 4), (8, 5)]
        
        with self.voiceover(text=tr("""Hay matrices cuya inversa se conoce sin hacer ninguna cuenta: las matrices de permutación. <bookmark mark='p'/> Una matriz de permutación es la matriz identidad con las columnas reordenadas. <bookmark mark='t'/> Esta es su transpuesta, <bookmark mark='i'/> y el producto de las dos es la identidad.""",
                                    """There are matrices whose inverse is known without doing any computation: permutation matrices. <bookmark mark='p'/> A permutation matrix is the identity matrix with its columns reordered. <bookmark mark='t'/> This is its transpose, <bookmark mark='i'/> and the product of the two is the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("p")
            self.play(FadeIn(nP), run_time=0.7)
            self.wait_until_bookmark("t")
            self.play(*[TransformFromCopy(gP[k], gPt[k]) for k in range(5)], FadeIn(gPt[5]), FadeIn(gPt[6]), FadeIn(nPt[1]), run_time=0.8)
            self.wait_until_bookmark("i")
            gPr = nPr[0][0]
            self.play(*[TransformFromCopy(gP[k], gPr[k]) for k in range(5)], *[TransformFromCopy(gPt[k], gPr[5 + k]) for k in range(6)],
                      FadeIn(gPr[11]), run_time=0.8)
            self.play(FadeIn(nPr[1]), run_time=0.6)
        self.wait(1.2)
        self.play(*[FadeOut(x) for x in (nP, nPt, nPr)], run_time=0.6)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre siempre: <bookmark mark='e'/> la inversa de una matriz de permutación es su transpuesta.""",
                                    """We are going to prove that this always happens: <bookmark mark='e'/> the inverse of a permutation matrix is its transpose.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Reordenar las columnas es hacer varios intercambios seguidos, así que una matriz de permutación <bookmark mark='d'/> es un producto de matrices de intercambio.""",
                                    """Reordering the columns means doing several interchanges in a row, so a permutation matrix <bookmark mark='d'/> is a product of interchange matrices.""")) as tracker:
            self.play(FadeIn(VGroup(*D[0][0:5])), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*D[0][5:13])), run_time=0.7)
        entero(self, D)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Intercambiar dos veces las mismas columnas nos deja como al principio. Por tanto, <bookmark mark='v'/> la inversa de una matriz de intercambio es ella misma. <bookmark mark='s'/> Además es simétrica: coincide con su transpuesta.""",
                                    """Interchanging the same two columns twice leaves the matrix as it was at the start. Therefore <bookmark mark='v'/> the inverse of an interchange matrix is the matrix itself. <bookmark mark='s'/> It is also symmetric: it is equal to its transpose.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(VGroup(*S[0][0:7])), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VGroup(*S[0][7:11])), run_time=0.7)
        entero(self, S)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Partimos <bookmark mark='z'/> de la inversa de la matriz de permutación, <bookmark mark='l1'/> que es la inversa de un producto de matrices de intercambio.""",
                                    """We start <bookmark mark='z'/> from the inverse of the permutation matrix, <bookmark mark='l1'/> which is the inverse of a product of interchange matrices.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(*[TransformFromCopy(E[0][k], Z0.g[k]) for k in range(7)], run_time=0.8)
            entera(self, Z0)
            self.wait_until_bookmark("l1")
            self.play(FadeIn(r1), *[TransformFromCopy(D[0][6 + k], Z1.g[2 + k]) for k in range(7)],
                      TransformFromCopy(Z0.g[5], Z1.g[10]), TransformFromCopy(Z0.g[6], Z1.g[11]),
                      *[FadeIn(Z1.g[k]) for k in (0, 1, 9)], run_time=1.1)
            entera(self, Z1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La inversa de un producto <bookmark mark='l2'/> es el producto de las inversas, en el orden contrario.""",
                                    """The inverse of a product <bookmark mark='l2'/> is the product of the inverses, in reverse order.""")) as tracker:
            paso_r(self, Z1, Z2, r2, [], m12, marca="l2", t_moviles=1.3, arco=-PI/2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La inversa de cada matriz de intercambio <bookmark mark='l3'/> es su transpuesta.""",
                                    """The inverse of each interchange matrix <bookmark mark='l3'/> is its transpose.""")) as tracker:
            paso_r(self, Z2, Z3, r3, f23, m23, marca="l3", extra=[Indicate(S, color=None, scale_factor=1.12)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el producto de las transpuestas <bookmark mark='l4'/> es la transpuesta del producto, otra vez en el orden contrario.""",
                                    """And the product of the transposes <bookmark mark='l4'/> is the transpose of the product, again in reverse order.""")) as tracker:
            paso_r(self, Z3, Z4, r4, [], m34, [1, 9], marca="l4", t_moviles=1.3, arco=-PI/2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Dentro de los paréntesis vuelve a estar <bookmark mark='l5'/> la matriz de permutación.""",
                                    """Inside the parentheses we have, once again, <bookmark mark='l5'/> the permutation matrix.""")) as tracker:
            paso_r(self, Z4, Z5, r5, f45, m45, marca="l5", extra=[Indicate(D, color=None, scale_factor=1.12)])
        self.wait(1.0)
        
        # los dos extremos de la cadena y, sin pausa, la conclusión
        ext = [Z0.tex, VGroup(*Z5.g[1:7])]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Así pues, <bookmark mark='e'/> la inversa de una matriz de permutación es su transpuesta.""",
                                    """So <bookmark mark='e'/> the inverse of a permutation matrix is its transpose.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

class L05_V03_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = colorea(tx(INV1, font_size=42), K_INV1, 24)
        f2 = colorea(tx(INV2, font_size=42), K_INV2, 21)
        f3 = colorea(tx(G4, font_size=46), K_G4, 11)
        f4 = colorea(tx(SEQ, font_size=46), K_SEQ, 23)
        f5 = colorea(tx(ENP, font_size=46), K_ENP, 14)
        rotulos = [tr("inversa de una transformación de Tipo I: el número opuesto", "inverse of a Type I operation: the opposite number"),
                   tr("inversa de una transformación de Tipo II: el número inverso", "inverse of a Type II operation: the inverse number"),
                   tr("la inversa de una matriz elemental es otra matriz elemental", "the inverse of an elementary matrix is another elementary matrix"),
                   tr("una secuencia se deshace en el orden contrario", "a sequence is undone in reverse order"),
                   tr("la inversa de una matriz de permutación es su transpuesta", "the inverse of a permutation matrix is its transpose")]
        filas = []
        for f, r, y in zip((f1, f2, f3, f4, f5), rotulos, (2.2, 1.1, 0.0, -1.1, -2.2)):
            f.move_to([-3.7, y, 0])
            t = texto(r, font_size=30)
            t.scale_to_fit_width(min(t.width, 6.0)).move_to([3.2, y, 0])
            filas.append(VGroup(f, t))
        
        with self.voiceover(text=tr("""Resumamos. Toda transformación elemental tiene una inversa, que la deshace: <bookmark mark='a'/> la de Tipo uno, con el número opuesto, <bookmark mark='a2'/> y la de Tipo dos, con el número inverso.""",
                                    """Let us sum up. Every elementary operation has an inverse, which undoes it: <bookmark mark='a'/> for Type one, with the opposite number, <bookmark mark='a2'/> and for Type two, with the inverse number.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.7)
            self.wait_until_bookmark("a2")
            self.play(FadeIn(filas[1]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Toda matriz elemental es invertible, <bookmark mark='b'/> y su inversa es la matriz elemental de la transformación inversa.""",
                                    """Every elementary matrix is invertible, <bookmark mark='b'/> and its inverse is the elementary matrix of the inverse operation.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una secuencia de transformaciones <bookmark mark='c'/> se deshace en el orden contrario. Por tanto, todo producto de matrices elementales es invertible.""",
                                    """A sequence of operations <bookmark mark='c'/> is undone in reverse order. Therefore every product of elementary matrices is invertible.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[3]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la inversa de una matriz de permutación <bookmark mark='d'/> es su transpuesta.""",
                                    """And the inverse of a permutation matrix <bookmark mark='d'/> is its transpose.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(filas[4]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que una matriz pre-escalonada, cuadrada y sin columnas nulas, es invertible.""",
                                    """In the next video we will see that a square pre-echelon matrix with no zero columns is invertible.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
