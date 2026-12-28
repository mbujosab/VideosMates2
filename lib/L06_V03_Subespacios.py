from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Subespacios", "Subspaces")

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

class L06_V03_Subespacios(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        ejes = plano((-7, 7), (-3.5, 3.5), 0.8, [0, -0.55, 0])
        P = lambda x, y: ejes.c2p(x, y)
        recta = Line(P(-7, -3.5), P(7, 3.5), color=COLOR_CONJ2, stroke_width=6)
        r_r2 = con_fondo(formula(R2, font_size=48)).move_to([6.2, -0.3, 0])
        r_recta = con_fondo(texto_mat(tr("múltiplos de ", "multiples of "), (r"(2,\,1,)", COLOR_V1), font_size=34, color=COLOR_CONJ2)).move_to([1.7, 1.8, 0])
        fx, fy = flecha(P(0, 0), P(2, 1), COLOR_V1), flecha(P(0, 0), P(4, 2), COLOR_V2, ancho=9)
        fy2 = flecha(P(2, 1), P(6, 3), COLOR_V2)
        p_suma = Dot(P(6, 3), radius=0.1, color=WHITE)
        fm = flecha(P(0, 0), P(-4, -2), WHITE)
        FS = formula(lista_r2("2,1", COLOR_V1), "+", lista_r2("4,2", COLOR_V2), "=", lista_r2("6,3"), font_size=40)
        fs = con_fondo(FS).move_to([-3.7, 1.55, 0])
        FM = formula(en("-2"), lista_r2("2,1", COLOR_V1), "=", lista_r2("-4,-2"), font_size=40)
        fmf = con_fondo(FM).move_to([3.6, -1.75, 0])
        cerr = con_fondo(Tex(tr("la recta es cerrada para las dos operaciones", "the line is closed under both operations"), font_size=34)).move_to([2.9, -2.8, 0])
        
        with self.voiceover(text=tr("""En este vídeo definiremos los subespacios: los subconjuntos de un espacio vectorial que son, a su vez, espacios vectoriales.""",
                                    """In this video we will define subspaces: the subsets of a vector space that are themselves vector spaces.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo en el plano. Los múltiplos <bookmark mark='v'/> de este vector <bookmark mark='r'/> forman una recta que pasa por el origen.""",
                                    """Let us start with an example in the plane. The multiples <bookmark mark='v'/> of this vector <bookmark mark='r'/> form a line through the origin.""")) as tracker:
            self.play(FadeIn(ejes), FadeIn(r_r2), run_time=0.8)
            self.wait_until_bookmark("v")
            self.play(GrowArrow(fx), run_time=0.6)
            self.wait_until_bookmark("r")
            self.add(recta, fx)   # la recta, por debajo del vector
            self.play(Create(recta), FadeIn(r_recta), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos <bookmark mark='y'/> otro vector de la recta. <bookmark mark='s'/> Si sumamos los dos, <bookmark mark='p'/> el resultado también está en la recta.""",
                                    """Let us take <bookmark mark='y'/> another vector of the line. <bookmark mark='s'/> If we add the two, <bookmark mark='p'/> the result is also on the line.""")) as tracker:
            self.wait_until_bookmark("y")
            self.add(fy, fx)      # el verde, más ancho, por debajo del azul
            self.play(GrowArrow(fy), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs[0]), *[FadeIn(g) for g in FS.p[:3]], TransformFromCopy(fy, fy2), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(g) for g in FS.p[3:]], FadeIn(p_suma), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y si multiplicamos <bookmark mark='e'/> un vector de la recta por un número, <bookmark mark='m'/> el resultado sigue en la recta.""",
                                    """And if we multiply <bookmark mark='e'/> a vector of the line by a number, <bookmark mark='m'/> the result stays on the line.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(fmf[0]), *[FadeIn(g) for g in FM.p[:2]], run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(GrowArrow(fm), *[FadeIn(g) for g in FM.p[2:]], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con estas dos operaciones nunca salimos de la recta. <bookmark mark='k'/> Decimos que la recta es cerrada para la suma y para el producto por escalares.""",
                                    """With these two operations we never leave the line. <bookmark mark='k'/> We say that the line is closed under addition and under scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(cerr), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        esp = Ellipse(width=6.0, height=4.9, color=COLOR_CONJ, stroke_width=3).set_fill(COLOR_CONJ, opacity=0.10).move_to([-3.7, -0.3, 0])
        sub = Ellipse(width=4.2, height=2.8, color=COLOR_CONJ2, stroke_width=3).set_fill(COLOR_CONJ2, opacity=0.18).move_to([-3.6, -0.8, 0])
        l_esp, l_sub = formula(EVV, font_size=50).move_to([-5.5, 1.1, 0]), formula(EVW, font_size=44).move_to([-5.0, -0.4, 0])
        def punto(pos, f, color, lado=UP):
            d = Dot(pos, radius=0.08, color=color)
            return VGroup(d, f.next_to(d, lado, buff=0.12))
        p_x = punto([-4.5, -1.55, 0], formula(VX, font_size=36), COLOR_V1)
        p_y = punto([-3.0, -1.8, 0], formula(VY, font_size=36), COLOR_V2)
        p_s = punto([-3.5, -0.45, 0], formula(VX, "+", VY, font_size=36), WHITE)
        p_a = punto([-2.3, -0.95, 0], formula(EA, VX, font_size=36), WHITE)
        F0 = formula(EVW, SUB, EVV, font_size=50).move_to([3.4, 2.2, 0])
        r_nv = Tex(tr("no vacío", "nonempty"), font_size=36).set_color(GRAY_A).next_to(F0, DOWN, buff=0.3)
        cuant = VGroup(Tex(tr("para todo", "for all"), font_size=34).set_color(GRAY_A), formula(VX, ",", VY, EN, EVW, font_size=38),
                       Tex(tr("y todo", "and all"), font_size=34).set_color(GRAY_A), formula(EA, EN, RR, font_size=38)).arrange(RIGHT, buff=0.2).move_to([3.4, 0.45, 0])
        C1, C2 = formula(VX, "+", VY, EN, EVW, font_size=46), formula(EA, VX, EN, EVW, font_size=46)
        n1, n2 = [Tex(f"{k}.", font_size=40).set_color(GRAY_B) for k in (1, 2)]
        for num, C, y in ((n1, C1, -0.55), (n2, C2, -1.5)):
            num.move_to([2.0, y, 0]); C.next_to(num, RIGHT, buff=0.35)
        ej = rotulo(tr("la recta del ejemplo es un subespacio de ", "the line of the example is a subspace of "), r"\R[2]", "", font_size=34).move_to([3.2, -2.8, 0])
        
        with self.voiceover(text=tr("""Partimos de <bookmark mark='V'/> un espacio vectorial <bookmark mark='W'/> y de un subconjunto: un conjunto formado por algunos de sus vectores.""",
                                    """We start with <bookmark mark='V'/> a vector space <bookmark mark='W'/> and a subset: a set made up of some of its vectors.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("V")
            self.play(FadeIn(esp), FadeIn(l_esp), run_time=0.7)
            self.wait_until_bookmark("W")
            self.play(FadeIn(sub), FadeIn(l_sub), FadeIn(F0), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para que el subconjunto sea un subespacio <bookmark mark='n'/> no puede ser vacío: debe contener algún vector. Además, debe cumplir dos condiciones.""",
                                    """For the subset to be a subspace <bookmark mark='n'/> it cannot be empty: it must contain some vector. In addition, it must meet two conditions.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_nv), FadeIn(p_x), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera es ser cerrado para la suma: <bookmark mark='s'/> la suma de dos vectores del subconjunto <bookmark mark='e'/> debe estar en el subconjunto.""",
                                    """The first is to be closed under addition: <bookmark mark='s'/> the sum of two vectors of the subset <bookmark mark='e'/> must be in the subset.""")) as tracker:
            self.play(FadeIn(cuant), FadeIn(n1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(p_y), *[FadeIn(g) for g in C1.p[:3]], run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(g) for g in C1.p[3:]], FadeIn(p_s), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La segunda es ser cerrado para el producto por escalares: <bookmark mark='p'/> un número por un vector del subconjunto <bookmark mark='e'/> debe dar otro vector del subconjunto.""",
                                    """The second is to be closed under scalar multiplication: <bookmark mark='p'/> a number times a vector of the subset <bookmark mark='e'/> must give another vector of the subset.""")) as tracker:
            self.play(FadeIn(n2), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(g) for g in C2.p[:2]], run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(g) for g in C2.p[2:]], FadeIn(p_a), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las operaciones son las del espacio vectorial. <bookmark mark='r'/> La recta del ejemplo es, por tanto, un subespacio del plano.""",
                                    """The operations are those of the vector space. <bookmark mark='r'/> The line of the example is therefore a subspace of the plane.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(ej), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El vector nulo y los opuestos", "The zero vector and the opposites"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        CERO, MENOS1 = en("0"), en("(-1)")
        T0 = formula(V0, EN, EVW, font_size=52).move_to([-2.6, 2.2, 0])
        T1 = formula("-", VX, EN, EVW, font_size=52).move_to([2.6, 2.2, 0])
        XW = formula(VX, EN, EVW, font_size=46).move_to([-5.3, -0.4, 0])
        ZX = formula(CERO, VX, EN, EVW, font_size=46).move_to([-1.2, 0.6, 0])
        ZT = formula(CERO, VX, "=", V0, font_size=46).move_to([3.7, 0.6, 0])
        MX = formula(MENOS1, VX, EN, EVW, font_size=46).move_to([-1.2, -1.4, 0])
        MT = formula(MENOS1, VX, "=", "-", VX, font_size=46).move_to([3.7, -1.4, 0])
        fl1 = Arrow(XW.get_right(), ZX.get_left(), buff=0.25, color=GRAY_B, stroke_width=3, tip_length=0.2)
        fl2 = Arrow(XW.get_right(), MX.get_left(), buff=0.25, color=GRAY_B, stroke_width=3, tip_length=0.2)
        def bajo(f, es_, en_):
            return Tex(tr(es_, en_), font_size=28).set_color(GRAY_A).next_to(f, DOWN, buff=0.25)
        r_xw = bajo(XW, "no es vacío", "it is not empty")
        r_zx, r_mx = bajo(ZX, "cerrado para el producto", "closed under multiplication"), bajo(MX, "cerrado para el producto", "closed under multiplication")
        r_zt, r_mt = bajo(ZT, "vídeo anterior", "previous video"), bajo(MT, "vídeo anterior", "previous video")
        
        with self.voiceover(text=tr("""Todo subespacio contiene <bookmark mark='z'/> al vector nulo del espacio vectorial.""",
                                    """Every subspace contains <bookmark mark='z'/> the zero vector of the vector space.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("z")
            self.play(FadeIn(T0), run_time=0.7)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\vect{0}$ está en $\EV{W}$.", r"Prove that $\vect{0}$ is in $\EV{W}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el vector nulo está en cualquier subespacio.",
                                                 "Pause the video and try to prove that the zero vector is in every subspace."),
                               pista=tr(r"multiplique por cero un vector de $\EV{W}$.", r"multiply a vector of $\EV{W}$ by zero."),
                               pista_voz=tr("multiplique por cero un vector del subespacio.", "multiply a vector of the subspace by zero."))
        
        with self.voiceover(text=tr("""Como el subespacio no es vacío, <bookmark mark='x'/> contiene algún vector. Y como es cerrado para el producto por escalares, <bookmark mark='z'/> contiene también al producto de cero por ese vector.""",
                                    """Since the subspace is not empty, <bookmark mark='x'/> it contains some vector. And since it is closed under scalar multiplication, <bookmark mark='z'/> it also contains the product of zero by that vector.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(XW), FadeIn(r_xw), run_time=0.7)
            self.wait_until_bookmark("z")
            self.play(GrowArrow(fl1), FadeIn(ZX.p[0]), *[TransformFromCopy(XW.p[k], ZX.p[k+1]) for k in range(3)], FadeIn(r_zx), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el vídeo anterior demostramos que <bookmark mark='t'/> el número cero por cualquier vector da el vector nulo. <bookmark mark='f'/> Así pues, el vector nulo está en el subespacio.""",
                                    """In the previous video we proved that <bookmark mark='t'/> the number zero times any vector gives the zero vector. <bookmark mark='f'/> So the zero vector is in the subspace.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(ZT), FadeIn(r_zt), run_time=0.7)
            self.wait_until_bookmark("f")
            caja0, viajero = marco(T0), T0.p[0].copy()
            self.play(TransformFromCopy(ZT.p[3], viajero), Create(caja0), run_time=0.9)
            self.remove(viajero)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Del mismo modo, el subespacio contiene <bookmark mark='m'/> al producto de menos uno por ese vector, <bookmark mark='o'/> que es su opuesto.""",
                                    """In the same way, the subspace contains <bookmark mark='m'/> the product of minus one by that vector, <bookmark mark='o'/> which is its opposite.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(GrowArrow(fl2), FadeIn(MX.p[0]), *[TransformFromCopy(XW.p[k], MX.p[k+1]) for k in range(3)], FadeIn(r_mx), run_time=0.9)
            self.wait_until_bookmark("o")
            self.play(FadeIn(MT), FadeIn(r_mt), run_time=0.7)
            caja1 = marco(T1)
            self.play(FadeIn(T1), Create(caja1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un subespacio contiene, por tanto, <bookmark mark='a'/> al vector nulo <bookmark mark='b'/> y al opuesto de cada uno de sus vectores.""",
                                    """A subspace therefore contains <bookmark mark='a'/> the zero vector <bookmark mark='b'/> and the opposite of each of its vectors.""")) as tracker:
            self.wait_until_bookmark("a")
            antes = destaca(self, [T0], factor=1.2)
            self.wait_until_bookmark("b")
            suelta(self, [T0], antes)
            antes = destaca(self, [T1], factor=1.2)
        self.wait(0.5)
        suelta(self, [T1], antes)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un subespacio es un espacio vectorial", "A subspace is a vector space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPS = VGroup(formula(VX, "+", VY, EN, EVW, font_size=46), formula(EA, VX, EN, EVW, font_size=46)).arrange(RIGHT, buff=1.8).move_to([0, 2.3, 0])
        PR = ocho(VX, VY, VZ, V0, EA, EB, font_size=34)
        LS, LP = lista(PR[:4], -5.6, 1.3, 0.62), lista(PR[4:], 1.0, 1.3, 0.62, desde=5)
        seis, dos = [LS[0], LS[1], *LP], [LS[2], LS[3]]
        N3 = formula(V0, EN, EVW, font_size=38).move_to([-1.3, LS[2].get_y(), 0])
        N4 = formula("-", VX, EN, EVW, font_size=38).move_to([-1.3, LS[3].get_y(), 0])
        her = rotulo(tr("seis se cumplen para todos los vectores de ", "six hold for all the vectors of "), r"\EV{V}", "").move_to([0, -1.55, 0])
        fin = texto_mat((r"\EV{W}", COLOR_CONJ2), tr(", con las operaciones de ", ", with the operations of "), (r"\EV{V}", COLOR_CONJ),
                        tr(", es un espacio vectorial", ", is a vector space"), font_size=38, color=WHITE).move_to([0, -2.7, 0])
        
        with self.voiceover(text=tr("""Un subespacio, con las operaciones del espacio que lo contiene, es también un espacio vectorial. Veamos que cumple la definición.""",
                                    """A subspace, with the operations of the space that contains it, is also a vector space. Let us see that it meets the definition.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las dos operaciones <bookmark mark='o'/> dan vectores del subespacio, porque es cerrado.""",
                                    """The two operations <bookmark mark='o'/> give vectors of the subspace, because it is closed.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(OPS), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Seis de las ocho propiedades <bookmark mark='s'/> se cumplen para todos los vectores del espacio. Por tanto, también para los del subespacio.""",
                                    """Six of the eight properties <bookmark mark='s'/> hold for all the vectors of the space. Therefore they also hold for those of the subspace.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(x) for x in seis], FadeIn(her), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las otras dos <bookmark mark='d'/> piden un vector nulo, y un opuesto para cada vector. Y acabamos de demostrar <bookmark mark='w'/> que están en el subespacio.""",
                                    """The other two <bookmark mark='d'/> ask for a zero vector, and for an opposite of each vector. And we have just proved <bookmark mark='w'/> that they are in the subspace.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(*[FadeIn(x) for x in dos], run_time=0.8)
            self.wait_until_bookmark("w")
            self.play(FadeIn(N3), FadeIn(N4), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='f'/> un subespacio es un espacio vectorial contenido en otro, con sus mismas operaciones.""",
                                    """So <bookmark mark='f'/> a subspace is a vector space contained in another one, with the same operations.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Conjuntos que no son subespacios", "Sets that are not subspaces"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        U = 0.72
        e1, e2 = plano((-2, 3), (-2, 3), U, [-4.4, -0.35, 0]), plano((-2, 3), (-2, 3), U, [3.4, -0.35, 0])
        recta = Line(e1.c2p(-2, 3), e1.c2p(3, -2), color=COLOR_CONJ2, stroke_width=6)
        o1 = Dot(e1.c2p(0, 0), radius=0.1, color=WHITE)
        l_o1 = con_fondo(formula(vn("0"), font_size=40), buff=0.06).next_to(o1, DL, buff=0.08)
        x1, x2 = aspa().move_to([-6.3, -2.95, 0]), aspa().move_to([0.7, -2.95, 0])
        t1 = texto_mat((r"\Vect{0}", WHITE), tr(" no está en la recta", " is not on the line")).next_to(x1, RIGHT, buff=0.25)
        cuad = Polygon(e2.c2p(0, 0), e2.c2p(3, 0), e2.c2p(3, 3), e2.c2p(0, 3), stroke_width=0).set_fill(COLOR_CONJ2, opacity=0.35)
        o2 = Dot(e2.c2p(0, 0), radius=0.1, color=WHITE)
        fu, fo = flecha(e2.c2p(0, 0), e2.c2p(1, 1), COLOR_V1), flecha(e2.c2p(0, 0), e2.c2p(-1, -1), WHITE)
        l_u = con_fondo(formula(lista_r2("1,1", COLOR_V1), font_size=34), buff=0.06).next_to(e2.c2p(1, 1), RIGHT, buff=0.15)
        l_o = con_fondo(formula(lista_r2("-1,-1"), font_size=34), buff=0.06).next_to(e2.c2p(-1, -1), DOWN, buff=0.12)
        t2 = texto_mat((r"(1,\,1,)", COLOR_V1), tr(" está; su opuesto, no", " is in it; its opposite is not")).next_to(x2, RIGHT, buff=0.25)
        si = VGroup(Tex(tr("En todo espacio vectorial, son subespacios", "In every vector space, the subspaces include"), font_size=34).set_color(GRAY_A),
                    formula((r"\{", 1), V0, (r"\}", 1), font_size=44), Tex(tr("y", "and"), font_size=34).set_color(GRAY_A), formula(EVV, font_size=44))
        si.arrange(RIGHT, buff=0.3).move_to([0, -3.5, 0])
        VGroup(x1, t1, x2, t2).shift(0.12*UP)
        
        with self.voiceover(text=tr("""Veamos dos subconjuntos del plano que no son subespacios. <bookmark mark='r'/> Esta recta no pasa por el origen. <bookmark mark='z'/> El vector nulo no está en ella, así que no es un subespacio.""",
                                    """Let us look at two subsets of the plane that are not subspaces. <bookmark mark='r'/> This line does not pass through the origin. <bookmark mark='z'/> The zero vector is not on it, so it is not a subspace.""")) as tracker:
            self.play(Write(cabecera), FadeIn(e1), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(Create(recta), run_time=0.8)
            self.wait_until_bookmark("z")
            self.play(FadeIn(o1), FadeIn(l_o1), run_time=0.5)
            self.play(FadeIn(x1), FadeIn(t1), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Este otro conjunto <bookmark mark='q'/> lo forman los vectores cuyas componentes no son negativas. <bookmark mark='c'/> Contiene al vector nulo. Pero contiene <bookmark mark='u'/> a este vector <bookmark mark='o'/> y no a su opuesto, así que tampoco es un subespacio.""",
                                    """This other set <bookmark mark='q'/> is made up of the vectors whose components are not negative. <bookmark mark='c'/> It contains the zero vector. But it contains <bookmark mark='u'/> this vector <bookmark mark='o'/> and not its opposite, so it is not a subspace either.""")) as tracker:
            self.play(FadeIn(e2), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(cuad), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(o2), run_time=0.4)
            self.wait_until_bookmark("u")
            self.play(GrowArrow(fu), FadeIn(l_u), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(GrowArrow(fo), FadeIn(l_o), run_time=0.6)
            self.play(FadeIn(x2), FadeIn(t2), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si falta el vector nulo, o el opuesto de algún vector, el conjunto no es un subespacio. Pero que estén no basta: hay que demostrar que el conjunto es cerrado para las dos operaciones.""",
                                    """If the zero vector is missing, or the opposite of some vector, the set is not a subspace. But their presence is not enough: we must prove that the set is closed under both operations.""")) as tracker:
            pass
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cambio, en cualquier espacio vectorial, <bookmark mark='c'/> el conjunto que solo contiene al vector nulo es un subespacio. <bookmark mark='t'/> Y el espacio vectorial entero también lo es.""",
                                    """By contrast, in any vector space, <bookmark mark='c'/> the set that contains only the zero vector is a subspace. <bookmark mark='t'/> And so is the whole vector space.""")) as tracker:
            self.play(FadeIn(si[0]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(si[1]), run_time=0.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(si[2]), FadeIn(si[3]), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Cerrado para las combinaciones lineales", "Closed under linear combinations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        UNO, CERO = en("1"), en("0")
        D1 = formula(VX, "+", VY, EN, EVW, font_size=42).move_to([-4.3, 2.4, 0])
        D2 = formula(EA, VX, EN, EVW, font_size=42).move_to([-4.3, 1.6, 0])
        SI = formula(SII, font_size=54).move_to([-1.5, 2.0, 0])
        CL = formula(EA, VX, "+", EB, VY, EN, EVW, font_size=52).move_to([2.4, 2.0, 0])     # piezas: a, x, +, b, y, en, W
        R1 = formula(UNO, VX, "+", UNO, VY, "=", VX, "+", VY, EN, EVW, font_size=44)
        R2_ = formula(EA, VX, "+", CERO, VY, "=", EA, VX, "+", V0, "=", EA, VX, EN, EVW, font_size=44)
        R1.move_to([0.6, 0.35, 0], aligned_edge=LEFT).shift(4.0*LEFT); R2_.move_to([0.6, -0.75, 0], aligned_edge=LEFT).shift(4.0*LEFT)
        s1 = VGroup(Tex(tr("con", "with"), font_size=32).set_color(GRAY_A), formula(EA, "=", EB, "=1", font_size=36)).arrange(RIGHT, buff=0.18).next_to(R1, LEFT, buff=0.5)
        s2 = VGroup(Tex(tr("con", "with"), font_size=32).set_color(GRAY_A), formula(EB, "=0", font_size=36)).arrange(RIGHT, buff=0.18).next_to(R2_, LEFT, buff=0.5)
        NV = formula(ess("a", "1"), vgs("x", "1", COLOR_V1), "+", PUNTOS, "+", ess("a", "n"), vgs("x", "n", COLOR_V1), EN, EVW, font_size=48).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""Las dos condiciones de la definición <bookmark mark='c'/> se pueden reunir en una. Un subconjunto no vacío es un subespacio si, y solo si, es cerrado para las combinaciones lineales de dos vectores.""",
                                    """The two conditions of the definition <bookmark mark='c'/> can be merged into one. A nonempty subset is a subspace if, and only if, it is closed under linear combinations of two vectors.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D1), FadeIn(D2), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(SI), FadeIn(CL), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si es un subespacio, <bookmark mark='m'/> los dos múltiplos están en él, porque es cerrado para el producto por escalares. <bookmark mark='s'/> Y su suma también, porque es cerrado para la suma.""",
                                    """If it is a subspace, <bookmark mark='m'/> the two multiples are in it, because it is closed under scalar multiplication. <bookmark mark='s'/> And so is their sum, because it is closed under addition.""")) as tracker:
            self.wait_until_bookmark("m")
            mult = [CL.p[0], CL.p[1], CL.p[3], CL.p[4], D2]; antes = destaca(self, mult, factor=1.2)
            self.wait_until_bookmark("s")
            suelta(self, mult, antes)
            sum_ = [CL.p[2], D1]; antes = destaca(self, sum_, factor=1.25)
        self.wait(0.4)
        suelta(self, sum_, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y al revés, supongamos que es cerrado para las combinaciones lineales. <bookmark mark='u'/> Con los dos coeficientes iguales a uno, <bookmark mark='v'/> la combinación lineal es la suma de los dos vectores. <bookmark mark='z'/> Y con el segundo coeficiente igual a cero, <bookmark mark='w'/> es un múltiplo del primer vector.""",
                                    """Conversely, suppose it is closed under linear combinations. <bookmark mark='u'/> With both coefficients equal to one, <bookmark mark='v'/> the linear combination is the sum of the two vectors. <bookmark mark='z'/> And with the second coefficient equal to zero, <bookmark mark='w'/> it is a multiple of the first vector.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(s1), *[TransformFromCopy(CL.p[k], R1.p[k]) for k in range(5)], run_time=0.9)
            self.wait_until_bookmark("v")
            self.play(*[FadeIn(g) for g in R1.p[5:]], run_time=0.7)
            self.wait_until_bookmark("z")
            self.play(FadeIn(s2), *[TransformFromCopy(CL.p[k], R2_.p[k]) for k in range(5)], run_time=0.9)
            self.wait_until_bookmark("w")
            self.play(*[FadeIn(g) for g in R2_.p[5:10]], run_time=0.6)
            self.play(*[FadeIn(g) for g in R2_.p[10:]], run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que el subconjunto <bookmark mark='s'/> es cerrado para la suma <bookmark mark='p'/> y para el producto por escalares.""",
                                    """So the subset <bookmark mark='s'/> is closed under addition <bookmark mark='p'/> and under scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("s")
            antes = destaca(self, [D1], factor=1.25)
            self.wait_until_bookmark("p")
            suelta(self, [D1], antes)
            antes = destaca(self, [D2], factor=1.25)
        self.wait(0.4)
        suelta(self, [D2], antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En un subespacio están, además, <bookmark mark='n'/> todas las combinaciones lineales de sus vectores, con cualquier número de sumandos: basta sumar los múltiplos de uno en uno.""",
                                    """A subspace contains, moreover, <bookmark mark='n'/> all the linear combinations of its vectors, with any number of terms: it is enough to add the multiples one at a time.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(NV), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Las combinaciones lineales forman un subespacio", "Linear combinations form a subspace"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        W1, W2 = vgs("v", "1", COLOR_V1), vgs("v", "2", COLOR_V2)
        V1_, VN_ = vgs("v", "1", COLOR_V1), vgs("v", "n", COLOR_V2)
        A1, AN, B1, BN, CC = ess("a", "1"), ess("a", "n"), ess("b", "1"), ess("b", "n"), es("c")
        # el ejemplo: piezas ( 2 v1 + 3 v2 ) + ( 4 v1 + 5 v2 ) = 6 v1 + 8 v2   y   10 ( 2 v1 + 3 v2 ) = 20 v1 + 30 v2
        EJ1 = formula("(", en("2"), W1, "+", en("3"), W2, ")", "+", "(", en("4"), W1, "+", en("5"), W2, ")", "=", en("6"), W1, "+", en("8"), W2, font_size=44).move_to([0, 1.3, 0])
        EJ2 = formula(en("10"), "(", en("2"), W1, "+", en("3"), W2, ")", "=", en("20"), W1, "+", en("30"), W2, font_size=44).move_to([0, -0.2, 0])
        ST = texto_mat(tr("el conjunto de las combinaciones lineales de ", "the set of linear combinations of "), (r"\vect[1]{v},\ldots,\vect[n]{v}", None),
                       tr(" es un subespacio", " is a subspace"), font_size=36, color=WHITE).move_to([0, 2.45, 0])
        ST[1][0:4].set_color(COLOR_V1); ST[1][9:13].set_color(COLOR_V2)
        tareas = VGroup(*[Tex(t, font_size=30) for t in (tr("no es vacío", "it is not empty"), tr("cerrado para la suma", "closed under addition"),
                                                         tr("cerrado para el producto por escalares", "closed under scalar multiplication"))])
        tareas.arrange(RIGHT, buff=1.1).move_to([0, 1.7, 0]).set_color(GRAY_B).set_opacity(0.45)
        vistos = [visto().next_to(t, RIGHT, buff=0.15) for t in tareas]
        def hecho(k):
            self.play(tareas[k].animate.set_opacity(1).set_color(WHITE), FadeIn(vistos[k]), run_time=0.5)
        Z = formula(en("0"), V1_, "+", PUNTOS, "+", en("0"), VN_, font_size=46).move_to([0, 0.3, 0])
        X0, Y0, DY, FSZ = -6.4, 0.75, 0.95, 36
        def linea(f, k, sangria=0.7):
            return f.move_to([X0 + (sangria if k else 0), Y0 - k*DY, 0], aligned_edge=LEFT)
        def regla(f, es_, en_):
            return Tex(tr(es_, en_), font_size=28).set_color(GRAY_A).next_to(f, RIGHT, buff=0.45)
        # cadena de la suma. Piezas de S0: ( a1 v1 + ... + an vn ) + ( b1 v1 + ... + bn vn )
        S0 = linea(formula(BA, A1, V1_, "+", PUNTOS, "+", AN, VN_, BC, "+", BA, B1, V1_, "+", PUNTOS, "+", BN, VN_, BC, font_size=FSZ), 0)
        # S1: = ( a1 v1 + b1 v1 ) + ... + ( an vn + bn vn )
        S1 = linea(formula("=", BA, A1, V1_, "+", B1, V1_, BC, "+", PUNTOS, "+", BA, AN, VN_, "+", BN, VN_, BC, font_size=FSZ), 1)
        # S2: = ( a1 + b1 ) v1 + ... + ( an + bn ) vn
        S2 = linea(formula("=", "(", A1, "+", B1, ")", V1_, "+", PUNTOS, "+", "(", AN, "+", BN, ")", VN_, font_size=FSZ), 2)
        rs1, rs2 = regla(S1, "conmutativa y asociativa", "commutative and associative"), regla(S2, "distributiva (suma de escalares)", "distributive (scalar addition)")
        # cadena del producto. Piezas de M0: c ( a1 v1 + ... + an vn )
        M0 = linea(formula(CC, BA, A1, V1_, "+", PUNTOS, "+", AN, VN_, BC, font_size=FSZ + 4), 0)
        # M1: = c ( a1 v1 ) + ... + c ( an vn )
        M1 = linea(formula("=", CC, BA, A1, V1_, BC, "+", PUNTOS, "+", CC, BA, AN, VN_, BC, font_size=FSZ + 4), 1)
        # M2: = ( c a1 ) v1 + ... + ( c an ) vn
        M2 = linea(formula("=", "(", CC, A1, ")", V1_, "+", PUNTOS, "+", "(", CC, AN, ")", VN_, font_size=FSZ + 4), 2)
        rm1, rm2 = regla(M1, "distributiva (suma de vectores)", "distributive (vector addition)"), regla(M2, "asociativa", "associative")
        
        with self.voiceover(text=tr("""Sumemos <bookmark mark='s'/> dos combinaciones lineales de dos vectores. <bookmark mark='r'/> El resultado es otra combinación lineal de los mismos vectores: sus coeficientes son las sumas de los coeficientes.""",
                                    """Let us add <bookmark mark='s'/> two linear combinations of two vectors. <bookmark mark='r'/> The result is another linear combination of the same vectors: its coefficients are the sums of the coefficients.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(g) for g in EJ1.p[:15]], run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in EJ1.p[15:]], run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si multiplicamos <bookmark mark='m'/> una combinación lineal por un número, <bookmark mark='r'/> obtenemos otra: cada coeficiente queda multiplicado por ese número.""",
                                    """And if we multiply <bookmark mark='m'/> a linear combination by a number, <bookmark mark='r'/> we get another one: each coefficient is multiplied by that number.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(*[FadeIn(g) for g in EJ2.p[:8]], run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in EJ2.p[8:]], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ocurre lo mismo con cualquier lista de vectores de un espacio vectorial: <bookmark mark='c'/> el conjunto de todas sus combinaciones lineales es un subespacio. Vamos a demostrarlo.""",
                                    """The same happens with any list of vectors of a vector space: <bookmark mark='c'/> the set of all their linear combinations is a subspace. Let us prove it.""")) as tracker:
            self.play(FadeOut(EJ1), FadeOut(EJ2), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(ST), run_time=0.7)
            self.play(FadeIn(tareas), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El conjunto no es vacío, porque contiene <bookmark mark='z'/> a la combinación lineal con todos los coeficientes nulos.""",
                                    """The set is not empty, because it contains <bookmark mark='z'/> the linear combination with all the coefficients equal to zero.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(Z), run_time=0.7)
        hecho(0)
        self.wait(0.6)
        self.play(FadeOut(Z), run_time=0.5)
        
        with self.voiceover(text=tr("""Sumemos ahora <bookmark mark='a'/> dos combinaciones lineales de los vectores. Por las propiedades conmutativa y asociativa de la suma <bookmark mark='b'/> podemos reordenar los sumandos y juntar los múltiplos de cada vector.""",
                                    """Now let us add <bookmark mark='a'/> two linear combinations of the vectors. By the commutative and associative properties of addition <bookmark mark='b'/> we can reorder the terms and group the multiples of each vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(S0), run_time=0.8)
            self.play(FadeIn(rs1), run_time=0.5)
            self.wait_until_bookmark("b")
            nace_p(self, S0, S1, [(1, 2), (2, 3), (11, 5), (12, 6), (4, 9), (14, 9), (6, 12), (7, 13), (16, 15), (17, 16)], run_time=1.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la propiedad distributiva respecto a la suma de escalares <bookmark mark='c'/> podemos sacar cada vector como factor común. <bookmark mark='r'/> El resultado es otra combinación lineal de los mismos vectores.""",
                                    """And by the distributive property over scalar addition <bookmark mark='c'/> we can factor out each vector. <bookmark mark='r'/> The result is another linear combination of the same vectors.""")) as tracker:
            self.play(FadeIn(rs2), run_time=0.5)
            self.wait_until_bookmark("c")
            nace_p(self, S1, S2, [(2, 2), (4, 3), (5, 4), (3, 6), (6, 6), (8, 7), (9, 8), (10, 9), (12, 11), (14, 12), (15, 13), (13, 15), (16, 15)], run_time=1.6)
            self.wait_until_bookmark("r")
            coef = [VGroup(*S2.p[1:6]), VGroup(*S2.p[10:15])]; antes = destaca(self, coef, factor=1.12)
        self.wait(0.5)
        suelta(self, coef, antes)
        hecho(1)
        self.wait(0.8)
        self.play(*[FadeOut(x) for x in (S0, S1, S2, rs1, rs2)], run_time=0.6)
        
        self.pausa_para_pensar(invitacion=tr("Demuestre que también es cerrado para el producto por escalares.", "Prove that it is also closed under scalar multiplication."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el conjunto también es cerrado para el producto por escalares.",
                                                 "Pause the video and try to prove that the set is also closed under scalar multiplication."))
        
        with self.voiceover(text=tr("""Multipliquemos <bookmark mark='a'/> una combinación lineal por un número. Por la propiedad distributiva respecto a la suma de vectores <bookmark mark='b'/> el número multiplica a cada sumando.""",
                                    """Let us multiply <bookmark mark='a'/> a linear combination by a number. By the distributive property over vector addition <bookmark mark='b'/> the number multiplies each term.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(M0), run_time=0.8)
            self.play(FadeIn(rm1), run_time=0.5)
            self.wait_until_bookmark("b")
            nace_p(self, M0, M1, [(0, 1), (0, 9), (2, 3), (3, 4), (4, 6), (5, 7), (6, 8), (7, 11), (8, 12)], run_time=1.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la propiedad asociativa <bookmark mark='c'/> podemos desplazar los paréntesis. <bookmark mark='r'/> De nuevo obtenemos una combinación lineal de los mismos vectores.""",
                                    """And by the associative property <bookmark mark='c'/> we can move the parentheses. <bookmark mark='r'/> Again we get a linear combination of the same vectors.""")) as tracker:
            self.play(FadeIn(rm2), run_time=0.5)
            self.wait_until_bookmark("c")
            nace_p(self, M1, M2, [(1, 2), (3, 3), (4, 5), (6, 6), (7, 7), (8, 8), (9, 10), (11, 11), (12, 13)], run_time=1.5)
            self.wait_until_bookmark("r")
            coef = [VGroup(*M2.p[1:5]), VGroup(*M2.p[9:13])]; antes = destaca(self, coef, factor=1.12)
        self.wait(0.5)
        suelta(self, coef, antes)
        hecho(2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='f'/> las combinaciones lineales de una lista de vectores forman un subespacio.""",
                                    """So <bookmark mark='f'/> the linear combinations of a list of vectors form a subspace.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(Create(marco(ST, buff=0.15)), run_time=0.7)
        self.wait(1.5)   # antes del resumen

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F0 = formula(EVW, SUB, EVV, font_size=46).move_to([-5.4, 2.25, 0])
        r_nv = Tex(tr("no vacío", "nonempty"), font_size=32).set_color(GRAY_A).next_to(F0, DOWN, buff=0.3)
        D1 = formula(VX, "+", VY, EN, EVW, font_size=42).move_to([-2.1, 2.4, 0])
        D2 = formula(EA, VX, EN, EVW, font_size=42).move_to([-2.1, 1.65, 0])
        SI = formula(SII, font_size=50).move_to([0.45, 2.0, 0])
        CL = formula(EA, VX, "+", EB, VY, EN, EVW, font_size=46).move_to([3.7, 2.0, 0])
        T0 = formula(V0, EN, EVW, font_size=46).move_to([-3.6, 0.45, 0])
        ev = texto_mat((r"\EV{W}", COLOR_CONJ2), tr(" es un espacio vectorial", " is a vector space"), font_size=38, color=WHITE).move_to([2.4, 0.45, 0])
        # la recta: los múltiplos de un vector
        c1 = np.array([-3.6, -1.6, 0]); d1 = np.array([np.cos(0.45), np.sin(0.45), 0])
        recta = Line(c1 - 2.2*d1, c1 + 2.2*d1, color=COLOR_CONJ2, stroke_width=6)
        dib1 = VGroup(recta, flecha(c1, c1 + 1.1*d1, COLOR_V1), Dot(c1, radius=0.07, color=WHITE))
        t1 = Tex(tr("los múltiplos de un vector", "the multiples of one vector"), font_size=30).set_color(GRAY_A).move_to([-3.6, -3.2, 0])
        # el plano: las combinaciones lineales de dos vectores (un paralelogramo)
        c2 = np.array([3.4, -1.7, 0]); u, v = np.array([2.1, 0.25, 0]), np.array([0.8, 0.85, 0])
        para = Polygon(c2 - u - v, c2 + u - v, c2 + u + v, c2 - u + v, color=COLOR_CONJ2, stroke_width=3).set_fill(COLOR_CONJ2, opacity=0.25)
        dib2 = VGroup(para, flecha(c2, c2 + 0.6*u, COLOR_V1), flecha(c2, c2 + 0.75*v, COLOR_V2), Dot(c2, radius=0.07, color=WHITE))
        t2 = Tex(tr("las combinaciones lineales de dos vectores", "the linear combinations of two vectors"), font_size=30).set_color(GRAY_A).move_to([3.4, -3.2, 0])
        
        with self.voiceover(text=tr("""Resumamos. Un subespacio es <bookmark mark='d'/> un subconjunto no vacío de un espacio vectorial, <bookmark mark='o'/> cerrado para la suma y para el producto por escalares; <bookmark mark='c'/> es decir, cerrado para las combinaciones lineales.""",
                                    """Let us sum up. A subspace is <bookmark mark='d'/> a nonempty subset of a vector space, <bookmark mark='o'/> closed under addition and under scalar multiplication; <bookmark mark='c'/> that is, closed under linear combinations.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(FadeIn(F0), FadeIn(r_nv), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(FadeIn(D1), FadeIn(D2), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(SI), FadeIn(CL), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Todo subespacio <bookmark mark='z'/> contiene al vector nulo, <bookmark mark='e'/> y es, a su vez, un espacio vectorial.""",
                                    """Every subspace <bookmark mark='z'/> contains the zero vector, <bookmark mark='e'/> and is itself a vector space.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(T0), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ev), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y las combinaciones lineales de una lista de vectores forman un subespacio. <bookmark mark='r'/> Los múltiplos de un vector del plano forman una recta que pasa por el origen. <bookmark mark='p'/> Y las combinaciones lineales de dos vectores pueden formar un plano que pasa por el origen.""",
                                    """And the linear combinations of a list of vectors form a subspace. <bookmark mark='r'/> The multiples of a vector of the plane form a line through the origin. <bookmark mark='p'/> And the linear combinations of two vectors can form a plane through the origin.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(dib1), FadeIn(t1), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(dib2), FadeIn(t2), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que la intersección de dos subespacios también es un subespacio.""",
                                    """In the next video we will see that the intersection of two subspaces is also a subspace.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L06_V03_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L06_V03_E01_Recta(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        ejes = plano((-7, 7), (-3.5, 3.5), 0.8, [0, -0.55, 0])
        P = lambda x, y: ejes.c2p(x, y)
        recta = Line(P(-7, -3.5), P(7, 3.5), color=COLOR_CONJ2, stroke_width=6)
        r_r2 = con_fondo(formula(R2, font_size=48)).move_to([6.2, -0.3, 0])
        r_recta = con_fondo(texto_mat(tr("múltiplos de ", "multiples of "), (r"(2,\,1,)", COLOR_V1), font_size=34, color=COLOR_CONJ2)).move_to([1.7, 1.8, 0])
        fx, fy = flecha(P(0, 0), P(2, 1), COLOR_V1), flecha(P(0, 0), P(4, 2), COLOR_V2, ancho=9)
        fy2 = flecha(P(2, 1), P(6, 3), COLOR_V2)
        p_suma = Dot(P(6, 3), radius=0.1, color=WHITE)
        fm = flecha(P(0, 0), P(-4, -2), WHITE)
        FS = formula(lista_r2("2,1", COLOR_V1), "+", lista_r2("4,2", COLOR_V2), "=", lista_r2("6,3"), font_size=40)
        fs = con_fondo(FS).move_to([-3.7, 1.55, 0])
        FM = formula(en("-2"), lista_r2("2,1", COLOR_V1), "=", lista_r2("-4,-2"), font_size=40)
        fmf = con_fondo(FM).move_to([3.6, -1.75, 0])
        cerr = con_fondo(Tex(tr("la recta es cerrada para las dos operaciones", "the line is closed under both operations"), font_size=34)).move_to([2.9, -2.8, 0])
        
        with self.voiceover(text=tr("""En este vídeo definiremos los subespacios: los subconjuntos de un espacio vectorial que son, a su vez, espacios vectoriales.""",
                                    """In this video we will define subspaces: the subsets of a vector space that are themselves vector spaces.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo en el plano. Los múltiplos <bookmark mark='v'/> de este vector <bookmark mark='r'/> forman una recta que pasa por el origen.""",
                                    """Let us start with an example in the plane. The multiples <bookmark mark='v'/> of this vector <bookmark mark='r'/> form a line through the origin.""")) as tracker:
            self.play(FadeIn(ejes), FadeIn(r_r2), run_time=0.8)
            self.wait_until_bookmark("v")
            self.play(GrowArrow(fx), run_time=0.6)
            self.wait_until_bookmark("r")
            self.add(recta, fx)   # la recta, por debajo del vector
            self.play(Create(recta), FadeIn(r_recta), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos <bookmark mark='y'/> otro vector de la recta. <bookmark mark='s'/> Si sumamos los dos, <bookmark mark='p'/> el resultado también está en la recta.""",
                                    """Let us take <bookmark mark='y'/> another vector of the line. <bookmark mark='s'/> If we add the two, <bookmark mark='p'/> the result is also on the line.""")) as tracker:
            self.wait_until_bookmark("y")
            self.add(fy, fx)      # el verde, más ancho, por debajo del azul
            self.play(GrowArrow(fy), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(fs[0]), *[FadeIn(g) for g in FS.p[:3]], TransformFromCopy(fy, fy2), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(g) for g in FS.p[3:]], FadeIn(p_suma), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y si multiplicamos <bookmark mark='e'/> un vector de la recta por un número, <bookmark mark='m'/> el resultado sigue en la recta.""",
                                    """And if we multiply <bookmark mark='e'/> a vector of the line by a number, <bookmark mark='m'/> the result stays on the line.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(fmf[0]), *[FadeIn(g) for g in FM.p[:2]], run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(GrowArrow(fm), *[FadeIn(g) for g in FM.p[2:]], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con estas dos operaciones nunca salimos de la recta. <bookmark mark='k'/> Decimos que la recta es cerrada para la suma y para el producto por escalares.""",
                                    """With these two operations we never leave the line. <bookmark mark='k'/> We say that the line is closed under addition and under scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(cerr), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V03_E02_Definicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        esp = Ellipse(width=6.0, height=4.9, color=COLOR_CONJ, stroke_width=3).set_fill(COLOR_CONJ, opacity=0.10).move_to([-3.7, -0.3, 0])
        sub = Ellipse(width=4.2, height=2.8, color=COLOR_CONJ2, stroke_width=3).set_fill(COLOR_CONJ2, opacity=0.18).move_to([-3.6, -0.8, 0])
        l_esp, l_sub = formula(EVV, font_size=50).move_to([-5.5, 1.1, 0]), formula(EVW, font_size=44).move_to([-5.0, -0.4, 0])
        def punto(pos, f, color, lado=UP):
            d = Dot(pos, radius=0.08, color=color)
            return VGroup(d, f.next_to(d, lado, buff=0.12))
        p_x = punto([-4.5, -1.55, 0], formula(VX, font_size=36), COLOR_V1)
        p_y = punto([-3.0, -1.8, 0], formula(VY, font_size=36), COLOR_V2)
        p_s = punto([-3.5, -0.45, 0], formula(VX, "+", VY, font_size=36), WHITE)
        p_a = punto([-2.3, -0.95, 0], formula(EA, VX, font_size=36), WHITE)
        F0 = formula(EVW, SUB, EVV, font_size=50).move_to([3.4, 2.2, 0])
        r_nv = Tex(tr("no vacío", "nonempty"), font_size=36).set_color(GRAY_A).next_to(F0, DOWN, buff=0.3)
        cuant = VGroup(Tex(tr("para todo", "for all"), font_size=34).set_color(GRAY_A), formula(VX, ",", VY, EN, EVW, font_size=38),
                       Tex(tr("y todo", "and all"), font_size=34).set_color(GRAY_A), formula(EA, EN, RR, font_size=38)).arrange(RIGHT, buff=0.2).move_to([3.4, 0.45, 0])
        C1, C2 = formula(VX, "+", VY, EN, EVW, font_size=46), formula(EA, VX, EN, EVW, font_size=46)
        n1, n2 = [Tex(f"{k}.", font_size=40).set_color(GRAY_B) for k in (1, 2)]
        for num, C, y in ((n1, C1, -0.55), (n2, C2, -1.5)):
            num.move_to([2.0, y, 0]); C.next_to(num, RIGHT, buff=0.35)
        ej = rotulo(tr("la recta del ejemplo es un subespacio de ", "the line of the example is a subspace of "), r"\R[2]", "", font_size=34).move_to([3.2, -2.8, 0])
        
        with self.voiceover(text=tr("""Partimos de <bookmark mark='V'/> un espacio vectorial <bookmark mark='W'/> y de un subconjunto: un conjunto formado por algunos de sus vectores.""",
                                    """We start with <bookmark mark='V'/> a vector space <bookmark mark='W'/> and a subset: a set made up of some of its vectors.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("V")
            self.play(FadeIn(esp), FadeIn(l_esp), run_time=0.7)
            self.wait_until_bookmark("W")
            self.play(FadeIn(sub), FadeIn(l_sub), FadeIn(F0), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para que el subconjunto sea un subespacio <bookmark mark='n'/> no puede ser vacío: debe contener algún vector. Además, debe cumplir dos condiciones.""",
                                    """For the subset to be a subspace <bookmark mark='n'/> it cannot be empty: it must contain some vector. In addition, it must meet two conditions.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_nv), FadeIn(p_x), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera es ser cerrado para la suma: <bookmark mark='s'/> la suma de dos vectores del subconjunto <bookmark mark='e'/> debe estar en el subconjunto.""",
                                    """The first is to be closed under addition: <bookmark mark='s'/> the sum of two vectors of the subset <bookmark mark='e'/> must be in the subset.""")) as tracker:
            self.play(FadeIn(cuant), FadeIn(n1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(p_y), *[FadeIn(g) for g in C1.p[:3]], run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(g) for g in C1.p[3:]], FadeIn(p_s), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La segunda es ser cerrado para el producto por escalares: <bookmark mark='p'/> un número por un vector del subconjunto <bookmark mark='e'/> debe dar otro vector del subconjunto.""",
                                    """The second is to be closed under scalar multiplication: <bookmark mark='p'/> a number times a vector of the subset <bookmark mark='e'/> must give another vector of the subset.""")) as tracker:
            self.play(FadeIn(n2), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(g) for g in C2.p[:2]], run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(g) for g in C2.p[2:]], FadeIn(p_a), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las operaciones son las del espacio vectorial. <bookmark mark='r'/> La recta del ejemplo es, por tanto, un subespacio del plano.""",
                                    """The operations are those of the vector space. <bookmark mark='r'/> The line of the example is therefore a subspace of the plane.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(ej), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V03_E03_NuloYOpuestos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El vector nulo y los opuestos", "The zero vector and the opposites"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        CERO, MENOS1 = en("0"), en("(-1)")
        T0 = formula(V0, EN, EVW, font_size=52).move_to([-2.6, 2.2, 0])
        T1 = formula("-", VX, EN, EVW, font_size=52).move_to([2.6, 2.2, 0])
        XW = formula(VX, EN, EVW, font_size=46).move_to([-5.3, -0.4, 0])
        ZX = formula(CERO, VX, EN, EVW, font_size=46).move_to([-1.2, 0.6, 0])
        ZT = formula(CERO, VX, "=", V0, font_size=46).move_to([3.7, 0.6, 0])
        MX = formula(MENOS1, VX, EN, EVW, font_size=46).move_to([-1.2, -1.4, 0])
        MT = formula(MENOS1, VX, "=", "-", VX, font_size=46).move_to([3.7, -1.4, 0])
        fl1 = Arrow(XW.get_right(), ZX.get_left(), buff=0.25, color=GRAY_B, stroke_width=3, tip_length=0.2)
        fl2 = Arrow(XW.get_right(), MX.get_left(), buff=0.25, color=GRAY_B, stroke_width=3, tip_length=0.2)
        def bajo(f, es_, en_):
            return Tex(tr(es_, en_), font_size=28).set_color(GRAY_A).next_to(f, DOWN, buff=0.25)
        r_xw = bajo(XW, "no es vacío", "it is not empty")
        r_zx, r_mx = bajo(ZX, "cerrado para el producto", "closed under multiplication"), bajo(MX, "cerrado para el producto", "closed under multiplication")
        r_zt, r_mt = bajo(ZT, "vídeo anterior", "previous video"), bajo(MT, "vídeo anterior", "previous video")
        
        with self.voiceover(text=tr("""Todo subespacio contiene <bookmark mark='z'/> al vector nulo del espacio vectorial.""",
                                    """Every subspace contains <bookmark mark='z'/> the zero vector of the vector space.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("z")
            self.play(FadeIn(T0), run_time=0.7)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\vect{0}$ está en $\EV{W}$.", r"Prove that $\vect{0}$ is in $\EV{W}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el vector nulo está en cualquier subespacio.",
                                                 "Pause the video and try to prove that the zero vector is in every subspace."),
                               pista=tr(r"multiplique por cero un vector de $\EV{W}$.", r"multiply a vector of $\EV{W}$ by zero."),
                               pista_voz=tr("multiplique por cero un vector del subespacio.", "multiply a vector of the subspace by zero."))
        
        with self.voiceover(text=tr("""Como el subespacio no es vacío, <bookmark mark='x'/> contiene algún vector. Y como es cerrado para el producto por escalares, <bookmark mark='z'/> contiene también al producto de cero por ese vector.""",
                                    """Since the subspace is not empty, <bookmark mark='x'/> it contains some vector. And since it is closed under scalar multiplication, <bookmark mark='z'/> it also contains the product of zero by that vector.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(XW), FadeIn(r_xw), run_time=0.7)
            self.wait_until_bookmark("z")
            self.play(GrowArrow(fl1), FadeIn(ZX.p[0]), *[TransformFromCopy(XW.p[k], ZX.p[k+1]) for k in range(3)], FadeIn(r_zx), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el vídeo anterior demostramos que <bookmark mark='t'/> el número cero por cualquier vector da el vector nulo. <bookmark mark='f'/> Así pues, el vector nulo está en el subespacio.""",
                                    """In the previous video we proved that <bookmark mark='t'/> the number zero times any vector gives the zero vector. <bookmark mark='f'/> So the zero vector is in the subspace.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(ZT), FadeIn(r_zt), run_time=0.7)
            self.wait_until_bookmark("f")
            caja0, viajero = marco(T0), T0.p[0].copy()
            self.play(TransformFromCopy(ZT.p[3], viajero), Create(caja0), run_time=0.9)
            self.remove(viajero)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Del mismo modo, el subespacio contiene <bookmark mark='m'/> al producto de menos uno por ese vector, <bookmark mark='o'/> que es su opuesto.""",
                                    """In the same way, the subspace contains <bookmark mark='m'/> the product of minus one by that vector, <bookmark mark='o'/> which is its opposite.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(GrowArrow(fl2), FadeIn(MX.p[0]), *[TransformFromCopy(XW.p[k], MX.p[k+1]) for k in range(3)], FadeIn(r_mx), run_time=0.9)
            self.wait_until_bookmark("o")
            self.play(FadeIn(MT), FadeIn(r_mt), run_time=0.7)
            caja1 = marco(T1)
            self.play(FadeIn(T1), Create(caja1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un subespacio contiene, por tanto, <bookmark mark='a'/> al vector nulo <bookmark mark='b'/> y al opuesto de cada uno de sus vectores.""",
                                    """A subspace therefore contains <bookmark mark='a'/> the zero vector <bookmark mark='b'/> and the opposite of each of its vectors.""")) as tracker:
            self.wait_until_bookmark("a")
            antes = destaca(self, [T0], factor=1.2)
            self.wait_until_bookmark("b")
            suelta(self, [T0], antes)
            antes = destaca(self, [T1], factor=1.2)
        self.wait(0.5)
        suelta(self, [T1], antes)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V03_E04_EspacioVectorial(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un subespacio es un espacio vectorial", "A subspace is a vector space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPS = VGroup(formula(VX, "+", VY, EN, EVW, font_size=46), formula(EA, VX, EN, EVW, font_size=46)).arrange(RIGHT, buff=1.8).move_to([0, 2.3, 0])
        PR = ocho(VX, VY, VZ, V0, EA, EB, font_size=34)
        LS, LP = lista(PR[:4], -5.6, 1.3, 0.62), lista(PR[4:], 1.0, 1.3, 0.62, desde=5)
        seis, dos = [LS[0], LS[1], *LP], [LS[2], LS[3]]
        N3 = formula(V0, EN, EVW, font_size=38).move_to([-1.3, LS[2].get_y(), 0])
        N4 = formula("-", VX, EN, EVW, font_size=38).move_to([-1.3, LS[3].get_y(), 0])
        her = rotulo(tr("seis se cumplen para todos los vectores de ", "six hold for all the vectors of "), r"\EV{V}", "").move_to([0, -1.55, 0])
        fin = texto_mat((r"\EV{W}", COLOR_CONJ2), tr(", con las operaciones de ", ", with the operations of "), (r"\EV{V}", COLOR_CONJ),
                        tr(", es un espacio vectorial", ", is a vector space"), font_size=38, color=WHITE).move_to([0, -2.7, 0])
        
        with self.voiceover(text=tr("""Un subespacio, con las operaciones del espacio que lo contiene, es también un espacio vectorial. Veamos que cumple la definición.""",
                                    """A subspace, with the operations of the space that contains it, is also a vector space. Let us see that it meets the definition.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las dos operaciones <bookmark mark='o'/> dan vectores del subespacio, porque es cerrado.""",
                                    """The two operations <bookmark mark='o'/> give vectors of the subspace, because it is closed.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(OPS), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Seis de las ocho propiedades <bookmark mark='s'/> se cumplen para todos los vectores del espacio. Por tanto, también para los del subespacio.""",
                                    """Six of the eight properties <bookmark mark='s'/> hold for all the vectors of the space. Therefore they also hold for those of the subspace.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(x) for x in seis], FadeIn(her), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las otras dos <bookmark mark='d'/> piden un vector nulo, y un opuesto para cada vector. Y acabamos de demostrar <bookmark mark='w'/> que están en el subespacio.""",
                                    """The other two <bookmark mark='d'/> ask for a zero vector, and for an opposite of each vector. And we have just proved <bookmark mark='w'/> that they are in the subspace.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(*[FadeIn(x) for x in dos], run_time=0.8)
            self.wait_until_bookmark("w")
            self.play(FadeIn(N3), FadeIn(N4), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='f'/> un subespacio es un espacio vectorial contenido en otro, con sus mismas operaciones.""",
                                    """So <bookmark mark='f'/> a subspace is a vector space contained in another one, with the same operations.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V03_E05_NoSubespacios(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Conjuntos que no son subespacios", "Sets that are not subspaces"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        U = 0.72
        e1, e2 = plano((-2, 3), (-2, 3), U, [-4.4, -0.35, 0]), plano((-2, 3), (-2, 3), U, [3.4, -0.35, 0])
        recta = Line(e1.c2p(-2, 3), e1.c2p(3, -2), color=COLOR_CONJ2, stroke_width=6)
        o1 = Dot(e1.c2p(0, 0), radius=0.1, color=WHITE)
        l_o1 = con_fondo(formula(vn("0"), font_size=40), buff=0.06).next_to(o1, DL, buff=0.08)
        x1, x2 = aspa().move_to([-6.3, -2.95, 0]), aspa().move_to([0.7, -2.95, 0])
        t1 = texto_mat((r"\Vect{0}", WHITE), tr(" no está en la recta", " is not on the line")).next_to(x1, RIGHT, buff=0.25)
        cuad = Polygon(e2.c2p(0, 0), e2.c2p(3, 0), e2.c2p(3, 3), e2.c2p(0, 3), stroke_width=0).set_fill(COLOR_CONJ2, opacity=0.35)
        o2 = Dot(e2.c2p(0, 0), radius=0.1, color=WHITE)
        fu, fo = flecha(e2.c2p(0, 0), e2.c2p(1, 1), COLOR_V1), flecha(e2.c2p(0, 0), e2.c2p(-1, -1), WHITE)
        l_u = con_fondo(formula(lista_r2("1,1", COLOR_V1), font_size=34), buff=0.06).next_to(e2.c2p(1, 1), RIGHT, buff=0.15)
        l_o = con_fondo(formula(lista_r2("-1,-1"), font_size=34), buff=0.06).next_to(e2.c2p(-1, -1), DOWN, buff=0.12)
        t2 = texto_mat((r"(1,\,1,)", COLOR_V1), tr(" está; su opuesto, no", " is in it; its opposite is not")).next_to(x2, RIGHT, buff=0.25)
        si = VGroup(Tex(tr("En todo espacio vectorial, son subespacios", "In every vector space, the subspaces include"), font_size=34).set_color(GRAY_A),
                    formula((r"\{", 1), V0, (r"\}", 1), font_size=44), Tex(tr("y", "and"), font_size=34).set_color(GRAY_A), formula(EVV, font_size=44))
        si.arrange(RIGHT, buff=0.3).move_to([0, -3.5, 0])
        VGroup(x1, t1, x2, t2).shift(0.12*UP)
        
        with self.voiceover(text=tr("""Veamos dos subconjuntos del plano que no son subespacios. <bookmark mark='r'/> Esta recta no pasa por el origen. <bookmark mark='z'/> El vector nulo no está en ella, así que no es un subespacio.""",
                                    """Let us look at two subsets of the plane that are not subspaces. <bookmark mark='r'/> This line does not pass through the origin. <bookmark mark='z'/> The zero vector is not on it, so it is not a subspace.""")) as tracker:
            self.play(Write(cabecera), FadeIn(e1), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(Create(recta), run_time=0.8)
            self.wait_until_bookmark("z")
            self.play(FadeIn(o1), FadeIn(l_o1), run_time=0.5)
            self.play(FadeIn(x1), FadeIn(t1), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Este otro conjunto <bookmark mark='q'/> lo forman los vectores cuyas componentes no son negativas. <bookmark mark='c'/> Contiene al vector nulo. Pero contiene <bookmark mark='u'/> a este vector <bookmark mark='o'/> y no a su opuesto, así que tampoco es un subespacio.""",
                                    """This other set <bookmark mark='q'/> is made up of the vectors whose components are not negative. <bookmark mark='c'/> It contains the zero vector. But it contains <bookmark mark='u'/> this vector <bookmark mark='o'/> and not its opposite, so it is not a subspace either.""")) as tracker:
            self.play(FadeIn(e2), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(cuad), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(o2), run_time=0.4)
            self.wait_until_bookmark("u")
            self.play(GrowArrow(fu), FadeIn(l_u), run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(GrowArrow(fo), FadeIn(l_o), run_time=0.6)
            self.play(FadeIn(x2), FadeIn(t2), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si falta el vector nulo, o el opuesto de algún vector, el conjunto no es un subespacio. Pero que estén no basta: hay que demostrar que el conjunto es cerrado para las dos operaciones.""",
                                    """If the zero vector is missing, or the opposite of some vector, the set is not a subspace. But their presence is not enough: we must prove that the set is closed under both operations.""")) as tracker:
            pass
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cambio, en cualquier espacio vectorial, <bookmark mark='c'/> el conjunto que solo contiene al vector nulo es un subespacio. <bookmark mark='t'/> Y el espacio vectorial entero también lo es.""",
                                    """By contrast, in any vector space, <bookmark mark='c'/> the set that contains only the zero vector is a subspace. <bookmark mark='t'/> And so is the whole vector space.""")) as tracker:
            self.play(FadeIn(si[0]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(si[1]), run_time=0.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(si[2]), FadeIn(si[3]), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V03_E06_Caracterizacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Cerrado para las combinaciones lineales", "Closed under linear combinations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        UNO, CERO = en("1"), en("0")
        D1 = formula(VX, "+", VY, EN, EVW, font_size=42).move_to([-4.3, 2.4, 0])
        D2 = formula(EA, VX, EN, EVW, font_size=42).move_to([-4.3, 1.6, 0])
        SI = formula(SII, font_size=54).move_to([-1.5, 2.0, 0])
        CL = formula(EA, VX, "+", EB, VY, EN, EVW, font_size=52).move_to([2.4, 2.0, 0])     # piezas: a, x, +, b, y, en, W
        R1 = formula(UNO, VX, "+", UNO, VY, "=", VX, "+", VY, EN, EVW, font_size=44)
        R2_ = formula(EA, VX, "+", CERO, VY, "=", EA, VX, "+", V0, "=", EA, VX, EN, EVW, font_size=44)
        R1.move_to([0.6, 0.35, 0], aligned_edge=LEFT).shift(4.0*LEFT); R2_.move_to([0.6, -0.75, 0], aligned_edge=LEFT).shift(4.0*LEFT)
        s1 = VGroup(Tex(tr("con", "with"), font_size=32).set_color(GRAY_A), formula(EA, "=", EB, "=1", font_size=36)).arrange(RIGHT, buff=0.18).next_to(R1, LEFT, buff=0.5)
        s2 = VGroup(Tex(tr("con", "with"), font_size=32).set_color(GRAY_A), formula(EB, "=0", font_size=36)).arrange(RIGHT, buff=0.18).next_to(R2_, LEFT, buff=0.5)
        NV = formula(ess("a", "1"), vgs("x", "1", COLOR_V1), "+", PUNTOS, "+", ess("a", "n"), vgs("x", "n", COLOR_V1), EN, EVW, font_size=48).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""Las dos condiciones de la definición <bookmark mark='c'/> se pueden reunir en una. Un subconjunto no vacío es un subespacio si, y solo si, es cerrado para las combinaciones lineales de dos vectores.""",
                                    """The two conditions of the definition <bookmark mark='c'/> can be merged into one. A nonempty subset is a subspace if, and only if, it is closed under linear combinations of two vectors.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D1), FadeIn(D2), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(SI), FadeIn(CL), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si es un subespacio, <bookmark mark='m'/> los dos múltiplos están en él, porque es cerrado para el producto por escalares. <bookmark mark='s'/> Y su suma también, porque es cerrado para la suma.""",
                                    """If it is a subspace, <bookmark mark='m'/> the two multiples are in it, because it is closed under scalar multiplication. <bookmark mark='s'/> And so is their sum, because it is closed under addition.""")) as tracker:
            self.wait_until_bookmark("m")
            mult = [CL.p[0], CL.p[1], CL.p[3], CL.p[4], D2]; antes = destaca(self, mult, factor=1.2)
            self.wait_until_bookmark("s")
            suelta(self, mult, antes)
            sum_ = [CL.p[2], D1]; antes = destaca(self, sum_, factor=1.25)
        self.wait(0.4)
        suelta(self, sum_, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y al revés, supongamos que es cerrado para las combinaciones lineales. <bookmark mark='u'/> Con los dos coeficientes iguales a uno, <bookmark mark='v'/> la combinación lineal es la suma de los dos vectores. <bookmark mark='z'/> Y con el segundo coeficiente igual a cero, <bookmark mark='w'/> es un múltiplo del primer vector.""",
                                    """Conversely, suppose it is closed under linear combinations. <bookmark mark='u'/> With both coefficients equal to one, <bookmark mark='v'/> the linear combination is the sum of the two vectors. <bookmark mark='z'/> And with the second coefficient equal to zero, <bookmark mark='w'/> it is a multiple of the first vector.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(s1), *[TransformFromCopy(CL.p[k], R1.p[k]) for k in range(5)], run_time=0.9)
            self.wait_until_bookmark("v")
            self.play(*[FadeIn(g) for g in R1.p[5:]], run_time=0.7)
            self.wait_until_bookmark("z")
            self.play(FadeIn(s2), *[TransformFromCopy(CL.p[k], R2_.p[k]) for k in range(5)], run_time=0.9)
            self.wait_until_bookmark("w")
            self.play(*[FadeIn(g) for g in R2_.p[5:10]], run_time=0.6)
            self.play(*[FadeIn(g) for g in R2_.p[10:]], run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que el subconjunto <bookmark mark='s'/> es cerrado para la suma <bookmark mark='p'/> y para el producto por escalares.""",
                                    """So the subset <bookmark mark='s'/> is closed under addition <bookmark mark='p'/> and under scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("s")
            antes = destaca(self, [D1], factor=1.25)
            self.wait_until_bookmark("p")
            suelta(self, [D1], antes)
            antes = destaca(self, [D2], factor=1.25)
        self.wait(0.4)
        suelta(self, [D2], antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En un subespacio están, además, <bookmark mark='n'/> todas las combinaciones lineales de sus vectores, con cualquier número de sumandos: basta sumar los múltiplos de uno en uno.""",
                                    """A subspace contains, moreover, <bookmark mark='n'/> all the linear combinations of its vectors, with any number of terms: it is enough to add the multiples one at a time.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(NV), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V03_E07_Combinaciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Las combinaciones lineales forman un subespacio", "Linear combinations form a subspace"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        W1, W2 = vgs("v", "1", COLOR_V1), vgs("v", "2", COLOR_V2)
        V1_, VN_ = vgs("v", "1", COLOR_V1), vgs("v", "n", COLOR_V2)
        A1, AN, B1, BN, CC = ess("a", "1"), ess("a", "n"), ess("b", "1"), ess("b", "n"), es("c")
        # el ejemplo: piezas ( 2 v1 + 3 v2 ) + ( 4 v1 + 5 v2 ) = 6 v1 + 8 v2   y   10 ( 2 v1 + 3 v2 ) = 20 v1 + 30 v2
        EJ1 = formula("(", en("2"), W1, "+", en("3"), W2, ")", "+", "(", en("4"), W1, "+", en("5"), W2, ")", "=", en("6"), W1, "+", en("8"), W2, font_size=44).move_to([0, 1.3, 0])
        EJ2 = formula(en("10"), "(", en("2"), W1, "+", en("3"), W2, ")", "=", en("20"), W1, "+", en("30"), W2, font_size=44).move_to([0, -0.2, 0])
        ST = texto_mat(tr("el conjunto de las combinaciones lineales de ", "the set of linear combinations of "), (r"\vect[1]{v},\ldots,\vect[n]{v}", None),
                       tr(" es un subespacio", " is a subspace"), font_size=36, color=WHITE).move_to([0, 2.45, 0])
        ST[1][0:4].set_color(COLOR_V1); ST[1][9:13].set_color(COLOR_V2)
        tareas = VGroup(*[Tex(t, font_size=30) for t in (tr("no es vacío", "it is not empty"), tr("cerrado para la suma", "closed under addition"),
                                                         tr("cerrado para el producto por escalares", "closed under scalar multiplication"))])
        tareas.arrange(RIGHT, buff=1.1).move_to([0, 1.7, 0]).set_color(GRAY_B).set_opacity(0.45)
        vistos = [visto().next_to(t, RIGHT, buff=0.15) for t in tareas]
        def hecho(k):
            self.play(tareas[k].animate.set_opacity(1).set_color(WHITE), FadeIn(vistos[k]), run_time=0.5)
        Z = formula(en("0"), V1_, "+", PUNTOS, "+", en("0"), VN_, font_size=46).move_to([0, 0.3, 0])
        X0, Y0, DY, FSZ = -6.4, 0.75, 0.95, 36
        def linea(f, k, sangria=0.7):
            return f.move_to([X0 + (sangria if k else 0), Y0 - k*DY, 0], aligned_edge=LEFT)
        def regla(f, es_, en_):
            return Tex(tr(es_, en_), font_size=28).set_color(GRAY_A).next_to(f, RIGHT, buff=0.45)
        # cadena de la suma. Piezas de S0: ( a1 v1 + ... + an vn ) + ( b1 v1 + ... + bn vn )
        S0 = linea(formula(BA, A1, V1_, "+", PUNTOS, "+", AN, VN_, BC, "+", BA, B1, V1_, "+", PUNTOS, "+", BN, VN_, BC, font_size=FSZ), 0)
        # S1: = ( a1 v1 + b1 v1 ) + ... + ( an vn + bn vn )
        S1 = linea(formula("=", BA, A1, V1_, "+", B1, V1_, BC, "+", PUNTOS, "+", BA, AN, VN_, "+", BN, VN_, BC, font_size=FSZ), 1)
        # S2: = ( a1 + b1 ) v1 + ... + ( an + bn ) vn
        S2 = linea(formula("=", "(", A1, "+", B1, ")", V1_, "+", PUNTOS, "+", "(", AN, "+", BN, ")", VN_, font_size=FSZ), 2)
        rs1, rs2 = regla(S1, "conmutativa y asociativa", "commutative and associative"), regla(S2, "distributiva (suma de escalares)", "distributive (scalar addition)")
        # cadena del producto. Piezas de M0: c ( a1 v1 + ... + an vn )
        M0 = linea(formula(CC, BA, A1, V1_, "+", PUNTOS, "+", AN, VN_, BC, font_size=FSZ + 4), 0)
        # M1: = c ( a1 v1 ) + ... + c ( an vn )
        M1 = linea(formula("=", CC, BA, A1, V1_, BC, "+", PUNTOS, "+", CC, BA, AN, VN_, BC, font_size=FSZ + 4), 1)
        # M2: = ( c a1 ) v1 + ... + ( c an ) vn
        M2 = linea(formula("=", "(", CC, A1, ")", V1_, "+", PUNTOS, "+", "(", CC, AN, ")", VN_, font_size=FSZ + 4), 2)
        rm1, rm2 = regla(M1, "distributiva (suma de vectores)", "distributive (vector addition)"), regla(M2, "asociativa", "associative")
        
        with self.voiceover(text=tr("""Sumemos <bookmark mark='s'/> dos combinaciones lineales de dos vectores. <bookmark mark='r'/> El resultado es otra combinación lineal de los mismos vectores: sus coeficientes son las sumas de los coeficientes.""",
                                    """Let us add <bookmark mark='s'/> two linear combinations of two vectors. <bookmark mark='r'/> The result is another linear combination of the same vectors: its coefficients are the sums of the coefficients.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(g) for g in EJ1.p[:15]], run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in EJ1.p[15:]], run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si multiplicamos <bookmark mark='m'/> una combinación lineal por un número, <bookmark mark='r'/> obtenemos otra: cada coeficiente queda multiplicado por ese número.""",
                                    """And if we multiply <bookmark mark='m'/> a linear combination by a number, <bookmark mark='r'/> we get another one: each coefficient is multiplied by that number.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(*[FadeIn(g) for g in EJ2.p[:8]], run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in EJ2.p[8:]], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ocurre lo mismo con cualquier lista de vectores de un espacio vectorial: <bookmark mark='c'/> el conjunto de todas sus combinaciones lineales es un subespacio. Vamos a demostrarlo.""",
                                    """The same happens with any list of vectors of a vector space: <bookmark mark='c'/> the set of all their linear combinations is a subspace. Let us prove it.""")) as tracker:
            self.play(FadeOut(EJ1), FadeOut(EJ2), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(ST), run_time=0.7)
            self.play(FadeIn(tareas), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El conjunto no es vacío, porque contiene <bookmark mark='z'/> a la combinación lineal con todos los coeficientes nulos.""",
                                    """The set is not empty, because it contains <bookmark mark='z'/> the linear combination with all the coefficients equal to zero.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(Z), run_time=0.7)
        hecho(0)
        self.wait(0.6)
        self.play(FadeOut(Z), run_time=0.5)
        
        with self.voiceover(text=tr("""Sumemos ahora <bookmark mark='a'/> dos combinaciones lineales de los vectores. Por las propiedades conmutativa y asociativa de la suma <bookmark mark='b'/> podemos reordenar los sumandos y juntar los múltiplos de cada vector.""",
                                    """Now let us add <bookmark mark='a'/> two linear combinations of the vectors. By the commutative and associative properties of addition <bookmark mark='b'/> we can reorder the terms and group the multiples of each vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(S0), run_time=0.8)
            self.play(FadeIn(rs1), run_time=0.5)
            self.wait_until_bookmark("b")
            nace_p(self, S0, S1, [(1, 2), (2, 3), (11, 5), (12, 6), (4, 9), (14, 9), (6, 12), (7, 13), (16, 15), (17, 16)], run_time=1.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la propiedad distributiva respecto a la suma de escalares <bookmark mark='c'/> podemos sacar cada vector como factor común. <bookmark mark='r'/> El resultado es otra combinación lineal de los mismos vectores.""",
                                    """And by the distributive property over scalar addition <bookmark mark='c'/> we can factor out each vector. <bookmark mark='r'/> The result is another linear combination of the same vectors.""")) as tracker:
            self.play(FadeIn(rs2), run_time=0.5)
            self.wait_until_bookmark("c")
            nace_p(self, S1, S2, [(2, 2), (4, 3), (5, 4), (3, 6), (6, 6), (8, 7), (9, 8), (10, 9), (12, 11), (14, 12), (15, 13), (13, 15), (16, 15)], run_time=1.6)
            self.wait_until_bookmark("r")
            coef = [VGroup(*S2.p[1:6]), VGroup(*S2.p[10:15])]; antes = destaca(self, coef, factor=1.12)
        self.wait(0.5)
        suelta(self, coef, antes)
        hecho(1)
        self.wait(0.8)
        self.play(*[FadeOut(x) for x in (S0, S1, S2, rs1, rs2)], run_time=0.6)
        
        self.pausa_para_pensar(invitacion=tr("Demuestre que también es cerrado para el producto por escalares.", "Prove that it is also closed under scalar multiplication."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el conjunto también es cerrado para el producto por escalares.",
                                                 "Pause the video and try to prove that the set is also closed under scalar multiplication."))
        
        with self.voiceover(text=tr("""Multipliquemos <bookmark mark='a'/> una combinación lineal por un número. Por la propiedad distributiva respecto a la suma de vectores <bookmark mark='b'/> el número multiplica a cada sumando.""",
                                    """Let us multiply <bookmark mark='a'/> a linear combination by a number. By the distributive property over vector addition <bookmark mark='b'/> the number multiplies each term.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(M0), run_time=0.8)
            self.play(FadeIn(rm1), run_time=0.5)
            self.wait_until_bookmark("b")
            nace_p(self, M0, M1, [(0, 1), (0, 9), (2, 3), (3, 4), (4, 6), (5, 7), (6, 8), (7, 11), (8, 12)], run_time=1.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la propiedad asociativa <bookmark mark='c'/> podemos desplazar los paréntesis. <bookmark mark='r'/> De nuevo obtenemos una combinación lineal de los mismos vectores.""",
                                    """And by the associative property <bookmark mark='c'/> we can move the parentheses. <bookmark mark='r'/> Again we get a linear combination of the same vectors.""")) as tracker:
            self.play(FadeIn(rm2), run_time=0.5)
            self.wait_until_bookmark("c")
            nace_p(self, M1, M2, [(1, 2), (3, 3), (4, 5), (6, 6), (7, 7), (8, 8), (9, 10), (11, 11), (12, 13)], run_time=1.5)
            self.wait_until_bookmark("r")
            coef = [VGroup(*M2.p[1:5]), VGroup(*M2.p[9:13])]; antes = destaca(self, coef, factor=1.12)
        self.wait(0.5)
        suelta(self, coef, antes)
        hecho(2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='f'/> las combinaciones lineales de una lista de vectores forman un subespacio.""",
                                    """So <bookmark mark='f'/> the linear combinations of a list of vectors form a subspace.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(Create(marco(ST, buff=0.15)), run_time=0.7)
        self.wait(1.5)   # antes del resumen

class L06_V03_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F0 = formula(EVW, SUB, EVV, font_size=46).move_to([-5.4, 2.25, 0])
        r_nv = Tex(tr("no vacío", "nonempty"), font_size=32).set_color(GRAY_A).next_to(F0, DOWN, buff=0.3)
        D1 = formula(VX, "+", VY, EN, EVW, font_size=42).move_to([-2.1, 2.4, 0])
        D2 = formula(EA, VX, EN, EVW, font_size=42).move_to([-2.1, 1.65, 0])
        SI = formula(SII, font_size=50).move_to([0.45, 2.0, 0])
        CL = formula(EA, VX, "+", EB, VY, EN, EVW, font_size=46).move_to([3.7, 2.0, 0])
        T0 = formula(V0, EN, EVW, font_size=46).move_to([-3.6, 0.45, 0])
        ev = texto_mat((r"\EV{W}", COLOR_CONJ2), tr(" es un espacio vectorial", " is a vector space"), font_size=38, color=WHITE).move_to([2.4, 0.45, 0])
        # la recta: los múltiplos de un vector
        c1 = np.array([-3.6, -1.6, 0]); d1 = np.array([np.cos(0.45), np.sin(0.45), 0])
        recta = Line(c1 - 2.2*d1, c1 + 2.2*d1, color=COLOR_CONJ2, stroke_width=6)
        dib1 = VGroup(recta, flecha(c1, c1 + 1.1*d1, COLOR_V1), Dot(c1, radius=0.07, color=WHITE))
        t1 = Tex(tr("los múltiplos de un vector", "the multiples of one vector"), font_size=30).set_color(GRAY_A).move_to([-3.6, -3.2, 0])
        # el plano: las combinaciones lineales de dos vectores (un paralelogramo)
        c2 = np.array([3.4, -1.7, 0]); u, v = np.array([2.1, 0.25, 0]), np.array([0.8, 0.85, 0])
        para = Polygon(c2 - u - v, c2 + u - v, c2 + u + v, c2 - u + v, color=COLOR_CONJ2, stroke_width=3).set_fill(COLOR_CONJ2, opacity=0.25)
        dib2 = VGroup(para, flecha(c2, c2 + 0.6*u, COLOR_V1), flecha(c2, c2 + 0.75*v, COLOR_V2), Dot(c2, radius=0.07, color=WHITE))
        t2 = Tex(tr("las combinaciones lineales de dos vectores", "the linear combinations of two vectors"), font_size=30).set_color(GRAY_A).move_to([3.4, -3.2, 0])
        
        with self.voiceover(text=tr("""Resumamos. Un subespacio es <bookmark mark='d'/> un subconjunto no vacío de un espacio vectorial, <bookmark mark='o'/> cerrado para la suma y para el producto por escalares; <bookmark mark='c'/> es decir, cerrado para las combinaciones lineales.""",
                                    """Let us sum up. A subspace is <bookmark mark='d'/> a nonempty subset of a vector space, <bookmark mark='o'/> closed under addition and under scalar multiplication; <bookmark mark='c'/> that is, closed under linear combinations.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(FadeIn(F0), FadeIn(r_nv), run_time=0.7)
            self.wait_until_bookmark("o")
            self.play(FadeIn(D1), FadeIn(D2), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(SI), FadeIn(CL), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Todo subespacio <bookmark mark='z'/> contiene al vector nulo, <bookmark mark='e'/> y es, a su vez, un espacio vectorial.""",
                                    """Every subspace <bookmark mark='z'/> contains the zero vector, <bookmark mark='e'/> and is itself a vector space.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(T0), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ev), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y las combinaciones lineales de una lista de vectores forman un subespacio. <bookmark mark='r'/> Los múltiplos de un vector del plano forman una recta que pasa por el origen. <bookmark mark='p'/> Y las combinaciones lineales de dos vectores pueden formar un plano que pasa por el origen.""",
                                    """And the linear combinations of a list of vectors form a subspace. <bookmark mark='r'/> The multiples of a vector of the plane form a line through the origin. <bookmark mark='p'/> And the linear combinations of two vectors can form a plane through the origin.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(dib1), FadeIn(t1), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(dib2), FadeIn(t2), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que la intersección de dos subespacios también es un subespacio.""",
                                    """In the next video we will see that the intersection of two subspaces is also a subspace.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
