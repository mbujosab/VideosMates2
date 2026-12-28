from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Sistemas homogéneos", "Homogeneous systems")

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

# --- Colores de la lección 7 (plan de la lección, tmp/PLAN_L03-L05.md) ---
COLOR_MA = COLOR_B       # matriz de coeficientes A: naranja
COLOR_X  = COLOR_A       # vector de incógnitas x, sus componentes y los vectores que se ponen en su lugar: azul
COLOR_LD = VERDE_VIVO    # vector del lado derecho b: verde vivo (el vector nulo, en blanco)

A_COLS = [[1, 1, -2], [1, -2, 1], [-2, 1, 1]]   # las columnas de la matriz del libro (Secciones 7.1 y 7.2); es simétrica
I_COLS = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]      # la matriz identidad de orden 3
B_LD   = [1, -2, 1]                              # lado derecho del sistema no homogéneo de la escena 1
INC    = ["x_1", "x_2", "x_3"]                   # las incógnitas

MA, VXI, VB, V0N = mt("A", COLOR_MA), vn("x", COLOR_X), vn("b", COLOR_LD), vn("0")
RM = (r"\R[m]", 2, COLOR_CONJ)

def en(t):
    """Un número que hace de escalar (2, 3, -1...): un glifo por carácter, en amarillo (L06-V03)."""
    return (t, len(t), COLOR_ESCALAR, "e")

def xs(k):
    """La incógnita x_k: dos glifos, en el azul del vector de incógnitas."""
    return (f"x_{k}", 2, COLOR_X, "v")

def lista_r3(t, color=WHITE):
    """Un vector de R^3 en horizontal, como el libro: lista_r3("2,2,2") es (2, 2, 2,). Un glifo por carácter, más los
    paréntesis y las tres comas (L06-V04)."""
    comps = t.split(",")
    assert len(comps) == 3, t
    return ("(" + r",\,".join(comps) + ",)", sum(len(c.replace("_", "")) for c in comps) + 5, color, "v")

def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles (L02-V05)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def vector_sim(textos, color=WHITE, escala=0.8):
    """Un vector de componentes simbólicas (x_1, x_2, x_3) en vertical, entre paréntesis (L02-V05)."""
    v = Matrix([[t] for t in textos], v_buff=0.62, left_bracket="(", right_bracket=")",
               element_to_mobject=lambda t: MathTex(t, tex_template=myTemplate))
    v.get_entries().set_color(color)
    return v.scale(escala)


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def coef(k, font_size=44, color=WHITE):
    """Un coeficiente numérico; si es negativo, entre paréntesis (nunca «+ −2»)."""
    return tx(str(k) if k >= 0 else rf"({k})", color, font_size)


def incognitas(font_size=44):
    """Las tres incógnitas, sueltas, para hacer de coeficientes."""
    return [tx(t, COLOR_X, font_size) for t in INC]


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (columna y su coeficiente)."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def sistema(M, X, D, font_size=48):
    """La línea de un sistema: matriz, vector de incógnitas, igual y lado derecho. Devuelve el grupo y el signo igual."""
    ig = tx("=", font_size=font_size)
    return fila([M, X, ig, D], pegados=(0,)), ig


def nace_vector(origenes, destino, run_time=1.0):
    """Las componentes de destino nacen de copias de las de los origenes (una lista de mobjects por componente) y
    sus paréntesis aparecen (L02-V05)."""
    return [FadeIn(destino.get_brackets())] + [TransformFromCopy(VGroup(*o), d)
                                               for o, d in zip(origenes, destino.get_entries())]


def cambia_componentes(escena, viejo, nuevo, run_time=0.8):
    """Las componentes del vector `viejo` se funden en las de `nuevo` (ya colocado en su sitio); los paréntesis no cambian."""
    escena.play(*[FadeTransform(a, b) for a, b in zip(viejo.get_entries(), nuevo.get_entries())], run_time=run_time)
    escena.remove(*viejo.get_entries()); escena.add(*nuevo.get_entries())


class Combinacion:
    """La combinación lineal de las columnas de una matriz numérica, en una línea: columna·coeficiente + ... seguida de
    las piezas de `cola` (signos igual y vectores). Con coefs=None, la suma de las columnas, sin coeficientes."""
    def __init__(self, cols, coefs, cola=(), font_size=44, escala=0.8):
        self.cols = [vector_col(c, escala=escala) for c in cols]
        self.coefs = list(coefs) if coefs else []
        self.mas = [tx("+", font_size=font_size) for _ in cols[1:]]
        piezas, pegados = [], []
        for k, c in enumerate(self.cols):
            if k:
                piezas.append(self.mas[k-1])
            if self.coefs:
                pegados.append(len(piezas)); piezas += [c, self.coefs[k]]
            else:
                piezas.append(c)
        self.g = fila(piezas + list(cola), pegados=pegados)

    def columnas(self, M):
        """Las columnas nacen de las de la matriz M."""
        return [FadeIn(c.get_brackets()) for c in self.cols] + [
            TransformFromCopy(M.get_columns()[j][i], c.get_entries()[i])
            for j, c in enumerate(self.cols) for i in range(len(c.get_entries()))]

    def coeficientes(self, V):
        """Los coeficientes nacen de las componentes del vector V, y con ellos llegan los signos de la suma."""
        return [TransformFromCopy(V.get_entries()[i], x) for i, x in enumerate(self.coefs)] + [FadeIn(m) for m in self.mas]

    def signos(self):
        return [FadeIn(m) for m in self.mas]

    def cambia(self, escena, nuevos, run_time=0.8):
        """Cada coeficiente se funde en el nuevo, en su sitio (a la altura de la línea)."""
        for o, n in zip(self.coefs, nuevos):
            n.move_to([o.get_x(), self.cols[0].get_y(), 0])
        escena.play(*[FadeTransform(o, n) for o, n in zip(self.coefs, nuevos)], run_time=run_time)
        escena.remove(*self.coefs); escena.add(*nuevos)
        self.coefs = list(nuevos)

    def sumandos(self, i):
        """Lo que interviene en la componente i del resultado: esa componente de cada columna y los coeficientes."""
        return [c.get_entries()[i] for c in self.cols] + list(self.coefs)

    def resultado(self, destino):
        """El vector destino nace de las columnas y de sus coeficientes."""
        return nace_vector([self.sumandos(i) for i in range(len(destino.get_entries()))], destino)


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


