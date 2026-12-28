from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Intersección de subespacios", "Intersection of subspaces")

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

class L06_V04_InterseccionDeSubespacios(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        c = np.array([-3.9, -0.8, 0]); d, e, u = np.array([1.7, 0.55, 0]), np.array([0.9, -0.65, 0]), np.array([0, 1.25, 0])
        suelo = Polygon(c - d - e, c + d - e, c + d + e, c - d + e, color=COLOR_CONJ2, stroke_width=3).set_fill(COLOR_CONJ2, opacity=0.22)   # V_2: última componente nula
        pared = Polygon(c - d - u, c + d - u, c + d + u, c - d + u, color=COLOR_CONJ, stroke_width=3).set_fill(COLOR_CONJ, opacity=0.22)     # V_1: primera componente nula
        corte = Line(c - d, c + d, color=WHITE, stroke_width=7)
        origen = Dot(c, radius=0.07, color=WHITE)
        l_v1 = formula(EV1, font_size=40).move_to(c + np.array([-1.0, 1.75, 0]))
        l_v2 = formula(EV2, font_size=40).move_to(c + np.array([2.2, -0.95, 0]))
        l_r3 = formula(R3, font_size=44).move_to([-6.2, 1.9, 0])
        S1 = formula(EV1, DP, lista_r3("0,x_2,x_3"), font_size=44).move_to([3.2, 1.9, 0])
        S2 = formula(EV2, DP, lista_r3("x_1,x_2,0"), font_size=44).move_to([3.2, 1.1, 0])
        SI = formula(EV1, CAP, EV2, DP, lista_r3("0,x_2,0"), font_size=44).move_to([3.2, 0.1, 0])
        for f, k in ((S1, 1), (S2, 1), (SI, 3)):          # los dos puntos, unos debajo de otros
            f.shift((2.3 - f.p[k].get_x())*RIGHT)
        FS = formula(lista_r3("0,2,0", COLOR_V1), "+", lista_r3("0,3,0", COLOR_V2), "=", lista_r3("0,5,0"), font_size=40).move_to([3.3, -1.2, 0])
        FM = formula(en("4"), lista_r3("0,2,0", COLOR_V1), "=", lista_r3("0,8,0"), font_size=40).move_to([3.3, -2.0, 0])
        cerr = Tex(tr("cerrada para las dos operaciones", "closed under both operations"), font_size=32).set_color(GRAY_A).move_to([3.3, -2.9, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos que la intersección de dos subespacios es un subespacio, y que con la unión no ocurre lo mismo.""",
                                    """In this video we will see that the intersection of two subspaces is a subspace, and that the same is not true of their union.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo en R tres. Los vectores <bookmark mark='a'/> con la primera componente nula forman un subespacio. <bookmark mark='b'/> Y los vectores con la última componente nula forman otro. <bookmark mark='p'/> Son dos planos que pasan por el origen.""",
                                    """Let us start with an example in R three. The vectors <bookmark mark='a'/> whose first component is zero form a subspace. <bookmark mark='b'/> And the vectors whose last component is zero form another one. <bookmark mark='p'/> They are two planes through the origin.""")) as tracker:
            self.play(FadeIn(l_r3), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(S1), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(S2), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(suelo), FadeIn(pared), FadeIn(l_v1), FadeIn(l_v2), FadeIn(origen), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su intersección <bookmark mark='i'/> la forman los vectores que están en los dos a la vez: <bookmark mark='c'/> los que tienen nulas la primera y la última componente. <bookmark mark='l'/> Es la recta en la que se cortan los dos planos.""",
                                    """Their intersection <bookmark mark='i'/> is made up of the vectors that are in both at once: <bookmark mark='c'/> those whose first and last components are zero. <bookmark mark='l'/> It is the line where the two planes meet.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(*[FadeIn(g) for g in SI.p[:4]], run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(SI.p[4]), run_time=0.7)
            self.wait_until_bookmark("l")
            self.add(corte, origen)
            self.play(Create(corte), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Sumemos <bookmark mark='s'/> dos vectores de la intersección. <bookmark mark='r'/> La suma también tiene nulas esas dos componentes.""",
                                    """Let us add <bookmark mark='s'/> two vectors of the intersection. <bookmark mark='r'/> Their sum also has those two components equal to zero.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(g) for g in FS.p[:3]], run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in FS.p[3:]], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si multiplicamos <bookmark mark='m'/> uno de ellos por un número, <bookmark mark='p'/> el resultado sigue en la intersección.""",
                                    """And if we multiply <bookmark mark='m'/> one of them by a number, <bookmark mark='p'/> the result stays in the intersection.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(*[FadeIn(g) for g in FM.p[:2]], run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(g) for g in FM.p[2:]], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En este ejemplo, <bookmark mark='k'/> la intersección es cerrada para la suma y para el producto por escalares.""",
                                    """In this example, <bookmark mark='k'/> the intersection is closed under addition and under scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(cerr), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La intersección es un subespacio", "The intersection is a subspace"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cv = np.array([-4.0, -0.9, 0])
        e1, e2, lente = venn(cv)
        l_v1 = formula(EV1, font_size=40).move_to(cv + np.array([-2.0, 1.75, 0]))
        l_v2 = formula(EV2, font_size=40).move_to(cv + np.array([2.0, 1.75, 0]))
        def punto(pos, f, color, lado=UP):
            p = Dot(cv + np.array(pos), radius=0.07, color=color)
            return VGroup(p, f.next_to(p, lado, buff=0.1))
        p_0 = punto([0, 0.72, 0], formula(V0, font_size=30), WHITE)
        p_x = punto([-0.4, 0.05, 0], formula(VX, font_size=30), COLOR_V1)
        p_y = punto([0.4, 0.05, 0], formula(VY, font_size=30), COLOR_V2)
        p_c = punto([0, -0.6, 0], formula(EA, VX, "+", EB, VY, font_size=28), WHITE, lado=DOWN)
        ENU = VGroup(formula(EV1, CAP, EV2, font_size=46), Tex(tr("es un subespacio", "is a subspace"), font_size=38)).arrange(RIGHT, buff=0.25).move_to([0, 2.35, 0])
        tareas = VGroup(Tex(tr("no es vacía", "it is not empty"), font_size=30), Tex(tr("cerrada para las combinaciones lineales", "closed under linear combinations"), font_size=30))
        tareas.arrange(RIGHT, buff=1.1).move_to([0, 1.6, 0]).set_color(GRAY_B).set_opacity(0.45)
        vistos = [visto(alto=0.2).next_to(t, RIGHT, buff=0.15) for t in tareas]
        def hecho(k):
            self.play(tareas[k].animate.set_opacity(1).set_color(WHITE), FadeIn(vistos[k]), run_time=0.5)
        XI, XD, XC, FSZ = 1.3, 4.9, 3.1, 44
        Z1 = formula(V0, EN, EV1, font_size=FSZ).move_to([XI, 0.5, 0])
        Z2 = formula(V0, EN, EV2, font_size=FSZ).move_to([XD, 0.5, 0])
        ZF = formula(V0, EN, EV1, CAP, EV2, font_size=FSZ).move_to([XC, -0.7, 0])
        XY = formula(VX, ",", VY, EN, EV1, CAP, EV2, font_size=FSZ).move_to([XC, 0.6, 0])     # piezas: x , y en V1 cap V2
        XY1 = formula(VX, ",", VY, EN, EV1, font_size=FSZ).move_to([XI, -0.4, 0])
        XY2 = formula(VX, ",", VY, EN, EV2, font_size=FSZ).move_to([XD, -0.4, 0])
        C1 = formula(EA, VX, "+", EB, VY, EN, EV1, font_size=FSZ).move_to([XI, -1.4, 0])       # piezas: a x + b y en V1
        C2 = formula(EA, VX, "+", EB, VY, EN, EV2, font_size=FSZ).move_to([XD, -1.4, 0])
        CF = formula(EA, VX, "+", EB, VY, EN, EV1, CAP, EV2, font_size=46).move_to([XC, -2.8, 0])
        r1 = texto_mat((r"\EV{V}_1", COLOR_CONJ), tr(" es un subespacio", " is a subspace"), font_size=28).next_to(C1, DOWN, buff=0.22)
        r2 = texto_mat((r"\EV{V}_2", COLOR_CONJ2), tr(" es un subespacio", " is a subspace"), font_size=28).next_to(C2, DOWN, buff=0.22)
        def enciende(conj):
            self.play(conj.animate.set_fill(opacity=0.4), run_time=0.25)
        def apaga(conj, opacidad):
            self.play(conj.animate.set_fill(opacity=opacidad), run_time=0.25)
        
        with self.voiceover(text=tr("""Tomemos ahora <bookmark mark='a'/> dos subespacios de un mismo espacio vectorial. <bookmark mark='i'/> Su intersección es el conjunto de los vectores que están en los dos.""",
                                    """Now let us take <bookmark mark='a'/> two subspaces of the same vector space. <bookmark mark='i'/> Their intersection is the set of the vectors that are in both.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(e1), FadeIn(e2), FadeIn(l_v1), FadeIn(l_v2), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(lente), FadeIn(ENU[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Vamos a demostrar que <bookmark mark='t'/> es un subespacio. Ya vimos que para ello basta <bookmark mark='n'/> que no sea vacía, <bookmark mark='c'/> y que sea cerrada para las combinaciones lineales de dos vectores.""",
                                    """We are going to prove that <bookmark mark='t'/> it is a subspace. We already saw that it is enough <bookmark mark='n'/> that it is not empty, <bookmark mark='c'/> and that it is closed under linear combinations of two vectors.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(ENU[1]), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(tareas[0]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(tareas[1]), run_time=0.5)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\EV{V}_1\cap\EV{V}_2$ es un subespacio.", r"Prove that $\EV{V}_1\cap\EV{V}_2$ is a subspace."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la intersección de dos subespacios es un subespacio.",
                                                 "Pause the video and try to prove that the intersection of two subspaces is a subspace."),
                               pista=tr("un vector de la intersección está en los dos subespacios.", "a vector of the intersection is in both subspaces."),
                               pista_voz=tr("un vector de la intersección está en los dos subespacios.", "a vector of the intersection is in both subspaces."))
        
        with self.voiceover(text=tr("""Todo subespacio contiene al vector nulo. Así que el vector nulo <bookmark mark='z'/> está en los dos subespacios, <bookmark mark='n'/> y la intersección no es vacía.""",
                                    """Every subspace contains the zero vector. So the zero vector <bookmark mark='z'/> is in both subspaces, <bookmark mark='n'/> and the intersection is not empty.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(Z1), FadeIn(Z2), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(*[TransformFromCopy(Z1.p[k], ZF.p[k]) for k in range(3)], TransformFromCopy(Z2.p[2], ZF.p[4]), FadeIn(ZF.p[3]), FadeIn(p_0), run_time=0.9)
        hecho(0)
        self.wait(0.8)
        self.play(FadeOut(Z1), FadeOut(Z2), FadeOut(ZF), run_time=0.5)
        
        with self.voiceover(text=tr("""Tomemos ahora <bookmark mark='x'/> dos vectores de la intersección. Los dos están <bookmark mark='d'/> en el primer subespacio, <bookmark mark='e'/> y también en el segundo.""",
                                    """Now let us take <bookmark mark='x'/> two vectors of the intersection. Both are <bookmark mark='d'/> in the first subspace, <bookmark mark='e'/> and also in the second.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(XY), FadeIn(p_x), FadeIn(p_y), run_time=0.7)
            self.wait_until_bookmark("d")
            enciende(e1)
            nace_p(self, XY, XY1, [(k, k) for k in range(5)], run_time=0.8)
            self.wait_until_bookmark("e")
            apaga(e1, 0.12); enciende(e2)
            nace_p(self, XY, XY2, [(0, 0), (1, 1), (2, 2), (3, 3), (6, 4)], run_time=0.8)
        apaga(e2, 0.15)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el primero es un subespacio, <bookmark mark='p'/> contiene a cualquier combinación lineal de los dos vectores. <bookmark mark='q'/> Y el segundo, por la misma razón, también.""",
                                    """Since the first one is a subspace, <bookmark mark='p'/> it contains every linear combination of the two vectors. <bookmark mark='q'/> And so does the second, for the same reason.""")) as tracker:
            self.play(FadeIn(r1), run_time=0.5)
            self.wait_until_bookmark("p")
            nace_p(self, XY1, C1, [(0, 1), (2, 4), (3, 5), (4, 6)], run_time=1.0)
            self.wait_until_bookmark("q")
            self.play(FadeIn(r2), run_time=0.4)
            nace_p(self, XY2, C2, [(0, 1), (2, 4), (3, 5), (4, 6)], run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La combinación lineal está en los dos subespacios: <bookmark mark='f'/> es decir, en su intersección.""",
                                    """The linear combination is in both subspaces: <bookmark mark='f'/> that is, in their intersection.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(*[TransformFromCopy(C1.p[k], CF.p[k]) for k in range(7)], TransformFromCopy(C2.p[6], CF.p[8]), FadeIn(CF.p[7]), FadeIn(p_c), run_time=1.0)
        hecho(1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='t'/> la intersección de dos subespacios es un subespacio.""",
                                    """So <bookmark mark='t'/> the intersection of two subspaces is a subspace.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(Create(marco(ENU, buff=0.15)), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La unión de dos subespacios", "The union of two subspaces"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ejes = plano((-3, 3), (-2.5, 2.5), 1.0, [-3.6, -0.6, 0])
        P = lambda x, y: ejes.c2p(x, y)
        r1 = Line(P(-3, 0), P(3, 0), color=COLOR_CONJ, stroke_width=6)
        r2 = Line(P(0, -2.5), P(0, 2.5), color=COLOR_CONJ2, stroke_width=6)
        l_r1 = con_fondo(formula(EV1, font_size=40), buff=0.06).move_to(P(2.55, 0.45))
        l_r2 = con_fondo(formula(EV2, font_size=40), buff=0.06).move_to(P(0.5, 2.15))
        l_r2d = con_fondo(formula(R2, font_size=44), buff=0.06).move_to(P(-2.5, 2.1))
        fx, fy = flecha(P(0, 0), P(1, 0), COLOR_V1), flecha(P(0, 0), P(0, 1), COLOR_V2)
        fy2 = flecha(P(1, 0), P(1, 1), COLOR_V2)
        fs = flecha(P(0, 0), P(1, 1), WHITE)
        p_s = Dot(P(1, 1), radius=0.09, color=WHITE)
        o = Dot(P(0, 0), radius=0.08, color=WHITE)
        l_x = con_fondo(formula(lista_r2("1,0", COLOR_V1), font_size=34), buff=0.06).move_to(P(0.75, -0.42))
        l_y = con_fondo(formula(lista_r2("0,1", COLOR_V2), font_size=34), buff=0.06).move_to(P(-0.8, 0.65))
        l_s = con_fondo(formula(lista_r2("1,1"), font_size=34), buff=0.06).move_to(P(1.85, 1.3))
        UN = formula(EV1, CUP, EV2, font_size=52).move_to([3.6, 2.2, 0])
        items = VGroup(con_visto(tr("contiene al vector nulo", "it contains the zero vector")),
                       con_visto(tr("contiene a los opuestos", "it contains the opposites")),
                       con_visto(tr("cerrada para el producto por escalares", "closed under scalar multiplication")))
        items.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([1.0, 0.6, 0], aligned_edge=LEFT)
        FS = formula(lista_r2("1,0", COLOR_V1), "+", lista_r2("0,1", COLOR_V2), "=", lista_r2("1,1"), font_size=40).move_to([3.6, -1.1, 0])
        x_s = aspa(lado=0.28).move_to([1.2, -1.9, 0])
        t_s = Tex(tr("no es cerrada para la suma", "it is not closed under addition"), font_size=30).next_to(x_s, RIGHT, buff=0.25)
        fin = VGroup(formula(EV1, CUP, EV2, font_size=42), Tex(tr("no es un subespacio", "is not a subspace"), font_size=36)).arrange(RIGHT, buff=0.25).move_to([3.6, -2.9, 0])
        
        with self.voiceover(text=tr("""La unión de dos subespacios <bookmark mark='u'/> es el conjunto de los vectores que están en alguno de los dos.""",
                                    """The union of two subspaces <bookmark mark='u'/> is the set of the vectors that are in at least one of them.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("u")
            self.play(FadeIn(UN), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veamos un ejemplo en el plano. Los múltiplos <bookmark mark='h'/> de este vector <bookmark mark='a'/> forman un subespacio: una recta que pasa por el origen. <bookmark mark='v'/> Y los múltiplos de este otro vector <bookmark mark='b'/> forman otro.""",
                                    """Let us look at an example in the plane. The multiples <bookmark mark='h'/> of this vector <bookmark mark='a'/> form a subspace: a line through the origin. <bookmark mark='v'/> And the multiples of this other vector <bookmark mark='b'/> form another one.""")) as tracker:
            self.play(FadeIn(ejes), FadeIn(l_r2d), run_time=0.8)
            self.wait_until_bookmark("h")
            self.play(GrowArrow(fx), FadeIn(l_x), run_time=0.6)
            self.wait_until_bookmark("a")
            self.add(r1, fx)      # la recta, por debajo del vector
            self.play(Create(r1), FadeIn(l_r1), run_time=0.9)
            self.wait_until_bookmark("v")
            self.play(GrowArrow(fy), FadeIn(l_y), run_time=0.6)
            self.wait_until_bookmark("b")
            self.add(r2, fx, fy)
            self.play(Create(r2), FadeIn(l_r2), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su unión es el conjunto de los vectores de las dos rectas. <bookmark mark='z'/> Contiene al vector nulo, <bookmark mark='o'/> y al opuesto de cada uno de sus vectores. <bookmark mark='m'/> Y un múltiplo de un vector de la unión sigue en la misma recta.""",
                                    """Their union is the set of the vectors of the two lines. <bookmark mark='z'/> It contains the zero vector, <bookmark mark='o'/> and the opposite of each of its vectors. <bookmark mark='m'/> And a multiple of a vector of the union stays on the same line.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(items[0]), FadeIn(o), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(FadeIn(items[1]), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(items[2]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Pero sumemos <bookmark mark='s'/> estos dos vectores, uno de cada recta. <bookmark mark='r'/> La suma no está en ninguna de las dos.""",
                                    """But let us add <bookmark mark='s'/> these two vectors, one from each line. <bookmark mark='r'/> Their sum is on neither of them.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(g) for g in FS.p[:3]], TransformFromCopy(fy, fy2), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(GrowArrow(fs), FadeIn(p_s), FadeIn(l_s), *[FadeIn(g) for g in FS.p[3:]], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La unión de estas dos rectas <bookmark mark='x'/> no es cerrada para la suma, <bookmark mark='n'/> así que no es un subespacio.""",
                                    """The union of these two lines <bookmark mark='x'/> is not closed under addition, <bookmark mark='n'/> so it is not a subspace.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(x_s), FadeIn(t_s), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, la unión de dos subespacios puede no ser un subespacio. Y este ejemplo enseña algo más: <bookmark mark='n'/> que un conjunto contenga al vector nulo y a los opuestos de sus vectores no basta para que sea un subespacio.""",
                                    """So the union of two subspaces may fail to be a subspace. And this example shows something else: <bookmark mark='n'/> for a set to be a subspace, it is not enough that it contains the zero vector and the opposites of its vectors.""")) as tracker:
            self.wait_until_bookmark("n")
            caja = marco(VGroup(items[0], items[1]), buff=0.12)
            self.play(Create(caja), run_time=0.7)
        self.wait(1.5)   # antes del resumen

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        e1, e2, lente = venn([-3.6, 0.5, 0], ancho=3.0, alto=2.6, sep=1.5)
        RI = VGroup(formula(EV1, CAP, EV2, font_size=46), Tex(tr("es un subespacio", "is a subspace"), font_size=36)).arrange(RIGHT, buff=0.25).move_to([-3.6, -1.7, 0])
        v_i = visto().next_to(RI, RIGHT, buff=0.25)
        cu = np.array([3.6, 0.5, 0]); U = 0.85
        r1 = Line(cu + 1.9*LEFT, cu + 1.9*RIGHT, color=COLOR_CONJ, stroke_width=6)
        r2 = Line(cu + 1.5*DOWN, cu + 1.5*UP, color=COLOR_CONJ2, stroke_width=6)
        fx, fy = flecha(cu, cu + U*RIGHT, COLOR_V1), flecha(cu, cu + U*UP, COLOR_V2)
        fs = flecha(cu, cu + U*(RIGHT + UP), WHITE)
        x_u = aspa(lado=0.26).move_to(cu + U*(RIGHT + UP) + 0.3*(RIGHT + UP))
        RU = VGroup(formula(EV1, CUP, EV2, font_size=46), Tex(tr("puede no ser un subespacio", "may fail to be a subspace"), font_size=36)).arrange(RIGHT, buff=0.25).move_to([3.6, -1.7, 0])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='i'/> La intersección de dos subespacios es un subespacio. <bookmark mark='u'/> Su unión, en cambio, puede no serlo: <bookmark mark='s'/> la suma de dos de sus vectores puede quedar fuera.""",
                                    """Let us sum up. <bookmark mark='i'/> The intersection of two subspaces is a subspace. <bookmark mark='u'/> Their union, by contrast, may fail to be one: <bookmark mark='s'/> the sum of two of its vectors may fall outside it.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(e1), FadeIn(e2), FadeIn(lente), FadeIn(RI), FadeIn(v_i), run_time=0.8)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r1), FadeIn(r2), FadeIn(RU), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(GrowArrow(fx), GrowArrow(fy), run_time=0.5)
            self.play(GrowArrow(fs), FadeIn(x_u), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo definiremos las funciones lineales.""",
                                    """In the next video we will define linear functions.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L06_V04_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L06_V04_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        c = np.array([-3.9, -0.8, 0]); d, e, u = np.array([1.7, 0.55, 0]), np.array([0.9, -0.65, 0]), np.array([0, 1.25, 0])
        suelo = Polygon(c - d - e, c + d - e, c + d + e, c - d + e, color=COLOR_CONJ2, stroke_width=3).set_fill(COLOR_CONJ2, opacity=0.22)   # V_2: última componente nula
        pared = Polygon(c - d - u, c + d - u, c + d + u, c - d + u, color=COLOR_CONJ, stroke_width=3).set_fill(COLOR_CONJ, opacity=0.22)     # V_1: primera componente nula
        corte = Line(c - d, c + d, color=WHITE, stroke_width=7)
        origen = Dot(c, radius=0.07, color=WHITE)
        l_v1 = formula(EV1, font_size=40).move_to(c + np.array([-1.0, 1.75, 0]))
        l_v2 = formula(EV2, font_size=40).move_to(c + np.array([2.2, -0.95, 0]))
        l_r3 = formula(R3, font_size=44).move_to([-6.2, 1.9, 0])
        S1 = formula(EV1, DP, lista_r3("0,x_2,x_3"), font_size=44).move_to([3.2, 1.9, 0])
        S2 = formula(EV2, DP, lista_r3("x_1,x_2,0"), font_size=44).move_to([3.2, 1.1, 0])
        SI = formula(EV1, CAP, EV2, DP, lista_r3("0,x_2,0"), font_size=44).move_to([3.2, 0.1, 0])
        for f, k in ((S1, 1), (S2, 1), (SI, 3)):          # los dos puntos, unos debajo de otros
            f.shift((2.3 - f.p[k].get_x())*RIGHT)
        FS = formula(lista_r3("0,2,0", COLOR_V1), "+", lista_r3("0,3,0", COLOR_V2), "=", lista_r3("0,5,0"), font_size=40).move_to([3.3, -1.2, 0])
        FM = formula(en("4"), lista_r3("0,2,0", COLOR_V1), "=", lista_r3("0,8,0"), font_size=40).move_to([3.3, -2.0, 0])
        cerr = Tex(tr("cerrada para las dos operaciones", "closed under both operations"), font_size=32).set_color(GRAY_A).move_to([3.3, -2.9, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos que la intersección de dos subespacios es un subespacio, y que con la unión no ocurre lo mismo.""",
                                    """In this video we will see that the intersection of two subspaces is a subspace, and that the same is not true of their union.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo en R tres. Los vectores <bookmark mark='a'/> con la primera componente nula forman un subespacio. <bookmark mark='b'/> Y los vectores con la última componente nula forman otro. <bookmark mark='p'/> Son dos planos que pasan por el origen.""",
                                    """Let us start with an example in R three. The vectors <bookmark mark='a'/> whose first component is zero form a subspace. <bookmark mark='b'/> And the vectors whose last component is zero form another one. <bookmark mark='p'/> They are two planes through the origin.""")) as tracker:
            self.play(FadeIn(l_r3), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(S1), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(S2), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(suelo), FadeIn(pared), FadeIn(l_v1), FadeIn(l_v2), FadeIn(origen), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su intersección <bookmark mark='i'/> la forman los vectores que están en los dos a la vez: <bookmark mark='c'/> los que tienen nulas la primera y la última componente. <bookmark mark='l'/> Es la recta en la que se cortan los dos planos.""",
                                    """Their intersection <bookmark mark='i'/> is made up of the vectors that are in both at once: <bookmark mark='c'/> those whose first and last components are zero. <bookmark mark='l'/> It is the line where the two planes meet.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(*[FadeIn(g) for g in SI.p[:4]], run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(SI.p[4]), run_time=0.7)
            self.wait_until_bookmark("l")
            self.add(corte, origen)
            self.play(Create(corte), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Sumemos <bookmark mark='s'/> dos vectores de la intersección. <bookmark mark='r'/> La suma también tiene nulas esas dos componentes.""",
                                    """Let us add <bookmark mark='s'/> two vectors of the intersection. <bookmark mark='r'/> Their sum also has those two components equal to zero.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(g) for g in FS.p[:3]], run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in FS.p[3:]], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si multiplicamos <bookmark mark='m'/> uno de ellos por un número, <bookmark mark='p'/> el resultado sigue en la intersección.""",
                                    """And if we multiply <bookmark mark='m'/> one of them by a number, <bookmark mark='p'/> the result stays in the intersection.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(*[FadeIn(g) for g in FM.p[:2]], run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(g) for g in FM.p[2:]], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En este ejemplo, <bookmark mark='k'/> la intersección es cerrada para la suma y para el producto por escalares.""",
                                    """In this example, <bookmark mark='k'/> the intersection is closed under addition and under scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(cerr), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V04_E02_Interseccion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La intersección es un subespacio", "The intersection is a subspace"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cv = np.array([-4.0, -0.9, 0])
        e1, e2, lente = venn(cv)
        l_v1 = formula(EV1, font_size=40).move_to(cv + np.array([-2.0, 1.75, 0]))
        l_v2 = formula(EV2, font_size=40).move_to(cv + np.array([2.0, 1.75, 0]))
        def punto(pos, f, color, lado=UP):
            p = Dot(cv + np.array(pos), radius=0.07, color=color)
            return VGroup(p, f.next_to(p, lado, buff=0.1))
        p_0 = punto([0, 0.72, 0], formula(V0, font_size=30), WHITE)
        p_x = punto([-0.4, 0.05, 0], formula(VX, font_size=30), COLOR_V1)
        p_y = punto([0.4, 0.05, 0], formula(VY, font_size=30), COLOR_V2)
        p_c = punto([0, -0.6, 0], formula(EA, VX, "+", EB, VY, font_size=28), WHITE, lado=DOWN)
        ENU = VGroup(formula(EV1, CAP, EV2, font_size=46), Tex(tr("es un subespacio", "is a subspace"), font_size=38)).arrange(RIGHT, buff=0.25).move_to([0, 2.35, 0])
        tareas = VGroup(Tex(tr("no es vacía", "it is not empty"), font_size=30), Tex(tr("cerrada para las combinaciones lineales", "closed under linear combinations"), font_size=30))
        tareas.arrange(RIGHT, buff=1.1).move_to([0, 1.6, 0]).set_color(GRAY_B).set_opacity(0.45)
        vistos = [visto(alto=0.2).next_to(t, RIGHT, buff=0.15) for t in tareas]
        def hecho(k):
            self.play(tareas[k].animate.set_opacity(1).set_color(WHITE), FadeIn(vistos[k]), run_time=0.5)
        XI, XD, XC, FSZ = 1.3, 4.9, 3.1, 44
        Z1 = formula(V0, EN, EV1, font_size=FSZ).move_to([XI, 0.5, 0])
        Z2 = formula(V0, EN, EV2, font_size=FSZ).move_to([XD, 0.5, 0])
        ZF = formula(V0, EN, EV1, CAP, EV2, font_size=FSZ).move_to([XC, -0.7, 0])
        XY = formula(VX, ",", VY, EN, EV1, CAP, EV2, font_size=FSZ).move_to([XC, 0.6, 0])     # piezas: x , y en V1 cap V2
        XY1 = formula(VX, ",", VY, EN, EV1, font_size=FSZ).move_to([XI, -0.4, 0])
        XY2 = formula(VX, ",", VY, EN, EV2, font_size=FSZ).move_to([XD, -0.4, 0])
        C1 = formula(EA, VX, "+", EB, VY, EN, EV1, font_size=FSZ).move_to([XI, -1.4, 0])       # piezas: a x + b y en V1
        C2 = formula(EA, VX, "+", EB, VY, EN, EV2, font_size=FSZ).move_to([XD, -1.4, 0])
        CF = formula(EA, VX, "+", EB, VY, EN, EV1, CAP, EV2, font_size=46).move_to([XC, -2.8, 0])
        r1 = texto_mat((r"\EV{V}_1", COLOR_CONJ), tr(" es un subespacio", " is a subspace"), font_size=28).next_to(C1, DOWN, buff=0.22)
        r2 = texto_mat((r"\EV{V}_2", COLOR_CONJ2), tr(" es un subespacio", " is a subspace"), font_size=28).next_to(C2, DOWN, buff=0.22)
        def enciende(conj):
            self.play(conj.animate.set_fill(opacity=0.4), run_time=0.25)
        def apaga(conj, opacidad):
            self.play(conj.animate.set_fill(opacity=opacidad), run_time=0.25)
        
        with self.voiceover(text=tr("""Tomemos ahora <bookmark mark='a'/> dos subespacios de un mismo espacio vectorial. <bookmark mark='i'/> Su intersección es el conjunto de los vectores que están en los dos.""",
                                    """Now let us take <bookmark mark='a'/> two subspaces of the same vector space. <bookmark mark='i'/> Their intersection is the set of the vectors that are in both.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(e1), FadeIn(e2), FadeIn(l_v1), FadeIn(l_v2), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(lente), FadeIn(ENU[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Vamos a demostrar que <bookmark mark='t'/> es un subespacio. Ya vimos que para ello basta <bookmark mark='n'/> que no sea vacía, <bookmark mark='c'/> y que sea cerrada para las combinaciones lineales de dos vectores.""",
                                    """We are going to prove that <bookmark mark='t'/> it is a subspace. We already saw that it is enough <bookmark mark='n'/> that it is not empty, <bookmark mark='c'/> and that it is closed under linear combinations of two vectors.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(ENU[1]), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(tareas[0]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(tareas[1]), run_time=0.5)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\EV{V}_1\cap\EV{V}_2$ es un subespacio.", r"Prove that $\EV{V}_1\cap\EV{V}_2$ is a subspace."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la intersección de dos subespacios es un subespacio.",
                                                 "Pause the video and try to prove that the intersection of two subspaces is a subspace."),
                               pista=tr("un vector de la intersección está en los dos subespacios.", "a vector of the intersection is in both subspaces."),
                               pista_voz=tr("un vector de la intersección está en los dos subespacios.", "a vector of the intersection is in both subspaces."))
        
        with self.voiceover(text=tr("""Todo subespacio contiene al vector nulo. Así que el vector nulo <bookmark mark='z'/> está en los dos subespacios, <bookmark mark='n'/> y la intersección no es vacía.""",
                                    """Every subspace contains the zero vector. So the zero vector <bookmark mark='z'/> is in both subspaces, <bookmark mark='n'/> and the intersection is not empty.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(Z1), FadeIn(Z2), run_time=0.7)
            self.wait_until_bookmark("n")
            self.play(*[TransformFromCopy(Z1.p[k], ZF.p[k]) for k in range(3)], TransformFromCopy(Z2.p[2], ZF.p[4]), FadeIn(ZF.p[3]), FadeIn(p_0), run_time=0.9)
        hecho(0)
        self.wait(0.8)
        self.play(FadeOut(Z1), FadeOut(Z2), FadeOut(ZF), run_time=0.5)
        
        with self.voiceover(text=tr("""Tomemos ahora <bookmark mark='x'/> dos vectores de la intersección. Los dos están <bookmark mark='d'/> en el primer subespacio, <bookmark mark='e'/> y también en el segundo.""",
                                    """Now let us take <bookmark mark='x'/> two vectors of the intersection. Both are <bookmark mark='d'/> in the first subspace, <bookmark mark='e'/> and also in the second.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(XY), FadeIn(p_x), FadeIn(p_y), run_time=0.7)
            self.wait_until_bookmark("d")
            enciende(e1)
            nace_p(self, XY, XY1, [(k, k) for k in range(5)], run_time=0.8)
            self.wait_until_bookmark("e")
            apaga(e1, 0.12); enciende(e2)
            nace_p(self, XY, XY2, [(0, 0), (1, 1), (2, 2), (3, 3), (6, 4)], run_time=0.8)
        apaga(e2, 0.15)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el primero es un subespacio, <bookmark mark='p'/> contiene a cualquier combinación lineal de los dos vectores. <bookmark mark='q'/> Y el segundo, por la misma razón, también.""",
                                    """Since the first one is a subspace, <bookmark mark='p'/> it contains every linear combination of the two vectors. <bookmark mark='q'/> And so does the second, for the same reason.""")) as tracker:
            self.play(FadeIn(r1), run_time=0.5)
            self.wait_until_bookmark("p")
            nace_p(self, XY1, C1, [(0, 1), (2, 4), (3, 5), (4, 6)], run_time=1.0)
            self.wait_until_bookmark("q")
            self.play(FadeIn(r2), run_time=0.4)
            nace_p(self, XY2, C2, [(0, 1), (2, 4), (3, 5), (4, 6)], run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La combinación lineal está en los dos subespacios: <bookmark mark='f'/> es decir, en su intersección.""",
                                    """The linear combination is in both subspaces: <bookmark mark='f'/> that is, in their intersection.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(*[TransformFromCopy(C1.p[k], CF.p[k]) for k in range(7)], TransformFromCopy(C2.p[6], CF.p[8]), FadeIn(CF.p[7]), FadeIn(p_c), run_time=1.0)
        hecho(1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='t'/> la intersección de dos subespacios es un subespacio.""",
                                    """So <bookmark mark='t'/> the intersection of two subspaces is a subspace.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(Create(marco(ENU, buff=0.15)), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V04_E03_Union(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La unión de dos subespacios", "The union of two subspaces"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ejes = plano((-3, 3), (-2.5, 2.5), 1.0, [-3.6, -0.6, 0])
        P = lambda x, y: ejes.c2p(x, y)
        r1 = Line(P(-3, 0), P(3, 0), color=COLOR_CONJ, stroke_width=6)
        r2 = Line(P(0, -2.5), P(0, 2.5), color=COLOR_CONJ2, stroke_width=6)
        l_r1 = con_fondo(formula(EV1, font_size=40), buff=0.06).move_to(P(2.55, 0.45))
        l_r2 = con_fondo(formula(EV2, font_size=40), buff=0.06).move_to(P(0.5, 2.15))
        l_r2d = con_fondo(formula(R2, font_size=44), buff=0.06).move_to(P(-2.5, 2.1))
        fx, fy = flecha(P(0, 0), P(1, 0), COLOR_V1), flecha(P(0, 0), P(0, 1), COLOR_V2)
        fy2 = flecha(P(1, 0), P(1, 1), COLOR_V2)
        fs = flecha(P(0, 0), P(1, 1), WHITE)
        p_s = Dot(P(1, 1), radius=0.09, color=WHITE)
        o = Dot(P(0, 0), radius=0.08, color=WHITE)
        l_x = con_fondo(formula(lista_r2("1,0", COLOR_V1), font_size=34), buff=0.06).move_to(P(0.75, -0.42))
        l_y = con_fondo(formula(lista_r2("0,1", COLOR_V2), font_size=34), buff=0.06).move_to(P(-0.8, 0.65))
        l_s = con_fondo(formula(lista_r2("1,1"), font_size=34), buff=0.06).move_to(P(1.85, 1.3))
        UN = formula(EV1, CUP, EV2, font_size=52).move_to([3.6, 2.2, 0])
        items = VGroup(con_visto(tr("contiene al vector nulo", "it contains the zero vector")),
                       con_visto(tr("contiene a los opuestos", "it contains the opposites")),
                       con_visto(tr("cerrada para el producto por escalares", "closed under scalar multiplication")))
        items.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([1.0, 0.6, 0], aligned_edge=LEFT)
        FS = formula(lista_r2("1,0", COLOR_V1), "+", lista_r2("0,1", COLOR_V2), "=", lista_r2("1,1"), font_size=40).move_to([3.6, -1.1, 0])
        x_s = aspa(lado=0.28).move_to([1.2, -1.9, 0])
        t_s = Tex(tr("no es cerrada para la suma", "it is not closed under addition"), font_size=30).next_to(x_s, RIGHT, buff=0.25)
        fin = VGroup(formula(EV1, CUP, EV2, font_size=42), Tex(tr("no es un subespacio", "is not a subspace"), font_size=36)).arrange(RIGHT, buff=0.25).move_to([3.6, -2.9, 0])
        
        with self.voiceover(text=tr("""La unión de dos subespacios <bookmark mark='u'/> es el conjunto de los vectores que están en alguno de los dos.""",
                                    """The union of two subspaces <bookmark mark='u'/> is the set of the vectors that are in at least one of them.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("u")
            self.play(FadeIn(UN), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veamos un ejemplo en el plano. Los múltiplos <bookmark mark='h'/> de este vector <bookmark mark='a'/> forman un subespacio: una recta que pasa por el origen. <bookmark mark='v'/> Y los múltiplos de este otro vector <bookmark mark='b'/> forman otro.""",
                                    """Let us look at an example in the plane. The multiples <bookmark mark='h'/> of this vector <bookmark mark='a'/> form a subspace: a line through the origin. <bookmark mark='v'/> And the multiples of this other vector <bookmark mark='b'/> form another one.""")) as tracker:
            self.play(FadeIn(ejes), FadeIn(l_r2d), run_time=0.8)
            self.wait_until_bookmark("h")
            self.play(GrowArrow(fx), FadeIn(l_x), run_time=0.6)
            self.wait_until_bookmark("a")
            self.add(r1, fx)      # la recta, por debajo del vector
            self.play(Create(r1), FadeIn(l_r1), run_time=0.9)
            self.wait_until_bookmark("v")
            self.play(GrowArrow(fy), FadeIn(l_y), run_time=0.6)
            self.wait_until_bookmark("b")
            self.add(r2, fx, fy)
            self.play(Create(r2), FadeIn(l_r2), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su unión es el conjunto de los vectores de las dos rectas. <bookmark mark='z'/> Contiene al vector nulo, <bookmark mark='o'/> y al opuesto de cada uno de sus vectores. <bookmark mark='m'/> Y un múltiplo de un vector de la unión sigue en la misma recta.""",
                                    """Their union is the set of the vectors of the two lines. <bookmark mark='z'/> It contains the zero vector, <bookmark mark='o'/> and the opposite of each of its vectors. <bookmark mark='m'/> And a multiple of a vector of the union stays on the same line.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(items[0]), FadeIn(o), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(FadeIn(items[1]), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(items[2]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Pero sumemos <bookmark mark='s'/> estos dos vectores, uno de cada recta. <bookmark mark='r'/> La suma no está en ninguna de las dos.""",
                                    """But let us add <bookmark mark='s'/> these two vectors, one from each line. <bookmark mark='r'/> Their sum is on neither of them.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(g) for g in FS.p[:3]], TransformFromCopy(fy, fy2), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(GrowArrow(fs), FadeIn(p_s), FadeIn(l_s), *[FadeIn(g) for g in FS.p[3:]], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La unión de estas dos rectas <bookmark mark='x'/> no es cerrada para la suma, <bookmark mark='n'/> así que no es un subespacio.""",
                                    """The union of these two lines <bookmark mark='x'/> is not closed under addition, <bookmark mark='n'/> so it is not a subspace.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(x_s), FadeIn(t_s), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, la unión de dos subespacios puede no ser un subespacio. Y este ejemplo enseña algo más: <bookmark mark='n'/> que un conjunto contenga al vector nulo y a los opuestos de sus vectores no basta para que sea un subespacio.""",
                                    """So the union of two subspaces may fail to be a subspace. And this example shows something else: <bookmark mark='n'/> for a set to be a subspace, it is not enough that it contains the zero vector and the opposites of its vectors.""")) as tracker:
            self.wait_until_bookmark("n")
            caja = marco(VGroup(items[0], items[1]), buff=0.12)
            self.play(Create(caja), run_time=0.7)
        self.wait(1.5)   # antes del resumen

class L06_V04_E04_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        e1, e2, lente = venn([-3.6, 0.5, 0], ancho=3.0, alto=2.6, sep=1.5)
        RI = VGroup(formula(EV1, CAP, EV2, font_size=46), Tex(tr("es un subespacio", "is a subspace"), font_size=36)).arrange(RIGHT, buff=0.25).move_to([-3.6, -1.7, 0])
        v_i = visto().next_to(RI, RIGHT, buff=0.25)
        cu = np.array([3.6, 0.5, 0]); U = 0.85
        r1 = Line(cu + 1.9*LEFT, cu + 1.9*RIGHT, color=COLOR_CONJ, stroke_width=6)
        r2 = Line(cu + 1.5*DOWN, cu + 1.5*UP, color=COLOR_CONJ2, stroke_width=6)
        fx, fy = flecha(cu, cu + U*RIGHT, COLOR_V1), flecha(cu, cu + U*UP, COLOR_V2)
        fs = flecha(cu, cu + U*(RIGHT + UP), WHITE)
        x_u = aspa(lado=0.26).move_to(cu + U*(RIGHT + UP) + 0.3*(RIGHT + UP))
        RU = VGroup(formula(EV1, CUP, EV2, font_size=46), Tex(tr("puede no ser un subespacio", "may fail to be a subspace"), font_size=36)).arrange(RIGHT, buff=0.25).move_to([3.6, -1.7, 0])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='i'/> La intersección de dos subespacios es un subespacio. <bookmark mark='u'/> Su unión, en cambio, puede no serlo: <bookmark mark='s'/> la suma de dos de sus vectores puede quedar fuera.""",
                                    """Let us sum up. <bookmark mark='i'/> The intersection of two subspaces is a subspace. <bookmark mark='u'/> Their union, by contrast, may fail to be one: <bookmark mark='s'/> the sum of two of its vectors may fall outside it.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(e1), FadeIn(e2), FadeIn(lente), FadeIn(RI), FadeIn(v_i), run_time=0.8)
            self.wait_until_bookmark("u")
            self.play(FadeIn(r1), FadeIn(r2), FadeIn(RU), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(GrowArrow(fx), GrowArrow(fy), run_time=0.5)
            self.play(GrowArrow(fs), FadeIn(x_u), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo definiremos las funciones lineales.""",
                                    """In the next video we will define linear functions.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
