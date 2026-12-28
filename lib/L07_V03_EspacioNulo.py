from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("El espacio nulo de una matriz", "The null space of a matrix")

# --- Colores de la lección 6 (decididos en L06-V01) ---
VERDE_VIVO  = ManimColor("#57E05A")
COLOR_CONJ  = ManimColor("#F48FB1")   # conjuntos, espacios y subespacios: rosa claro
COLOR_CONJ2 = ManimColor("#DA5BE8")   # un segundo conjunto o subespacio en la misma pantalla: magenta
COLOR_V1, COLOR_V2, COLOR_V3 = COLOR_A, VERDE_VIVO, COLOR_B   # primer, segundo y tercer vector: azul, verde vivo, naranja

SUELTOS = set("+-=()0123456789,")     # símbolos que pueden ir en una pieza sin contar: un glifo cada uno


def formula(*piezas, font_size=40):
    """Una MathTex hecha de piezas. Cada pieza: una cadena de símbolos sueltos o una tupla (tex, glifos[, color[, papel]]);
    el color puede ser una lista, con un color (o None) por glifo. Comprueba la cuenta de glifos."""
    tex, trozos, n, igs = "", [], 0, []
    for p in piezas:
        if isinstance(p, str):
            assert set(p) <= SUELTOS, p
            igs += [n + i for i, ch in enumerate(p) if ch == "="]
            p = (p, len(p))
        t, k, c, papel = (*p, None, None)[:4]
        trozos.append((n, n + k, c, papel)); n += k
        tex += t + " "
    m = MathTex(tex, tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == n, (tex, len(m[0]), n)
    m.p, m.vec, m.esc, m.ig = [], [], [], igs
    for a, b, c, papel in trozos:
        g = m[0][a:b]
        if isinstance(c, (list, tuple)):
            for x, cc in zip(g, c):
                if cc is not None:
                    x.set_color(cc)
        elif c is not None:
            g.set_color(c)
        m.p.append(g)
        if papel == "v":
            m.vec.append(g)
        elif papel == "e":
            m.esc.append(g)
    return m


def vg(letra, color=WHITE):
    """Vector de un espacio cualquiera, con flecha: tres glifos (asta, punta y letra)."""
    return (rf"\vect{{{letra}}}", 3, color, "v")

def vn(letra, color=WHITE):
    """Vector de R^n, en negrita."""
    return (rf"\Vect{{{letra}}}", 1, color, "v")

def mt(letra, color=WHITE):
    """Matriz."""
    return (rf"\Mat{{{letra}}}", 1, color, "v")

def nu(letra, color=WHITE):
    """Número que hace de vector (en R o en R^+)."""
    return (letra, 1, color, "v")

def es(letra):
    """Escalar."""
    return (letra, 1, COLOR_ESCALAR, "e")

def elevado(a):
    """Exponente escalar: x^a se escribe nu("x", c), elevado("a")."""
    return (rf"^{{{a}}}", 1, COLOR_ESCALAR, "e")

EN, NOEN, CDOT = (r"\in", 1), (r"\notin", 2), (r"\cdot", 1)
EVV = (r"\EV{V}", 1, COLOR_CONJ)
RN, RMN = (r"\R[n]", 2, COLOR_CONJ), (r"\R[m\times n]", 4, COLOR_CONJ)
RR, RP = (r"\R", 1, COLOR_CONJ), (r"\R[+]", 2, COLOR_CONJ)
VX, VY, VZ, V0 = vg("x", COLOR_V1), vg("y", COLOR_V2), vg("z", COLOR_V3), vg("0")   # los vectores genéricos
EA, EB = es("a"), es("b")                                                           # y los escalares


def ocho(u, v, w, o, s, t, font_size=40):
    """Las ocho propiedades para los vectores u, v, w, el nulo o y los escalares s, t (piezas de formula)."""
    f = lambda *p: formula(*p, font_size=font_size)
    return [f(u, "+", v, "=", v, "+", u),
            f(u, "+(", v, "+", w, ")=(", u, "+", v, ")+", w),
            f(u, "+", o, "=", u),
            f(u, "+(-", u, ")=", o),
            f(s, "(", u, "+", v, ")=", s, u, "+", s, v),
            f("(", s, "+", t, ")", u, "=", s, u, "+", t, u),
            f(s, "(", t, u, ")=(", s, t, ")", u),
            f("1", u, "=", u)]


def numerada(f, k, x, y):
    """La fórmula f con su número k delante: el número empieza en x y el primer «=» queda a la altura y."""
    num = Tex(f"{k}.", font_size=f.font_size).set_color(GRAY_B)
    num.move_to([x, y, 0], aligned_edge=LEFT)
    f.next_to(num, RIGHT, buff=0.25)
    f.shift((y - f[0][f.ig[0]].get_y())*UP)
    num.set_y(y + 0.04)
    return VGroup(num, f)


def lista(props, x, y0, dy, desde=1):
    """Las fórmulas numeradas (desde `desde`), en columna: empiezan en x, la primera a la altura y0 y cada una dy más abajo."""
    return VGroup(*[numerada(f, desde + k, x, y0 - k*dy) for k, f in enumerate(props)])

EVW = (r"\EV{W}", 1, COLOR_CONJ2)     # el subespacio: segundo conjunto de la pantalla, en magenta
R2  = (r"\R[2]", 2, COLOR_CONJ)
SUB, SII, IMPL = (r"\subset", 1), (r"\Leftrightarrow", 1), (r"\Rightarrow", 1)
PUNTOS, BA, BC = (r"\cdots", 3), (r"\big(", 1), (r"\big)", 1)

def vgs(letra, sub, color=WHITE):
    """Vector con flecha y subíndice: cuatro glifos (asta, punta, letra y subíndice)."""
    return (rf"\vect[{sub}]{{{letra}}}", 4, color, "v")

def ess(letra, sub):
    """Escalar con subíndice: dos glifos."""
    return (rf"{letra}_{{{sub}}}", 2, COLOR_ESCALAR, "e")

def en(t):
    """Un número que hace de escalar (0, 1, 10, (-1)...): un glifo por carácter, en amarillo."""
    return (t, len(t), COLOR_ESCALAR, "e")

def lista_r2(t, color=WHITE):
    """Un vector numérico de R^2 en horizontal, como el libro: lista_r2("2,1") es (2, 1,). Un glifo por carácter, más los paréntesis y la coma final."""
    a, b = t.split(",")
    return (rf"({a},\,{b},)", len(a) + len(b) + 4, color, "v")


def nace_p(escena, origen, destino, pares, run_time=1.2):
    """La fórmula destino nace de la fórmula origen, pieza a pieza: cada par (i, j) copia la pieza i de origen en la
    pieza j de destino (dos piezas de origen pueden ir a la misma de destino); las demás piezas de destino aparecen."""
    hechos, anims, sobran = set(), [], []
    for i, j in pares:
        if j in hechos:
            tmp = destino.p[j].copy(); sobran.append(tmp)
            anims.append(TransformFromCopy(origen.p[i], tmp))
        else:
            hechos.add(j)
            anims.append(TransformFromCopy(origen.p[i], destino.p[j]))
    anims += [FadeIn(destino.p[j]) for j in range(len(destino.p)) if j not in hechos]
    escena.play(*anims, run_time=run_time)
    escena.remove(*sobran)

EV1 = (r"\EV{V}_1", 2, COLOR_CONJ)     # primer subespacio: rosa
EV2 = (r"\EV{V}_2", 2, COLOR_CONJ2)    # segundo subespacio: magenta
CAP, CUP, DP = (r"\cap", 1), (r"\cup", 1), (":", 1)
R3 = (r"\R[3]", 2, COLOR_CONJ)

def lista_r3(t, color=WHITE):
    """Un vector de R^3 en horizontal, como el libro: lista_r3("0,2,0") es (0, 2, 0,) y lista_r3("0,x_2,x_3"), (0, x_2, x_3,).
    Un glifo por carácter (sin contar «_»), más los paréntesis y las tres comas."""
    comps = t.split(",")
    assert len(comps) == 3, t
    return ("(" + r",\,".join(comps) + ",)", sum(len(c.replace("_", "")) for c in comps) + 5, color, "v")


def venn(centro, ancho=3.6, alto=3.2, sep=1.8):
    """Dos conjuntos que se solapan: el primero en rosa, el segundo en magenta y la zona común en blanco."""
    c = np.array(centro, dtype=float)
    e1 = Ellipse(width=ancho, height=alto, color=COLOR_CONJ, stroke_width=3).set_fill(COLOR_CONJ, opacity=0.12).move_to(c + sep/2*LEFT)
    e2 = Ellipse(width=ancho, height=alto, color=COLOR_CONJ2, stroke_width=3).set_fill(COLOR_CONJ2, opacity=0.15).move_to(c + sep/2*RIGHT)
    lente = Intersection(e1, e2, color=WHITE, stroke_width=3, fill_opacity=0.3)
    return e1, e2, lente


def con_visto(texto, font_size=30):
    """Una línea de una lista de comprobaciones: la marca y el texto."""
    return VGroup(visto(alto=0.2), Tex(texto, font_size=font_size)).arrange(RIGHT, buff=0.22)

def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def marco(mob, color=COLOR_ESCALAR, buff=0.1):
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08, stroke_width=3)


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def rotulo(antes, conj, despues, font_size=36, color=GRAY_A):
    """Un rótulo con un símbolo de conjunto (en rosa) en medio: antes + $conj$ + despues."""
    r = Tex(antes, f"${conj}$", despues, tex_template=myTemplate, font_size=font_size).set_color(color)
    r[1].set_color(COLOR_CONJ)
    return r