def visto(alto=0.24, color=WHITE):
    v = VMobject(color=color, stroke_width=5)
    v.set_points_as_corners([[-0.5, 0, 0], [-0.15, -0.4, 0], [0.55, 0.5, 0]])
    return v.scale_to_fit_height(alto)


def gris(texto, font_size=30):
    """Un rótulo pequeño, en gris claro."""
    return Tex(texto, font_size=font_size).set_color(GRAY_A)

class L07_V02_SistemasHomogeneos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A, X, B, Z = matriz(A_COLS), vector_sim(INC, COLOR_X), vector_col(B_LD, COLOR_LD), vector_col([0, 0, 0])
        S, ig = sistema(A, X, B); S.move_to([0, 0.5, 0])
        Z.move_to(B)
        r_a = gris(tr("matriz de coeficientes", "coefficient matrix")).next_to(A, DOWN, buff=0.25)
        r_x = gris(tr("vector de incógnitas", "vector of unknowns")).next_to(X, UP, buff=0.25)
        r_b = gris(tr("lado derecho", "right-hand side")).next_to(B, DOWN, buff=0.25).align_to(B, LEFT)
        FAXB = formula(MA, VXI, "=", VB, font_size=60).move_to([-2.0, -2.45, 0])
        FAX0 = formula(MA, VXI, "=", V0N, font_size=60)
        FAX0.shift(FAXB[0][2].get_center() - FAX0[0][2].get_center())   # alineadas por el signo igual
        r_h = Tex(tr("sistema homogéneo", "homogeneous system"), font_size=40).next_to(FAXB, RIGHT, buff=0.8)
        caja = marco(VGroup(FAX0, r_h), buff=0.22)
        
        with self.voiceover(text=tr("""En este vídeo veremos los sistemas de ecuaciones lineales homogéneos: los que tienen un vector nulo en el lado derecho.""",
                                    """In this video we will look at homogeneous systems of linear equations: those with a zero vector on the right-hand side.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un sistema de ecuaciones lineales se escribe con <bookmark mark='a'/> una matriz de coeficientes, <bookmark mark='x'/> un vector de incógnitas <bookmark mark='b'/> y un vector en el lado derecho.""",
                                    """A system of linear equations is written with <bookmark mark='a'/> a coefficient matrix, <bookmark mark='x'/> a vector of unknowns <bookmark mark='b'/> and a vector on the right-hand side.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), FadeIn(r_a), FadeIn(FAXB.p[0]), run_time=0.6)
            self.wait_until_bookmark("x")
            self.play(FadeIn(X), FadeIn(r_x), FadeIn(FAXB.p[1]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(ig), FadeIn(B), FadeIn(r_b), FadeIn(FAXB.p[2]), FadeIn(FAXB.p[3]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Cuando el vector del lado derecho <bookmark mark='z'/> es un vector nulo, decimos que el sistema <bookmark mark='h'/> es homogéneo.""",
                                    """When the vector on the right-hand side <bookmark mark='z'/> is a zero vector, we say that the system <bookmark mark='h'/> is homogeneous.""")) as tracker:
            antes = destaca(self, list(B.get_entries()), factor=1.2)
            self.wait_until_bookmark("z")
            suelta(self, list(B.get_entries()), antes)
            self.play(*[FadeTransform(b, z) for b, z in zip(B.get_entries(), Z.get_entries())], FadeTransform(FAXB.p[3], FAX0.p[3]), run_time=0.9)
            self.remove(*B.get_entries(), FAXB, *FAXB[0]); self.add(*Z.get_entries(), FAX0)
            self.wait_until_bookmark("h")
            self.play(FadeIn(r_h), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En los vídeos de esta lección, <bookmark mark='c'/> todos los sistemas serán homogéneos.""",
                                    """In the videos of this lecture, <bookmark mark='c'/> all the systems will be homogeneous.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(Create(caja), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una combinación lineal de las columnas", "A linear combination of the columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, X, Z = matriz(A_COLS), vector_sim(INC, COLOR_X), vector_col([0, 0, 0])
        S, ig = sistema(A, X, Z); S.move_to([0, 1.55, 0])
        ig2, Z2 = tx("="), vector_col([0, 0, 0])
        C = Combinacion(A_COLS, incognitas(), cola=[ig2, Z2]); C.g.move_to([0, -0.85, 0])
        preg = Tex(tr("¿Qué combinaciones lineales de las columnas son vectores nulos?", "Which linear combinations of the columns are zero vectors?"), font_size=36).set_color(COLOR_ESCALAR).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Tomemos este sistema homogéneo. Su lado izquierdo es el producto de una matriz por un vector. <bookmark mark='c'/> Es, por tanto, una combinación lineal de las columnas de la matriz: <bookmark mark='k'/> cada columna, multiplicada por una incógnita.""",
                                    """Take this homogeneous system. Its left-hand side is the product of a matrix by a vector. <bookmark mark='c'/> It is therefore a linear combination of the columns of the matrix: <bookmark mark='k'/> each column, multiplied by an unknown.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(*C.columnas(A), run_time=1.2)
            self.wait_until_bookmark("k")
            self.play(*C.coeficientes(X), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el sistema pide que esa combinación lineal <bookmark mark='z'/> sea igual al vector nulo del lado derecho.""",
                                    """And the system requires that linear combination <bookmark mark='z'/> to be equal to the zero vector on the right-hand side.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(ig2), FadeIn(Z2.get_brackets()), *[TransformFromCopy(a, b) for a, b in zip(Z.get_entries(), Z2.get_entries())], run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, un sistema homogéneo pregunta por <bookmark mark='q'/> las combinaciones lineales de las columnas que dan un vector nulo.""",
                                    """So a homogeneous system asks for <bookmark mark='q'/> the linear combinations of the columns that give a zero vector.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(preg), run_time=0.6)
            antes = destaca(self, C.coefs, factor=1.3)
        self.wait(0.4)
        suelta(self, C.coefs, antes)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La solución trivial", "The trivial solution"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, X, Z = matriz(A_COLS), vector_sim(INC, COLOR_X), vector_col([0, 0, 0])
        S, ig = sistema(A, X, Z); S.move_to([0, 1.55, 0])
        X0 = vector_col([0, 0, 0]).move_to(X)
        ig2, Z2 = tx("="), vector_col([0, 0, 0])
        C = Combinacion(A_COLS, incognitas(), cola=[ig2, Z2]); C.g.move_to([0, -0.7, 0])
        ceros = [coef(0) for _ in range(3)]
        ok = visto().next_to(S, RIGHT, buff=0.45)
        FA0 = formula(MA, V0N, "=", V0N, font_size=56).move_to([-2.9, -2.5, 0])
        o_a = formula(MA, EN, RMN, font_size=32).next_to(FA0, LEFT, buff=0.6)
        o_n = formula(RN, font_size=30).next_to(FA0.p[1], DOWN, buff=0.22)
        o_m = formula(RM, font_size=30).next_to(FA0.p[3], DOWN, buff=0.22)
        T = VGroup(formula(VXI, "=", V0N, font_size=52), Tex(tr("solución trivial", "trivial solution"), font_size=40)).arrange(RIGHT, buff=0.45).move_to([3.5, -2.55, 0])
        caja = marco(T, buff=0.2)
        
        with self.voiceover(text=tr("""Recuerde que una solución del sistema es un vector que, puesto en el lugar <bookmark mark='x'/> del vector de incógnitas, <bookmark mark='i'/> hace cierta la igualdad.""",
                                    """Recall that a solution of the system is a vector that, put in place <bookmark mark='x'/> of the vector of unknowns, <bookmark mark='i'/> makes the equality true.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), *[FadeIn(c) for c in C.cols], *[FadeIn(x) for x in C.coefs], *C.signos(), run_time=0.9)
            self.wait_until_bookmark("x")
            xs_ = list(X.get_entries()); antes = destaca(self, xs_, factor=1.25)
            self.wait_until_bookmark("i")
            suelta(self, xs_, antes)
            antes = destaca(self, [ig], factor=1.5)
        self.wait(0.3)
        suelta(self, [ig], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Probemos con <bookmark mark='n'/> un vector nulo. <bookmark mark='k'/> Cada columna queda multiplicada por cero, <bookmark mark='r'/> así que el resultado es un vector nulo, <bookmark mark='v'/> y la igualdad es cierta.""",
                                    """Let us try <bookmark mark='n'/> a zero vector. <bookmark mark='k'/> Each column is multiplied by zero, <bookmark mark='r'/> so the result is a zero vector, <bookmark mark='v'/> and the equality is true.""")) as tracker:
            self.wait_until_bookmark("n")
            cambia_componentes(self, X, X0)
            self.wait_until_bookmark("k")
            C.cambia(self, ceros)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), *C.resultado(Z2), run_time=1.0)
            self.wait_until_bookmark("v")
            self.play(FadeIn(ok), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esto no depende de la matriz. <bookmark mark='f'/> El producto de una matriz por un vector nulo es un vector nulo.""",
                                    """This does not depend on the matrix. <bookmark mark='f'/> The product of a matrix by a zero vector is a zero vector.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(FA0), FadeIn(o_a), FadeIn(o_n), FadeIn(o_m), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, todo sistema homogéneo tiene, al menos, una solución: <bookmark mark='t'/> el vector nulo. La llamamos <bookmark mark='c'/> solución trivial.""",
                                    """Therefore every homogeneous system has at least one solution: <bookmark mark='t'/> the zero vector. We call it <bookmark mark='c'/> the trivial solution.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(T[0]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(T[1]), Create(caja), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Solo la solución trivial", "Only the trivial solution"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        I, X, Z = matriz(I_COLS), vector_sim(INC, COLOR_X), vector_col([0, 0, 0])
        S, ig = sistema(I, X, Z); S.move_to([0, 1.55, 0])
        ig2, XV, ig3, Z3 = tx("="), vector_sim(INC, COLOR_X), tx("="), vector_col([0, 0, 0])
        C = Combinacion(I_COLS, incognitas(), cola=[ig2, XV, ig3, Z3]); C.g.move_to([0, -0.7, 0])
        EQ = formula(xs(1), "=0", (r",\quad", 1), xs(2), "=0", (r",\quad", 1), xs(3), "=0", font_size=46).move_to([-3.0, -2.65, 0])
        U = VGroup(Tex(tr("única solución:", "the only solution:"), font_size=38), formula(VXI, "=", V0N, font_size=50)).arrange(RIGHT, buff=0.3).move_to([3.5, -2.65, 0])
        
        with self.voiceover(text=tr("""Algunos sistemas homogéneos solo tienen la solución trivial. Tomemos como matriz de coeficientes <bookmark mark='m'/> la matriz identidad de orden tres.""",
                                    """Some homogeneous systems have only the trivial solution. Let us take as coefficient matrix <bookmark mark='m'/> the identity matrix of order three.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("m")
            self.play(FadeIn(S), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El lado izquierdo es <bookmark mark='c'/> esta combinación lineal de sus columnas, <bookmark mark='r'/> que da el propio vector de incógnitas.""",
                                    """The left-hand side is <bookmark mark='c'/> this linear combination of its columns, <bookmark mark='r'/> which gives the vector of unknowns itself.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*C.columnas(I), *C.coeficientes(X), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), *C.resultado(XV), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para que sea igual <bookmark mark='z'/> al vector nulo del lado derecho, <bookmark mark='u'/> todas las incógnitas tienen que ser cero.""",
                                    """For it to be equal <bookmark mark='z'/> to the zero vector on the right-hand side, <bookmark mark='u'/> all the unknowns must be zero.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(ig3), FadeIn(Z3.get_brackets()), *[TransformFromCopy(a, b) for a, b in zip(Z.get_entries(), Z3.get_entries())], run_time=0.9)
            self.wait_until_bookmark("u")
            self.play(*[TransformFromCopy(XV.get_entries()[k], EQ.p[3*k]) for k in range(3)],
                      *[FadeIn(EQ.p[j]) for j in range(len(EQ.p)) if j % 3], run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Este sistema no tiene más solución <bookmark mark='t'/> que la trivial.""",
                                    """This system has no solution <bookmark mark='t'/> other than the trivial one.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(U), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Soluciones no triviales", "Nontrivial solutions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, X, Z = matriz(A_COLS), vector_sim(INC, COLOR_X), vector_col([0, 0, 0])
        S, ig = sistema(A, X, Z); S.move_to([0, 1.55, 0])
        D = vector_col([2, 2, 2], COLOR_X).move_to(X)
        ig2, MID, ig3, Z2 = tx("="), vector_sim(["2+2-4", "2-4+2", "-4+2+2"]), tx("="), vector_col([0, 0, 0])
        C = Combinacion(A_COLS, [coef(2, color=COLOR_X) for _ in range(3)], cola=[ig2, MID, ig3, Z2]); C.g.move_to([0, -0.65, 0])
        ok = visto().next_to(S, RIGHT, buff=0.45)
        r_nt = Tex(tr("solución no trivial", "nontrivial solution"), font_size=30).next_to(ok, RIGHT, buff=0.25)
        
        with self.voiceover(text=tr("""Otros sistemas homogéneos tienen más soluciones. Volvamos al primer sistema, <bookmark mark='p'/> y probemos con este vector.""",
                                    """Other homogeneous systems have more solutions. Let us go back to the first system, <bookmark mark='p'/> and try this vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=0.9)
            self.wait_until_bookmark("p")
            cambia_componentes(self, X, D)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Formamos <bookmark mark='c'/> la combinación lineal de las columnas, cada una multiplicada por dos. Al hacer la cuenta, <bookmark mark='m'/> cada componente se anula: <bookmark mark='r'/> el resultado es un vector nulo.""",
                                    """We form <bookmark mark='c'/> the linear combination of the columns, each multiplied by two. Working it out, <bookmark mark='m'/> each component cancels: <bookmark mark='r'/> the result is a zero vector.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*C.columnas(A), *C.coeficientes(D), run_time=1.2)
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig2), *C.resultado(MID), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig3), FadeIn(Z2.get_brackets()), *[TransformFromCopy(a, b) for a, b in zip(MID.get_entries(), Z2.get_entries())], run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Este vector es, por tanto, <bookmark mark='s'/> una solución del sistema, <bookmark mark='n'/> y no es la trivial.""",
                                    """This vector is therefore <bookmark mark='s'/> a solution of the system, <bookmark mark='n'/> and it is not the trivial one.""")) as tracker:
            ds = list(D.get_entries()); antes = destaca(self, ds, factor=1.25)
            self.wait_until_bookmark("s")
            suelta(self, ds, antes)
            self.play(FadeIn(ok), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_nt), run_time=0.6)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Busque otras soluciones de este sistema.", "Look for other solutions of this system."),
                               invitacion_voz=tr("Pause el vídeo y busque otras soluciones de este sistema.",
                                                 "Pause the video and look for other solutions of this system."))
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Múltiplos y sumas de soluciones", "Multiples and sums of solutions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, escala=0.7).move_to([-4.6, 1.65, 0])
        ig, Z = tx("=", font_size=42), vector_col([0, 0, 0], escala=0.7)
        C = Combinacion(A_COLS, None, cola=[ig, Z], font_size=42, escala=0.7); C.g.move_to([1.6, 1.65, 0])
        X_ROT, X_F = -6.5, -4.4
        def linea(rot, y, *fs):
            """Una fila: el rótulo a la izquierda y las fórmulas detrás, cada una empezando donde se diga."""
            r = gris(rot, font_size=32).move_to([X_ROT, y, 0], aligned_edge=LEFT)
            for f, x in fs:
                f.move_to([x, y, 0], aligned_edge=LEFT)
            return r
        UNO, DOS, TRES, MEN = [lambda t=t: lista_r3(t, COLOR_X) for t in ("1,1,1", "2,2,2", "3,3,3", "-1,-1,-1")]
        L1 = formula(UNO(), font_size=42)
        L2 = formula(en("2"), UNO(), "=", DOS(), font_size=42)
        L3 = formula(en("-1"), UNO(), "=", MEN(), font_size=42)
        L4 = formula(DOS(), "+", MEN(), "=", UNO(), font_size=42)
        r1 = linea(tr("solución", "solution"), 0.05, (L1, X_F))
        r2 = linea(tr("múltiplos", "multiples"), -0.85, (L2, X_F), (L3, 0.6))
        r3 = linea(tr("suma", "sum"), -1.75, (L4, X_F))
        preg = Tex(tr("¿Ocurre en todo sistema homogéneo?", "Does it happen in every homogeneous system?"), font_size=38).set_color(COLOR_ESCALAR).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Las tres columnas de esta matriz <bookmark mark='s'/> suman un vector nulo. Por eso es una solución <bookmark mark='u'/> el vector con sus tres componentes iguales a uno.""",
                                    """The three columns of this matrix <bookmark mark='s'/> add up to a zero vector. That is why <bookmark mark='u'/> the vector with its three components equal to one is a solution.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), run_time=0.9)
            self.wait_until_bookmark("s")
            self.play(*C.columnas(A), *C.signos(), run_time=1.0)
            self.play(FadeIn(ig), FadeIn(Z), run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r1), FadeIn(L1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También son soluciones <bookmark mark='m'/> sus múltiplos: <bookmark mark='d'/> el vector que probamos antes, <bookmark mark='t'/> y muchos otros.""",
                                    """Its multiples <bookmark mark='m'/> are also solutions: <bookmark mark='d'/> the vector we tried before, <bookmark mark='t'/> and many others.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(L2.p[0]), TransformFromCopy(L1.p[0], L2.p[1]), FadeIn(L2.p[2]), FadeIn(L2.p[3]), run_time=0.9)
            self.wait_until_bookmark("t")
            self.play(FadeIn(L3.p[0]), TransformFromCopy(L1.p[0], L3.p[1]), FadeIn(L3.p[2]), FadeIn(L3.p[3]), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y al sumar <bookmark mark='a'/> dos soluciones <bookmark mark='s'/> obtenemos otra solución.""",
                                    """And when we add <bookmark mark='a'/> two solutions <bookmark mark='s'/> we get another solution.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(r3), TransformFromCopy(L2.p[3], L4.p[0]), FadeIn(L4.p[1]), TransformFromCopy(L3.p[3], L4.p[2]), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(L4.p[3]), FadeIn(L4.p[4]), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esto es lo que ocurre en este ejemplo. <bookmark mark='q'/> Todavía no hemos demostrado que ocurra en cualquier sistema homogéneo.""",
                                    """This is what happens in this example. <bookmark mark='q'/> We have not yet proved that it happens in every homogeneous system.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(preg), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F1 = formula(MA, VXI, "=", V0N, font_size=54).move_to([-5.0, 2.05, 0])
        t1 = Tex(tr("sistema homogéneo", "homogeneous system"), font_size=38).move_to([-3.2, 2.05, 0], aligned_edge=LEFT)
        F2 = formula(MA, V0N, "=", V0N, font_size=54).move_to([-5.0, 0.95, 0])
        F2.shift((F1[0][2].get_x() - F2[0][2].get_x())*RIGHT)
        t2 = VGroup(formula(VXI, "=", V0N, font_size=46), Tex(tr("siempre es solución: la solución trivial", "is always a solution: the trivial solution"), font_size=38)).arrange(RIGHT, buff=0.3).move_to([-3.2, 0.95, 0], aligned_edge=LEFT)
        def pequeno(cols, x):
            s, _ = sistema(matriz(cols, escala=0.55), vector_sim(INC, COLOR_X, escala=0.55), vector_col([0, 0, 0], escala=0.55), font_size=36)
            return s.move_to([x, -1.15, 0])
        SI, SA = pequeno(I_COLS, -3.5), pequeno(A_COLS, 3.5)
        t3 = gris(tr("solo la solución trivial", "only the trivial solution"), font_size=34).next_to(SI, DOWN, buff=0.35)
        t4 = gris(tr("muchas más soluciones", "many more solutions"), font_size=34).next_to(SA, DOWN, buff=0.35)
        
        with self.voiceover(text=tr("""Resumamos. Un sistema de ecuaciones lineales <bookmark mark='h'/> es homogéneo cuando su lado derecho es un vector nulo. <bookmark mark='t'/> El vector nulo siempre es una solución: la solución trivial. <bookmark mark='u'/> Algunos sistemas homogéneos no tienen ninguna otra, <bookmark mark='o'/> y otros tienen muchas más.""",
                                    """Let us sum up. A system of linear equations <bookmark mark='h'/> is homogeneous when its right-hand side is a zero vector. <bookmark mark='t'/> The zero vector is always a solution: the trivial solution. <bookmark mark='u'/> Some homogeneous systems have no other, <bookmark mark='o'/> and others have many more.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("h")
            self.play(FadeIn(F1), FadeIn(t1), run_time=0.7)
            self.wait_until_bookmark("t")
            self.play(FadeIn(F2), FadeIn(t2), run_time=0.7)
            self.wait_until_bookmark("u")
            self.play(FadeIn(SI), FadeIn(t3), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(FadeIn(SA), FadeIn(t4), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo demostraremos que, en cualquier sistema homogéneo, los múltiplos y las sumas de soluciones son también soluciones. El conjunto de todas las soluciones es un subespacio: el espacio nulo de la matriz.""",
                                    """In the next video we will prove that, in every homogeneous system, the multiples and the sums of solutions are also solutions. The set of all the solutions is a subspace: the null space of the matrix.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L07_V02_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L07_V02_E01_Homogeneo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A, X, B, Z = matriz(A_COLS), vector_sim(INC, COLOR_X), vector_col(B_LD, COLOR_LD), vector_col([0, 0, 0])
        S, ig = sistema(A, X, B); S.move_to([0, 0.5, 0])
        Z.move_to(B)
        r_a = gris(tr("matriz de coeficientes", "coefficient matrix")).next_to(A, DOWN, buff=0.25)
        r_x = gris(tr("vector de incógnitas", "vector of unknowns")).next_to(X, UP, buff=0.25)
        r_b = gris(tr("lado derecho", "right-hand side")).next_to(B, DOWN, buff=0.25).align_to(B, LEFT)
        FAXB = formula(MA, VXI, "=", VB, font_size=60).move_to([-2.0, -2.45, 0])
        FAX0 = formula(MA, VXI, "=", V0N, font_size=60)
        FAX0.shift(FAXB[0][2].get_center() - FAX0[0][2].get_center())   # alineadas por el signo igual
        r_h = Tex(tr("sistema homogéneo", "homogeneous system"), font_size=40).next_to(FAXB, RIGHT, buff=0.8)
        caja = marco(VGroup(FAX0, r_h), buff=0.22)
        
        with self.voiceover(text=tr("""En este vídeo veremos los sistemas de ecuaciones lineales homogéneos: los que tienen un vector nulo en el lado derecho.""",
                                    """In this video we will look at homogeneous systems of linear equations: those with a zero vector on the right-hand side.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un sistema de ecuaciones lineales se escribe con <bookmark mark='a'/> una matriz de coeficientes, <bookmark mark='x'/> un vector de incógnitas <bookmark mark='b'/> y un vector en el lado derecho.""",
                                    """A system of linear equations is written with <bookmark mark='a'/> a coefficient matrix, <bookmark mark='x'/> a vector of unknowns <bookmark mark='b'/> and a vector on the right-hand side.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), FadeIn(r_a), FadeIn(FAXB.p[0]), run_time=0.6)
            self.wait_until_bookmark("x")
            self.play(FadeIn(X), FadeIn(r_x), FadeIn(FAXB.p[1]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(ig), FadeIn(B), FadeIn(r_b), FadeIn(FAXB.p[2]), FadeIn(FAXB.p[3]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Cuando el vector del lado derecho <bookmark mark='z'/> es un vector nulo, decimos que el sistema <bookmark mark='h'/> es homogéneo.""",
                                    """When the vector on the right-hand side <bookmark mark='z'/> is a zero vector, we say that the system <bookmark mark='h'/> is homogeneous.""")) as tracker:
            antes = destaca(self, list(B.get_entries()), factor=1.2)
            self.wait_until_bookmark("z")
            suelta(self, list(B.get_entries()), antes)
            self.play(*[FadeTransform(b, z) for b, z in zip(B.get_entries(), Z.get_entries())], FadeTransform(FAXB.p[3], FAX0.p[3]), run_time=0.9)
            self.remove(*B.get_entries(), FAXB, *FAXB[0]); self.add(*Z.get_entries(), FAX0)
            self.wait_until_bookmark("h")
            self.play(FadeIn(r_h), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En los vídeos de esta lección, <bookmark mark='c'/> todos los sistemas serán homogéneos.""",
                                    """In the videos of this lecture, <bookmark mark='c'/> all the systems will be homogeneous.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(Create(caja), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V02_E02_Pregunta(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una combinación lineal de las columnas", "A linear combination of the columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, X, Z = matriz(A_COLS), vector_sim(INC, COLOR_X), vector_col([0, 0, 0])
        S, ig = sistema(A, X, Z); S.move_to([0, 1.55, 0])
        ig2, Z2 = tx("="), vector_col([0, 0, 0])
        C = Combinacion(A_COLS, incognitas(), cola=[ig2, Z2]); C.g.move_to([0, -0.85, 0])
        preg = Tex(tr("¿Qué combinaciones lineales de las columnas son vectores nulos?", "Which linear combinations of the columns are zero vectors?"), font_size=36).set_color(COLOR_ESCALAR).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Tomemos este sistema homogéneo. Su lado izquierdo es el producto de una matriz por un vector. <bookmark mark='c'/> Es, por tanto, una combinación lineal de las columnas de la matriz: <bookmark mark='k'/> cada columna, multiplicada por una incógnita.""",
                                    """Take this homogeneous system. Its left-hand side is the product of a matrix by a vector. <bookmark mark='c'/> It is therefore a linear combination of the columns of the matrix: <bookmark mark='k'/> each column, multiplied by an unknown.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(*C.columnas(A), run_time=1.2)
            self.wait_until_bookmark("k")
            self.play(*C.coeficientes(X), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el sistema pide que esa combinación lineal <bookmark mark='z'/> sea igual al vector nulo del lado derecho.""",
                                    """And the system requires that linear combination <bookmark mark='z'/> to be equal to the zero vector on the right-hand side.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(ig2), FadeIn(Z2.get_brackets()), *[TransformFromCopy(a, b) for a, b in zip(Z.get_entries(), Z2.get_entries())], run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, un sistema homogéneo pregunta por <bookmark mark='q'/> las combinaciones lineales de las columnas que dan un vector nulo.""",
                                    """So a homogeneous system asks for <bookmark mark='q'/> the linear combinations of the columns that give a zero vector.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(preg), run_time=0.6)
            antes = destaca(self, C.coefs, factor=1.3)
        self.wait(0.4)
        suelta(self, C.coefs, antes)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V02_E03_Trivial(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La solución trivial", "The trivial solution"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, X, Z = matriz(A_COLS), vector_sim(INC, COLOR_X), vector_col([0, 0, 0])
        S, ig = sistema(A, X, Z); S.move_to([0, 1.55, 0])
        X0 = vector_col([0, 0, 0]).move_to(X)
        ig2, Z2 = tx("="), vector_col([0, 0, 0])
        C = Combinacion(A_COLS, incognitas(), cola=[ig2, Z2]); C.g.move_to([0, -0.7, 0])
        ceros = [coef(0) for _ in range(3)]
        ok = visto().next_to(S, RIGHT, buff=0.45)
        FA0 = formula(MA, V0N, "=", V0N, font_size=56).move_to([-2.9, -2.5, 0])
        o_a = formula(MA, EN, RMN, font_size=32).next_to(FA0, LEFT, buff=0.6)
        o_n = formula(RN, font_size=30).next_to(FA0.p[1], DOWN, buff=0.22)
        o_m = formula(RM, font_size=30).next_to(FA0.p[3], DOWN, buff=0.22)
        T = VGroup(formula(VXI, "=", V0N, font_size=52), Tex(tr("solución trivial", "trivial solution"), font_size=40)).arrange(RIGHT, buff=0.45).move_to([3.5, -2.55, 0])
        caja = marco(T, buff=0.2)
        
        with self.voiceover(text=tr("""Recuerde que una solución del sistema es un vector que, puesto en el lugar <bookmark mark='x'/> del vector de incógnitas, <bookmark mark='i'/> hace cierta la igualdad.""",
                                    """Recall that a solution of the system is a vector that, put in place <bookmark mark='x'/> of the vector of unknowns, <bookmark mark='i'/> makes the equality true.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), *[FadeIn(c) for c in C.cols], *[FadeIn(x) for x in C.coefs], *C.signos(), run_time=0.9)
            self.wait_until_bookmark("x")
            xs_ = list(X.get_entries()); antes = destaca(self, xs_, factor=1.25)
            self.wait_until_bookmark("i")
            suelta(self, xs_, antes)
            antes = destaca(self, [ig], factor=1.5)
        self.wait(0.3)
        suelta(self, [ig], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Probemos con <bookmark mark='n'/> un vector nulo. <bookmark mark='k'/> Cada columna queda multiplicada por cero, <bookmark mark='r'/> así que el resultado es un vector nulo, <bookmark mark='v'/> y la igualdad es cierta.""",
                                    """Let us try <bookmark mark='n'/> a zero vector. <bookmark mark='k'/> Each column is multiplied by zero, <bookmark mark='r'/> so the result is a zero vector, <bookmark mark='v'/> and the equality is true.""")) as tracker:
            self.wait_until_bookmark("n")
            cambia_componentes(self, X, X0)
            self.wait_until_bookmark("k")
            C.cambia(self, ceros)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), *C.resultado(Z2), run_time=1.0)
            self.wait_until_bookmark("v")
            self.play(FadeIn(ok), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esto no depende de la matriz. <bookmark mark='f'/> El producto de una matriz por un vector nulo es un vector nulo.""",
                                    """This does not depend on the matrix. <bookmark mark='f'/> The product of a matrix by a zero vector is a zero vector.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(FA0), FadeIn(o_a), FadeIn(o_n), FadeIn(o_m), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, todo sistema homogéneo tiene, al menos, una solución: <bookmark mark='t'/> el vector nulo. La llamamos <bookmark mark='c'/> solución trivial.""",
                                    """Therefore every homogeneous system has at least one solution: <bookmark mark='t'/> the zero vector. We call it <bookmark mark='c'/> the trivial solution.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(T[0]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(T[1]), Create(caja), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V02_E04_SoloTrivial(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Solo la solución trivial", "Only the trivial solution"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        I, X, Z = matriz(I_COLS), vector_sim(INC, COLOR_X), vector_col([0, 0, 0])
        S, ig = sistema(I, X, Z); S.move_to([0, 1.55, 0])
        ig2, XV, ig3, Z3 = tx("="), vector_sim(INC, COLOR_X), tx("="), vector_col([0, 0, 0])
        C = Combinacion(I_COLS, incognitas(), cola=[ig2, XV, ig3, Z3]); C.g.move_to([0, -0.7, 0])
        EQ = formula(xs(1), "=0", (r",\quad", 1), xs(2), "=0", (r",\quad", 1), xs(3), "=0", font_size=46).move_to([-3.0, -2.65, 0])
        U = VGroup(Tex(tr("única solución:", "the only solution:"), font_size=38), formula(VXI, "=", V0N, font_size=50)).arrange(RIGHT, buff=0.3).move_to([3.5, -2.65, 0])
        
        with self.voiceover(text=tr("""Algunos sistemas homogéneos solo tienen la solución trivial. Tomemos como matriz de coeficientes <bookmark mark='m'/> la matriz identidad de orden tres.""",
                                    """Some homogeneous systems have only the trivial solution. Let us take as coefficient matrix <bookmark mark='m'/> the identity matrix of order three.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("m")
            self.play(FadeIn(S), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El lado izquierdo es <bookmark mark='c'/> esta combinación lineal de sus columnas, <bookmark mark='r'/> que da el propio vector de incógnitas.""",
                                    """The left-hand side is <bookmark mark='c'/> this linear combination of its columns, <bookmark mark='r'/> which gives the vector of unknowns itself.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*C.columnas(I), *C.coeficientes(X), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), *C.resultado(XV), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para que sea igual <bookmark mark='z'/> al vector nulo del lado derecho, <bookmark mark='u'/> todas las incógnitas tienen que ser cero.""",
                                    """For it to be equal <bookmark mark='z'/> to the zero vector on the right-hand side, <bookmark mark='u'/> all the unknowns must be zero.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(ig3), FadeIn(Z3.get_brackets()), *[TransformFromCopy(a, b) for a, b in zip(Z.get_entries(), Z3.get_entries())], run_time=0.9)
            self.wait_until_bookmark("u")
            self.play(*[TransformFromCopy(XV.get_entries()[k], EQ.p[3*k]) for k in range(3)],
                      *[FadeIn(EQ.p[j]) for j in range(len(EQ.p)) if j % 3], run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Este sistema no tiene más solución <bookmark mark='t'/> que la trivial.""",
                                    """This system has no solution <bookmark mark='t'/> other than the trivial one.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(U), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V02_E05_NoTriviales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Soluciones no triviales", "Nontrivial solutions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, X, Z = matriz(A_COLS), vector_sim(INC, COLOR_X), vector_col([0, 0, 0])
        S, ig = sistema(A, X, Z); S.move_to([0, 1.55, 0])
        D = vector_col([2, 2, 2], COLOR_X).move_to(X)
        ig2, MID, ig3, Z2 = tx("="), vector_sim(["2+2-4", "2-4+2", "-4+2+2"]), tx("="), vector_col([0, 0, 0])
        C = Combinacion(A_COLS, [coef(2, color=COLOR_X) for _ in range(3)], cola=[ig2, MID, ig3, Z2]); C.g.move_to([0, -0.65, 0])
        ok = visto().next_to(S, RIGHT, buff=0.45)
        r_nt = Tex(tr("solución no trivial", "nontrivial solution"), font_size=30).next_to(ok, RIGHT, buff=0.25)
        
        with self.voiceover(text=tr("""Otros sistemas homogéneos tienen más soluciones. Volvamos al primer sistema, <bookmark mark='p'/> y probemos con este vector.""",
                                    """Other homogeneous systems have more solutions. Let us go back to the first system, <bookmark mark='p'/> and try this vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=0.9)
            self.wait_until_bookmark("p")
            cambia_componentes(self, X, D)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Formamos <bookmark mark='c'/> la combinación lineal de las columnas, cada una multiplicada por dos. Al hacer la cuenta, <bookmark mark='m'/> cada componente se anula: <bookmark mark='r'/> el resultado es un vector nulo.""",
                                    """We form <bookmark mark='c'/> the linear combination of the columns, each multiplied by two. Working it out, <bookmark mark='m'/> each component cancels: <bookmark mark='r'/> the result is a zero vector.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*C.columnas(A), *C.coeficientes(D), run_time=1.2)
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig2), *C.resultado(MID), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig3), FadeIn(Z2.get_brackets()), *[TransformFromCopy(a, b) for a, b in zip(MID.get_entries(), Z2.get_entries())], run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Este vector es, por tanto, <bookmark mark='s'/> una solución del sistema, <bookmark mark='n'/> y no es la trivial.""",
                                    """This vector is therefore <bookmark mark='s'/> a solution of the system, <bookmark mark='n'/> and it is not the trivial one.""")) as tracker:
            ds = list(D.get_entries()); antes = destaca(self, ds, factor=1.25)
            self.wait_until_bookmark("s")
            suelta(self, ds, antes)
            self.play(FadeIn(ok), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_nt), run_time=0.6)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Busque otras soluciones de este sistema.", "Look for other solutions of this system."),
                               invitacion_voz=tr("Pause el vídeo y busque otras soluciones de este sistema.",
                                                 "Pause the video and look for other solutions of this system."))
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V02_E06_MultiplosYSumas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Múltiplos y sumas de soluciones", "Multiples and sums of solutions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, escala=0.7).move_to([-4.6, 1.65, 0])
        ig, Z = tx("=", font_size=42), vector_col([0, 0, 0], escala=0.7)
        C = Combinacion(A_COLS, None, cola=[ig, Z], font_size=42, escala=0.7); C.g.move_to([1.6, 1.65, 0])
        X_ROT, X_F = -6.5, -4.4
        def linea(rot, y, *fs):
            """Una fila: el rótulo a la izquierda y las fórmulas detrás, cada una empezando donde se diga."""
            r = gris(rot, font_size=32).move_to([X_ROT, y, 0], aligned_edge=LEFT)
            for f, x in fs:
                f.move_to([x, y, 0], aligned_edge=LEFT)
            return r
        UNO, DOS, TRES, MEN = [lambda t=t: lista_r3(t, COLOR_X) for t in ("1,1,1", "2,2,2", "3,3,3", "-1,-1,-1")]
        L1 = formula(UNO(), font_size=42)
        L2 = formula(en("2"), UNO(), "=", DOS(), font_size=42)
        L3 = formula(en("-1"), UNO(), "=", MEN(), font_size=42)
        L4 = formula(DOS(), "+", MEN(), "=", UNO(), font_size=42)
        r1 = linea(tr("solución", "solution"), 0.05, (L1, X_F))
        r2 = linea(tr("múltiplos", "multiples"), -0.85, (L2, X_F), (L3, 0.6))
        r3 = linea(tr("suma", "sum"), -1.75, (L4, X_F))
        preg = Tex(tr("¿Ocurre en todo sistema homogéneo?", "Does it happen in every homogeneous system?"), font_size=38).set_color(COLOR_ESCALAR).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Las tres columnas de esta matriz <bookmark mark='s'/> suman un vector nulo. Por eso es una solución <bookmark mark='u'/> el vector con sus tres componentes iguales a uno.""",
                                    """The three columns of this matrix <bookmark mark='s'/> add up to a zero vector. That is why <bookmark mark='u'/> the vector with its three components equal to one is a solution.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), run_time=0.9)
            self.wait_until_bookmark("s")
            self.play(*C.columnas(A), *C.signos(), run_time=1.0)
            self.play(FadeIn(ig), FadeIn(Z), run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r1), FadeIn(L1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También son soluciones <bookmark mark='m'/> sus múltiplos: <bookmark mark='d'/> el vector que probamos antes, <bookmark mark='t'/> y muchos otros.""",
                                    """Its multiples <bookmark mark='m'/> are also solutions: <bookmark mark='d'/> the vector we tried before, <bookmark mark='t'/> and many others.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(L2.p[0]), TransformFromCopy(L1.p[0], L2.p[1]), FadeIn(L2.p[2]), FadeIn(L2.p[3]), run_time=0.9)
            self.wait_until_bookmark("t")
            self.play(FadeIn(L3.p[0]), TransformFromCopy(L1.p[0], L3.p[1]), FadeIn(L3.p[2]), FadeIn(L3.p[3]), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y al sumar <bookmark mark='a'/> dos soluciones <bookmark mark='s'/> obtenemos otra solución.""",
                                    """And when we add <bookmark mark='a'/> two solutions <bookmark mark='s'/> we get another solution.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(r3), TransformFromCopy(L2.p[3], L4.p[0]), FadeIn(L4.p[1]), TransformFromCopy(L3.p[3], L4.p[2]), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(L4.p[3]), FadeIn(L4.p[4]), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esto es lo que ocurre en este ejemplo. <bookmark mark='q'/> Todavía no hemos demostrado que ocurra en cualquier sistema homogéneo.""",
                                    """This is what happens in this example. <bookmark mark='q'/> We have not yet proved that it happens in every homogeneous system.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(preg), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L07_V02_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F1 = formula(MA, VXI, "=", V0N, font_size=54).move_to([-5.0, 2.05, 0])
        t1 = Tex(tr("sistema homogéneo", "homogeneous system"), font_size=38).move_to([-3.2, 2.05, 0], aligned_edge=LEFT)
        F2 = formula(MA, V0N, "=", V0N, font_size=54).move_to([-5.0, 0.95, 0])
        F2.shift((F1[0][2].get_x() - F2[0][2].get_x())*RIGHT)
        t2 = VGroup(formula(VXI, "=", V0N, font_size=46), Tex(tr("siempre es solución: la solución trivial", "is always a solution: the trivial solution"), font_size=38)).arrange(RIGHT, buff=0.3).move_to([-3.2, 0.95, 0], aligned_edge=LEFT)
        def pequeno(cols, x):
            s, _ = sistema(matriz(cols, escala=0.55), vector_sim(INC, COLOR_X, escala=0.55), vector_col([0, 0, 0], escala=0.55), font_size=36)
            return s.move_to([x, -1.15, 0])
        SI, SA = pequeno(I_COLS, -3.5), pequeno(A_COLS, 3.5)
        t3 = gris(tr("solo la solución trivial", "only the trivial solution"), font_size=34).next_to(SI, DOWN, buff=0.35)
        t4 = gris(tr("muchas más soluciones", "many more solutions"), font_size=34).next_to(SA, DOWN, buff=0.35)
        
        with self.voiceover(text=tr("""Resumamos. Un sistema de ecuaciones lineales <bookmark mark='h'/> es homogéneo cuando su lado derecho es un vector nulo. <bookmark mark='t'/> El vector nulo siempre es una solución: la solución trivial. <bookmark mark='u'/> Algunos sistemas homogéneos no tienen ninguna otra, <bookmark mark='o'/> y otros tienen muchas más.""",
                                    """Let us sum up. A system of linear equations <bookmark mark='h'/> is homogeneous when its right-hand side is a zero vector. <bookmark mark='t'/> The zero vector is always a solution: the trivial solution. <bookmark mark='u'/> Some homogeneous systems have no other, <bookmark mark='o'/> and others have many more.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("h")
            self.play(FadeIn(F1), FadeIn(t1), run_time=0.7)
            self.wait_until_bookmark("t")
            self.play(FadeIn(F2), FadeIn(t2), run_time=0.7)
            self.wait_until_bookmark("u")
            self.play(FadeIn(SI), FadeIn(t3), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(FadeIn(SA), FadeIn(t4), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo demostraremos que, en cualquier sistema homogéneo, los múltiplos y las sumas de soluciones son también soluciones. El conjunto de todas las soluciones es un subespacio: el espacio nulo de la matriz.""",
                                    """In the next video we will prove that, in every homogeneous system, the multiples and the sums of solutions are also solutions. The set of all the solutions is a subspace: the null space of the matrix.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
