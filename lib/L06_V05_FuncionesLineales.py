from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Funciones lineales", "Linear functions")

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

# Los colores de la lección 6 (COLOR_CONJ, COLOR_V1, COLOR_V2...) vienen del chunk «Colores y piezas de la lección 6».
# colores de la tanda para los factores de un producto: A naranja, B morado; transformaciones elementales, celeste
COLOR_MA, COLOR_MB = COLOR_B, PURPLE_A
COLOR_TAU = ManimColor("#4FC3F7")
COLOR_HUECO = GRAY_B                     # el guion que marca el sitio del argumento

EJ_COLS = [[1, 0, 1], [2, 1, 0]]         # la matriz del ejemplo, por columnas: A = [1 2; 0 1; 1 0]
EX, EY = [1, 2], [3, 1]                  # los dos vectores del ejemplo
ES, ED = [a + b for a, b in zip(EX, EY)], [2*a for a in EX]   # su suma y el doble del primero


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


# la función del ejemplo es lineal en estos dos casos (lo que la escena 1 enseña)
assert por(EJ_COLS, ES) == [a + b for a, b in zip(por(EJ_COLS, EX), por(EJ_COLS, EY))]
assert por(EJ_COLS, ED) == [2*a for a in por(EJ_COLS, EX)]


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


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
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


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


def vh(valores):
    """Un vector numérico en horizontal, con la coma final del libro: (1,2,)."""
    return "(" + "".join(f"{v}," for v in valores) + ")"


def componentes(m, k0, valores):
    """Los glifos de cada número de un vector horizontal de la fórmula m; k0 es el índice del primer número."""
    grupos, k = [], k0
    for v in valores:
        n = len(str(v))
        grupos.append(m[0][k:k+n]); k += n + 1     # tras cada número, su coma
    return grupos


def sin(m, grupos):
    """Los glifos de la fórmula m que no están en `grupos` (lo que aparece mientras los números nacen de otros)."""
    dentro = {id(g) for grupo in grupos for g in grupo}
    return VGroup(*[g for g in m[0] if id(g) not in dentro])


def renglon(tex, colores, k_igual, x, y, font_size=44):
    """Una fórmula con su signo igual (el glifo k_igual) en el punto (x, y): los iguales, unos bajo otros."""
    m = tx(tex, font_size=font_size)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m.shift(np.array([x, y, 0]) - m[0][k_igual].get_center())


def tras(m, anterior, k_igual, buff=0.22):
    """La fórmula m (que empieza por un igual) a continuación de `anterior`, con su igual a la altura del de ella
    (el glifo k_igual de `anterior`)."""
    m.next_to(anterior, RIGHT, buff=buff)
    return m.shift((anterior[0][k_igual].get_y() - m[0][0].get_y())*UP)


def nombre(texto, font_size=32):
    """El nombre de una propiedad, en gris."""
    return Tex(texto, font_size=font_size).set_color(GRAY_A)


def copia(origen, destino, pares, **kw):
    """Los glifos de `destino` que nacen de glifos de `origen`: pares (desde, hasta) de origen y de destino."""
    return [TransformFromCopy(origen[0][a[0]:a[1]], destino[0][b[0]:b[1]], **kw) for a, b in pares]