def texto_mat(*trozos, font_size=34, color=GRAY_A):
    """Un rótulo hecho de trozos: una cadena es texto; una tupla (tex, color) es una fórmula de ese color."""
    r = Tex(*[t if isinstance(t, str) else f"${t[0]}$" for t in trozos], tex_template=myTemplate, font_size=font_size).set_color(color)
    for k, t in enumerate(trozos):
        if not isinstance(t, str) and t[1] is not None:
            r[k].set_color(t[1])
    return r


def con_fondo(mob, buff=0.12):
    """El objeto sobre un fondo oscuro, para que se lea encima de una cuadrícula."""
    return VGroup(BackgroundRectangle(mob, fill_opacity=0.85, buff=buff), mob)


def flecha(ini, fin, color, ancho=5):
    return Arrow(ini, fin, buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12, tip_length=0.22)


def plano(xr, yr, unidad, origen):
    """Una cuadrícula de R^2 con el origen en el punto `origen` de la pantalla."""
    p = NumberPlane(x_range=(xr[0], xr[1], 1), y_range=(yr[0], yr[1], 1), x_length=unidad*(xr[1] - xr[0]), y_length=unidad*(yr[1] - yr[0]),
                    background_line_style={"stroke_width": 3, "stroke_opacity": 0.4})
    return p.shift(np.array(origen, dtype=float) - p.c2p(0, 0))


def aspa(lado=0.32, color=RED):
    return VGroup(Line([-1, -1, 0], [1, 1, 0]), Line([-1, 1, 0], [1, -1, 0])).set_color(color).set_stroke(width=6).scale(lado/2)


def visto(alto=0.24, color=WHITE):
    v = VMobject(color=color, stroke_width=5)
    v.set_points_as_corners([[-0.5, 0, 0], [-0.15, -0.4, 0], [0.55, 0.5, 0]])
    return v.scale_to_fit_height(alto)

# --- Colores de la lección 7 (plan de la tanda): matriz de coeficientes naranja, lado derecho verde vivo ---
COLOR_MA, COLOR_LD = COLOR_B, VERDE_VIVO

AM, IM = mt("A", COLOR_MA), mt("I")
XN, YN, ZN, BN = vn("x", COLOR_V1), vn("y", COLOR_V2), vn("0"), vn("b", COLOR_LD)
NUL  = (r"\nulls{A}", 4, [COLOR_CONJ, None, COLOR_MA, None])   # el espacio nulo: la ene, en el rosa de los conjuntos
NULI = (r"\nulls{I}", 4, [COLOR_CONJ, None, None, None])
LLA, LLC, MID, NE = (r"\{", 1), (r"\}", 1), (r"\;\mid\;", 1), (r"\ne", 2)
MXN = (r"m\times n", 3)

A_COLS = [[1, 1, -2], [1, -2, 1], [-2, 1, 1]]     # la matriz del ejemplo (la del libro, Sección 7.2), por columnas
B_EJ = [1, 1, -2]                                 # lado derecho no nulo del ejemplo de la escena 5


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


# lo que la voz afirma del ejemplo
assert por(A_COLS, [1, 1, 1]) == [0, 0, 0] and por(A_COLS, [2, 2, 2]) == [0, 0, 0] and por(A_COLS, [3, 3, 3]) == [0, 0, 0]
assert por(A_COLS, [0, 0, 0]) != B_EJ