class L06_V05_FuncionesLineales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        MA = matriz(EJ_COLS, escala=0.62)
        lA = colorea(tx(r"\Mat{A}=", font_size=44), {0: COLOR_MA}, 2)
        fila([lA, MA]).move_to([-3.4, 1.7, 0])
        E = colorea(tx(r"\deffun{f}{\R[2]}{\R[3]}{\Vect{x}}{\MV{A}{x}}", font_size=50),
                    {(2, 4): COLOR_CONJ, (6, 8): COLOR_CONJ, 8: COLOR_V1, 12: COLOR_MA, 13: COLOR_V1}, 14).move_to([2.4, 1.7, 0])
        FX_, FY_, FS_, FD_ = por(EJ_COLS, EX), por(EJ_COLS, EY), por(EJ_COLS, ES), por(EJ_COLS, ED)
        x_in, x_out, ys = -4.3, -0.3, [0.3, -0.55, -1.4, -2.25]
        X = renglon(r"\Vect{x}=" + vh(EX), {0: COLOR_V1}, 1, x_in, ys[0])
        FX = renglon(r"f(\Vect{x})=" + vh(FX_), {2: COLOR_V1}, 4, x_out, ys[0])
        Y = renglon(r"\Vect{y}=" + vh(EY), {0: COLOR_V2}, 1, x_in, ys[1])
        FY = renglon(r"f(\Vect{y})=" + vh(FY_), {2: COLOR_V2}, 4, x_out, ys[1])
        S = renglon(r"\Vect{x}+\Vect{y}=" + vh(ES), {0: COLOR_V1, 2: COLOR_V2}, 3, x_in, ys[2])
        FS = renglon(r"f(\Vect{x}+\Vect{y})=" + vh(FS_), {2: COLOR_V1, 4: COLOR_V2}, 6, x_out, ys[2])
        FS2 = tras(colorea(tx(r"=f(\Vect{x})+f(\Vect{y})", font_size=44), {3: COLOR_V1, 8: COLOR_V2}, 10), FS, 6)
        D = renglon(r"2\Vect{x}=" + vh(ED), {0: COLOR_ESCALAR, 1: COLOR_V1}, 2, x_in, ys[3])
        FD = renglon(r"f(2\Vect{x})=" + vh(FD_), {2: COLOR_ESCALAR, 3: COLOR_V1}, 5, x_out, ys[3])
        FD2 = tras(colorea(tx(r"=2f(\Vect{x})", font_size=44), {1: COLOR_ESCALAR, 4: COLOR_V1}, 6), FD, 5)
        nx, ny, ns, nd = componentes(X, 3, EX), componentes(Y, 3, EY), componentes(S, 5, ES), componentes(D, 4, ED)
        nfx, nfy = componentes(FX, 6, FX_), componentes(FY, 6, FY_)
        
        with self.voiceover(text=tr("""En este vídeo definiremos las funciones lineales, y veremos que casi todas las operaciones de este curso lo son.""",
                                    """In this video we will define linear functions, and we will see that almost all the operations of this course are linear functions.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo. Tomemos <bookmark mark='m'/> esta matriz. Con ella definimos una función, <bookmark mark='f'/> que asigna a cada vector el producto de la matriz por ese vector.""",
                                    """Let us start with an example. Take <bookmark mark='m'/> this matrix. With it we define a function, <bookmark mark='f'/> which assigns to each vector the product of the matrix by that vector.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(lA), FadeIn(MA), run_time=0.7)
            self.wait_until_bookmark("f")
            # la fila de abajo del esquema: a cada vector, la matriz (que viene de su letra) por ese vector
            self.play(FadeIn(E[0][0:2]), FadeIn(E[0][8:12]), TransformFromCopy(lA[0][0], E[0][12]), FadeIn(E[0][13]), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz tiene <bookmark mark='k'/> dos columnas <bookmark mark='r'/> y tres filas. Por eso la función toma <bookmark mark='d'/> vectores de R dos, <bookmark mark='c'/> y devuelve vectores de R tres.""",
                                    """The matrix has <bookmark mark='k'/> two columns <bookmark mark='r'/> and three rows. That is why the function takes <bookmark mark='d'/> vectors of R two, <bookmark mark='c'/> and returns vectors of R three.""")) as tracker:
            fc = VGroup(*[franja_columna(MA, j) for j in range(2)])
            ff = VGroup(*[franja_fila(MA, i) for i in range(3)])
            self.wait_until_bookmark("k")
            self.play(FadeIn(fc), run_time=0.3)
            self.wait_until_bookmark("r")
            self.play(FadeOut(fc), FadeIn(ff), run_time=0.3)
            self.wait_until_bookmark("d")
            self.play(FadeOut(ff), FadeIn(E[0][2:4]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(E[0][4:8]), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='x'/> a este vector <bookmark mark='y'/> le asigna este otro.""",
                                    """For example, <bookmark mark='x'/> to this vector <bookmark mark='y'/> it assigns this other one.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(X), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(FadeIn(FX), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A este segundo vector le asigna <bookmark mark='y'/> este resultado.""",
                                    """To this second vector it assigns <bookmark mark='y'/> this result.""")) as tracker:
            self.play(FadeIn(Y), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(FadeIn(FY), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Sumemos ahora <bookmark mark='s'/> los dos vectores. A la suma, la función le asigna <bookmark mark='f'/> este vector, <bookmark mark='r'/> que es la suma de los dos resultados anteriores.""",
                                    """Now let us add <bookmark mark='s'/> the two vectors. To their sum, the function assigns <bookmark mark='f'/> this vector, <bookmark mark='r'/> which is the sum of the two previous results.""")) as tracker:
            self.wait_until_bookmark("s")
            # cada componente de la suma nace de las de los dos vectores
            self.play(FadeIn(sin(S, ns)), *[TransformFromCopy(VGroup(*nx[i], *ny[i]), ns[i]) for i in range(len(ES))], run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(FS), run_time=0.5)
            self.wait_until_bookmark("r")
            sumandos = [*nfx, *nfy]; antes = resalta(self, sumandos, factor=1.25)
            self.play(FadeIn(FS2), run_time=0.6)
        self.wait(0.6)
        suelta(self, sumandos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Da igual sumar <bookmark mark='a'/> antes <bookmark mark='d'/> o después de aplicar la función.""",
                                    """It does not matter whether we add <bookmark mark='a'/> before <bookmark mark='d'/> or after applying the function.""")) as tracker:
            self.wait_until_bookmark("a")
            mas1 = [FS[0][3]]; antes = resalta(self, mas1, factor=1.5)     # la suma de dentro: antes de aplicar la función
            self.wait_until_bookmark("d")
            suelta(self, mas1, antes)
            mas2 = [FS2[0][5]]; antes = resalta(self, mas2, factor=1.5)    # la suma de fuera: después
        self.wait(0.4)
        suelta(self, mas2, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con el producto por un escalar ocurre lo mismo. <bookmark mark='d'/> Al doble del primer vector, la función le asigna <bookmark mark='f'/> este vector, <bookmark mark='r'/> que es el doble de su resultado.""",
                                    """The same happens with multiplication by a scalar. <bookmark mark='d'/> To twice the first vector, the function assigns <bookmark mark='f'/> this vector, <bookmark mark='r'/> which is twice its result.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(sin(D, nd)), *[TransformFromCopy(nx[i], nd[i]) for i in range(len(ED))], run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(FD), run_time=0.5)
            self.wait_until_bookmark("r")
            antes = resalta(self, nfx, factor=1.25)
            self.play(FadeIn(FD2), run_time=0.6)
        self.wait(0.6)
        suelta(self, nfx, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las funciones que se comportan así con la suma y con el producto por escalares se llaman lineales.""",
                                    """Functions that behave like this with addition and with scalar multiplication are called linear.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Función lineal", "Linear function"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DF = colorea(tx(r"\mifun{f}{\EV{D}}{\EV{V}}", font_size=64), {2: COLOR_CONJ, 4: COLOR_CONJ}, 5).move_to([0, 2.3, 0])
        rot_ev = Tex(tr("espacios vectoriales", "vector spaces"), font_size=32).set_color(COLOR_CONJ)
        rot_ev.next_to(DF[0][2:], DOWN, buff=0.22)
        D1 = Tex(tr("es ", "is "), tr(r"\textbf{lineal}", r"\textbf{linear}"), tr(" si, para todo ", " if, for all "),
                 r"$\vect{x},\vect{y}\in\EV{D}$", tr(" y todo ", " and all "), r"$\alpha\in\R$", ",",
                 tex_template=myTemplate, font_size=40).move_to([0, 0.85, 0])
        assert len(D1[3]) == 9 and len(D1[5]) == 3
        D1[3][0:3].set_color(COLOR_V1); D1[3][4:7].set_color(COLOR_V2); D1[3][8].set_color(COLOR_CONJ); D1[5][0].set_color(COLOR_ESCALAR); D1[5][2].set_color(COLOR_CONJ)
        x_ig = -2.6
        P1 = colorea(tx(r"f(\vect{x}+\vect{y})=f(\vect{x})+f(\vect{y})", font_size=54),
                     {(2, 5): COLOR_V1, (6, 9): COLOR_V2, (13, 16): COLOR_V1, (20, 23): COLOR_V2}, 24)
        P1.shift(np.array([x_ig, -0.2, 0]) - P1[0][10].get_center())
        P2 = colorea(tx(r"f(\alpha\vect{x})=\alpha f(\vect{x})", font_size=54),
                     {2: COLOR_ESCALAR, (3, 6): COLOR_V1, 8: COLOR_ESCALAR, (11, 14): COLOR_V1}, 15)
        P2.shift(np.array([x_ig, -1.9, 0]) - P2[0][7].get_center())
        n1 = nombre(tr("distributiva respecto a la suma", "distributive over addition"))
        n1.move_to([1.5, P1[0][10].get_y(), 0], aligned_edge=LEFT)
        n2 = VGroup(nombre(tr("asociativa respecto al", "associative with respect to")),
                    nombre(tr("producto por escalares", "scalar multiplication"))).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        n2.move_to([1.5, P2[0][7].get_y(), 0], aligned_edge=LEFT)
        s1 = Tex(tr("suma de ", "addition of "), r"$\EV{D}$", tex_template=myTemplate, font_size=32)
        s2 = Tex(tr("suma de ", "addition of "), r"$\EV{V}$", tex_template=myTemplate, font_size=32)
        s1[1].set_color(COLOR_CONJ); s2[1].set_color(COLOR_CONJ)
        s1.move_to([P1[0][5].get_x(), -0.95, 0]); s2.move_to([P1[0][17].get_x(), -0.95, 0])
        
        with self.voiceover(text=tr("""Tomemos dos espacios vectoriales, <bookmark mark='e'/> y una función <bookmark mark='f'/> que asigna a cada vector del primero un vector del segundo.""",
                                    """Take two vector spaces, <bookmark mark='e'/> and a function <bookmark mark='f'/> that assigns to each vector of the first one a vector of the second one.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(DF[0][2]), FadeIn(DF[0][4]), FadeIn(rot_ev), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(DF[0][0:2]), FadeIn(DF[0][3]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La función es lineal <bookmark mark='l'/> si cumple dos propiedades.""",
                                    """The function is linear <bookmark mark='l'/> if it satisfies two properties.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(D1), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera: <bookmark mark='a'/> lo que asigna a una suma de vectores <bookmark mark='b'/> es la suma de lo que asigna a cada uno. <bookmark mark='n'/> Decimos que la función es distributiva respecto a la suma.""",
                                    """The first one: <bookmark mark='a'/> what it assigns to a sum of vectors <bookmark mark='b'/> is the sum of what it assigns to each of them. <bookmark mark='n'/> We say that the function is distributive over addition.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(P1[0][0:10]), run_time=0.6)
            self.wait_until_bookmark("b")
            # la función se reparte entre los dos sumandos
            self.play(FadeIn(P1[0][10]), FadeIn(P1[0][17]),
                      *copia(P1, P1, [((0, 2), (11, 13)), ((2, 5), (13, 16)), ((9, 10), (16, 17)),
                                      ((0, 2), (18, 20)), ((6, 9), (20, 23)), ((9, 10), (23, 24))]), run_time=1.1)
            self.wait_until_bookmark("n")
            self.play(FadeIn(n1), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La segunda: <bookmark mark='a'/> lo que asigna al producto de un vector por un escalar <bookmark mark='b'/> es ese escalar por lo que asigna al vector. <bookmark mark='n'/> Decimos que es asociativa respecto al producto por escalares.""",
                                    """The second one: <bookmark mark='a'/> what it assigns to the product of a vector by a scalar <bookmark mark='b'/> is that scalar times what it assigns to the vector. <bookmark mark='n'/> We say that it is associative with respect to scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(P2[0][0:7]), run_time=0.6)
            self.wait_until_bookmark("b")
            # el escalar sale de la función
            self.play(FadeIn(P2[0][7]), *copia(P2, P2, [((2, 3), (8, 9))], path_arc=-PI/2),
                      *copia(P2, P2, [((0, 2), (9, 11)), ((3, 6), (11, 14)), ((6, 7), (14, 15))]), run_time=1.1)
            self.wait_until_bookmark("n")
            self.play(FadeIn(n2), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En la primera igualdad hay dos sumas distintas: <bookmark mark='i'/> a la izquierda se suman vectores del primer espacio, <bookmark mark='d'/> y a la derecha vectores del segundo.""",
                                    """In the first equality there are two different additions: <bookmark mark='i'/> on the left we add vectors of the first space, <bookmark mark='d'/> and on the right, vectors of the second one.""")) as tracker:
            self.wait_until_bookmark("i")
            mas1 = [P1[0][5]]; antes1 = resalta(self, mas1, factor=1.5)
            self.play(FadeIn(s1), run_time=0.4)
            self.wait_until_bookmark("d")
            suelta(self, mas1, antes1)
            mas2 = [P1[0][17]]; antes2 = resalta(self, mas2, factor=1.5)
            self.play(FadeIn(s2), run_time=0.4)
        self.wait(0.5)
        suelta(self, mas2, antes2)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Ejemplos que ya hemos usado", "Examples we have already used"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        xi, xd = -3.6, 3.4
        ES_ = colorea(tx(r"\deffun{\elemR{\_}{i}}{\R[n]}{\R}{\Vect{x}}{x_{i}}", font_size=46),
                      {0: COLOR_HUECO, (4, 6): COLOR_CONJ, 8: COLOR_CONJ, 9: COLOR_V1, 13: COLOR_V1}, 15).move_to([xi, 1.6, 0])
        S1 = colorea(tx(r"\elemR{(\Vect{x}+\Vect{y})}{i}=\eleVR{x}{i}+\eleVR{y}{i}", font_size=40),
                     {1: COLOR_V1, 3: COLOR_V2, 8: COLOR_V1, 12: COLOR_V2}, 15)
        S1.shift(np.array([xi, -0.1, 0]) - S1[0][7].get_center())
        S2 = colorea(tx(r"\elemRp{\lambda\Vect{x}}{i}=\lambda\eleVRpE{x}{i}", font_size=40),
                     {1: COLOR_ESCALAR, 2: COLOR_V1, 7: COLOR_ESCALAR, 9: COLOR_V1}, 13)
        S2.shift(np.array([xi, -1.0, 0]) - S2[0][6].get_center())
        ET = colorea(tx(r"\deffun{\MatT{\_}}{\R[m\times n]}{\R[n\times m]}{\Mat{A}}{\MatT{A}}", font_size=46),
                     {0: COLOR_HUECO, (3, 7): COLOR_CONJ, (9, 13): COLOR_CONJ, 13: COLOR_MA, (17, 19): COLOR_MA}, 19).move_to([xd, 1.6, 0])
        T1 = colorea(tx(r"\Transp{\Mat{A}+\Mat{B}}=\MatT{A}+\MatT{B}", font_size=40),
                     {1: COLOR_MA, 3: COLOR_MB, (7, 9): COLOR_MA, (10, 12): COLOR_MB}, 12)
        T1.shift(np.array([xd, -0.1, 0]) - T1[0][6].get_center())
        T2 = colorea(tx(r"\Transp{\lambda\Mat{A}}=\lambda\MatTpE{A}", font_size=40),
                     {1: COLOR_ESCALAR, 2: COLOR_MA, 6: COLOR_ESCALAR, (8, 10): COLOR_MA}, 11)
        T2.shift(np.array([xd, -1.0, 0]) - T2[0][5].get_center())
        
        with self.voiceover(text=tr("""Ya hemos usado muchas funciones lineales, aunque sin llamarlas así.""",
                                    """We have already used many linear functions, although without calling them that.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera fue el selector. <bookmark mark='e'/> Seleccionar una componente asigna a cada vector de R n un número. <bookmark mark='h'/> En el nombre de la función, el guion marca el sitio del vector.""",
                                    """The first one was the selector. <bookmark mark='e'/> Selecting a component assigns a number to each vector of R n. <bookmark mark='h'/> In the name of the function, the underscore marks the place of the vector.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(ES_), run_time=0.7)
            self.wait_until_bookmark("h")
            hueco = [ES_[0][0]]; antes = resalta(self, hueco, factor=1.6)
        self.wait(0.4)
        suelta(self, hueco, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esta función es lineal: <bookmark mark='s'/> sus dos propiedades son la definición de suma de vectores, <bookmark mark='p'/> y la definición de producto de un vector por un escalar.""",
                                    """This function is linear: <bookmark mark='s'/> its two properties are the definition of vector addition, <bookmark mark='p'/> and the definition of the product of a vector by a scalar.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(S1), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(S2), run_time=0.6)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""La transposición también es una función: <bookmark mark='t'/> asigna a cada matriz su transpuesta. <bookmark mark='d'/> Aquí los dos espacios vectoriales son conjuntos de matrices.""",
                                    """Transposition is also a function: <bookmark mark='t'/> it assigns to each matrix its transpose. <bookmark mark='d'/> Here the two vector spaces are sets of matrices.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(ET), run_time=0.7)
            self.wait_until_bookmark("d")
            conj = [ET[0][3:7], ET[0][9:13]]; antes = resalta(self, conj, factor=1.2)
        self.wait(0.4)
        suelta(self, conj, antes)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Escriba las dos propiedades para la transposición.",
                                             "Write down the two properties for transposition."),
                               invitacion_voz=tr("Pause el vídeo y escriba las dos propiedades de la definición para la transposición.",
                                                 "Pause the video and write down the two properties of the definition for transposition."))
        
        with self.voiceover(text=tr("""Son estas dos igualdades. <bookmark mark='a'/> La transposición es distributiva respecto a la suma de matrices, <bookmark mark='b'/> y asociativa respecto al producto de una matriz por un escalar.""",
                                    """They are these two equalities. <bookmark mark='a'/> Transposition is distributive over matrix addition, <bookmark mark='b'/> and associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(T1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(T2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya demostramos las dos, así que la transposición es una función lineal.""",
                                    """We have already proved both, so transposition is a linear function.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Productos con un factor fijo", "Products with one factor held fixed"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        PR = colorea(tx(r"\MV{A}{b}", font_size=72), {0: COLOR_MA, 1: COLOR_V1}, 2).move_to([0, 2.2, 0])
        xi, xd = -3.5, 3.5
        QA = colorea(tx(r"\deffun{\MV{A}{\_}}{\R[n]}{\R[m]}{\Vect{b}}{\MV{A}{b}}", font_size=46),
                     {0: COLOR_MA, 1: COLOR_HUECO, (3, 5): COLOR_CONJ, (7, 9): COLOR_CONJ, 9: COLOR_V1, 13: COLOR_MA, 14: COLOR_V1}, 15).move_to([xi, 0.75, 0])
        A1 = colorea(tx(r"\Mat{A}(\Vect{b}+\Vect{c})=\MV{A}{b}+\MV{A}{c}", font_size=40),
                     {0: COLOR_MA, 7: COLOR_MA, 10: COLOR_MA, 2: COLOR_V1, 8: COLOR_V1, 4: COLOR_V2, 11: COLOR_V2}, 12)
        A1.shift(np.array([xi, -0.8, 0]) - A1[0][6].get_center())
        A2 = colorea(tx(r"\Mat{A}(\lambda\Vect{b})=\lambda(\MV{A}{b})", font_size=40),
                     {0: COLOR_MA, 8: COLOR_MA, 2: COLOR_ESCALAR, 6: COLOR_ESCALAR, 3: COLOR_V1, 9: COLOR_V1}, 11)
        A2.shift(np.array([xi, -1.65, 0]) - A2[0][5].get_center())
        QB = colorea(tx(r"\deffun{\MV{\_}{b}}{\R[m\times n]}{\R[m]}{\Mat{A}}{\MV{A}{b}}", font_size=46),
                     {0: COLOR_HUECO, 1: COLOR_V1, (3, 7): COLOR_CONJ, (9, 11): COLOR_CONJ, 11: COLOR_MA, 15: COLOR_MA, 16: COLOR_V1}, 17).move_to([xd, 0.75, 0])
        B1 = colorea(tx(r"(\Mat{A}+\Mat{B})\Vect{b}=\MV{A}{b}+\MV{B}{b}", font_size=40),
                     {1: COLOR_MA, 7: COLOR_MA, 3: COLOR_MB, 10: COLOR_MB, 5: COLOR_V1, 8: COLOR_V1, 11: COLOR_V1}, 12)
        B1.shift(np.array([xd, -0.8, 0]) - B1[0][6].get_center())
        B2 = colorea(tx(r"(\lambda\Mat{A})\Vect{b}=\lambda(\MV{A}{b})", font_size=40),
                     {1: COLOR_ESCALAR, 6: COLOR_ESCALAR, 2: COLOR_MA, 8: COLOR_MA, 4: COLOR_V1, 9: COLOR_V1}, 11)
        B2.shift(np.array([xd, -1.65, 0]) - B2[0][5].get_center())
        # segunda parte: los demás productos
        ys = [1.8, 0.7, -0.4, -1.7]
        rot = [Tex(t, font_size=36).set_color(GRAY_A) for t in (tr("producto punto", "dot product"),
                                                                 tr("vector por matriz", "vector times matrix"),
                                                                 tr("producto de matrices", "matrix product"),
                                                                 tr("transformación elemental", "elementary operation"))]
        for r, y in zip(rot, ys):
            r.move_to([-6.2, y, 0], aligned_edge=LEFT)
        cA, cB, cV = COLOR_MA, COLOR_MB, COLOR_V1
        pares = [(colorea(tx(r"\Vect{a}\mapsto\dotprod{a}{b}", font_size=46), {0: cV, 3: cV, 5: COLOR_V2}, 6),
                  colorea(tx(r"\Vect{b}\mapsto\dotprod{a}{b}", font_size=46), {0: COLOR_V2, 3: cV, 5: COLOR_V2}, 6)),
                 (colorea(tx(r"\Vect{a}\mapsto\VM{a}{B}", font_size=46), {0: cV, 3: cV, 4: cB}, 5),
                  colorea(tx(r"\Mat{B}\mapsto\VM{a}{B}", font_size=46), {0: cB, 3: cV, 4: cB}, 5)),
                 (colorea(tx(r"\Mat{A}\mapsto\MN{A}{B}", font_size=46), {0: cA, 3: cA, 4: cB}, 5),
                  colorea(tx(r"\Mat{B}\mapsto\MN{A}{B}", font_size=46), {0: cB, 3: cA, 4: cB}, 5))]
        for (p, q), y in zip(pares, ys):
            p.move_to([0.4, y, 0]); q.move_to([4.2, y, 0])
        TE = colorea(tx(r"\Mat{A}\mapsto\TEC{\Mat{A}}=\Mat{A}\TECpE{\Mat{I}}", font_size=46),
                     {0: cA, 3: cA, 6: cA, 4: COLOR_TAU, 8: COLOR_TAU, 9: COLOR_TAU}, 11).move_to([2.3, ys[3], 0])
        
        with self.voiceover(text=tr("""El producto de una matriz por un vector <bookmark mark='p'/> tiene dos argumentos: <bookmark mark='m'/> la matriz <bookmark mark='v'/> y el vector.""",
                                    """The product of a matrix by a vector <bookmark mark='p'/> has two arguments: <bookmark mark='m'/> the matrix <bookmark mark='v'/> and the vector.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(PR), run_time=0.5)
            self.wait_until_bookmark("m")
            lm = [PR[0][0]]; antes_m = destaca(self, lm)
            self.wait_until_bookmark("v")
            suelta(self, lm, antes_m)
            lv = [PR[0][1]]; antes_v = destaca(self, lv)
        self.wait(0.3)
        suelta(self, lv, antes_v)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si fijamos la matriz, <bookmark mark='e'/> obtenemos una función del vector, como la del principio del vídeo.""",
                                    """If we hold the matrix fixed, <bookmark mark='e'/> we get a function of the vector, like the one at the beginning of the video.""")) as tracker:
            lm = [PR[0][0]]; antes_m = destaca(self, lm)       # la matriz, señalada mientras la voz dice que se fija
            self.wait_until_bookmark("e")
            self.play(TransformFromCopy(PR[0][0], QA[0][0]), FadeIn(QA[0][1:]), run_time=0.9)
            suelta(self, lm, antes_m)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es lineal, <bookmark mark='q'/> porque el producto es lineal en el vector.""",
                                    """It is linear, <bookmark mark='q'/> because the product is linear in the vector.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(A1), FadeIn(A2), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Si fijamos el vector, <bookmark mark='e'/> obtenemos otra función, que asigna a cada matriz un vector.""",
                                    """If we hold the vector fixed, <bookmark mark='e'/> we get another function, which assigns a vector to each matrix.""")) as tracker:
            lv = [PR[0][1]]; antes_v = destaca(self, lv)
            self.wait_until_bookmark("e")
            self.play(TransformFromCopy(PR[0][1], QB[0][1]), FadeIn(QB[0][0]), FadeIn(QB[0][2:]), run_time=0.9)
            suelta(self, lv, antes_v)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""También es lineal, <bookmark mark='q'/> porque el producto es lineal en la matriz.""",
                                    """It is also linear, <bookmark mark='q'/> because the product is linear in the matrix.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(B1), FadeIn(B2), run_time=0.7)
        self.wait(1.5)
        # se retira la primera parte (no todo: quedan la cabecera y la marca de autoría)
        self.play(*[FadeOut(m) for m in (PR, QA, A1, A2, QB, B1, B2)], run_time=0.6)
        
        with self.voiceover(text=tr("""Lo mismo ocurre con los demás productos: <bookmark mark='a'/> el producto punto, <bookmark mark='b'/> el producto de un vector por una matriz, <bookmark mark='c'/> y el producto de matrices.""",
                                    """The same happens with the other products: <bookmark mark='a'/> the dot product, <bookmark mark='b'/> the product of a vector by a matrix, <bookmark mark='c'/> and the product of matrices.""")) as tracker:
            for k, marca in enumerate("abc"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(rot[k]), FadeIn(pares[k][0]), FadeIn(pares[k][1]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y transformar las columnas de una matriz <bookmark mark='t'/> también es una función lineal, <bookmark mark='e'/> porque equivale a multiplicarla por una matriz elemental.""",
                                    """And applying an elementary operation to the columns of a matrix <bookmark mark='t'/> is also a linear function, <bookmark mark='e'/> because it amounts to multiplying it by an elementary matrix.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(rot[3]), FadeIn(TE[0][0:5]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(TE[0][5]), TransformFromCopy(TE[0][3], TE[0][6]), FadeIn(TE[0][7:9]),
                      TransformFromCopy(TE[0][4], TE[0][9]), FadeIn(TE[0][10]), run_time=0.9)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una función que no es lineal", "A function that is not linear"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        QN = colorea(tx(r"\deffun{f}{\R}{\R}{x}{x^2}", font_size=52), {2: COLOR_CONJ, 5: COLOR_CONJ}, 12).move_to([0, 1.9, 0])
        x_ig = -0.6
        N1 = tx(r"f(1+2)=3^2=9", font_size=50); assert len(N1[0]) == 11
        N1.shift(np.array([x_ig, 0.3, 0]) - N1[0][6].get_center())
        N2 = tx(r"f(1)+f(2)=1^2+2^2=5", font_size=50); assert len(N2[0]) == 17
        N2.shift(np.array([x_ig, -0.7, 0]) - N2[0][9].get_center())
        NE = colorea(tx(r"f(1+2)\ne f(1)+f(2)", font_size=54), {6: COLOR_ESCALAR, 7: COLOR_ESCALAR}, 17).move_to([0, -2.1, 0])
        
        with self.voiceover(text=tr("""No todas las funciones son lineales. Tomemos <bookmark mark='e'/> la función que eleva cada número al cuadrado.""",
                                    """Not all functions are linear. Take <bookmark mark='e'/> the function that squares each number.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(QN), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A la suma de uno y dos <bookmark mark='a'/> le asigna nueve.""",
                                    """To the sum of one and two <bookmark mark='a'/> it assigns nine.""")) as tracker:
            self.play(FadeIn(N1[0][0:6]), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(N1[0][6:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cambio, si sumamos lo que asigna a cada uno, <bookmark mark='b'/> obtenemos cinco.""",
                                    """However, if we add what it assigns to each of them, <bookmark mark='b'/> we get five.""")) as tracker:
            self.play(FadeIn(N2[0][0:9]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(N2[0][9:]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='n'/> esta función no es distributiva respecto a la suma: no es lineal.""",
                                    """So <bookmark mark='n'/> this function is not distributive over addition: it is not linear.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(TransformFromCopy(N1[0][0:6], NE[0][0:6]), FadeIn(NE[0][6:8]), TransformFromCopy(N2[0][0:9], NE[0][8:]), run_time=1.0)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        t1 = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(r" es \textbf{lineal} si", r" is \textbf{linear} if"),
                 tex_template=myTemplate, font_size=44).move_to([0, 2.3, 0])
        assert len(t1[0]) == 5
        t1[0][2].set_color(COLOR_CONJ); t1[0][4].set_color(COLOR_CONJ)
        x_ig = -0.4
        P1 = colorea(tx(r"f(\vect{x}+\vect{y})=f(\vect{x})+f(\vect{y})", font_size=50),
                     {(2, 5): COLOR_V1, (6, 9): COLOR_V2, (13, 16): COLOR_V1, (20, 23): COLOR_V2}, 24)
        P1.shift(np.array([x_ig, 1.3, 0]) - P1[0][10].get_center())
        P2 = colorea(tx(r"f(\alpha\vect{x})=\alpha f(\vect{x})", font_size=50),
                     {2: COLOR_ESCALAR, (3, 6): COLOR_V1, 8: COLOR_ESCALAR, (11, 14): COLOR_V1}, 15)
        P2.shift(np.array([x_ig, 0.35, 0]) - P2[0][7].get_center())
        t2 = Tex(tr("Funciones lineales que ya hemos usado:", "Linear functions we have already used:"), font_size=40).move_to([0, -1.0, 0])
        r1 = colorea(tx(r"\Vect{x}\mapsto\eleVR{x}{i}", font_size=46), {0: COLOR_V1, 3: COLOR_V1}, 6)
        r2 = colorea(tx(r"\Mat{A}\mapsto\MatT{A}", font_size=46), {0: COLOR_MA, (3, 5): COLOR_MA}, 5)
        r3 = colorea(tx(r"\Vect{b}\mapsto\MV{A}{b}", font_size=46), {0: COLOR_V1, 3: COLOR_MA, 4: COLOR_V1}, 5)
        r4 = colorea(tx(r"\Mat{A}\mapsto\MV{A}{b}", font_size=46), {0: COLOR_MA, 3: COLOR_MA, 4: COLOR_V1}, 5)
        VGroup(r1, r2, r3, r4).arrange(RIGHT, buff=1.0).move_to([0, -2.0, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una función entre dos espacios vectoriales es lineal <bookmark mark='a'/> si es distributiva respecto a la suma, <bookmark mark='b'/> y asociativa respecto al producto por escalares.""",
                                    """Let us sum up. A function between two vector spaces is linear <bookmark mark='a'/> if it is distributive over addition, <bookmark mark='b'/> and associative with respect to scalar multiplication.""")) as tracker:
            self.play(Write(cabecera), FadeIn(t1), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(P1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(P2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El selector, <bookmark mark='s'/> la transposición <bookmark mark='t'/> y los productos con un factor fijo <bookmark mark='p'/> son funciones lineales.""",
                                    """The selector, <bookmark mark='s'/> transposition, <bookmark mark='t'/> and the products with one factor held fixed <bookmark mark='p'/> are linear functions.""")) as tracker:
            self.play(FadeIn(t2), FadeIn(r1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(r3), FadeIn(r4), run_time=0.5)
            self.wait_until_bookmark("p")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos algunas propiedades de las funciones lineales.""",
                                    """In the next video we will see some properties of linear functions.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L06_V05_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L06_V05_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        MA = matriz(EJ_COLS, escala=0.62)
        lA = colorea(tx(r"\Mat{A}=", font_size=44), {0: COLOR_MA}, 2)
        fila([lA, MA]).move_to([-3.4, 1.7, 0])
        E = colorea(tx(r"\deffun{f}{\R[2]}{\R[3]}{\Vect{x}}{\MV{A}{x}}", font_size=50),
                    {(2, 4): COLOR_CONJ, (6, 8): COLOR_CONJ, 8: COLOR_V1, 12: COLOR_MA, 13: COLOR_V1}, 14).move_to([2.4, 1.7, 0])
        FX_, FY_, FS_, FD_ = por(EJ_COLS, EX), por(EJ_COLS, EY), por(EJ_COLS, ES), por(EJ_COLS, ED)
        x_in, x_out, ys = -4.3, -0.3, [0.3, -0.55, -1.4, -2.25]
        X = renglon(r"\Vect{x}=" + vh(EX), {0: COLOR_V1}, 1, x_in, ys[0])
        FX = renglon(r"f(\Vect{x})=" + vh(FX_), {2: COLOR_V1}, 4, x_out, ys[0])
        Y = renglon(r"\Vect{y}=" + vh(EY), {0: COLOR_V2}, 1, x_in, ys[1])
        FY = renglon(r"f(\Vect{y})=" + vh(FY_), {2: COLOR_V2}, 4, x_out, ys[1])
        S = renglon(r"\Vect{x}+\Vect{y}=" + vh(ES), {0: COLOR_V1, 2: COLOR_V2}, 3, x_in, ys[2])
        FS = renglon(r"f(\Vect{x}+\Vect{y})=" + vh(FS_), {2: COLOR_V1, 4: COLOR_V2}, 6, x_out, ys[2])
        FS2 = tras(colorea(tx(r"=f(\Vect{x})+f(\Vect{y})", font_size=44), {3: COLOR_V1, 8: COLOR_V2}, 10), FS, 6)
        D = renglon(r"2\Vect{x}=" + vh(ED), {0: COLOR_ESCALAR, 1: COLOR_V1}, 2, x_in, ys[3])
        FD = renglon(r"f(2\Vect{x})=" + vh(FD_), {2: COLOR_ESCALAR, 3: COLOR_V1}, 5, x_out, ys[3])
        FD2 = tras(colorea(tx(r"=2f(\Vect{x})", font_size=44), {1: COLOR_ESCALAR, 4: COLOR_V1}, 6), FD, 5)
        nx, ny, ns, nd = componentes(X, 3, EX), componentes(Y, 3, EY), componentes(S, 5, ES), componentes(D, 4, ED)
        nfx, nfy = componentes(FX, 6, FX_), componentes(FY, 6, FY_)
        
        with self.voiceover(text=tr("""En este vídeo definiremos las funciones lineales, y veremos que casi todas las operaciones de este curso lo son.""",
                                    """In this video we will define linear functions, and we will see that almost all the operations of this course are linear functions.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo. Tomemos <bookmark mark='m'/> esta matriz. Con ella definimos una función, <bookmark mark='f'/> que asigna a cada vector el producto de la matriz por ese vector.""",
                                    """Let us start with an example. Take <bookmark mark='m'/> this matrix. With it we define a function, <bookmark mark='f'/> which assigns to each vector the product of the matrix by that vector.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(lA), FadeIn(MA), run_time=0.7)
            self.wait_until_bookmark("f")
            # la fila de abajo del esquema: a cada vector, la matriz (que viene de su letra) por ese vector
            self.play(FadeIn(E[0][0:2]), FadeIn(E[0][8:12]), TransformFromCopy(lA[0][0], E[0][12]), FadeIn(E[0][13]), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz tiene <bookmark mark='k'/> dos columnas <bookmark mark='r'/> y tres filas. Por eso la función toma <bookmark mark='d'/> vectores de R dos, <bookmark mark='c'/> y devuelve vectores de R tres.""",
                                    """The matrix has <bookmark mark='k'/> two columns <bookmark mark='r'/> and three rows. That is why the function takes <bookmark mark='d'/> vectors of R two, <bookmark mark='c'/> and returns vectors of R three.""")) as tracker:
            fc = VGroup(*[franja_columna(MA, j) for j in range(2)])
            ff = VGroup(*[franja_fila(MA, i) for i in range(3)])
            self.wait_until_bookmark("k")
            self.play(FadeIn(fc), run_time=0.3)
            self.wait_until_bookmark("r")
            self.play(FadeOut(fc), FadeIn(ff), run_time=0.3)
            self.wait_until_bookmark("d")
            self.play(FadeOut(ff), FadeIn(E[0][2:4]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(E[0][4:8]), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='x'/> a este vector <bookmark mark='y'/> le asigna este otro.""",
                                    """For example, <bookmark mark='x'/> to this vector <bookmark mark='y'/> it assigns this other one.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(X), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(FadeIn(FX), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A este segundo vector le asigna <bookmark mark='y'/> este resultado.""",
                                    """To this second vector it assigns <bookmark mark='y'/> this result.""")) as tracker:
            self.play(FadeIn(Y), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(FadeIn(FY), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Sumemos ahora <bookmark mark='s'/> los dos vectores. A la suma, la función le asigna <bookmark mark='f'/> este vector, <bookmark mark='r'/> que es la suma de los dos resultados anteriores.""",
                                    """Now let us add <bookmark mark='s'/> the two vectors. To their sum, the function assigns <bookmark mark='f'/> this vector, <bookmark mark='r'/> which is the sum of the two previous results.""")) as tracker:
            self.wait_until_bookmark("s")
            # cada componente de la suma nace de las de los dos vectores
            self.play(FadeIn(sin(S, ns)), *[TransformFromCopy(VGroup(*nx[i], *ny[i]), ns[i]) for i in range(len(ES))], run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(FS), run_time=0.5)
            self.wait_until_bookmark("r")
            sumandos = [*nfx, *nfy]; antes = resalta(self, sumandos, factor=1.25)
            self.play(FadeIn(FS2), run_time=0.6)
        self.wait(0.6)
        suelta(self, sumandos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Da igual sumar <bookmark mark='a'/> antes <bookmark mark='d'/> o después de aplicar la función.""",
                                    """It does not matter whether we add <bookmark mark='a'/> before <bookmark mark='d'/> or after applying the function.""")) as tracker:
            self.wait_until_bookmark("a")
            mas1 = [FS[0][3]]; antes = resalta(self, mas1, factor=1.5)     # la suma de dentro: antes de aplicar la función
            self.wait_until_bookmark("d")
            suelta(self, mas1, antes)
            mas2 = [FS2[0][5]]; antes = resalta(self, mas2, factor=1.5)    # la suma de fuera: después
        self.wait(0.4)
        suelta(self, mas2, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con el producto por un escalar ocurre lo mismo. <bookmark mark='d'/> Al doble del primer vector, la función le asigna <bookmark mark='f'/> este vector, <bookmark mark='r'/> que es el doble de su resultado.""",
                                    """The same happens with multiplication by a scalar. <bookmark mark='d'/> To twice the first vector, the function assigns <bookmark mark='f'/> this vector, <bookmark mark='r'/> which is twice its result.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(sin(D, nd)), *[TransformFromCopy(nx[i], nd[i]) for i in range(len(ED))], run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(FD), run_time=0.5)
            self.wait_until_bookmark("r")
            antes = resalta(self, nfx, factor=1.25)
            self.play(FadeIn(FD2), run_time=0.6)
        self.wait(0.6)
        suelta(self, nfx, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las funciones que se comportan así con la suma y con el producto por escalares se llaman lineales.""",
                                    """Functions that behave like this with addition and with scalar multiplication are called linear.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V05_E02_FuncionLineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Función lineal", "Linear function"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DF = colorea(tx(r"\mifun{f}{\EV{D}}{\EV{V}}", font_size=64), {2: COLOR_CONJ, 4: COLOR_CONJ}, 5).move_to([0, 2.3, 0])
        rot_ev = Tex(tr("espacios vectoriales", "vector spaces"), font_size=32).set_color(COLOR_CONJ)
        rot_ev.next_to(DF[0][2:], DOWN, buff=0.22)
        D1 = Tex(tr("es ", "is "), tr(r"\textbf{lineal}", r"\textbf{linear}"), tr(" si, para todo ", " if, for all "),
                 r"$\vect{x},\vect{y}\in\EV{D}$", tr(" y todo ", " and all "), r"$\alpha\in\R$", ",",
                 tex_template=myTemplate, font_size=40).move_to([0, 0.85, 0])
        assert len(D1[3]) == 9 and len(D1[5]) == 3
        D1[3][0:3].set_color(COLOR_V1); D1[3][4:7].set_color(COLOR_V2); D1[3][8].set_color(COLOR_CONJ); D1[5][0].set_color(COLOR_ESCALAR); D1[5][2].set_color(COLOR_CONJ)
        x_ig = -2.6
        P1 = colorea(tx(r"f(\vect{x}+\vect{y})=f(\vect{x})+f(\vect{y})", font_size=54),
                     {(2, 5): COLOR_V1, (6, 9): COLOR_V2, (13, 16): COLOR_V1, (20, 23): COLOR_V2}, 24)
        P1.shift(np.array([x_ig, -0.2, 0]) - P1[0][10].get_center())
        P2 = colorea(tx(r"f(\alpha\vect{x})=\alpha f(\vect{x})", font_size=54),
                     {2: COLOR_ESCALAR, (3, 6): COLOR_V1, 8: COLOR_ESCALAR, (11, 14): COLOR_V1}, 15)
        P2.shift(np.array([x_ig, -1.9, 0]) - P2[0][7].get_center())
        n1 = nombre(tr("distributiva respecto a la suma", "distributive over addition"))
        n1.move_to([1.5, P1[0][10].get_y(), 0], aligned_edge=LEFT)
        n2 = VGroup(nombre(tr("asociativa respecto al", "associative with respect to")),
                    nombre(tr("producto por escalares", "scalar multiplication"))).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        n2.move_to([1.5, P2[0][7].get_y(), 0], aligned_edge=LEFT)
        s1 = Tex(tr("suma de ", "addition of "), r"$\EV{D}$", tex_template=myTemplate, font_size=32)
        s2 = Tex(tr("suma de ", "addition of "), r"$\EV{V}$", tex_template=myTemplate, font_size=32)
        s1[1].set_color(COLOR_CONJ); s2[1].set_color(COLOR_CONJ)
        s1.move_to([P1[0][5].get_x(), -0.95, 0]); s2.move_to([P1[0][17].get_x(), -0.95, 0])
        
        with self.voiceover(text=tr("""Tomemos dos espacios vectoriales, <bookmark mark='e'/> y una función <bookmark mark='f'/> que asigna a cada vector del primero un vector del segundo.""",
                                    """Take two vector spaces, <bookmark mark='e'/> and a function <bookmark mark='f'/> that assigns to each vector of the first one a vector of the second one.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(DF[0][2]), FadeIn(DF[0][4]), FadeIn(rot_ev), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(DF[0][0:2]), FadeIn(DF[0][3]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La función es lineal <bookmark mark='l'/> si cumple dos propiedades.""",
                                    """The function is linear <bookmark mark='l'/> if it satisfies two properties.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(D1), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera: <bookmark mark='a'/> lo que asigna a una suma de vectores <bookmark mark='b'/> es la suma de lo que asigna a cada uno. <bookmark mark='n'/> Decimos que la función es distributiva respecto a la suma.""",
                                    """The first one: <bookmark mark='a'/> what it assigns to a sum of vectors <bookmark mark='b'/> is the sum of what it assigns to each of them. <bookmark mark='n'/> We say that the function is distributive over addition.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(P1[0][0:10]), run_time=0.6)
            self.wait_until_bookmark("b")
            # la función se reparte entre los dos sumandos
            self.play(FadeIn(P1[0][10]), FadeIn(P1[0][17]),
                      *copia(P1, P1, [((0, 2), (11, 13)), ((2, 5), (13, 16)), ((9, 10), (16, 17)),
                                      ((0, 2), (18, 20)), ((6, 9), (20, 23)), ((9, 10), (23, 24))]), run_time=1.1)
            self.wait_until_bookmark("n")
            self.play(FadeIn(n1), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La segunda: <bookmark mark='a'/> lo que asigna al producto de un vector por un escalar <bookmark mark='b'/> es ese escalar por lo que asigna al vector. <bookmark mark='n'/> Decimos que es asociativa respecto al producto por escalares.""",
                                    """The second one: <bookmark mark='a'/> what it assigns to the product of a vector by a scalar <bookmark mark='b'/> is that scalar times what it assigns to the vector. <bookmark mark='n'/> We say that it is associative with respect to scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(P2[0][0:7]), run_time=0.6)
            self.wait_until_bookmark("b")
            # el escalar sale de la función
            self.play(FadeIn(P2[0][7]), *copia(P2, P2, [((2, 3), (8, 9))], path_arc=-PI/2),
                      *copia(P2, P2, [((0, 2), (9, 11)), ((3, 6), (11, 14)), ((6, 7), (14, 15))]), run_time=1.1)
            self.wait_until_bookmark("n")
            self.play(FadeIn(n2), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En la primera igualdad hay dos sumas distintas: <bookmark mark='i'/> a la izquierda se suman vectores del primer espacio, <bookmark mark='d'/> y a la derecha vectores del segundo.""",
                                    """In the first equality there are two different additions: <bookmark mark='i'/> on the left we add vectors of the first space, <bookmark mark='d'/> and on the right, vectors of the second one.""")) as tracker:
            self.wait_until_bookmark("i")
            mas1 = [P1[0][5]]; antes1 = resalta(self, mas1, factor=1.5)
            self.play(FadeIn(s1), run_time=0.4)
            self.wait_until_bookmark("d")
            suelta(self, mas1, antes1)
            mas2 = [P1[0][17]]; antes2 = resalta(self, mas2, factor=1.5)
            self.play(FadeIn(s2), run_time=0.4)
        self.wait(0.5)
        suelta(self, mas2, antes2)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V05_E03_YaUsados(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Ejemplos que ya hemos usado", "Examples we have already used"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        xi, xd = -3.6, 3.4
        ES_ = colorea(tx(r"\deffun{\elemR{\_}{i}}{\R[n]}{\R}{\Vect{x}}{x_{i}}", font_size=46),
                      {0: COLOR_HUECO, (4, 6): COLOR_CONJ, 8: COLOR_CONJ, 9: COLOR_V1, 13: COLOR_V1}, 15).move_to([xi, 1.6, 0])
        S1 = colorea(tx(r"\elemR{(\Vect{x}+\Vect{y})}{i}=\eleVR{x}{i}+\eleVR{y}{i}", font_size=40),
                     {1: COLOR_V1, 3: COLOR_V2, 8: COLOR_V1, 12: COLOR_V2}, 15)
        S1.shift(np.array([xi, -0.1, 0]) - S1[0][7].get_center())
        S2 = colorea(tx(r"\elemRp{\lambda\Vect{x}}{i}=\lambda\eleVRpE{x}{i}", font_size=40),
                     {1: COLOR_ESCALAR, 2: COLOR_V1, 7: COLOR_ESCALAR, 9: COLOR_V1}, 13)
        S2.shift(np.array([xi, -1.0, 0]) - S2[0][6].get_center())
        ET = colorea(tx(r"\deffun{\MatT{\_}}{\R[m\times n]}{\R[n\times m]}{\Mat{A}}{\MatT{A}}", font_size=46),
                     {0: COLOR_HUECO, (3, 7): COLOR_CONJ, (9, 13): COLOR_CONJ, 13: COLOR_MA, (17, 19): COLOR_MA}, 19).move_to([xd, 1.6, 0])
        T1 = colorea(tx(r"\Transp{\Mat{A}+\Mat{B}}=\MatT{A}+\MatT{B}", font_size=40),
                     {1: COLOR_MA, 3: COLOR_MB, (7, 9): COLOR_MA, (10, 12): COLOR_MB}, 12)
        T1.shift(np.array([xd, -0.1, 0]) - T1[0][6].get_center())
        T2 = colorea(tx(r"\Transp{\lambda\Mat{A}}=\lambda\MatTpE{A}", font_size=40),
                     {1: COLOR_ESCALAR, 2: COLOR_MA, 6: COLOR_ESCALAR, (8, 10): COLOR_MA}, 11)
        T2.shift(np.array([xd, -1.0, 0]) - T2[0][5].get_center())
        
        with self.voiceover(text=tr("""Ya hemos usado muchas funciones lineales, aunque sin llamarlas así.""",
                                    """We have already used many linear functions, although without calling them that.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera fue el selector. <bookmark mark='e'/> Seleccionar una componente asigna a cada vector de R n un número. <bookmark mark='h'/> En el nombre de la función, el guion marca el sitio del vector.""",
                                    """The first one was the selector. <bookmark mark='e'/> Selecting a component assigns a number to each vector of R n. <bookmark mark='h'/> In the name of the function, the underscore marks the place of the vector.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(ES_), run_time=0.7)
            self.wait_until_bookmark("h")
            hueco = [ES_[0][0]]; antes = resalta(self, hueco, factor=1.6)
        self.wait(0.4)
        suelta(self, hueco, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esta función es lineal: <bookmark mark='s'/> sus dos propiedades son la definición de suma de vectores, <bookmark mark='p'/> y la definición de producto de un vector por un escalar.""",
                                    """This function is linear: <bookmark mark='s'/> its two properties are the definition of vector addition, <bookmark mark='p'/> and the definition of the product of a vector by a scalar.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(S1), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(S2), run_time=0.6)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""La transposición también es una función: <bookmark mark='t'/> asigna a cada matriz su transpuesta. <bookmark mark='d'/> Aquí los dos espacios vectoriales son conjuntos de matrices.""",
                                    """Transposition is also a function: <bookmark mark='t'/> it assigns to each matrix its transpose. <bookmark mark='d'/> Here the two vector spaces are sets of matrices.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(ET), run_time=0.7)
            self.wait_until_bookmark("d")
            conj = [ET[0][3:7], ET[0][9:13]]; antes = resalta(self, conj, factor=1.2)
        self.wait(0.4)
        suelta(self, conj, antes)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Escriba las dos propiedades para la transposición.",
                                             "Write down the two properties for transposition."),
                               invitacion_voz=tr("Pause el vídeo y escriba las dos propiedades de la definición para la transposición.",
                                                 "Pause the video and write down the two properties of the definition for transposition."))
        
        with self.voiceover(text=tr("""Son estas dos igualdades. <bookmark mark='a'/> La transposición es distributiva respecto a la suma de matrices, <bookmark mark='b'/> y asociativa respecto al producto de una matriz por un escalar.""",
                                    """They are these two equalities. <bookmark mark='a'/> Transposition is distributive over matrix addition, <bookmark mark='b'/> and associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(T1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(T2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya demostramos las dos, así que la transposición es una función lineal.""",
                                    """We have already proved both, so transposition is a linear function.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V05_E04_FactorFijo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Productos con un factor fijo", "Products with one factor held fixed"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        PR = colorea(tx(r"\MV{A}{b}", font_size=72), {0: COLOR_MA, 1: COLOR_V1}, 2).move_to([0, 2.2, 0])
        xi, xd = -3.5, 3.5
        QA = colorea(tx(r"\deffun{\MV{A}{\_}}{\R[n]}{\R[m]}{\Vect{b}}{\MV{A}{b}}", font_size=46),
                     {0: COLOR_MA, 1: COLOR_HUECO, (3, 5): COLOR_CONJ, (7, 9): COLOR_CONJ, 9: COLOR_V1, 13: COLOR_MA, 14: COLOR_V1}, 15).move_to([xi, 0.75, 0])
        A1 = colorea(tx(r"\Mat{A}(\Vect{b}+\Vect{c})=\MV{A}{b}+\MV{A}{c}", font_size=40),
                     {0: COLOR_MA, 7: COLOR_MA, 10: COLOR_MA, 2: COLOR_V1, 8: COLOR_V1, 4: COLOR_V2, 11: COLOR_V2}, 12)
        A1.shift(np.array([xi, -0.8, 0]) - A1[0][6].get_center())
        A2 = colorea(tx(r"\Mat{A}(\lambda\Vect{b})=\lambda(\MV{A}{b})", font_size=40),
                     {0: COLOR_MA, 8: COLOR_MA, 2: COLOR_ESCALAR, 6: COLOR_ESCALAR, 3: COLOR_V1, 9: COLOR_V1}, 11)
        A2.shift(np.array([xi, -1.65, 0]) - A2[0][5].get_center())
        QB = colorea(tx(r"\deffun{\MV{\_}{b}}{\R[m\times n]}{\R[m]}{\Mat{A}}{\MV{A}{b}}", font_size=46),
                     {0: COLOR_HUECO, 1: COLOR_V1, (3, 7): COLOR_CONJ, (9, 11): COLOR_CONJ, 11: COLOR_MA, 15: COLOR_MA, 16: COLOR_V1}, 17).move_to([xd, 0.75, 0])
        B1 = colorea(tx(r"(\Mat{A}+\Mat{B})\Vect{b}=\MV{A}{b}+\MV{B}{b}", font_size=40),
                     {1: COLOR_MA, 7: COLOR_MA, 3: COLOR_MB, 10: COLOR_MB, 5: COLOR_V1, 8: COLOR_V1, 11: COLOR_V1}, 12)
        B1.shift(np.array([xd, -0.8, 0]) - B1[0][6].get_center())
        B2 = colorea(tx(r"(\lambda\Mat{A})\Vect{b}=\lambda(\MV{A}{b})", font_size=40),
                     {1: COLOR_ESCALAR, 6: COLOR_ESCALAR, 2: COLOR_MA, 8: COLOR_MA, 4: COLOR_V1, 9: COLOR_V1}, 11)
        B2.shift(np.array([xd, -1.65, 0]) - B2[0][5].get_center())
        # segunda parte: los demás productos
        ys = [1.8, 0.7, -0.4, -1.7]
        rot = [Tex(t, font_size=36).set_color(GRAY_A) for t in (tr("producto punto", "dot product"),
                                                                 tr("vector por matriz", "vector times matrix"),
                                                                 tr("producto de matrices", "matrix product"),
                                                                 tr("transformación elemental", "elementary operation"))]
        for r, y in zip(rot, ys):
            r.move_to([-6.2, y, 0], aligned_edge=LEFT)
        cA, cB, cV = COLOR_MA, COLOR_MB, COLOR_V1
        pares = [(colorea(tx(r"\Vect{a}\mapsto\dotprod{a}{b}", font_size=46), {0: cV, 3: cV, 5: COLOR_V2}, 6),
                  colorea(tx(r"\Vect{b}\mapsto\dotprod{a}{b}", font_size=46), {0: COLOR_V2, 3: cV, 5: COLOR_V2}, 6)),
                 (colorea(tx(r"\Vect{a}\mapsto\VM{a}{B}", font_size=46), {0: cV, 3: cV, 4: cB}, 5),
                  colorea(tx(r"\Mat{B}\mapsto\VM{a}{B}", font_size=46), {0: cB, 3: cV, 4: cB}, 5)),
                 (colorea(tx(r"\Mat{A}\mapsto\MN{A}{B}", font_size=46), {0: cA, 3: cA, 4: cB}, 5),
                  colorea(tx(r"\Mat{B}\mapsto\MN{A}{B}", font_size=46), {0: cB, 3: cA, 4: cB}, 5))]
        for (p, q), y in zip(pares, ys):
            p.move_to([0.4, y, 0]); q.move_to([4.2, y, 0])
        TE = colorea(tx(r"\Mat{A}\mapsto\TEC{\Mat{A}}=\Mat{A}\TECpE{\Mat{I}}", font_size=46),
                     {0: cA, 3: cA, 6: cA, 4: COLOR_TAU, 8: COLOR_TAU, 9: COLOR_TAU}, 11).move_to([2.3, ys[3], 0])
        
        with self.voiceover(text=tr("""El producto de una matriz por un vector <bookmark mark='p'/> tiene dos argumentos: <bookmark mark='m'/> la matriz <bookmark mark='v'/> y el vector.""",
                                    """The product of a matrix by a vector <bookmark mark='p'/> has two arguments: <bookmark mark='m'/> the matrix <bookmark mark='v'/> and the vector.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(PR), run_time=0.5)
            self.wait_until_bookmark("m")
            lm = [PR[0][0]]; antes_m = destaca(self, lm)
            self.wait_until_bookmark("v")
            suelta(self, lm, antes_m)
            lv = [PR[0][1]]; antes_v = destaca(self, lv)
        self.wait(0.3)
        suelta(self, lv, antes_v)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si fijamos la matriz, <bookmark mark='e'/> obtenemos una función del vector, como la del principio del vídeo.""",
                                    """If we hold the matrix fixed, <bookmark mark='e'/> we get a function of the vector, like the one at the beginning of the video.""")) as tracker:
            lm = [PR[0][0]]; antes_m = destaca(self, lm)       # la matriz, señalada mientras la voz dice que se fija
            self.wait_until_bookmark("e")
            self.play(TransformFromCopy(PR[0][0], QA[0][0]), FadeIn(QA[0][1:]), run_time=0.9)
            suelta(self, lm, antes_m)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es lineal, <bookmark mark='q'/> porque el producto es lineal en el vector.""",
                                    """It is linear, <bookmark mark='q'/> because the product is linear in the vector.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(A1), FadeIn(A2), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Si fijamos el vector, <bookmark mark='e'/> obtenemos otra función, que asigna a cada matriz un vector.""",
                                    """If we hold the vector fixed, <bookmark mark='e'/> we get another function, which assigns a vector to each matrix.""")) as tracker:
            lv = [PR[0][1]]; antes_v = destaca(self, lv)
            self.wait_until_bookmark("e")
            self.play(TransformFromCopy(PR[0][1], QB[0][1]), FadeIn(QB[0][0]), FadeIn(QB[0][2:]), run_time=0.9)
            suelta(self, lv, antes_v)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""También es lineal, <bookmark mark='q'/> porque el producto es lineal en la matriz.""",
                                    """It is also linear, <bookmark mark='q'/> because the product is linear in the matrix.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(B1), FadeIn(B2), run_time=0.7)
        self.wait(1.5)
        # se retira la primera parte (no todo: quedan la cabecera y la marca de autoría)
        self.play(*[FadeOut(m) for m in (PR, QA, A1, A2, QB, B1, B2)], run_time=0.6)
        
        with self.voiceover(text=tr("""Lo mismo ocurre con los demás productos: <bookmark mark='a'/> el producto punto, <bookmark mark='b'/> el producto de un vector por una matriz, <bookmark mark='c'/> y el producto de matrices.""",
                                    """The same happens with the other products: <bookmark mark='a'/> the dot product, <bookmark mark='b'/> the product of a vector by a matrix, <bookmark mark='c'/> and the product of matrices.""")) as tracker:
            for k, marca in enumerate("abc"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(rot[k]), FadeIn(pares[k][0]), FadeIn(pares[k][1]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y transformar las columnas de una matriz <bookmark mark='t'/> también es una función lineal, <bookmark mark='e'/> porque equivale a multiplicarla por una matriz elemental.""",
                                    """And applying an elementary operation to the columns of a matrix <bookmark mark='t'/> is also a linear function, <bookmark mark='e'/> because it amounts to multiplying it by an elementary matrix.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(rot[3]), FadeIn(TE[0][0:5]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(TE[0][5]), TransformFromCopy(TE[0][3], TE[0][6]), FadeIn(TE[0][7:9]),
                      TransformFromCopy(TE[0][4], TE[0][9]), FadeIn(TE[0][10]), run_time=0.9)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V05_E05_NoLineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una función que no es lineal", "A function that is not linear"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        QN = colorea(tx(r"\deffun{f}{\R}{\R}{x}{x^2}", font_size=52), {2: COLOR_CONJ, 5: COLOR_CONJ}, 12).move_to([0, 1.9, 0])
        x_ig = -0.6
        N1 = tx(r"f(1+2)=3^2=9", font_size=50); assert len(N1[0]) == 11
        N1.shift(np.array([x_ig, 0.3, 0]) - N1[0][6].get_center())
        N2 = tx(r"f(1)+f(2)=1^2+2^2=5", font_size=50); assert len(N2[0]) == 17
        N2.shift(np.array([x_ig, -0.7, 0]) - N2[0][9].get_center())
        NE = colorea(tx(r"f(1+2)\ne f(1)+f(2)", font_size=54), {6: COLOR_ESCALAR, 7: COLOR_ESCALAR}, 17).move_to([0, -2.1, 0])
        
        with self.voiceover(text=tr("""No todas las funciones son lineales. Tomemos <bookmark mark='e'/> la función que eleva cada número al cuadrado.""",
                                    """Not all functions are linear. Take <bookmark mark='e'/> the function that squares each number.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(QN), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A la suma de uno y dos <bookmark mark='a'/> le asigna nueve.""",
                                    """To the sum of one and two <bookmark mark='a'/> it assigns nine.""")) as tracker:
            self.play(FadeIn(N1[0][0:6]), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(N1[0][6:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cambio, si sumamos lo que asigna a cada uno, <bookmark mark='b'/> obtenemos cinco.""",
                                    """However, if we add what it assigns to each of them, <bookmark mark='b'/> we get five.""")) as tracker:
            self.play(FadeIn(N2[0][0:9]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(N2[0][9:]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='n'/> esta función no es distributiva respecto a la suma: no es lineal.""",
                                    """So <bookmark mark='n'/> this function is not distributive over addition: it is not linear.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(TransformFromCopy(N1[0][0:6], NE[0][0:6]), FadeIn(NE[0][6:8]), TransformFromCopy(N2[0][0:9], NE[0][8:]), run_time=1.0)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V05_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        t1 = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(r" es \textbf{lineal} si", r" is \textbf{linear} if"),
                 tex_template=myTemplate, font_size=44).move_to([0, 2.3, 0])
        assert len(t1[0]) == 5
        t1[0][2].set_color(COLOR_CONJ); t1[0][4].set_color(COLOR_CONJ)
        x_ig = -0.4
        P1 = colorea(tx(r"f(\vect{x}+\vect{y})=f(\vect{x})+f(\vect{y})", font_size=50),
                     {(2, 5): COLOR_V1, (6, 9): COLOR_V2, (13, 16): COLOR_V1, (20, 23): COLOR_V2}, 24)
        P1.shift(np.array([x_ig, 1.3, 0]) - P1[0][10].get_center())
        P2 = colorea(tx(r"f(\alpha\vect{x})=\alpha f(\vect{x})", font_size=50),
                     {2: COLOR_ESCALAR, (3, 6): COLOR_V1, 8: COLOR_ESCALAR, (11, 14): COLOR_V1}, 15)
        P2.shift(np.array([x_ig, 0.35, 0]) - P2[0][7].get_center())
        t2 = Tex(tr("Funciones lineales que ya hemos usado:", "Linear functions we have already used:"), font_size=40).move_to([0, -1.0, 0])
        r1 = colorea(tx(r"\Vect{x}\mapsto\eleVR{x}{i}", font_size=46), {0: COLOR_V1, 3: COLOR_V1}, 6)
        r2 = colorea(tx(r"\Mat{A}\mapsto\MatT{A}", font_size=46), {0: COLOR_MA, (3, 5): COLOR_MA}, 5)
        r3 = colorea(tx(r"\Vect{b}\mapsto\MV{A}{b}", font_size=46), {0: COLOR_V1, 3: COLOR_MA, 4: COLOR_V1}, 5)
        r4 = colorea(tx(r"\Mat{A}\mapsto\MV{A}{b}", font_size=46), {0: COLOR_MA, 3: COLOR_MA, 4: COLOR_V1}, 5)
        VGroup(r1, r2, r3, r4).arrange(RIGHT, buff=1.0).move_to([0, -2.0, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una función entre dos espacios vectoriales es lineal <bookmark mark='a'/> si es distributiva respecto a la suma, <bookmark mark='b'/> y asociativa respecto al producto por escalares.""",
                                    """Let us sum up. A function between two vector spaces is linear <bookmark mark='a'/> if it is distributive over addition, <bookmark mark='b'/> and associative with respect to scalar multiplication.""")) as tracker:
            self.play(Write(cabecera), FadeIn(t1), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(P1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(P2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El selector, <bookmark mark='s'/> la transposición <bookmark mark='t'/> y los productos con un factor fijo <bookmark mark='p'/> son funciones lineales.""",
                                    """The selector, <bookmark mark='s'/> transposition, <bookmark mark='t'/> and the products with one factor held fixed <bookmark mark='p'/> are linear functions.""")) as tracker:
            self.play(FadeIn(t2), FadeIn(r1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(r3), FadeIn(r4), run_time=0.5)
            self.wait_until_bookmark("p")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos algunas propiedades de las funciones lineales.""",
                                    """In the next video we will see some properties of linear functions.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