def matriz(columnas, escala=0.62, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def columna(valores, color=WHITE, escala=0.62, v_buff=0.62):
    """Un vector en columna, entre paréntesis; las componentes, números o símbolos (x_1...)."""
    m = Matrix([[str(v)] for v in valores], v_buff=v_buff, left_bracket="(", right_bracket=")",
               element_to_mobject_config={"tex_template": myTemplate})
    m.get_entries().set_color(color)
    return m.scale(escala)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def en_igual(f, x, y, k=0):
    """La fórmula f con su pieza k (un signo igual, por lo general) en el punto (x, y)."""
    return f.shift(np.array([x, y, 0]) - f.p[k].get_center())


def nace_g(escena, origen, destino, pares, aparecen=(), run_time=1.2):
    """Como nace_p, pero solo aparecen las piezas de `aparecen`: cada par (i, j) copia la pieza i de origen en la pieza
    j de destino (dos piezas de origen pueden ir a la misma de destino). Origen y destino pueden ser la misma fórmula."""
    hechos, anims, sobran = set(), [], []
    for i, j in pares:
        d = destino.p[j]
        if j in hechos:
            d = d.copy(); sobran.append(d)
        hechos.add(j)
        anims.append(TransformFromCopy(origen.p[i], d))
    anims += [FadeIn(destino.p[j]) for j in aparecen]
    escena.play(*anims, run_time=run_time)
    escena.remove(*sobran)

class L07_V03_EspacioNulo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        SIM = formula(AM, XN, "=", ZN, font_size=52).move_to([-3.4, 2.1, 0])
        MA = matriz(A_COLS); CX = columna(["x_1", "x_2", "x_3"], COLOR_V1); IG = tx("=", font_size=44); CZ = columna([0, 0, 0])
        fila([MA, CX, IG, CZ], pegados=(0,)).move_to([-3.4, 0.75, 0])
        cab_s = Tex(tr("soluciones", "solutions"), font_size=34).set_color(GRAY_A).move_to([4.0, 2.1, 0])
        S0 = formula(lista_r3("0,0,0"), font_size=44).move_to([4.0, 1.35, 0])
        S1 = formula(lista_r3("1,1,1", COLOR_V1), font_size=44).move_to([4.0, 0.6, 0])
        mas_s = tx(r"\vdots", font_size=44).move_to([4.0, -0.15, 0])
        cols = [columna(c) for c in A_COLS]
        unos = [tx("1", COLOR_V1, font_size=40) for _ in range(3)]   # los números de una solución, en azul (L07-V01 y L07-V02)
        mas = [tx("+", font_size=40) for _ in range(2)]
        IG2 = tx("=", font_size=44); CZ2 = columna([0, 0, 0])
        fila([cols[0], unos[0], mas[0], cols[1], unos[1], mas[1], cols[2], unos[2], IG2, CZ2], pegados=(0, 3, 6)).move_to([-2.9, -1.9, 0])
        
        with self.voiceover(text=tr("""En este vídeo definiremos el espacio nulo de una matriz, y demostraremos que es un subespacio.""",
                                    """In this video we will define the null space of a matrix, and we will prove that it is a subspace.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos <bookmark mark='m'/> esta matriz, y el sistema de ecuaciones <bookmark mark='s'/> que la tiene como matriz de coeficientes. Su lado derecho <bookmark mark='z'/> es el vector nulo: es un sistema homogéneo.""",
                                    """Let us take <bookmark mark='m'/> this matrix, and the system of equations <bookmark mark='s'/> that has it as its coefficient matrix. Its right-hand side <bookmark mark='z'/> is the zero vector: it is a homogeneous system.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(MA), FadeIn(SIM.p[0]), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(CX), FadeIn(IG), FadeIn(SIM.p[1]), FadeIn(SIM.p[2]), run_time=0.7)
            self.wait_until_bookmark("z")
            self.play(FadeIn(CZ), FadeIn(SIM.p[3]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El vector nulo <bookmark mark='a'/> siempre es una solución de un sistema homogéneo: la solución trivial.""",
                                    """The zero vector <bookmark mark='a'/> is always a solution of a homogeneous system: the trivial solution.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(cab_s), FadeIn(S0), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pero este sistema tiene más soluciones. La suma <bookmark mark='c'/> de las tres columnas de esta matriz es el vector nulo. Así que el vector <bookmark mark='u'/> con sus tres componentes iguales a uno <bookmark mark='s'/> también es una solución.""",
                                    """But this system has more solutions. The sum <bookmark mark='c'/> of the three columns of this matrix is the zero vector. So the vector <bookmark mark='u'/> with all three components equal to one <bookmark mark='s'/> is also a solution.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(MA.get_columns()[j], cols[j].get_entries()) for j in range(3)],
                      *[FadeIn(cols[j].get_brackets()) for j in range(3)], *[FadeIn(x) for x in mas], FadeIn(IG2), FadeIn(CZ2), run_time=1.2)
            self.wait_until_bookmark("u")
            self.play(*[FadeIn(x, scale=1.5) for x in unos], run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(VGroup(*unos), S1), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Al conjunto <bookmark mark='n'/> de todas las soluciones de un sistema homogéneo le vamos a dar un nombre.""",
                                    """We are going to give a name <bookmark mark='n'/> to the set of all the solutions of a homogeneous system.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(mas_s), Create(marco(VGroup(S0, S1, mas_s), color=COLOR_CONJ, buff=0.2)), run_time=0.9)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El espacio nulo", "The null space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        l_A = VGroup(formula(AM, font_size=48), Tex(tr("de orden", "of order"), font_size=34).set_color(GRAY_A), formula(MXN, font_size=40)).arrange(RIGHT, buff=0.22).move_to([-3.6, 2.2, 0])
        SIS = formula(AM, XN, "=", ZN, font_size=52).move_to([-3.6, 1.3, 0])
        l_x = formula(XN, EN, RN, font_size=44).move_to([-3.6, 0.45, 0])
        nom = texto_mat(tr("espacio nulo de ", "null space of "), (r"\Mat{A}", COLOR_MA), font_size=38, color=WHITE).move_to([3.3, 2.0, 0])
        N = formula(NUL, font_size=64).move_to([3.3, 1.0, 0])
        DEF = formula(NUL, "=", LLA, XN, EN, RN, MID, AM, XN, "=", ZN, LLC, font_size=56).move_to([0, -1.2, 0])   # piezas: 0 N(A), 1 =, 2 {, 3 x, 4 en, 5 R^n, 6 |, 7 A, 8 x, 9 =, 10 0, 11 }
        ecs = VGroup(*DEF.p[7:11])
        caja = marco(ecs, buff=0.12)
        l_ec = Tex(tr("ecuaciones cartesianas", "Cartesian equations"), font_size=34).set_color(COLOR_ESCALAR).next_to(caja, DOWN, buff=0.25)
        
        with self.voiceover(text=tr("""Tomemos una matriz <bookmark mark='o'/> de orden 'm' por 'n', y el sistema homogéneo <bookmark mark='s'/> que la tiene como matriz de coeficientes. Sus soluciones <bookmark mark='x'/> son vectores de R n: tienen una componente por cada columna de la matriz.""",
                                    """Let us take a matrix <bookmark mark='o'/> of order 'm' by 'n', and the homogeneous system <bookmark mark='s'/> that has it as its coefficient matrix. Its solutions <bookmark mark='x'/> are vectors of R n: they have one component for each column of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("o")
            self.play(FadeIn(l_A), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(l_A[0].p[0], SIS.p[0]), *[FadeIn(SIS.p[k]) for k in (1, 2, 3)], run_time=0.8)
            self.wait_until_bookmark("x")
            self.play(TransformFromCopy(SIS.p[1], l_x.p[0]), FadeIn(l_x.p[1]), FadeIn(l_x.p[2]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El conjunto de todas esas soluciones se llama <bookmark mark='n'/> espacio nulo de la matriz, <bookmark mark='d'/> y lo denotamos así.""",
                                    """The set of all those solutions is called <bookmark mark='n'/> the null space of the matrix, <bookmark mark='d'/> and we denote it like this.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nom), run_time=0.7)
            self.wait_until_bookmark("d")
            self.play(FadeIn(N), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Es decir, el espacio nulo <bookmark mark='d'/> es el conjunto <bookmark mark='l'/> de los vectores de R n <bookmark mark='c'/> cuyo producto por la matriz es el vector nulo.""",
                                    """That is, the null space <bookmark mark='d'/> is the set <bookmark mark='l'/> of the vectors of R n <bookmark mark='c'/> whose product by the matrix is the zero vector.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(TransformFromCopy(N.p[0], DEF.p[0]), FadeIn(DEF.p[1]), run_time=0.8)
            self.wait_until_bookmark("l")
            self.play(FadeIn(DEF.p[2]), *[TransformFromCopy(l_x.p[k], DEF.p[3 + k]) for k in range(3)], run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(DEF.p[6]), *[TransformFromCopy(SIS.p[k], DEF.p[7 + k]) for k in range(4)], FadeIn(DEF.p[11]), run_time=0.9)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""El sistema <bookmark mark='s'/> describe el conjunto mediante ecuaciones. Por eso decimos que son <bookmark mark='e'/> unas ecuaciones cartesianas del espacio nulo. Sirven para comprobar si un vector pertenece al conjunto: basta multiplicarlo por la matriz.""",
                                    """The system <bookmark mark='s'/> describes the set by means of equations. That is why we say that these are <bookmark mark='e'/> Cartesian equations of the null space. They let us check whether a vector belongs to the set: we just multiply it by the matrix.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(Create(caja), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(FadeIn(l_ec), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos ejemplos", "Two examples"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XI = -4.2
        IX = formula(IM, XN, "=", ZN, font_size=52).move_to([XI, 1.9, 0])
        X0 = formula(XN, "=", ZN, font_size=52).move_to([XI, 0.8, 0])
        NI = formula(NULI, "=", LLA, ZN, LLC, font_size=52).move_to([XI, -0.5, 0])
        sep = Line([-1.6, 2.4, 0], [-1.6, -3.0, 0], color=GRAY_D, stroke_width=2)
        XD = 2.9
        MA = matriz(A_COLS, escala=0.55); lA = formula(AM, "=", font_size=44)
        fila([lA, MA]).move_to([XD, 1.75, 0])
        P1 = formula(lista_r3("1,1,1", COLOR_V1), EN, NUL, font_size=42).move_to([XD - 1.7, 0.3, 0])
        P2 = formula(lista_r3("2,2,2", COLOR_V2), EN, NUL, font_size=42).move_to([XD + 2.0, 0.3, 0])
        FS = formula(lista_r3("1,1,1", COLOR_V1), "+", lista_r3("2,2,2", COLOR_V2), "=", lista_r3("3,3,3"), font_size=42).move_to([XD, -0.9, 0])
        P3 = formula(lista_r3("3,3,3"), EN, NUL, font_size=42).move_to([XD, -1.8, 0])
        fin = Tex(tr("la suma de dos soluciones es otra solución", "the sum of two solutions is another solution"), font_size=32).set_color(GRAY_A).move_to([XD, -2.8, 0])
        
        with self.voiceover(text=tr("""Veamos dos ejemplos. Si la matriz de coeficientes <bookmark mark='i'/> es una matriz identidad, el producto por un vector <bookmark mark='x'/> da ese mismo vector. Así que la única solución es el vector nulo.""",
                                    """Let us look at two examples. If the coefficient matrix <bookmark mark='i'/> is an identity matrix, the product by a vector <bookmark mark='x'/> gives that same vector. So the only solution is the zero vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(IX), run_time=0.7)
            self.wait_until_bookmark("x")
            nace_p(self, IX, X0, [(1, 0), (2, 1), (3, 2)], run_time=0.9)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El espacio nulo de una matriz identidad <bookmark mark='n'/> solo contiene al vector nulo.""",
                                    """The null space of an identity matrix <bookmark mark='n'/> contains only the zero vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(NI), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En cambio, el espacio nulo <bookmark mark='a'/> de la matriz del principio contiene más vectores. Ya vimos que <bookmark mark='u'/> este vector es una solución. <bookmark mark='d'/> Y puede comprobar que este otro también lo es.""",
                                    """By contrast, the null space <bookmark mark='a'/> of the matrix we started with contains more vectors. We already saw that <bookmark mark='u'/> this vector is a solution. <bookmark mark='d'/> And you can check that this other one is a solution too.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(sep), FadeIn(lA), FadeIn(MA), run_time=0.8)
            self.wait_until_bookmark("u")
            self.play(FadeIn(P1), run_time=0.7)
            self.wait_until_bookmark("d")
            self.play(FadeIn(P2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Sumemos <bookmark mark='s'/> estos dos vectores. <bookmark mark='r'/> La suma <bookmark mark='p'/> también es una solución del sistema: la matriz por este vector da el vector nulo.""",
                                    """Let us add <bookmark mark='s'/> these two vectors. <bookmark mark='r'/> Their sum <bookmark mark='p'/> is also a solution of the system: the matrix times this vector gives the zero vector.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(P1.p[0], FS.p[0]), TransformFromCopy(P2.p[0], FS.p[2]), FadeIn(FS.p[1]), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(FadeIn(FS.p[3]), FadeIn(FS.p[4]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(TransformFromCopy(FS.p[4], P3.p[0]), FadeIn(P3.p[1]), FadeIn(P3.p[2]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En este ejemplo, <bookmark mark='f'/> la suma de dos soluciones es otra solución. Vamos a demostrar que con cualquier matriz ocurre lo mismo.""",
                                    """In this example, <bookmark mark='f'/> the sum of two solutions is another solution. We are going to prove that the same happens with any matrix.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El espacio nulo es un subespacio", "The null space is a subspace"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ENU = VGroup(formula(NUL, font_size=46), Tex(tr("es un subespacio de", "is a subspace of"), font_size=38), formula(RN, font_size=46)).arrange(RIGHT, buff=0.25).move_to([0, 2.5, 0])
        tareas = VGroup(Tex(tr("no es vacío", "it is not empty"), font_size=30), Tex(tr("cerrado para las combinaciones lineales", "closed under linear combinations"), font_size=30))
        tareas.arrange(RIGHT, buff=1.1).move_to([0, 1.8, 0]).set_color(GRAY_B).set_opacity(0.45)
        vistos = [visto(alto=0.2).next_to(t, RIGHT, buff=0.15) for t in tareas]
        def hecho(k):
            self.play(tareas[k].animate.set_opacity(1).set_color(WHITE), FadeIn(vistos[k]), run_time=0.5)
        # el conjunto no es vacío
        Z1 = formula(AM, ZN, "=", ZN, font_size=48).move_to([0, 0.6, 0])
        Z2 = formula(ZN, EN, NUL, font_size=48).move_to([0, -0.5, 0])
        # hipótesis
        XH = -5.5
        H1 = formula(AM, XN, "=", ZN, font_size=40).move_to([XH, 0.9, 0])
        H2 = formula(AM, YN, "=", ZN, font_size=40).move_to([XH, 0.2, 0])
        H3 = formula(EA, ",", EB, EN, RR, font_size=40).move_to([XH, -0.5, 0])
        # la cadena
        XE, YS, FSZ = -1.1, [0.95, 0.25, -0.45, -1.15, -1.85], 40
        F1 = en_igual(formula(AM, BA, EA, XN, "+", EB, YN, BC, "=", AM, BA, EA, XN, BC, "+", AM, BA, EB, YN, BC, font_size=FSZ), XE, YS[0], k=8)
        R2 = en_igual(formula("=", EA, BA, AM, XN, BC, "+", EB, BA, AM, YN, BC, font_size=FSZ), XE, YS[1])
        R3 = en_igual(formula("=", EA, ZN, "+", EB, ZN, font_size=FSZ), XE, YS[2])
        R4 = en_igual(formula("=", ZN, "+", ZN, font_size=FSZ), XE, YS[3])
        R5 = en_igual(formula("=", ZN, font_size=FSZ), XE, YS[4])
        XR = 3.0
        def regla(r, y):
            return r.set_color(GRAY_A).move_to([XR, y, 0], aligned_edge=LEFT)
        reglas = [regla(Tex(tr("propiedad distributiva", "distributive property"), font_size=28), YS[0]),
                  regla(Tex(tr("propiedad asociativa", "associative property"), font_size=28), YS[1]),
                  texto_mat((r"\Vect{x}", COLOR_V1), tr(" e ", " and "), (r"\Vect{y}", COLOR_V2), tr(" son soluciones", " are solutions"), font_size=28).move_to([XR, YS[2], 0], aligned_edge=LEFT),
                  regla(Tex(tr("múltiplo del vector nulo", "multiple of the zero vector"), font_size=28), YS[3]),
                  regla(Tex(tr("elemento neutro de la suma", "identity element of addition"), font_size=28), YS[4])]
        CF = formula(EA, XN, "+", EB, YN, EN, NUL, font_size=46).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Vamos a demostrar que el espacio nulo de una matriz <bookmark mark='t'/> es un subespacio de R n. Ya vimos que para ello basta <bookmark mark='n'/> que no sea vacío, <bookmark mark='c'/> y que sea cerrado para las combinaciones lineales de dos vectores.""",
                                    """We are going to prove that the null space of a matrix <bookmark mark='t'/> is a subspace of R n. We already saw that it is enough <bookmark mark='n'/> that it is not empty, <bookmark mark='c'/> and that it is closed under linear combinations of two vectors.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(FadeIn(ENU), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(FadeIn(tareas[0]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(tareas[1]), run_time=0.5)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\nulls{A}$ es un subespacio.", r"Prove that $\nulls{A}$ is a subspace."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el espacio nulo de una matriz es un subespacio.",
                                                 "Pause the video and try to prove that the null space of a matrix is a subspace."))
        
        with self.voiceover(text=tr("""La matriz por el vector nulo <bookmark mark='z'/> da el vector nulo. Así que el vector nulo <bookmark mark='n'/> pertenece al espacio nulo, que por tanto no es vacío.""",
                                    """The matrix times the zero vector <bookmark mark='z'/> gives the zero vector. So the zero vector <bookmark mark='n'/> belongs to the null space, which is therefore not empty.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(Z1), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(TransformFromCopy(Z1.p[1], Z2.p[0]), FadeIn(Z2.p[1]), TransformFromCopy(Z1.p[0], Z2.p[2]), run_time=0.9)
        hecho(0)
        self.wait(0.8)
        self.play(FadeOut(Z1), FadeOut(Z2), run_time=0.5)
        
        with self.voiceover(text=tr("""Tomemos ahora <bookmark mark='h'/> dos vectores del espacio nulo, es decir, dos soluciones del sistema, <bookmark mark='e'/> y dos números. Tenemos que ver que la matriz <bookmark mark='c'/> por una combinación lineal de los dos vectores también es el vector nulo.""",
                                    """Now let us take <bookmark mark='h'/> two vectors of the null space, that is, two solutions of the system, <bookmark mark='e'/> and two numbers. We have to see that the matrix <bookmark mark='c'/> times a linear combination of the two vectors is also the zero vector.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H1), FadeIn(H2), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(FadeIn(H3), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(F1.p[k]) for k in range(8)], run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de una matriz por un vector es distributivo respecto a la suma: <bookmark mark='d'/> podemos multiplicar la matriz por cada sumando.""",
                                    """The product of a matrix by a vector is distributive over addition: <bookmark mark='d'/> we can multiply the matrix by each term.""")) as tracker:
            self.play(FadeIn(reglas[0]), run_time=0.5)
            self.wait_until_bookmark("d")
            nace_g(self, F1, F1, [(0, 9), (0, 15), (1, 10), (2, 11), (3, 12), (4, 14), (5, 17), (6, 18), (7, 19)], aparecen=(8, 13, 16))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y es asociativo respecto al producto por un escalar: en cada sumando, <bookmark mark='e'/> el escalar pasa delante del producto.""",
                                    """And it is associative with scalar multiplication: in each term, <bookmark mark='e'/> the scalar moves in front of the product.""")) as tracker:
            self.play(FadeIn(reglas[1]), run_time=0.5)
            self.wait_until_bookmark("e")
            nace_g(self, F1, R2, [(9, 3), (10, 2), (11, 1), (12, 4), (13, 5), (14, 6), (15, 9), (16, 8), (17, 7), (18, 10), (19, 11)], aparecen=(0,))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como los dos vectores son soluciones del sistema, <bookmark mark='z'/> cada uno de estos productos es el vector nulo.""",
                                    """Since both vectors are solutions of the system, <bookmark mark='z'/> each of these products is the zero vector.""")) as tracker:
            antes = destaca(self, [H1, H2], factor=1.15)
            self.play(FadeIn(reglas[2]), run_time=0.4)
            self.wait_until_bookmark("z")
            nace_g(self, R2, R3, [(1, 1), (3, 2), (4, 2), (6, 3), (7, 4), (9, 5), (10, 5)], aparecen=(0,))
            suelta(self, [H1, H2], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un múltiplo del vector nulo <bookmark mark='m'/> es el vector nulo.""",
                                    """A multiple of the zero vector <bookmark mark='m'/> is the zero vector.""")) as tracker:
            self.play(FadeIn(reglas[3]), run_time=0.5)
            self.wait_until_bookmark("m")
            nace_g(self, R3, R4, [(1, 1), (2, 1), (3, 2), (4, 3), (5, 3)], aparecen=(0,), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y el vector nulo es el elemento neutro de la suma: <bookmark mark='s'/> el resultado es el vector nulo.""",
                                    """And the zero vector is the identity element of addition: <bookmark mark='s'/> the result is the zero vector.""")) as tracker:
            self.play(FadeIn(reglas[4]), run_time=0.5)
            self.wait_until_bookmark("s")
            nace_g(self, R4, R5, [(1, 1), (3, 1)], aparecen=(0,), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La combinación lineal <bookmark mark='c'/> también es una solución del sistema: pertenece al espacio nulo.""",
                                    """The linear combination <bookmark mark='c'/> is also a solution of the system: it belongs to the null space.""")) as tracker:
            ext = VGroup(*F1.p[0:8]); antes = [ext.copy(), R5.p[1].copy()]
            self.play(ext.animate.scale(1.15), R5.p[1].animate.scale(1.3).set_color(COLOR_ESCALAR), run_time=0.3)   # los dos extremos de la cadena
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(F1.p[2 + k], CF.p[k]) for k in range(5)], FadeIn(CF.p[5]), FadeIn(CF.p[6]), run_time=1.0)
            suelta(self, [ext, R5.p[1]], antes)
        hecho(1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='t'/> el espacio nulo de una matriz de n columnas es un subespacio de R n.""",
                                    """So <bookmark mark='t'/> the null space of a matrix with n columns is a subspace of R n.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(Create(marco(ENU, buff=0.15)), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Si el sistema no es homogéneo", "If the system is not homogeneous"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA = matriz(A_COLS); CX = columna(["x_1", "x_2", "x_3"], COLOR_V1); IG = tx("=", font_size=44); CB = columna(B_EJ, COLOR_LD)
        fila([MA, CX, IG, CB], pegados=(0,)).move_to([-3.2, 1.5, 0])
        SB = formula(AM, XN, "=", BN, font_size=52).move_to([3.4, 1.9, 0])
        BNZ = formula(BN, NE, ZN, font_size=44).move_to([3.4, 1.1, 0])
        A0 = formula(AM, ZN, "=", ZN, NE, BN, font_size=52).move_to([0, -0.5, 0])          # piezas: 0 A, 1 0, 2 =, 3 0, 4 distinto, 5 b
        noz = VGroup(formula(ZN, font_size=46), Tex(tr("no es una solución", "is not a solution"), font_size=36)).arrange(RIGHT, buff=0.25).move_to([0, -1.6, 0])
        x_c = aspa(lado=0.28)
        t_c = Tex(tr("el conjunto de soluciones no es un subespacio", "the set of solutions is not a subspace"), font_size=36)
        VGroup(x_c, t_c).arrange(RIGHT, buff=0.3).move_to([0, -2.8, 0])
        
        with self.voiceover(text=tr("""Cambiemos ahora el lado derecho <bookmark mark='b'/> por un vector que no sea nulo. <bookmark mark='s'/> El sistema ya no es homogéneo.""",
                                    """Now let us change the right-hand side <bookmark mark='b'/> to a vector that is not zero. <bookmark mark='s'/> The system is no longer homogeneous.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(CX), FadeIn(IG), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(FadeIn(CB, scale=1.2), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SB), FadeIn(BNZ), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz por el vector nulo <bookmark mark='z'/> da el vector nulo, <bookmark mark='n'/> que no es el lado derecho. Así que el vector nulo <bookmark mark='x'/> no es una solución del sistema.""",
                                    """The matrix times the zero vector <bookmark mark='z'/> gives the zero vector, <bookmark mark='n'/> which is not the right-hand side. So the zero vector <bookmark mark='x'/> is not a solution of the system.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(*[FadeIn(A0.p[k]) for k in range(4)], run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(FadeIn(A0.p[4]), TransformFromCopy(SB.p[3], A0.p[5]), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(noz), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y ya vimos que todo subespacio contiene al vector nulo. Por tanto, el conjunto de soluciones de un sistema que no es homogéneo <bookmark mark='c'/> nunca es un subespacio.""",
                                    """And we already saw that every subspace contains the zero vector. Therefore, the set of solutions of a system that is not homogeneous <bookmark mark='c'/> is never a subspace.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(x_c), FadeIn(t_c), run_time=0.7)
        self.wait(1.5)   # antes del resumen

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DEF = formula(NUL, "=", LLA, XN, EN, RN, MID, AM, XN, "=", ZN, LLC, font_size=52).move_to([0, 2.0, 0])
        SUBE = VGroup(formula(NUL, font_size=46), Tex(tr("es un subespacio de", "is a subspace of"), font_size=38), formula(RN, font_size=46)).arrange(RIGHT, buff=0.25).move_to([0, 0.7, 0])
        v_s = visto().next_to(SUBE, RIGHT, buff=0.3)
        CL = formula(AM, XN, "=", ZN, ",", AM, YN, "=", ZN, IMPL, AM, BA, EA, XN, "+", EB, YN, BC, "=", ZN, font_size=42).move_to([0, -0.4, 0])
        NH = VGroup(formula(AM, XN, "=", BN, ",", BN, NE, ZN, font_size=44), Tex(tr("sus soluciones no forman un subespacio", "its solutions do not form a subspace"), font_size=34)).arrange(RIGHT, buff=0.4).move_to([0.3, -2.0, 0])
        x_n = aspa(lado=0.26).next_to(NH, LEFT, buff=0.3)
        
        with self.voiceover(text=tr("""Resumamos. El espacio nulo de una matriz <bookmark mark='d'/> es el conjunto de las soluciones del sistema homogéneo que la tiene como matriz de coeficientes.""",
                                    """Let us sum up. The null space of a matrix <bookmark mark='d'/> is the set of the solutions of the homogeneous system that has it as its coefficient matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Es un subespacio: <bookmark mark='s'/> las combinaciones lineales <bookmark mark='c'/> de soluciones de un sistema homogéneo también son soluciones.""",
                                    """It is a subspace: <bookmark mark='s'/> the linear combinations <bookmark mark='c'/> of solutions of a homogeneous system are also solutions.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(SUBE), FadeIn(v_s), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(CL), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cambio, las soluciones de un sistema <bookmark mark='n'/> que no es homogéneo no forman un subespacio.""",
                                    """By contrast, the solutions of a system <bookmark mark='n'/> that is not homogeneous do not form a subspace.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(NH), FadeIn(x_n), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos un método para encontrar todas las soluciones de un sistema homogéneo.""",
                                    """In the next video we will see a method to find all the solutions of a homogeneous system.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L07_V03_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L07_V03_E01_SistemaHomogeneo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        SIM = formula(AM, XN, "=", ZN, font_size=52).move_to([-3.4, 2.1, 0])
        MA = matriz(A_COLS); CX = columna(["x_1", "x_2", "x_3"], COLOR_V1); IG = tx("=", font_size=44); CZ = columna([0, 0, 0])
        fila([MA, CX, IG, CZ], pegados=(0,)).move_to([-3.4, 0.75, 0])
        cab_s = Tex(tr("soluciones", "solutions"), font_size=34).set_color(GRAY_A).move_to([4.0, 2.1, 0])
        S0 = formula(lista_r3("0,0,0"), font_size=44).move_to([4.0, 1.35, 0])
        S1 = formula(lista_r3("1,1,1", COLOR_V1), font_size=44).move_to([4.0, 0.6, 0])
        mas_s = tx(r"\vdots", font_size=44).move_to([4.0, -0.15, 0])
        cols = [columna(c) for c in A_COLS]
        unos = [tx("1", COLOR_V1, font_size=40) for _ in range(3)]   # los números de una solución, en azul (L07-V01 y L07-V02)
        mas = [tx("+", font_size=40) for _ in range(2)]
        IG2 = tx("=", font_size=44); CZ2 = columna([0, 0, 0])
        fila([cols[0], unos[0], mas[0], cols[1], unos[1], mas[1], cols[2], unos[2], IG2, CZ2], pegados=(0, 3, 6)).move_to([-2.9, -1.9, 0])
        
        with self.voiceover(text=tr("""En este vídeo definiremos el espacio nulo de una matriz, y demostraremos que es un subespacio.""",
                                    """In this video we will define the null space of a matrix, and we will prove that it is a subspace.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos <bookmark mark='m'/> esta matriz, y el sistema de ecuaciones <bookmark mark='s'/> que la tiene como matriz de coeficientes. Su lado derecho <bookmark mark='z'/> es el vector nulo: es un sistema homogéneo.""",
                                    """Let us take <bookmark mark='m'/> this matrix, and the system of equations <bookmark mark='s'/> that has it as its coefficient matrix. Its right-hand side <bookmark mark='z'/> is the zero vector: it is a homogeneous system.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(MA), FadeIn(SIM.p[0]), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(CX), FadeIn(IG), FadeIn(SIM.p[1]), FadeIn(SIM.p[2]), run_time=0.7)
            self.wait_until_bookmark("z")
            self.play(FadeIn(CZ), FadeIn(SIM.p[3]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El vector nulo <bookmark mark='a'/> siempre es una solución de un sistema homogéneo: la solución trivial.""",
                                    """The zero vector <bookmark mark='a'/> is always a solution of a homogeneous system: the trivial solution.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(cab_s), FadeIn(S0), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pero este sistema tiene más soluciones. La suma <bookmark mark='c'/> de las tres columnas de esta matriz es el vector nulo. Así que el vector <bookmark mark='u'/> con sus tres componentes iguales a uno <bookmark mark='s'/> también es una solución.""",
                                    """But this system has more solutions. The sum <bookmark mark='c'/> of the three columns of this matrix is the zero vector. So the vector <bookmark mark='u'/> with all three components equal to one <bookmark mark='s'/> is also a solution.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(MA.get_columns()[j], cols[j].get_entries()) for j in range(3)],
                      *[FadeIn(cols[j].get_brackets()) for j in range(3)], *[FadeIn(x) for x in mas], FadeIn(IG2), FadeIn(CZ2), run_time=1.2)
            self.wait_until_bookmark("u")
            self.play(*[FadeIn(x, scale=1.5) for x in unos], run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(VGroup(*unos), S1), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Al conjunto <bookmark mark='n'/> de todas las soluciones de un sistema homogéneo le vamos a dar un nombre.""",
                                    """We are going to give a name <bookmark mark='n'/> to the set of all the solutions of a homogeneous system.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(mas_s), Create(marco(VGroup(S0, S1, mas_s), color=COLOR_CONJ, buff=0.2)), run_time=0.9)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V03_E02_EspacioNulo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El espacio nulo", "The null space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        l_A = VGroup(formula(AM, font_size=48), Tex(tr("de orden", "of order"), font_size=34).set_color(GRAY_A), formula(MXN, font_size=40)).arrange(RIGHT, buff=0.22).move_to([-3.6, 2.2, 0])
        SIS = formula(AM, XN, "=", ZN, font_size=52).move_to([-3.6, 1.3, 0])
        l_x = formula(XN, EN, RN, font_size=44).move_to([-3.6, 0.45, 0])
        nom = texto_mat(tr("espacio nulo de ", "null space of "), (r"\Mat{A}", COLOR_MA), font_size=38, color=WHITE).move_to([3.3, 2.0, 0])
        N = formula(NUL, font_size=64).move_to([3.3, 1.0, 0])
        DEF = formula(NUL, "=", LLA, XN, EN, RN, MID, AM, XN, "=", ZN, LLC, font_size=56).move_to([0, -1.2, 0])   # piezas: 0 N(A), 1 =, 2 {, 3 x, 4 en, 5 R^n, 6 |, 7 A, 8 x, 9 =, 10 0, 11 }
        ecs = VGroup(*DEF.p[7:11])
        caja = marco(ecs, buff=0.12)
        l_ec = Tex(tr("ecuaciones cartesianas", "Cartesian equations"), font_size=34).set_color(COLOR_ESCALAR).next_to(caja, DOWN, buff=0.25)
        
        with self.voiceover(text=tr("""Tomemos una matriz <bookmark mark='o'/> de orden 'm' por 'n', y el sistema homogéneo <bookmark mark='s'/> que la tiene como matriz de coeficientes. Sus soluciones <bookmark mark='x'/> son vectores de R n: tienen una componente por cada columna de la matriz.""",
                                    """Let us take a matrix <bookmark mark='o'/> of order 'm' by 'n', and the homogeneous system <bookmark mark='s'/> that has it as its coefficient matrix. Its solutions <bookmark mark='x'/> are vectors of R n: they have one component for each column of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("o")
            self.play(FadeIn(l_A), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(l_A[0].p[0], SIS.p[0]), *[FadeIn(SIS.p[k]) for k in (1, 2, 3)], run_time=0.8)
            self.wait_until_bookmark("x")
            self.play(TransformFromCopy(SIS.p[1], l_x.p[0]), FadeIn(l_x.p[1]), FadeIn(l_x.p[2]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El conjunto de todas esas soluciones se llama <bookmark mark='n'/> espacio nulo de la matriz, <bookmark mark='d'/> y lo denotamos así.""",
                                    """The set of all those solutions is called <bookmark mark='n'/> the null space of the matrix, <bookmark mark='d'/> and we denote it like this.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nom), run_time=0.7)
            self.wait_until_bookmark("d")
            self.play(FadeIn(N), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Es decir, el espacio nulo <bookmark mark='d'/> es el conjunto <bookmark mark='l'/> de los vectores de R n <bookmark mark='c'/> cuyo producto por la matriz es el vector nulo.""",
                                    """That is, the null space <bookmark mark='d'/> is the set <bookmark mark='l'/> of the vectors of R n <bookmark mark='c'/> whose product by the matrix is the zero vector.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(TransformFromCopy(N.p[0], DEF.p[0]), FadeIn(DEF.p[1]), run_time=0.8)
            self.wait_until_bookmark("l")
            self.play(FadeIn(DEF.p[2]), *[TransformFromCopy(l_x.p[k], DEF.p[3 + k]) for k in range(3)], run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(DEF.p[6]), *[TransformFromCopy(SIS.p[k], DEF.p[7 + k]) for k in range(4)], FadeIn(DEF.p[11]), run_time=0.9)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""El sistema <bookmark mark='s'/> describe el conjunto mediante ecuaciones. Por eso decimos que son <bookmark mark='e'/> unas ecuaciones cartesianas del espacio nulo. Sirven para comprobar si un vector pertenece al conjunto: basta multiplicarlo por la matriz.""",
                                    """The system <bookmark mark='s'/> describes the set by means of equations. That is why we say that these are <bookmark mark='e'/> Cartesian equations of the null space. They let us check whether a vector belongs to the set: we just multiply it by the matrix.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(Create(caja), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(FadeIn(l_ec), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V03_E03_DosEjemplos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos ejemplos", "Two examples"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XI = -4.2
        IX = formula(IM, XN, "=", ZN, font_size=52).move_to([XI, 1.9, 0])
        X0 = formula(XN, "=", ZN, font_size=52).move_to([XI, 0.8, 0])
        NI = formula(NULI, "=", LLA, ZN, LLC, font_size=52).move_to([XI, -0.5, 0])
        sep = Line([-1.6, 2.4, 0], [-1.6, -3.0, 0], color=GRAY_D, stroke_width=2)
        XD = 2.9
        MA = matriz(A_COLS, escala=0.55); lA = formula(AM, "=", font_size=44)
        fila([lA, MA]).move_to([XD, 1.75, 0])
        P1 = formula(lista_r3("1,1,1", COLOR_V1), EN, NUL, font_size=42).move_to([XD - 1.7, 0.3, 0])
        P2 = formula(lista_r3("2,2,2", COLOR_V2), EN, NUL, font_size=42).move_to([XD + 2.0, 0.3, 0])
        FS = formula(lista_r3("1,1,1", COLOR_V1), "+", lista_r3("2,2,2", COLOR_V2), "=", lista_r3("3,3,3"), font_size=42).move_to([XD, -0.9, 0])
        P3 = formula(lista_r3("3,3,3"), EN, NUL, font_size=42).move_to([XD, -1.8, 0])
        fin = Tex(tr("la suma de dos soluciones es otra solución", "the sum of two solutions is another solution"), font_size=32).set_color(GRAY_A).move_to([XD, -2.8, 0])
        
        with self.voiceover(text=tr("""Veamos dos ejemplos. Si la matriz de coeficientes <bookmark mark='i'/> es una matriz identidad, el producto por un vector <bookmark mark='x'/> da ese mismo vector. Así que la única solución es el vector nulo.""",
                                    """Let us look at two examples. If the coefficient matrix <bookmark mark='i'/> is an identity matrix, the product by a vector <bookmark mark='x'/> gives that same vector. So the only solution is the zero vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(IX), run_time=0.7)
            self.wait_until_bookmark("x")
            nace_p(self, IX, X0, [(1, 0), (2, 1), (3, 2)], run_time=0.9)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El espacio nulo de una matriz identidad <bookmark mark='n'/> solo contiene al vector nulo.""",
                                    """The null space of an identity matrix <bookmark mark='n'/> contains only the zero vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(NI), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En cambio, el espacio nulo <bookmark mark='a'/> de la matriz del principio contiene más vectores. Ya vimos que <bookmark mark='u'/> este vector es una solución. <bookmark mark='d'/> Y puede comprobar que este otro también lo es.""",
                                    """By contrast, the null space <bookmark mark='a'/> of the matrix we started with contains more vectors. We already saw that <bookmark mark='u'/> this vector is a solution. <bookmark mark='d'/> And you can check that this other one is a solution too.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(sep), FadeIn(lA), FadeIn(MA), run_time=0.8)
            self.wait_until_bookmark("u")
            self.play(FadeIn(P1), run_time=0.7)
            self.wait_until_bookmark("d")
            self.play(FadeIn(P2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Sumemos <bookmark mark='s'/> estos dos vectores. <bookmark mark='r'/> La suma <bookmark mark='p'/> también es una solución del sistema: la matriz por este vector da el vector nulo.""",
                                    """Let us add <bookmark mark='s'/> these two vectors. <bookmark mark='r'/> Their sum <bookmark mark='p'/> is also a solution of the system: the matrix times this vector gives the zero vector.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(P1.p[0], FS.p[0]), TransformFromCopy(P2.p[0], FS.p[2]), FadeIn(FS.p[1]), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(FadeIn(FS.p[3]), FadeIn(FS.p[4]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(TransformFromCopy(FS.p[4], P3.p[0]), FadeIn(P3.p[1]), FadeIn(P3.p[2]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En este ejemplo, <bookmark mark='f'/> la suma de dos soluciones es otra solución. Vamos a demostrar que con cualquier matriz ocurre lo mismo.""",
                                    """In this example, <bookmark mark='f'/> the sum of two solutions is another solution. We are going to prove that the same happens with any matrix.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V03_E04_EsUnSubespacio(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El espacio nulo es un subespacio", "The null space is a subspace"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ENU = VGroup(formula(NUL, font_size=46), Tex(tr("es un subespacio de", "is a subspace of"), font_size=38), formula(RN, font_size=46)).arrange(RIGHT, buff=0.25).move_to([0, 2.5, 0])
        tareas = VGroup(Tex(tr("no es vacío", "it is not empty"), font_size=30), Tex(tr("cerrado para las combinaciones lineales", "closed under linear combinations"), font_size=30))
        tareas.arrange(RIGHT, buff=1.1).move_to([0, 1.8, 0]).set_color(GRAY_B).set_opacity(0.45)
        vistos = [visto(alto=0.2).next_to(t, RIGHT, buff=0.15) for t in tareas]
        def hecho(k):
            self.play(tareas[k].animate.set_opacity(1).set_color(WHITE), FadeIn(vistos[k]), run_time=0.5)
        # el conjunto no es vacío
        Z1 = formula(AM, ZN, "=", ZN, font_size=48).move_to([0, 0.6, 0])
        Z2 = formula(ZN, EN, NUL, font_size=48).move_to([0, -0.5, 0])
        # hipótesis
        XH = -5.5
        H1 = formula(AM, XN, "=", ZN, font_size=40).move_to([XH, 0.9, 0])
        H2 = formula(AM, YN, "=", ZN, font_size=40).move_to([XH, 0.2, 0])
        H3 = formula(EA, ",", EB, EN, RR, font_size=40).move_to([XH, -0.5, 0])
        # la cadena
        XE, YS, FSZ = -1.1, [0.95, 0.25, -0.45, -1.15, -1.85], 40
        F1 = en_igual(formula(AM, BA, EA, XN, "+", EB, YN, BC, "=", AM, BA, EA, XN, BC, "+", AM, BA, EB, YN, BC, font_size=FSZ), XE, YS[0], k=8)
        R2 = en_igual(formula("=", EA, BA, AM, XN, BC, "+", EB, BA, AM, YN, BC, font_size=FSZ), XE, YS[1])
        R3 = en_igual(formula("=", EA, ZN, "+", EB, ZN, font_size=FSZ), XE, YS[2])
        R4 = en_igual(formula("=", ZN, "+", ZN, font_size=FSZ), XE, YS[3])
        R5 = en_igual(formula("=", ZN, font_size=FSZ), XE, YS[4])
        XR = 3.0
        def regla(r, y):
            return r.set_color(GRAY_A).move_to([XR, y, 0], aligned_edge=LEFT)
        reglas = [regla(Tex(tr("propiedad distributiva", "distributive property"), font_size=28), YS[0]),
                  regla(Tex(tr("propiedad asociativa", "associative property"), font_size=28), YS[1]),
                  texto_mat((r"\Vect{x}", COLOR_V1), tr(" e ", " and "), (r"\Vect{y}", COLOR_V2), tr(" son soluciones", " are solutions"), font_size=28).move_to([XR, YS[2], 0], aligned_edge=LEFT),
                  regla(Tex(tr("múltiplo del vector nulo", "multiple of the zero vector"), font_size=28), YS[3]),
                  regla(Tex(tr("elemento neutro de la suma", "identity element of addition"), font_size=28), YS[4])]
        CF = formula(EA, XN, "+", EB, YN, EN, NUL, font_size=46).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Vamos a demostrar que el espacio nulo de una matriz <bookmark mark='t'/> es un subespacio de R n. Ya vimos que para ello basta <bookmark mark='n'/> que no sea vacío, <bookmark mark='c'/> y que sea cerrado para las combinaciones lineales de dos vectores.""",
                                    """We are going to prove that the null space of a matrix <bookmark mark='t'/> is a subspace of R n. We already saw that it is enough <bookmark mark='n'/> that it is not empty, <bookmark mark='c'/> and that it is closed under linear combinations of two vectors.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(FadeIn(ENU), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(FadeIn(tareas[0]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(tareas[1]), run_time=0.5)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\nulls{A}$ es un subespacio.", r"Prove that $\nulls{A}$ is a subspace."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el espacio nulo de una matriz es un subespacio.",
                                                 "Pause the video and try to prove that the null space of a matrix is a subspace."))
        
        with self.voiceover(text=tr("""La matriz por el vector nulo <bookmark mark='z'/> da el vector nulo. Así que el vector nulo <bookmark mark='n'/> pertenece al espacio nulo, que por tanto no es vacío.""",
                                    """The matrix times the zero vector <bookmark mark='z'/> gives the zero vector. So the zero vector <bookmark mark='n'/> belongs to the null space, which is therefore not empty.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(Z1), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(TransformFromCopy(Z1.p[1], Z2.p[0]), FadeIn(Z2.p[1]), TransformFromCopy(Z1.p[0], Z2.p[2]), run_time=0.9)
        hecho(0)
        self.wait(0.8)
        self.play(FadeOut(Z1), FadeOut(Z2), run_time=0.5)
        
        with self.voiceover(text=tr("""Tomemos ahora <bookmark mark='h'/> dos vectores del espacio nulo, es decir, dos soluciones del sistema, <bookmark mark='e'/> y dos números. Tenemos que ver que la matriz <bookmark mark='c'/> por una combinación lineal de los dos vectores también es el vector nulo.""",
                                    """Now let us take <bookmark mark='h'/> two vectors of the null space, that is, two solutions of the system, <bookmark mark='e'/> and two numbers. We have to see that the matrix <bookmark mark='c'/> times a linear combination of the two vectors is also the zero vector.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H1), FadeIn(H2), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(FadeIn(H3), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(F1.p[k]) for k in range(8)], run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de una matriz por un vector es distributivo respecto a la suma: <bookmark mark='d'/> podemos multiplicar la matriz por cada sumando.""",
                                    """The product of a matrix by a vector is distributive over addition: <bookmark mark='d'/> we can multiply the matrix by each term.""")) as tracker:
            self.play(FadeIn(reglas[0]), run_time=0.5)
            self.wait_until_bookmark("d")
            nace_g(self, F1, F1, [(0, 9), (0, 15), (1, 10), (2, 11), (3, 12), (4, 14), (5, 17), (6, 18), (7, 19)], aparecen=(8, 13, 16))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y es asociativo respecto al producto por un escalar: en cada sumando, <bookmark mark='e'/> el escalar pasa delante del producto.""",
                                    """And it is associative with scalar multiplication: in each term, <bookmark mark='e'/> the scalar moves in front of the product.""")) as tracker:
            self.play(FadeIn(reglas[1]), run_time=0.5)
            self.wait_until_bookmark("e")
            nace_g(self, F1, R2, [(9, 3), (10, 2), (11, 1), (12, 4), (13, 5), (14, 6), (15, 9), (16, 8), (17, 7), (18, 10), (19, 11)], aparecen=(0,))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como los dos vectores son soluciones del sistema, <bookmark mark='z'/> cada uno de estos productos es el vector nulo.""",
                                    """Since both vectors are solutions of the system, <bookmark mark='z'/> each of these products is the zero vector.""")) as tracker:
            antes = destaca(self, [H1, H2], factor=1.15)
            self.play(FadeIn(reglas[2]), run_time=0.4)
            self.wait_until_bookmark("z")
            nace_g(self, R2, R3, [(1, 1), (3, 2), (4, 2), (6, 3), (7, 4), (9, 5), (10, 5)], aparecen=(0,))
            suelta(self, [H1, H2], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un múltiplo del vector nulo <bookmark mark='m'/> es el vector nulo.""",
                                    """A multiple of the zero vector <bookmark mark='m'/> is the zero vector.""")) as tracker:
            self.play(FadeIn(reglas[3]), run_time=0.5)
            self.wait_until_bookmark("m")
            nace_g(self, R3, R4, [(1, 1), (2, 1), (3, 2), (4, 3), (5, 3)], aparecen=(0,), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y el vector nulo es el elemento neutro de la suma: <bookmark mark='s'/> el resultado es el vector nulo.""",
                                    """And the zero vector is the identity element of addition: <bookmark mark='s'/> the result is the zero vector.""")) as tracker:
            self.play(FadeIn(reglas[4]), run_time=0.5)
            self.wait_until_bookmark("s")
            nace_g(self, R4, R5, [(1, 1), (3, 1)], aparecen=(0,), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La combinación lineal <bookmark mark='c'/> también es una solución del sistema: pertenece al espacio nulo.""",
                                    """The linear combination <bookmark mark='c'/> is also a solution of the system: it belongs to the null space.""")) as tracker:
            ext = VGroup(*F1.p[0:8]); antes = [ext.copy(), R5.p[1].copy()]
            self.play(ext.animate.scale(1.15), R5.p[1].animate.scale(1.3).set_color(COLOR_ESCALAR), run_time=0.3)   # los dos extremos de la cadena
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(F1.p[2 + k], CF.p[k]) for k in range(5)], FadeIn(CF.p[5]), FadeIn(CF.p[6]), run_time=1.0)
            suelta(self, [ext, R5.p[1]], antes)
        hecho(1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='t'/> el espacio nulo de una matriz de n columnas es un subespacio de R n.""",
                                    """So <bookmark mark='t'/> the null space of a matrix with n columns is a subspace of R n.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(Create(marco(ENU, buff=0.15)), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V03_E05_NoHomogeneos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Si el sistema no es homogéneo", "If the system is not homogeneous"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA = matriz(A_COLS); CX = columna(["x_1", "x_2", "x_3"], COLOR_V1); IG = tx("=", font_size=44); CB = columna(B_EJ, COLOR_LD)
        fila([MA, CX, IG, CB], pegados=(0,)).move_to([-3.2, 1.5, 0])
        SB = formula(AM, XN, "=", BN, font_size=52).move_to([3.4, 1.9, 0])
        BNZ = formula(BN, NE, ZN, font_size=44).move_to([3.4, 1.1, 0])
        A0 = formula(AM, ZN, "=", ZN, NE, BN, font_size=52).move_to([0, -0.5, 0])          # piezas: 0 A, 1 0, 2 =, 3 0, 4 distinto, 5 b
        noz = VGroup(formula(ZN, font_size=46), Tex(tr("no es una solución", "is not a solution"), font_size=36)).arrange(RIGHT, buff=0.25).move_to([0, -1.6, 0])
        x_c = aspa(lado=0.28)
        t_c = Tex(tr("el conjunto de soluciones no es un subespacio", "the set of solutions is not a subspace"), font_size=36)
        VGroup(x_c, t_c).arrange(RIGHT, buff=0.3).move_to([0, -2.8, 0])
        
        with self.voiceover(text=tr("""Cambiemos ahora el lado derecho <bookmark mark='b'/> por un vector que no sea nulo. <bookmark mark='s'/> El sistema ya no es homogéneo.""",
                                    """Now let us change the right-hand side <bookmark mark='b'/> to a vector that is not zero. <bookmark mark='s'/> The system is no longer homogeneous.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(CX), FadeIn(IG), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(FadeIn(CB, scale=1.2), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SB), FadeIn(BNZ), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz por el vector nulo <bookmark mark='z'/> da el vector nulo, <bookmark mark='n'/> que no es el lado derecho. Así que el vector nulo <bookmark mark='x'/> no es una solución del sistema.""",
                                    """The matrix times the zero vector <bookmark mark='z'/> gives the zero vector, <bookmark mark='n'/> which is not the right-hand side. So the zero vector <bookmark mark='x'/> is not a solution of the system.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(*[FadeIn(A0.p[k]) for k in range(4)], run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(FadeIn(A0.p[4]), TransformFromCopy(SB.p[3], A0.p[5]), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(noz), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y ya vimos que todo subespacio contiene al vector nulo. Por tanto, el conjunto de soluciones de un sistema que no es homogéneo <bookmark mark='c'/> nunca es un subespacio.""",
                                    """And we already saw that every subspace contains the zero vector. Therefore, the set of solutions of a system that is not homogeneous <bookmark mark='c'/> is never a subspace.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(x_c), FadeIn(t_c), run_time=0.7)
        self.wait(1.5)   # antes del resumen

class L07_V03_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DEF = formula(NUL, "=", LLA, XN, EN, RN, MID, AM, XN, "=", ZN, LLC, font_size=52).move_to([0, 2.0, 0])
        SUBE = VGroup(formula(NUL, font_size=46), Tex(tr("es un subespacio de", "is a subspace of"), font_size=38), formula(RN, font_size=46)).arrange(RIGHT, buff=0.25).move_to([0, 0.7, 0])
        v_s = visto().next_to(SUBE, RIGHT, buff=0.3)
        CL = formula(AM, XN, "=", ZN, ",", AM, YN, "=", ZN, IMPL, AM, BA, EA, XN, "+", EB, YN, BC, "=", ZN, font_size=42).move_to([0, -0.4, 0])
        NH = VGroup(formula(AM, XN, "=", BN, ",", BN, NE, ZN, font_size=44), Tex(tr("sus soluciones no forman un subespacio", "its solutions do not form a subspace"), font_size=34)).arrange(RIGHT, buff=0.4).move_to([0.3, -2.0, 0])
        x_n = aspa(lado=0.26).next_to(NH, LEFT, buff=0.3)
        
        with self.voiceover(text=tr("""Resumamos. El espacio nulo de una matriz <bookmark mark='d'/> es el conjunto de las soluciones del sistema homogéneo que la tiene como matriz de coeficientes.""",
                                    """Let us sum up. The null space of a matrix <bookmark mark='d'/> is the set of the solutions of the homogeneous system that has it as its coefficient matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Es un subespacio: <bookmark mark='s'/> las combinaciones lineales <bookmark mark='c'/> de soluciones de un sistema homogéneo también son soluciones.""",
                                    """It is a subspace: <bookmark mark='s'/> the linear combinations <bookmark mark='c'/> of solutions of a homogeneous system are also solutions.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(SUBE), FadeIn(v_s), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(CL), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cambio, las soluciones de un sistema <bookmark mark='n'/> que no es homogéneo no forman un subespacio.""",
                                    """By contrast, the solutions of a system <bookmark mark='n'/> that is not homogeneous do not form a subspace.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(NH), FadeIn(x_n), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos un método para encontrar todas las soluciones de un sistema homogéneo.""",
                                    """In the next video we will see a method to find all the solutions of a homogeneous system.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
