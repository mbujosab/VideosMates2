from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Rectas y planos", "Lines and planes")

A_PL, B_PL = [4, 2], [-1, 2]     # los vectores de V03 (transparencia de clase)
B_RECTA = [-2, -1]               # el segundo vector, sobre la recta del primero
U3, V3 = [1, 0, 1], [0, 1, 1]    # en el espacio: el plano z = x + y
W_FUERA, W_DENTRO = [-0.6, -0.1, 0.8], [1, 1, 2]   # un tercero fuera del plano y otro dentro (u + v)
# W_FUERA forma unos 31° con la normal del plano (Marcos, 2026-12-04: más abierto; el anterior, (1, −1, 1), quedaba a 19°
# del plano); los planos paralelos pasan por las puntas de sus múltiplos −2, −1, 1, 2
V5 = [1, 0, 2, -1, 3]
ZOOM_3D = 1.2                    # I3 (auditoría 1): figura 3D mayor (antes 0,95)
# de canto: la cámara mira en la dirección de u + 2v = (1, 2, 3), que está en el plano; la franja queda casi horizontal y
# u, v y u + v se ven dentro de ella con longitudes distintas (en la dirección de u − v, u y v se proyectaban sobre la
# misma flecha; en la de u + v, el tercer vector u + v se veía como un punto)
CANTO = dict(phi=np.arccos(3/np.sqrt(14)), theta=np.arctan2(2, 1))
CENTRO_3D = [0, 0, 0.35]         # la figura algo más baja, para que no toque la cabecera


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.06):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (coeficiente y su vector)."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:
        p.set_y(piezas[0].get_y())
    return g


def decimal(v):
    """Un entero sin decimales; si no, una cifra decimal, en español con coma."""
    if abs(v - round(v)) < 0.05:
        return str(int(round(v)))
    t = f"{v:.1f}"
    return t.replace(".", "{,}") if LANG == "es" else t


def num(tr_):
    v = tr_.get_value()   # un coeficiente negativo, entre paréntesis
    return tx(decimal(v) if v > -0.05 else rf"({decimal(v)})", COLOR_ESCALAR)


def flecha(ini, fin, color, ancho=5):
    return Arrow(ini, fin, buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12, tip_length=0.22)


def plano2d():
    return NumberPlane(x_range=(-7, 7, 1), y_range=(-3.5, 3.5, 1), x_length=11.2, y_length=5.6,
                       background_line_style={"stroke_width": 3, "stroke_opacity": 0.4}).move_to([0, -0.55, 0])


def rotulo_r2(ejes):
    """«ℝ²» junto al borde superior de la cuadrícula, a la derecha del eje y lejos de la recta de a, con fondo (escenas 1 y 2)."""
    t = MathTex(r"\R[2]", tex_template=myTemplate, font_size=48).move_to(ejes.c2p(2.5, 3.5) + np.array([0, -0.45, 0]))   # auditoría 2, H2: en la esquina estaba sobre la recta de a
    return VGroup(BackgroundRectangle(t, fill_opacity=0.9, buff=0.1), t)


def rastro(punto, color=COLOR_RESULTADO, cada=0.05, dentro=None, radio=0.045, dot=Dot):
    """Puntos que se van dejando en punto() mientras la escena anima; parar con g.clear_updaters()."""
    g = VGroup(); reloj = {"t": 0.0}
    def deja(m, dt):
        reloj["t"] += dt
        if reloj["t"] >= cada:
            reloj["t"] = 0.0
            q = punto()
            if dentro is None or dentro(q):
                m.add(dot(q, radius=radio, color=color))
    g.add_updater(deja)
    return g


def espacio3d(zmax=3):
    # retoque 2: ejes grises y puntas pequeñas (no mayores que las de los vectores); zmax < 3 acorta el eje vertical
    return ThreeDAxes(x_range=(-3, 3, 1), y_range=(-3, 3, 1), z_range=(-3, zmax, 1), x_length=6, y_length=6, z_length=3 + zmax,
                      axis_config={"stroke_opacity": 0.6, "color": GRAY_B, "tip_width": 0.16, "tip_height": 0.2})


def flecha3d(ejes, v, color):
    fin = ejes.c2p(*v)
    if np.linalg.norm(fin - ejes.c2p(0, 0, 0)) < 0.08:
        return Dot3D(ejes.c2p(0, 0, 0), radius=0.08, color=color)
    return Arrow3D(ejes.c2p(0, 0, 0), fin, color=color, thickness=0.045, height=0.32, base_radius=0.11)   # I3: más gruesas


def flecha3d_de(ejes, ini, v, color):
    """Flecha de v colocada en la punta de ini (para la suma, regla del paralelogramo)."""
    a, b = ejes.c2p(*ini), ejes.c2p(*[x + y for x, y in zip(ini, v)])
    if np.linalg.norm(b - a) < 0.08:
        return VGroup()
    return Arrow3D(a, b, color=color, thickness=0.045, height=0.32, base_radius=0.11)


def plano3d(ejes, u, v, lado=1.35, opacidad=0.45):
    return Surface(lambda a, b: ejes.c2p(*[a*x + b*y for x, y in zip(u, v)]), u_range=(-lado, lado), v_range=(-lado, lado),
                   resolution=(8, 8), fill_opacity=opacidad, checkerboard_colors=[BLUE_D, BLUE_E], stroke_width=0.3)


def envolvente(puntos):
    """Polígono convexo de unos puntos del plano (cadena monótona)."""
    ps = sorted({(round(p[0], 6), round(p[1], 6)) for p in puntos})
    def giro(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    inf, sup = [], []
    for p in ps:
        while len(inf) >= 2 and giro(inf[-2], inf[-1], p) <= 0: inf.pop()
        inf.append(p)
    for p in reversed(ps):
        while len(sup) >= 2 and giro(sup[-2], sup[-1], p) <= 0: sup.pop()
        sup.append(p)
    return [np.array([x, y, 0]) for x, y in inf[:-1] + sup[:-1]]


def figura(tipo, centro, esc=0.5):
    """Una figura de ℝ³ en perspectiva fija: ejes oblicuos y el punto, la recta, el plano o el espacio."""
    c = np.array(centro, dtype=float)
    ex, ey, ez = np.array([-0.55, -0.42, 0]), np.array([1, 0, 0]), np.array([0, 1, 0])
    def P(x, y, z): return c + esc*(x*ex + y*ey + z*ez)
    ejes = VGroup(*[Arrow(P(0, 0, 0), P(*e), buff=0, color=GRAY_B, stroke_width=3, tip_length=0.15)
                    for e in ((2.4, 0, 0), (0, 2.4, 0), (0, 0, 2.4))])
    if tipo == "punto":
        cosa = Dot(P(0, 0, 0), radius=0.1, color=COLOR_RESULTADO)
    elif tipo == "recta":
        cosa = Line(P(*[-1.9*x for x in U3]), P(*[1.9*x for x in U3]), color=COLOR_A, stroke_width=6)
    elif tipo == "plano":
        cosa = Polygon(*[P(*[s*x + t*y for x, y in zip(U3, V3)]) for s, t in ((-1.05, -1.05), (1.05, -1.05), (1.05, 1.05), (-1.05, 1.05))],
                       color=BLUE_D, fill_opacity=0.5, stroke_width=2)
    else:
        l = 1.1
        cosa = Polygon(*envolvente([P(x, y, z) for x in (-l, l) for y in (-l, l) for z in (-l, l)]),
                       color=BLUE_D, fill_opacity=0.35, stroke_width=2)
    return VGroup(cosa, ejes)

class L02_V04_RectasYPlanos(MiEscena3DConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46, include_underline=False).set_color(COLOR_TITULO)   # Marcos, 2026-12-11: sin la línea, que distrae de la recta
        ilustra = aviso("ilustra").to_corner(DR, buff=0.35)
        ejes = plano2d(); O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        s = ValueTracker(1)
        modo = {"nulo": False}
        def punta(): return O if modo["nulo"] else p([s.get_value()*x for x in A_PL])
        def dibujo():
            if modo["nulo"] or abs(s.get_value()) < 0.04:
                return Dot(O, radius=0.1, color=COLOR_RESULTADO if modo["nulo"] else COLOR_A)
            return flecha(O, punta(), COLOR_A)
        def formula():
            # I1 (auditoría 1): con el vector nulo, «1,4 · 0» (pegado se leía 1,40)
            if modo["nulo"]:
                g = VGroup(num(s), tx(r"\cdot"), tx(r"\Vect{0}", COLOR_RESULTADO)); fila(list(g))
            else:
                g = VGroup(num(s), tx(r"\Vect{a}", COLOR_A)); fila(list(g), pegados=(0,))
            g.move_to([-4.7, 1.55, 0])
            return VGroup(BackgroundRectangle(g, fill_opacity=0.9, buff=0.15), g)
        fa = flecha(O, p(A_PL), COLOR_A)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), UP, buff=0.12)
        multiplos = Tex(tr(r"múltiplos de $\Vect{a}$", r"multiples of $\Vect{a}$"), tex_template=myTemplate, font_size=36)
        multiplos.next_to([-4.7, 1.55, 0], DOWN, buff=0.6)
        multiplos_fondo = VGroup(BackgroundRectangle(multiplos, fill_opacity=0.9, buff=0.1), multiplos)
        r2 = rotulo_r2(ejes)
        
        with self.voiceover(text=tr("""En este vídeo veremos la forma geométrica del conjunto de todas las combinaciones lineales de uno, de dos y de tres vectores.<bookmark mark='v3'/>""",
                                    """In this video we will see the shape formed by all the linear combinations of one, two or three vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.play(FadeIn(ejes), FadeIn(ilustra), run_time=0.8)
        self.wait(0.8)
        
        # dónde empezamos: ℝ² (Marcos, 2026-12-04), con las palabras de la escena 3 («Con vectores de tres componentes...»)
        with self.voiceover(text=tr("""Empecemos con <bookmark mark='d'/> vectores de dos componentes, que se dibujan en el plano.""",
                                    """Let us start with <bookmark mark='d'/> vectors of two components, which are drawn in the plane.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(r2), run_time=0.6)
        self.wait(0.6)
        
        # «no nulo» (Marcos, 2026-12-04); «múltiplos», con su rótulo, en su palabra; sin rastro todavía
        with self.voiceover(text=tr("""Tomemos un solo vector no nulo. <bookmark mark='p'/> Sus combinaciones lineales son los productos de ese vector por un número: <bookmark mark='m'/> son sus múltiplos.<bookmark mark='v2'/>""",
                                    """Let us take a single nonzero vector. <bookmark mark='p'/> Its linear combinations are the products of that vector by a number: <bookmark mark='m'/> they are its scalar multiples.""")) as tracker:
            self.play(GrowArrow(fa), FadeIn(la), run_time=0.8)
            self.wait_until_bookmark("p")
            self.remove(fa)
            F = always_redraw(formula); dib = always_redraw(dibujo)
            self.add(dib, F)
            self.play(FadeOut(la), run_time=0.3)
            for v_ in (1.6, 0.5, -1.0):
                self.play(s.animate.set_value(v_), run_time=0.8 + 0.4*abs(v_ - s.get_value()))
            self.wait_until_bookmark("m")
            self.play(FadeIn(multiplos_fondo), run_time=0.5)
        self.wait(0.6)
        
        # H2: los puntos, en su frase
        with self.voiceover(text=tr("""Marquemos con un punto cada uno.<bookmark mark='v2'/>""",
                                    """Let us mark each one with a point.""")) as tracker:
            huella = rastro(punta, COLOR_A); self.add(huella)
            for v_ in (-1.6, 1.0, 1.75, -1.75, 1.0):
                self.play(s.animate.set_value(v_), run_time=0.6 + 0.35*abs(v_ - s.get_value()))
            huella.clear_updaters()
        self.wait(0.4)
        
        recta = Line(p([-1.75*x for x in A_PL]), p([1.75*x for x in A_PL]), color=COLOR_A, stroke_width=5)
        origen = Dot(O, radius=0.11, color=COLOR_ESCALAR)
        with self.voiceover(text=tr("""Todos esos puntos forman <bookmark mark='r'/> una recta que pasa <bookmark mark='o'/> por el origen.<bookmark mark='v2'/>""",
                                    """All those points form <bookmark mark='r'/> a line through <bookmark mark='o'/> the origin.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(Create(recta), FadeOut(huella), run_time=1.0)
            self.wait_until_bookmark("o")
            self.play(GrowFromCenter(origen), run_time=0.4)
            self.play(origen.animate.scale(1.6), rate_func=there_and_back, run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pasa por el origen porque con el coeficiente cero <bookmark mark='c'/> obtenemos el vector nulo.<bookmark mark='v2'/>""",
                                    """It goes through the origin because with coefficient zero <bookmark mark='c'/> we get the zero vector.""")) as tracker:
            # Marcos, 2026-12-13: el coeficiente llega a cero con «coeficiente cero» y en «obtenemos el vector nulo» se
            # señala 0·a arriba a la izquierda (crece en amarillo y se sostiene hasta el final de la frase)
            self.play(FadeOut(origen), run_time=0.3)
            self.play(s.animate.set_value(0), run_time=max(0.6, tracker.time_until_bookmark("c")))
            s.set_value(0); self.remove(F); F0 = formula(); self.add(F0)
            F0_fin = F0.copy()
            self.wait_until_bookmark("c")
            self.play(F0[1].animate.scale(1.3, about_edge=UL).set_color(COLOR_ESCALAR),
                      F0[0].animate.scale(1.3, about_edge=UL), run_time=0.25)
        self.wait(0.3)
        self.play(Transform(F0, F0_fin), run_time=0.25)
        self.remove(F0); self.add(F)
        self.wait(0.4)   # pausa breve antes del caso especial
        
        multiplos_0 = Tex(tr(r"múltiplos de $\Vect{0}$", r"multiples of $\Vect{0}$"), tex_template=myTemplate, font_size=36).move_to(multiplos)
        with self.voiceover(text=tr("""El vector nulo es un caso especial. <bookmark mark='n'/> Todos sus múltiplos son el vector nulo, así que sus combinaciones lineales forman un solo punto: <bookmark mark='u'/> el origen.<bookmark mark='v3'/>""",
                                    """The zero vector is a special case. <bookmark mark='n'/> All its scalar multiples are the zero vector, so its linear combinations form a single point: <bookmark mark='u'/> the origin.""")) as tracker:
            self.play(FadeOut(recta), run_time=0.5)
            s.set_value(1); modo["nulo"] = True
            self.play(FadeTransform(multiplos, multiplos_0), run_time=0.5)
            self.wait_until_bookmark("n")
            for v_ in (1.6, -1.2, 1.4):
                self.play(s.animate.set_value(v_), run_time=0.9)
            self.wait_until_bookmark("u")
            self.remove(dib); punto = Dot(O, radius=0.1, color=COLOR_RESULTADO); self.add(punto)
            self.play(punto.animate.scale(1.8).set_color(COLOR_ESCALAR), run_time=0.3)
        self.wait(1.2)   # auditoría 2, H4: entre escenas, 1,2-1,5 s (sin pausa_media)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos vectores", "Two vectors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        pregunta = aviso("pregunta", tr("¿A qué puntos\\\\podemos llegar?", "Which points\\\\can we reach?"), font_size=32)
        pregunta.to_corner(UL, buff=0.35)   # Marcos, 2026-12-11: fuera de la cuadrícula (abajo a la derecha quedaba junto al punto del ejemplo)
        ejes = plano2d(); O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        s, t, k = ValueTracker(1), ValueTracker(1), ValueTracker(0)   # k: de b = (−1, 2) a (−2, −1)
        g0, g3 = ValueTracker(1), ValueTracker(1)                      # tamaño de cada coeficiente (se señalan creciendo)
        def bv(): return [(1 - k.get_value())*x + k.get_value()*y for x, y in zip(B_PL, B_RECTA)]
        def fin(): return [s.get_value()*x + t.get_value()*y for x, y in zip(A_PL, bv())]
        def tramos():
            sa = [s.get_value()*x for x in A_PL]
            g = VGroup()
            if abs(s.get_value()) > 0.04: g.add(flecha(O, p(sa), COLOR_A))
            if abs(t.get_value()) > 0.04: g.add(flecha(p(sa), p(fin()), COLOR_B))
            if np.linalg.norm(fin()) > 0.1 and abs(t.get_value()) > 0.04:   # con t = 0 el resultado taparía a 'a'
                g.add(flecha(O, p(fin()), COLOR_RESULTADO, 6))
            return g
        def formula():
            g = VGroup(num(s).scale(g0.get_value()), tx(r"\Vect{a}", COLOR_A), tx("+"), num(t).scale(g3.get_value()), tx(r"\Vect{b}", COLOR_B))
            fila(list(g), pegados=(0, 3)); g.move_to([-4.3, 1.55, 0])
            return VGroup(BackgroundRectangle(g, fill_opacity=0.9, buff=0.15), g)
        def dentro(q): return abs(q[0] - O[0]) <= 5.6 and abs(q[1] - O[1]) <= 2.8
        fa, fb = flecha(O, p(A_PL), COLOR_A), flecha(O, p(B_PL), COLOR_B)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), UP, buff=0.12)
        lb = tx(r"\Vect{b}", COLOR_B, 44).next_to(fb.get_end(), LEFT, buff=0.12)
        r2 = rotulo_r2(ejes)   # seguimos en ℝ²
        
        with self.voiceover(text=tr("""Tomemos ahora dos vectores, <bookmark mark='d'/> sin que ninguno sea múltiplo del otro.""",
                                    """Now let us take two vectors, <bookmark mark='d'/> neither of which is a scalar multiple of the other.""")) as tracker:
            self.play(Write(cabecera), FadeIn(ejes), FadeIn(r2), run_time=0.8)
            self.play(GrowArrow(fa), GrowArrow(fb), FadeIn(la), FadeIn(lb), FadeIn(pregunta), run_time=0.8)
            self.wait_until_bookmark("d")   # cada uno se estira en su recta, y las dos rectas son distintas
            self.play(Transform(fa, flecha(O, p([1.5*x for x in A_PL]), COLOR_A), rate_func=there_and_back_with_pause),
                      Transform(fb, flecha(O, p([1.5*x for x in B_PL]), COLOR_B), rate_func=there_and_back_with_pause), run_time=1.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con sus combinaciones lineales <bookmark mark='l'/> llegamos a cualquier punto del plano.<bookmark mark='v3'/>""",
                                    """With their linear combinations <bookmark mark='l'/> we can reach any point in the plane.""")) as tracker:
            dib = always_redraw(tramos); F = always_redraw(formula)
            pregunta.set_z_index(5)   # auditoría 2, H3: las flechas del barrido pasan por debajo de la tarjeta
            # barrido en zigzag por filas del resultado (x, y), que así no sale de la cuadrícula:
            # s = (y + 2x)/10, t = 4s − x (las flechas intermedias tampoco salen)
            def st(x, y): s_ = (y + 2*x)/10; return s_, 4*s_ - x
            s0, t0 = st(-6.5, -3); s.set_value(s0); t.set_value(t0)
            huella = rastro(lambda: p(fin()), cada=0.025, dentro=dentro)
            self.wait_until_bookmark("l")
            self.remove(fa, fb, la, lb)   # auditoría 2, H3: a y b siguen a la vista hasta que empieza el barrido
            self.add(dib, huella, F)   # sin FadeIn: always_redraw cambia de número de piezas
            for j, y_ in enumerate(np.linspace(-3, 3, 9)):
                xa, xb = (-6.5, 6.5) if j % 2 == 0 else (6.5, -6.5)
                s_, t_ = st(xa, y_); self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=0.2, rate_func=linear)
                s_, t_ = st(xb, y_); self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=0.75, rate_func=linear)
            huella.clear_updaters()
            color_plano = Rectangle(width=ejes.width, height=ejes.height, stroke_width=0, fill_color=COLOR_RESULTADO,
                                    fill_opacity=0.22).move_to(ejes)
            self.play(FadeIn(color_plano), FadeOut(huella), run_time=0.8)
            self.bring_to_front(pregunta)
        self.wait(0.8)
        
        P_EJ = [6, -2]   # = 1·a + (−2)·b
        punto = Dot(p(P_EJ), radius=0.11, color=COLOR_ESCALAR)
        coord = tx(r"(6,\,-2)", COLOR_ESCALAR, 36).next_to(punto, DOWN, buff=0.18)   # debajo del punto: ni la resultante ni −2b lo tapan
        with self.voiceover(text=tr("""Por ejemplo, al punto de coordenadas seis y menos dos llegamos con <bookmark mark='u'/> el primer vector <bookmark mark='d'/> menos dos veces el segundo.<bookmark mark='v2'/>""",
                                    """For example, to reach the point with coordinates six and minus two, we take <bookmark mark='u'/> the first vector <bookmark mark='d'/> minus twice the second.<bookmark mark='v3'/>""")) as tracker:
            # Marcos, 2026-12-04: en «A este punto» solo destaca el punto; a y b, los de partida, atenuados.
            # «el primer vector»: a desde el origen (y la fórmula); «menos dos veces el segundo»: b desde el origen se
            # estira a −2b y después se traslada a la punta de a (paralelogramo), que llega al punto; entonces la resultante.
            fa0, fb0 = flecha(O, p(A_PL), COLOR_A).set_opacity(0.3), flecha(O, p(B_PL), COLOR_B).set_opacity(0.3)
            self.play(FadeOut(color_plano), FadeOut(dib), FadeOut(F), FadeIn(fa0), FadeIn(fb0),
                      GrowFromCenter(punto), FadeIn(coord), run_time=0.8)
            self.play(punto.animate.scale(1.6), rate_func=there_and_back, run_time=0.6)
            s.set_value(1); t.set_value(0)
            self.wait_until_bookmark("u")
            self.add(F)   # always_redraw: sin FadeIn
            self.play(fa0.animate.set_opacity(1), g0.animate.set_value(1.3), run_time=0.3)
            self.wait_until_bookmark("d")
            m2b = [-2*x for x in B_PL]
            self.play(g0.animate.set_value(1), g3.animate.set_value(1.3), t.animate.set_value(-2),
                      Transform(fb0, flecha(O, p(m2b), COLOR_B)), run_time=1.0)
            self.play(fb0.animate.shift(p(A_PL) - O), run_time=0.8)
            res = flecha(O, p(P_EJ), COLOR_RESULTADO, 6)
            self.play(GrowArrow(res), run_time=0.5)
            dib = always_redraw(tramos)   # nueva: la anterior quedó congelada tras su FadeOut
            self.remove(fa0, fb0, res); self.add(dib)   # la misma imagen, ya con la cadena viva (s = 1, t = −2)
        self.wait(2.0)   # retoque 1: un segundo más con la resultante en el punto
        
        recta_a = DashedLine(p([-1.75*x for x in A_PL]), p([1.75*x for x in A_PL]), color=COLOR_A, stroke_width=3)
        with self.voiceover(text=tr("""En cambio, si el segundo vector es múltiplo del primero, <bookmark mark='s'/> ambos caen en la misma recta, <bookmark mark='r'/> y sus combinaciones lineales <bookmark mark='t'/> no salen de ella.""",
                                    """On the other hand, if the second vector is a scalar multiple of the first, <bookmark mark='s'/> both lie on the same line, <bookmark mark='r'/> and their linear combinations <bookmark mark='t'/> do not leave it.""")) as tracker:
            # Marcos, 2026-12-04: un vector es la flecha desde el origen; la cadena (truco del paralelogramo) solo para sumar.
            # Primero a y b desde el origen; b pasa a ser múltiplo de a (sentido opuesto) y la cadena vuelve en «sus combinaciones».
            fa_o = flecha(O, p(A_PL), COLOR_A); fb_o = always_redraw(lambda: flecha(O, p(bv()), COLOR_B))
            self.play(FadeOut(punto), FadeOut(coord), FadeOut(dib), FadeOut(F), FadeIn(fa_o), FadeIn(fb_o), run_time=0.6)
            g3.set_value(1); s.set_value(1); t.set_value(1)
            self.wait_until_bookmark("s")
            self.play(k.animate.set_value(1), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(Create(recta_a), run_time=0.8)
            self.wait_until_bookmark("t")
            dib = always_redraw(tramos); self.remove(fa_o, fb_o); self.add(dib, F)   # always_redraw: sin FadeIn
            huella = rastro(lambda: p(fin()), cada=0.03, dentro=dentro); self.add(huella)
            for s_, t_ in ((1.2, -1.0), (-1.0, 1.0), (-1.2, -1.0), (1.0, 1.0)):
                self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=1.0)
            huella.clear_updaters()
        self.wait(1.5)   # auditoría 2, H4

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("En el espacio", "In space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        self.add_fixed_in_frame_mobjects(cabecera); self.remove(cabecera)
        self.set_camera_orientation(phi=68*DEGREES, theta=-135*DEGREES, zoom=ZOOM_3D, frame_center=CENTRO_3D)
        ejes = espacio3d()
        s, t = ValueTracker(1), ValueTracker(0)
        def fin(): return [s.get_value()*x + t.get_value()*y for x, y in zip(U3, V3)]
        def p3(v): return ejes.c2p(*v)
        pto = lambda q, radius, color: Dot3D(q, radius=radius, color=color, resolution=(4, 4))
        
        with self.voiceover(text=tr("""Con vectores de tres componentes ocurre lo mismo. <bookmark mark='u'/> Las combinaciones lineales de un vector forman una recta que pasa por el origen.""",
                                    """With vectors of three components the same thing happens. <bookmark mark='u'/> The linear combinations of one vector form a line through the origin.""")) as tracker:
            self.play(Write(cabecera), Create(ejes), run_time=1.2)
            self.begin_ambient_camera_rotation(rate=0.05)
            self.wait_until_bookmark("u")
            fu = always_redraw(lambda: flecha3d(ejes, [s.get_value()*x for x in U3], COLOR_A))
            self.add(fu)
            huella = rastro(lambda: p3(fin()), COLOR_A, cada=0.06, dot=pto); self.add(huella)
            for v_ in (2.2, -2.2, 1.0):
                self.play(s.animate.set_value(v_), run_time=1.4)
            huella.clear_updaters()
            recta = Line3D(p3([-2.4*x for x in U3]), p3([2.4*x for x in U3]), color=COLOR_A, thickness=0.03)
            self.play(FadeIn(recta), FadeOut(huella), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con dos vectores, <bookmark mark='v'/> si ninguno es múltiplo del otro, <bookmark mark='p'/> las combinaciones lineales forman un plano que pasa por el origen.<bookmark mark='v3'/>""",
                                    """With two vectors, <bookmark mark='v'/> if neither is a scalar multiple of the other, <bookmark mark='p'/> the linear combinations form a plane through the origin.""")) as tracker:
            self.wait_until_bookmark("v")
            fv = flecha3d(ejes, V3, COLOR_B)
            self.play(FadeIn(fv), run_time=0.6)
            self.wait_until_bookmark("p")
            # Marcos, 2026-12-04: como en el plano, se ve la suma (s·u desde el origen, t·v en su punta, el resultado en blanco)
            self.remove(fu)
            def suma3d():
                su = [s.get_value()*x for x in U3]
                return VGroup(flecha3d(ejes, su, COLOR_A), flecha3d_de(ejes, su, [t.get_value()*y for y in V3], COLOR_B),
                              flecha3d(ejes, fin(), COLOR_RESULTADO))
            s.set_value(1); t.set_value(0); fr = always_redraw(suma3d); self.add(fr)
            self.play(FadeOut(fv), t.animate.set_value(1), run_time=0.8)     # un ejemplo: u + v
            self.wait(0.4)
            # auditoría 2, H1: barrido hasta ±1,35, el lado del plano (con ±1,6 las flechas salían por abajo)
            self.play(s.animate.set_value(-1.35), t.animate.set_value(-1.35), run_time=0.8)
            huella = rastro(lambda: p3(fin()), cada=0.025, dot=pto); self.add(huella)
            for j, t_ in enumerate(np.linspace(-1.35, 1.35, 9)):
                self.play(t.animate.set_value(t_), run_time=0.12)
                self.play(s.animate.set_value(1.35 if j % 2 == 0 else -1.35), run_time=0.5, rate_func=linear)
            huella.clear_updaters()
            plano = plano3d(ejes, U3, V3)
            self.play(FadeIn(plano), FadeOut(huella), FadeOut(fr), FadeOut(recta), run_time=1.0)
            fu = flecha3d(ejes, U3, COLOR_A); fv = flecha3d(ejes, V3, COLOR_B); self.add(fu, fv)
        self.wait(0.6)
        
        # H5: el giro, con su frase (de canto: véase CANTO)
        self.stop_ambient_camera_rotation()
        # Marcos, 2026-12-13: «pues ambos son puntos del plano», para recordar que el vector es el punto, no la flecha
        # (L01-V03; tarjeta en Studio). Sin animación en «puntos»: de canto no se ve bien (la marca p queda sin usar)
        with self.voiceover(text=tr("""Si miramos de canto estas combinaciones lineales, <bookmark mark='c'/> vemos que forman un plano que contiene <bookmark mark='d'/> a los dos vectores, pues ambos son <bookmark mark='p'/> puntos del plano.""",
                                    """Seen edge-on, <bookmark mark='c'/> these linear combinations form a plane that contains <bookmark mark='d'/> the two vectors, since both are <bookmark mark='p'/> points of the plane.<bookmark mark='v2'/>""")) as tracker:
            self.move_camera(**CANTO, zoom=ZOOM_3D*1.3, frame_center=[0, 0, 0.45], run_time=2.0)   # retoque 2: más cerca
            self.wait_until_bookmark("d")
            self.play(*[f_.animate.scale(1.15, about_point=ejes.c2p(0, 0, 0)) for f_ in (fu, fv)], rate_func=there_and_back, run_time=0.8)
        self.wait(1.2)   # auditoría 2, H1 y H4: la escena acaba de canto (la 4 empieza así); al volver, el plano tapaba la cabecera

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un tercer vector", "A third vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        self.add_fixed_in_frame_mobjects(cabecera); self.remove(cabecera)
        # toda la escena de canto o casi de canto (Marcos, 2026-12-04): el plano es una franja y el tercer vector sale de ella
        self.set_camera_orientation(**CANTO, zoom=ZOOM_3D*1.3, frame_center=[0, 0, 0.45])   # de canto, más cerca
        ejes = espacio3d(zmax=2.2)   # retoque 4: eje vertical más corto, para que en los vaivenes no cruce la cabecera
        O3 = ejes.c2p(0, 0, 0)
        plano = plano3d(ejes, U3, V3)
        fu, fv = flecha3d(ejes, U3, COLOR_A), flecha3d(ejes, V3, COLOR_B)
        fw = flecha3d(ejes, W_FUERA, COLOR_C)
        MULT = (1, 2, -1, -2)   # cada plano paralelo pasa por la punta de un múltiplo del tercer vector (Marcos, 2026-12-04)
        copias = VGroup(*[plano3d(ejes, U3, V3, opacidad=0.2).shift(ejes.c2p(*[c*x for x in W_FUERA]) - O3) for c in MULT])
        multiplos = VGroup(*[flecha3d(ejes, [c*x for x in W_FUERA], COLOR_C).set_opacity(0.6) for c in MULT[1:]])
        def vaiven():
            """De canto a casi de canto y vuelta: se aprecia que son planos y no líneas."""
            self.move_camera(phi=CANTO["phi"] + 16*DEGREES, theta=CANTO["theta"], run_time=1.6)
            self.move_camera(**CANTO, run_time=1.6)
        
        self.play(Write(cabecera), FadeIn(ejes), FadeIn(plano), FadeIn(fu), FadeIn(fv), run_time=1.0)
        with self.voiceover(text=tr("""Añadamos <bookmark mark='w'/> un tercer vector que no es combinación lineal de los otros dos: <bookmark mark='f'/> no está en su plano.<bookmark mark='v2'/>""",
                                    """Let us add <bookmark mark='w'/> a third vector that is not a linear combination of the other two: <bookmark mark='f'/> it is not in their plane.""")) as tracker:
            self.wait_until_bookmark("w")
            self.play(FadeIn(fw), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(fw.animate.scale(1.15, about_point=O3), rate_func=there_and_back, run_time=0.8)
        vaiven()
        
        with self.voiceover(text=tr("""Con él podemos salir del plano, <bookmark mark='s'/> y las combinaciones lineales de los tres vectores llenan todo el espacio.""",
                                    """With it we can leave the plane, <bookmark mark='s'/> and the linear combinations of the three vectors fill the whole space.""")) as tracker:
            self.play(FadeIn(copias[0]), run_time=0.6)                       # el plano por la punta del tercer vector
            self.play(FadeIn(multiplos[0]), FadeIn(copias[1]), run_time=0.6)  # 2w
            self.wait_until_bookmark("s")
            for m_, c_ in zip(multiplos[1:], copias[2:]):                    # −w, −2w
                self.play(FadeIn(m_), FadeIn(c_), run_time=0.6)
            self.play(*[c_.animate.set_fill(opacity=0.32) for c_ in copias], rate_func=there_and_back, run_time=1.0)
        self.wait(1.0)
        
        # el tercer vector como suma de los otros dos, en una vista oblicua donde se ve; después, de canto: dentro de la franja
        fw_d = flecha3d(ejes, W_DENTRO, COLOR_C)
        copia_v = flecha3d(ejes, V3, COLOR_B)
        with self.voiceover(text=tr("""En cambio, si el tercer vector es combinación lineal de los otros dos, <bookmark mark='c'/> está en su plano, <bookmark mark='e'/> y no salimos de él.""",
                                    """On the other hand, if the third vector is a linear combination of the other two, <bookmark mark='c'/> it is in their plane, <bookmark mark='e'/> and we do not leave it.""")) as tracker:
            self.play(FadeOut(copias), FadeOut(multiplos), FadeOut(fw), run_time=0.5)
            self.move_camera(phi=68*DEGREES, theta=-135*DEGREES, zoom=ZOOM_3D*0.85, frame_center=CENTRO_3D, run_time=1.4)
            self.add(copia_v)
            self.play(copia_v.animate.shift(ejes.c2p(*U3) - O3), run_time=0.8)   # punta con cola
            self.play(FadeIn(fw_d), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeOut(copia_v), run_time=0.3)
            self.move_camera(**CANTO, zoom=ZOOM_3D*1.3, frame_center=[0, 0, 0.45], run_time=1.6)
            self.wait_until_bookmark("e")
            self.play(plano.animate.set_fill(opacity=0.75), rate_func=there_and_back, run_time=1.0)
        vaiven()   # auditoría 2, H4: sin más espera

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo
        self.stop_ambient_camera_rotation(); self.set_camera_orientation(phi=0, theta=-90*DEGREES, zoom=1)

        self.creditos()
        cabecera = Tex(tr("Con más componentes", "With more components"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        v5 = IntegerMatrix([[x] for x in V5], v_buff=0.62, left_bracket="(", right_bracket=")").scale(0.95)
        v5.get_entries().set_color(COLOR_A)
        v5.move_to([-4.2, 0.55, 0])
        r1 = Tex(tr(r"1 vector $\to$ una recta", r"1 vector $\to$ a line"), font_size=44)
        r2 = Tex(tr(r"2 vectores $\to$ un plano", r"2 vectors $\to$ a plane"), font_size=44)
        r3 = Tex(tr(r"3 vectores $\to$ un espacio tridimensional", r"3 vectors $\to$ a three-dimensional space"), font_size=44)   # Marcos, 2026-12-04
        r4 = MathTex(r"\vdots", font_size=44)   # se puede seguir (Marcos, 2026-12-04; la voz no lo dice)
        VGroup(r1, r2, r3).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([1.6, 0.55, 0])
        r4.next_to(r3, DOWN, buff=0.25).set_x(r3.get_left()[0] + 0.12)   # bajo los números de vectores
        # I4: la condición, escrita (la idea central del vídeo)
        c1 = Tex(tr("Cada vector nuevo añade una dirección", "Each new vector adds a direction"), font_size=42)
        c2 = Tex(tr("si no es combinación lineal de los anteriores", "if it is not a linear combination of the previous ones"),
                 font_size=42).set_color(COLOR_ESCALAR)
        VGroup(c1, c2).arrange(DOWN, buff=0.3).move_to([0, -2.3, 0])
        
        with self.voiceover(text=tr("""No podemos dibujar los vectores de más de tres componentes, <bookmark mark='i'/> pero la idea es la misma.<bookmark mark='v2'/>""",
                                    """We cannot draw vectors with more than three components, <bookmark mark='i'/> but the idea is the same.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), FadeIn(v5), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(r1), run_time=0.5)
            self.play(FadeIn(r2), run_time=0.5)
            self.play(FadeIn(r3), run_time=0.5)
            self.play(FadeIn(r4), run_time=0.4)
        self.wait(1.5)   # auditoría 2, H6: tiempo para leer los tres rótulos
        
        with self.voiceover(text=tr("""Cada vector nuevo añade una dirección, <bookmark mark='c'/> siempre que no sea combinación lineal de los anteriores.<bookmark mark='v3'/>""",
                                    """Each new vector adds a direction, <bookmark mark='c'/> as long as it is not a linear combination of the previous ones.""")) as tracker:
            self.play(FadeIn(c1), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(c2), run_time=0.6)
        self.wait(1.5)   # auditoría 2, H4

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # I4: figuras mayores, rótulos a 36 pt, la condición debajo. Las figuras quedan en su orden (punto, recta, plano,
        # espacio) y cada una aparece en su palabra (la voz nombra antes la recta que el punto)
        xs = (-5.0, -1.68, 1.62, 4.75)   # retoque 3: algo menores y con aire, lejos del sello
        figs = [figura(tp, [x, 0.75, 0], esc=0.68) for tp, x in zip(("punto", "recta", "plano", "espacio"), xs)]
        textos = (tr("vector nulo", "zero vector"), tr("un vector", "one vector"), tr("dos vectores", "two vectors"), tr("tres vectores", "three vectors"))
        dan = (tr("un punto", "a point"), tr("una recta", "a line"), tr("un plano", "a plane"), tr("todo el espacio", "the whole space"))
        rots = [VGroup(Tex(a_, font_size=36).set_color(GRAY_B), Tex(b_, font_size=36)).arrange(DOWN, buff=0.18).move_to([x, -1.2, 0])
                for a_, b_, x in zip(textos, dan, xs)]
        cond = Tex(tr("Cada vector nuevo añade una dirección", "Each new vector adds a direction"), font_size=36)
        cond2 = Tex(tr("si no es combinación lineal de los anteriores", "if it is not a linear combination of the previous ones"),
                    font_size=36).set_color(COLOR_ESCALAR)
        VGroup(cond, cond2).arrange(DOWN, buff=0.2).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""Resumamos. Las combinaciones lineales de un vector <bookmark mark='r'/> forman una recta que pasa por el origen; las del vector nulo, <bookmark mark='n'/> un solo punto. Con dos vectores <bookmark mark='p'/> podemos obtener un plano, y con tres, <bookmark mark='e'/> todo el espacio.<bookmark mark='v2'/>""",
                                    """Let us sum up. The linear combinations of one vector <bookmark mark='r'/> form a line through the origin; those of the zero vector form <bookmark mark='n'/> a single point. With two vectors <bookmark mark='p'/> we can get a plane, and with three, <bookmark mark='e'/> the whole space.<bookmark mark='v3'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            for m, j in zip("rnpe", (1, 0, 2, 3)):
                self.wait_until_bookmark(m)
                self.play(FadeIn(figs[j]), FadeIn(rots[j]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada vector nuevo solo añade una dirección <bookmark mark='c'/> si no es combinación lineal de los anteriores.""",
                                    """Each new vector only adds a direction <bookmark mark='c'/> if it is not a linear combination of the previous ones.""")) as tracker:
            self.play(FadeIn(cond), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(cond2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos una forma compacta de escribir una combinación lineal: el producto de una matriz por un vector.<bookmark mark='v2'/>""",
                                    """In the next video we will see a compact way of writing a linear combination: the product of a matrix and a vector.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V04_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V04_E01_UnVector(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46, include_underline=False).set_color(COLOR_TITULO)   # Marcos, 2026-12-11: sin la línea, que distrae de la recta
        ilustra = aviso("ilustra").to_corner(DR, buff=0.35)
        ejes = plano2d(); O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        s = ValueTracker(1)
        modo = {"nulo": False}
        def punta(): return O if modo["nulo"] else p([s.get_value()*x for x in A_PL])
        def dibujo():
            if modo["nulo"] or abs(s.get_value()) < 0.04:
                return Dot(O, radius=0.1, color=COLOR_RESULTADO if modo["nulo"] else COLOR_A)
            return flecha(O, punta(), COLOR_A)
        def formula():
            # I1 (auditoría 1): con el vector nulo, «1,4 · 0» (pegado se leía 1,40)
            if modo["nulo"]:
                g = VGroup(num(s), tx(r"\cdot"), tx(r"\Vect{0}", COLOR_RESULTADO)); fila(list(g))
            else:
                g = VGroup(num(s), tx(r"\Vect{a}", COLOR_A)); fila(list(g), pegados=(0,))
            g.move_to([-4.7, 1.55, 0])
            return VGroup(BackgroundRectangle(g, fill_opacity=0.9, buff=0.15), g)
        fa = flecha(O, p(A_PL), COLOR_A)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), UP, buff=0.12)
        multiplos = Tex(tr(r"múltiplos de $\Vect{a}$", r"multiples of $\Vect{a}$"), tex_template=myTemplate, font_size=36)
        multiplos.next_to([-4.7, 1.55, 0], DOWN, buff=0.6)
        multiplos_fondo = VGroup(BackgroundRectangle(multiplos, fill_opacity=0.9, buff=0.1), multiplos)
        r2 = rotulo_r2(ejes)
        
        with self.voiceover(text=tr("""En este vídeo veremos la forma geométrica del conjunto de todas las combinaciones lineales de uno, de dos y de tres vectores.<bookmark mark='v3'/>""",
                                    """In this video we will see the shape formed by all the linear combinations of one, two or three vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.play(FadeIn(ejes), FadeIn(ilustra), run_time=0.8)
        self.wait(0.8)
        
        # dónde empezamos: ℝ² (Marcos, 2026-12-04), con las palabras de la escena 3 («Con vectores de tres componentes...»)
        with self.voiceover(text=tr("""Empecemos con <bookmark mark='d'/> vectores de dos componentes, que se dibujan en el plano.""",
                                    """Let us start with <bookmark mark='d'/> vectors of two components, which are drawn in the plane.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(r2), run_time=0.6)
        self.wait(0.6)
        
        # «no nulo» (Marcos, 2026-12-04); «múltiplos», con su rótulo, en su palabra; sin rastro todavía
        with self.voiceover(text=tr("""Tomemos un solo vector no nulo. <bookmark mark='p'/> Sus combinaciones lineales son los productos de ese vector por un número: <bookmark mark='m'/> son sus múltiplos.<bookmark mark='v2'/>""",
                                    """Let us take a single nonzero vector. <bookmark mark='p'/> Its linear combinations are the products of that vector by a number: <bookmark mark='m'/> they are its scalar multiples.""")) as tracker:
            self.play(GrowArrow(fa), FadeIn(la), run_time=0.8)
            self.wait_until_bookmark("p")
            self.remove(fa)
            F = always_redraw(formula); dib = always_redraw(dibujo)
            self.add(dib, F)
            self.play(FadeOut(la), run_time=0.3)
            for v_ in (1.6, 0.5, -1.0):
                self.play(s.animate.set_value(v_), run_time=0.8 + 0.4*abs(v_ - s.get_value()))
            self.wait_until_bookmark("m")
            self.play(FadeIn(multiplos_fondo), run_time=0.5)
        self.wait(0.6)
        
        # H2: los puntos, en su frase
        with self.voiceover(text=tr("""Marquemos con un punto cada uno.<bookmark mark='v2'/>""",
                                    """Let us mark each one with a point.""")) as tracker:
            huella = rastro(punta, COLOR_A); self.add(huella)
            for v_ in (-1.6, 1.0, 1.75, -1.75, 1.0):
                self.play(s.animate.set_value(v_), run_time=0.6 + 0.35*abs(v_ - s.get_value()))
            huella.clear_updaters()
        self.wait(0.4)
        
        recta = Line(p([-1.75*x for x in A_PL]), p([1.75*x for x in A_PL]), color=COLOR_A, stroke_width=5)
        origen = Dot(O, radius=0.11, color=COLOR_ESCALAR)
        with self.voiceover(text=tr("""Todos esos puntos forman <bookmark mark='r'/> una recta que pasa <bookmark mark='o'/> por el origen.<bookmark mark='v2'/>""",
                                    """All those points form <bookmark mark='r'/> a line through <bookmark mark='o'/> the origin.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(Create(recta), FadeOut(huella), run_time=1.0)
            self.wait_until_bookmark("o")
            self.play(GrowFromCenter(origen), run_time=0.4)
            self.play(origen.animate.scale(1.6), rate_func=there_and_back, run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pasa por el origen porque con el coeficiente cero <bookmark mark='c'/> obtenemos el vector nulo.<bookmark mark='v2'/>""",
                                    """It goes through the origin because with coefficient zero <bookmark mark='c'/> we get the zero vector.""")) as tracker:
            # Marcos, 2026-12-13: el coeficiente llega a cero con «coeficiente cero» y en «obtenemos el vector nulo» se
            # señala 0·a arriba a la izquierda (crece en amarillo y se sostiene hasta el final de la frase)
            self.play(FadeOut(origen), run_time=0.3)
            self.play(s.animate.set_value(0), run_time=max(0.6, tracker.time_until_bookmark("c")))
            s.set_value(0); self.remove(F); F0 = formula(); self.add(F0)
            F0_fin = F0.copy()
            self.wait_until_bookmark("c")
            self.play(F0[1].animate.scale(1.3, about_edge=UL).set_color(COLOR_ESCALAR),
                      F0[0].animate.scale(1.3, about_edge=UL), run_time=0.25)
        self.wait(0.3)
        self.play(Transform(F0, F0_fin), run_time=0.25)
        self.remove(F0); self.add(F)
        self.wait(0.4)   # pausa breve antes del caso especial
        
        multiplos_0 = Tex(tr(r"múltiplos de $\Vect{0}$", r"multiples of $\Vect{0}$"), tex_template=myTemplate, font_size=36).move_to(multiplos)
        with self.voiceover(text=tr("""El vector nulo es un caso especial. <bookmark mark='n'/> Todos sus múltiplos son el vector nulo, así que sus combinaciones lineales forman un solo punto: <bookmark mark='u'/> el origen.<bookmark mark='v3'/>""",
                                    """The zero vector is a special case. <bookmark mark='n'/> All its scalar multiples are the zero vector, so its linear combinations form a single point: <bookmark mark='u'/> the origin.""")) as tracker:
            self.play(FadeOut(recta), run_time=0.5)
            s.set_value(1); modo["nulo"] = True
            self.play(FadeTransform(multiplos, multiplos_0), run_time=0.5)
            self.wait_until_bookmark("n")
            for v_ in (1.6, -1.2, 1.4):
                self.play(s.animate.set_value(v_), run_time=0.9)
            self.wait_until_bookmark("u")
            self.remove(dib); punto = Dot(O, radius=0.1, color=COLOR_RESULTADO); self.add(punto)
            self.play(punto.animate.scale(1.8).set_color(COLOR_ESCALAR), run_time=0.3)
        self.wait(1.2)   # auditoría 2, H4: entre escenas, 1,2-1,5 s (sin pausa_media)

class L02_V04_E02_DosVectores(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos vectores", "Two vectors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        pregunta = aviso("pregunta", tr("¿A qué puntos\\\\podemos llegar?", "Which points\\\\can we reach?"), font_size=32)
        pregunta.to_corner(UL, buff=0.35)   # Marcos, 2026-12-11: fuera de la cuadrícula (abajo a la derecha quedaba junto al punto del ejemplo)
        ejes = plano2d(); O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        s, t, k = ValueTracker(1), ValueTracker(1), ValueTracker(0)   # k: de b = (−1, 2) a (−2, −1)
        g0, g3 = ValueTracker(1), ValueTracker(1)                      # tamaño de cada coeficiente (se señalan creciendo)
        def bv(): return [(1 - k.get_value())*x + k.get_value()*y for x, y in zip(B_PL, B_RECTA)]
        def fin(): return [s.get_value()*x + t.get_value()*y for x, y in zip(A_PL, bv())]
        def tramos():
            sa = [s.get_value()*x for x in A_PL]
            g = VGroup()
            if abs(s.get_value()) > 0.04: g.add(flecha(O, p(sa), COLOR_A))
            if abs(t.get_value()) > 0.04: g.add(flecha(p(sa), p(fin()), COLOR_B))
            if np.linalg.norm(fin()) > 0.1 and abs(t.get_value()) > 0.04:   # con t = 0 el resultado taparía a 'a'
                g.add(flecha(O, p(fin()), COLOR_RESULTADO, 6))
            return g
        def formula():
            g = VGroup(num(s).scale(g0.get_value()), tx(r"\Vect{a}", COLOR_A), tx("+"), num(t).scale(g3.get_value()), tx(r"\Vect{b}", COLOR_B))
            fila(list(g), pegados=(0, 3)); g.move_to([-4.3, 1.55, 0])
            return VGroup(BackgroundRectangle(g, fill_opacity=0.9, buff=0.15), g)
        def dentro(q): return abs(q[0] - O[0]) <= 5.6 and abs(q[1] - O[1]) <= 2.8
        fa, fb = flecha(O, p(A_PL), COLOR_A), flecha(O, p(B_PL), COLOR_B)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), UP, buff=0.12)
        lb = tx(r"\Vect{b}", COLOR_B, 44).next_to(fb.get_end(), LEFT, buff=0.12)
        r2 = rotulo_r2(ejes)   # seguimos en ℝ²
        
        with self.voiceover(text=tr("""Tomemos ahora dos vectores, <bookmark mark='d'/> sin que ninguno sea múltiplo del otro.""",
                                    """Now let us take two vectors, <bookmark mark='d'/> neither of which is a scalar multiple of the other.""")) as tracker:
            self.play(Write(cabecera), FadeIn(ejes), FadeIn(r2), run_time=0.8)
            self.play(GrowArrow(fa), GrowArrow(fb), FadeIn(la), FadeIn(lb), FadeIn(pregunta), run_time=0.8)
            self.wait_until_bookmark("d")   # cada uno se estira en su recta, y las dos rectas son distintas
            self.play(Transform(fa, flecha(O, p([1.5*x for x in A_PL]), COLOR_A), rate_func=there_and_back_with_pause),
                      Transform(fb, flecha(O, p([1.5*x for x in B_PL]), COLOR_B), rate_func=there_and_back_with_pause), run_time=1.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con sus combinaciones lineales <bookmark mark='l'/> llegamos a cualquier punto del plano.<bookmark mark='v3'/>""",
                                    """With their linear combinations <bookmark mark='l'/> we can reach any point in the plane.""")) as tracker:
            dib = always_redraw(tramos); F = always_redraw(formula)
            pregunta.set_z_index(5)   # auditoría 2, H3: las flechas del barrido pasan por debajo de la tarjeta
            # barrido en zigzag por filas del resultado (x, y), que así no sale de la cuadrícula:
            # s = (y + 2x)/10, t = 4s − x (las flechas intermedias tampoco salen)
            def st(x, y): s_ = (y + 2*x)/10; return s_, 4*s_ - x
            s0, t0 = st(-6.5, -3); s.set_value(s0); t.set_value(t0)
            huella = rastro(lambda: p(fin()), cada=0.025, dentro=dentro)
            self.wait_until_bookmark("l")
            self.remove(fa, fb, la, lb)   # auditoría 2, H3: a y b siguen a la vista hasta que empieza el barrido
            self.add(dib, huella, F)   # sin FadeIn: always_redraw cambia de número de piezas
            for j, y_ in enumerate(np.linspace(-3, 3, 9)):
                xa, xb = (-6.5, 6.5) if j % 2 == 0 else (6.5, -6.5)
                s_, t_ = st(xa, y_); self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=0.2, rate_func=linear)
                s_, t_ = st(xb, y_); self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=0.75, rate_func=linear)
            huella.clear_updaters()
            color_plano = Rectangle(width=ejes.width, height=ejes.height, stroke_width=0, fill_color=COLOR_RESULTADO,
                                    fill_opacity=0.22).move_to(ejes)
            self.play(FadeIn(color_plano), FadeOut(huella), run_time=0.8)
            self.bring_to_front(pregunta)
        self.wait(0.8)
        
        P_EJ = [6, -2]   # = 1·a + (−2)·b
        punto = Dot(p(P_EJ), radius=0.11, color=COLOR_ESCALAR)
        coord = tx(r"(6,\,-2)", COLOR_ESCALAR, 36).next_to(punto, DOWN, buff=0.18)   # debajo del punto: ni la resultante ni −2b lo tapan
        with self.voiceover(text=tr("""Por ejemplo, al punto de coordenadas seis y menos dos llegamos con <bookmark mark='u'/> el primer vector <bookmark mark='d'/> menos dos veces el segundo.<bookmark mark='v2'/>""",
                                    """For example, to reach the point with coordinates six and minus two, we take <bookmark mark='u'/> the first vector <bookmark mark='d'/> minus twice the second.<bookmark mark='v3'/>""")) as tracker:
            # Marcos, 2026-12-04: en «A este punto» solo destaca el punto; a y b, los de partida, atenuados.
            # «el primer vector»: a desde el origen (y la fórmula); «menos dos veces el segundo»: b desde el origen se
            # estira a −2b y después se traslada a la punta de a (paralelogramo), que llega al punto; entonces la resultante.
            fa0, fb0 = flecha(O, p(A_PL), COLOR_A).set_opacity(0.3), flecha(O, p(B_PL), COLOR_B).set_opacity(0.3)
            self.play(FadeOut(color_plano), FadeOut(dib), FadeOut(F), FadeIn(fa0), FadeIn(fb0),
                      GrowFromCenter(punto), FadeIn(coord), run_time=0.8)
            self.play(punto.animate.scale(1.6), rate_func=there_and_back, run_time=0.6)
            s.set_value(1); t.set_value(0)
            self.wait_until_bookmark("u")
            self.add(F)   # always_redraw: sin FadeIn
            self.play(fa0.animate.set_opacity(1), g0.animate.set_value(1.3), run_time=0.3)
            self.wait_until_bookmark("d")
            m2b = [-2*x for x in B_PL]
            self.play(g0.animate.set_value(1), g3.animate.set_value(1.3), t.animate.set_value(-2),
                      Transform(fb0, flecha(O, p(m2b), COLOR_B)), run_time=1.0)
            self.play(fb0.animate.shift(p(A_PL) - O), run_time=0.8)
            res = flecha(O, p(P_EJ), COLOR_RESULTADO, 6)
            self.play(GrowArrow(res), run_time=0.5)
            dib = always_redraw(tramos)   # nueva: la anterior quedó congelada tras su FadeOut
            self.remove(fa0, fb0, res); self.add(dib)   # la misma imagen, ya con la cadena viva (s = 1, t = −2)
        self.wait(2.0)   # retoque 1: un segundo más con la resultante en el punto
        
        recta_a = DashedLine(p([-1.75*x for x in A_PL]), p([1.75*x for x in A_PL]), color=COLOR_A, stroke_width=3)
        with self.voiceover(text=tr("""En cambio, si el segundo vector es múltiplo del primero, <bookmark mark='s'/> ambos caen en la misma recta, <bookmark mark='r'/> y sus combinaciones lineales <bookmark mark='t'/> no salen de ella.""",
                                    """On the other hand, if the second vector is a scalar multiple of the first, <bookmark mark='s'/> both lie on the same line, <bookmark mark='r'/> and their linear combinations <bookmark mark='t'/> do not leave it.""")) as tracker:
            # Marcos, 2026-12-04: un vector es la flecha desde el origen; la cadena (truco del paralelogramo) solo para sumar.
            # Primero a y b desde el origen; b pasa a ser múltiplo de a (sentido opuesto) y la cadena vuelve en «sus combinaciones».
            fa_o = flecha(O, p(A_PL), COLOR_A); fb_o = always_redraw(lambda: flecha(O, p(bv()), COLOR_B))
            self.play(FadeOut(punto), FadeOut(coord), FadeOut(dib), FadeOut(F), FadeIn(fa_o), FadeIn(fb_o), run_time=0.6)
            g3.set_value(1); s.set_value(1); t.set_value(1)
            self.wait_until_bookmark("s")
            self.play(k.animate.set_value(1), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(Create(recta_a), run_time=0.8)
            self.wait_until_bookmark("t")
            dib = always_redraw(tramos); self.remove(fa_o, fb_o); self.add(dib, F)   # always_redraw: sin FadeIn
            huella = rastro(lambda: p(fin()), cada=0.03, dentro=dentro); self.add(huella)
            for s_, t_ in ((1.2, -1.0), (-1.0, 1.0), (-1.2, -1.0), (1.0, 1.0)):
                self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=1.0)
            huella.clear_updaters()
        self.wait(1.5)   # auditoría 2, H4

class L02_V04_E03_Espacio(MiEscena3DConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("En el espacio", "In space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        self.add_fixed_in_frame_mobjects(cabecera); self.remove(cabecera)
        self.set_camera_orientation(phi=68*DEGREES, theta=-135*DEGREES, zoom=ZOOM_3D, frame_center=CENTRO_3D)
        ejes = espacio3d()
        s, t = ValueTracker(1), ValueTracker(0)
        def fin(): return [s.get_value()*x + t.get_value()*y for x, y in zip(U3, V3)]
        def p3(v): return ejes.c2p(*v)
        pto = lambda q, radius, color: Dot3D(q, radius=radius, color=color, resolution=(4, 4))
        
        with self.voiceover(text=tr("""Con vectores de tres componentes ocurre lo mismo. <bookmark mark='u'/> Las combinaciones lineales de un vector forman una recta que pasa por el origen.""",
                                    """With vectors of three components the same thing happens. <bookmark mark='u'/> The linear combinations of one vector form a line through the origin.""")) as tracker:
            self.play(Write(cabecera), Create(ejes), run_time=1.2)
            self.begin_ambient_camera_rotation(rate=0.05)
            self.wait_until_bookmark("u")
            fu = always_redraw(lambda: flecha3d(ejes, [s.get_value()*x for x in U3], COLOR_A))
            self.add(fu)
            huella = rastro(lambda: p3(fin()), COLOR_A, cada=0.06, dot=pto); self.add(huella)
            for v_ in (2.2, -2.2, 1.0):
                self.play(s.animate.set_value(v_), run_time=1.4)
            huella.clear_updaters()
            recta = Line3D(p3([-2.4*x for x in U3]), p3([2.4*x for x in U3]), color=COLOR_A, thickness=0.03)
            self.play(FadeIn(recta), FadeOut(huella), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con dos vectores, <bookmark mark='v'/> si ninguno es múltiplo del otro, <bookmark mark='p'/> las combinaciones lineales forman un plano que pasa por el origen.<bookmark mark='v3'/>""",
                                    """With two vectors, <bookmark mark='v'/> if neither is a scalar multiple of the other, <bookmark mark='p'/> the linear combinations form a plane through the origin.""")) as tracker:
            self.wait_until_bookmark("v")
            fv = flecha3d(ejes, V3, COLOR_B)
            self.play(FadeIn(fv), run_time=0.6)
            self.wait_until_bookmark("p")
            # Marcos, 2026-12-04: como en el plano, se ve la suma (s·u desde el origen, t·v en su punta, el resultado en blanco)
            self.remove(fu)
            def suma3d():
                su = [s.get_value()*x for x in U3]
                return VGroup(flecha3d(ejes, su, COLOR_A), flecha3d_de(ejes, su, [t.get_value()*y for y in V3], COLOR_B),
                              flecha3d(ejes, fin(), COLOR_RESULTADO))
            s.set_value(1); t.set_value(0); fr = always_redraw(suma3d); self.add(fr)
            self.play(FadeOut(fv), t.animate.set_value(1), run_time=0.8)     # un ejemplo: u + v
            self.wait(0.4)
            # auditoría 2, H1: barrido hasta ±1,35, el lado del plano (con ±1,6 las flechas salían por abajo)
            self.play(s.animate.set_value(-1.35), t.animate.set_value(-1.35), run_time=0.8)
            huella = rastro(lambda: p3(fin()), cada=0.025, dot=pto); self.add(huella)
            for j, t_ in enumerate(np.linspace(-1.35, 1.35, 9)):
                self.play(t.animate.set_value(t_), run_time=0.12)
                self.play(s.animate.set_value(1.35 if j % 2 == 0 else -1.35), run_time=0.5, rate_func=linear)
            huella.clear_updaters()
            plano = plano3d(ejes, U3, V3)
            self.play(FadeIn(plano), FadeOut(huella), FadeOut(fr), FadeOut(recta), run_time=1.0)
            fu = flecha3d(ejes, U3, COLOR_A); fv = flecha3d(ejes, V3, COLOR_B); self.add(fu, fv)
        self.wait(0.6)
        
        # H5: el giro, con su frase (de canto: véase CANTO)
        self.stop_ambient_camera_rotation()
        # Marcos, 2026-12-13: «pues ambos son puntos del plano», para recordar que el vector es el punto, no la flecha
        # (L01-V03; tarjeta en Studio). Sin animación en «puntos»: de canto no se ve bien (la marca p queda sin usar)
        with self.voiceover(text=tr("""Si miramos de canto estas combinaciones lineales, <bookmark mark='c'/> vemos que forman un plano que contiene <bookmark mark='d'/> a los dos vectores, pues ambos son <bookmark mark='p'/> puntos del plano.""",
                                    """Seen edge-on, <bookmark mark='c'/> these linear combinations form a plane that contains <bookmark mark='d'/> the two vectors, since both are <bookmark mark='p'/> points of the plane.<bookmark mark='v2'/>""")) as tracker:
            self.move_camera(**CANTO, zoom=ZOOM_3D*1.3, frame_center=[0, 0, 0.45], run_time=2.0)   # retoque 2: más cerca
            self.wait_until_bookmark("d")
            self.play(*[f_.animate.scale(1.15, about_point=ejes.c2p(0, 0, 0)) for f_ in (fu, fv)], rate_func=there_and_back, run_time=0.8)
        self.wait(1.2)   # auditoría 2, H1 y H4: la escena acaba de canto (la 4 empieza así); al volver, el plano tapaba la cabecera

class L02_V04_E04_TercerVector(MiEscena3DConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un tercer vector", "A third vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        self.add_fixed_in_frame_mobjects(cabecera); self.remove(cabecera)
        # toda la escena de canto o casi de canto (Marcos, 2026-12-04): el plano es una franja y el tercer vector sale de ella
        self.set_camera_orientation(**CANTO, zoom=ZOOM_3D*1.3, frame_center=[0, 0, 0.45])   # de canto, más cerca
        ejes = espacio3d(zmax=2.2)   # retoque 4: eje vertical más corto, para que en los vaivenes no cruce la cabecera
        O3 = ejes.c2p(0, 0, 0)
        plano = plano3d(ejes, U3, V3)
        fu, fv = flecha3d(ejes, U3, COLOR_A), flecha3d(ejes, V3, COLOR_B)
        fw = flecha3d(ejes, W_FUERA, COLOR_C)
        MULT = (1, 2, -1, -2)   # cada plano paralelo pasa por la punta de un múltiplo del tercer vector (Marcos, 2026-12-04)
        copias = VGroup(*[plano3d(ejes, U3, V3, opacidad=0.2).shift(ejes.c2p(*[c*x for x in W_FUERA]) - O3) for c in MULT])
        multiplos = VGroup(*[flecha3d(ejes, [c*x for x in W_FUERA], COLOR_C).set_opacity(0.6) for c in MULT[1:]])
        def vaiven():
            """De canto a casi de canto y vuelta: se aprecia que son planos y no líneas."""
            self.move_camera(phi=CANTO["phi"] + 16*DEGREES, theta=CANTO["theta"], run_time=1.6)
            self.move_camera(**CANTO, run_time=1.6)
        
        self.play(Write(cabecera), FadeIn(ejes), FadeIn(plano), FadeIn(fu), FadeIn(fv), run_time=1.0)
        with self.voiceover(text=tr("""Añadamos <bookmark mark='w'/> un tercer vector que no es combinación lineal de los otros dos: <bookmark mark='f'/> no está en su plano.<bookmark mark='v2'/>""",
                                    """Let us add <bookmark mark='w'/> a third vector that is not a linear combination of the other two: <bookmark mark='f'/> it is not in their plane.""")) as tracker:
            self.wait_until_bookmark("w")
            self.play(FadeIn(fw), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(fw.animate.scale(1.15, about_point=O3), rate_func=there_and_back, run_time=0.8)
        vaiven()
        
        with self.voiceover(text=tr("""Con él podemos salir del plano, <bookmark mark='s'/> y las combinaciones lineales de los tres vectores llenan todo el espacio.""",
                                    """With it we can leave the plane, <bookmark mark='s'/> and the linear combinations of the three vectors fill the whole space.""")) as tracker:
            self.play(FadeIn(copias[0]), run_time=0.6)                       # el plano por la punta del tercer vector
            self.play(FadeIn(multiplos[0]), FadeIn(copias[1]), run_time=0.6)  # 2w
            self.wait_until_bookmark("s")
            for m_, c_ in zip(multiplos[1:], copias[2:]):                    # −w, −2w
                self.play(FadeIn(m_), FadeIn(c_), run_time=0.6)
            self.play(*[c_.animate.set_fill(opacity=0.32) for c_ in copias], rate_func=there_and_back, run_time=1.0)
        self.wait(1.0)
        
        # el tercer vector como suma de los otros dos, en una vista oblicua donde se ve; después, de canto: dentro de la franja
        fw_d = flecha3d(ejes, W_DENTRO, COLOR_C)
        copia_v = flecha3d(ejes, V3, COLOR_B)
        with self.voiceover(text=tr("""En cambio, si el tercer vector es combinación lineal de los otros dos, <bookmark mark='c'/> está en su plano, <bookmark mark='e'/> y no salimos de él.""",
                                    """On the other hand, if the third vector is a linear combination of the other two, <bookmark mark='c'/> it is in their plane, <bookmark mark='e'/> and we do not leave it.""")) as tracker:
            self.play(FadeOut(copias), FadeOut(multiplos), FadeOut(fw), run_time=0.5)
            self.move_camera(phi=68*DEGREES, theta=-135*DEGREES, zoom=ZOOM_3D*0.85, frame_center=CENTRO_3D, run_time=1.4)
            self.add(copia_v)
            self.play(copia_v.animate.shift(ejes.c2p(*U3) - O3), run_time=0.8)   # punta con cola
            self.play(FadeIn(fw_d), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeOut(copia_v), run_time=0.3)
            self.move_camera(**CANTO, zoom=ZOOM_3D*1.3, frame_center=[0, 0, 0.45], run_time=1.6)
            self.wait_until_bookmark("e")
            self.play(plano.animate.set_fill(opacity=0.75), rate_func=there_and_back, run_time=1.0)
        vaiven()   # auditoría 2, H4: sin más espera

class L02_V04_E05_MasComponentes(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Con más componentes", "With more components"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        v5 = IntegerMatrix([[x] for x in V5], v_buff=0.62, left_bracket="(", right_bracket=")").scale(0.95)
        v5.get_entries().set_color(COLOR_A)
        v5.move_to([-4.2, 0.55, 0])
        r1 = Tex(tr(r"1 vector $\to$ una recta", r"1 vector $\to$ a line"), font_size=44)
        r2 = Tex(tr(r"2 vectores $\to$ un plano", r"2 vectors $\to$ a plane"), font_size=44)
        r3 = Tex(tr(r"3 vectores $\to$ un espacio tridimensional", r"3 vectors $\to$ a three-dimensional space"), font_size=44)   # Marcos, 2026-12-04
        r4 = MathTex(r"\vdots", font_size=44)   # se puede seguir (Marcos, 2026-12-04; la voz no lo dice)
        VGroup(r1, r2, r3).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([1.6, 0.55, 0])
        r4.next_to(r3, DOWN, buff=0.25).set_x(r3.get_left()[0] + 0.12)   # bajo los números de vectores
        # I4: la condición, escrita (la idea central del vídeo)
        c1 = Tex(tr("Cada vector nuevo añade una dirección", "Each new vector adds a direction"), font_size=42)
        c2 = Tex(tr("si no es combinación lineal de los anteriores", "if it is not a linear combination of the previous ones"),
                 font_size=42).set_color(COLOR_ESCALAR)
        VGroup(c1, c2).arrange(DOWN, buff=0.3).move_to([0, -2.3, 0])
        
        with self.voiceover(text=tr("""No podemos dibujar los vectores de más de tres componentes, <bookmark mark='i'/> pero la idea es la misma.<bookmark mark='v2'/>""",
                                    """We cannot draw vectors with more than three components, <bookmark mark='i'/> but the idea is the same.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), FadeIn(v5), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(r1), run_time=0.5)
            self.play(FadeIn(r2), run_time=0.5)
            self.play(FadeIn(r3), run_time=0.5)
            self.play(FadeIn(r4), run_time=0.4)
        self.wait(1.5)   # auditoría 2, H6: tiempo para leer los tres rótulos
        
        with self.voiceover(text=tr("""Cada vector nuevo añade una dirección, <bookmark mark='c'/> siempre que no sea combinación lineal de los anteriores.<bookmark mark='v3'/>""",
                                    """Each new vector adds a direction, <bookmark mark='c'/> as long as it is not a linear combination of the previous ones.""")) as tracker:
            self.play(FadeIn(c1), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(c2), run_time=0.6)
        self.wait(1.5)   # auditoría 2, H4

class L02_V04_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # I4: figuras mayores, rótulos a 36 pt, la condición debajo. Las figuras quedan en su orden (punto, recta, plano,
        # espacio) y cada una aparece en su palabra (la voz nombra antes la recta que el punto)
        xs = (-5.0, -1.68, 1.62, 4.75)   # retoque 3: algo menores y con aire, lejos del sello
        figs = [figura(tp, [x, 0.75, 0], esc=0.68) for tp, x in zip(("punto", "recta", "plano", "espacio"), xs)]
        textos = (tr("vector nulo", "zero vector"), tr("un vector", "one vector"), tr("dos vectores", "two vectors"), tr("tres vectores", "three vectors"))
        dan = (tr("un punto", "a point"), tr("una recta", "a line"), tr("un plano", "a plane"), tr("todo el espacio", "the whole space"))
        rots = [VGroup(Tex(a_, font_size=36).set_color(GRAY_B), Tex(b_, font_size=36)).arrange(DOWN, buff=0.18).move_to([x, -1.2, 0])
                for a_, b_, x in zip(textos, dan, xs)]
        cond = Tex(tr("Cada vector nuevo añade una dirección", "Each new vector adds a direction"), font_size=36)
        cond2 = Tex(tr("si no es combinación lineal de los anteriores", "if it is not a linear combination of the previous ones"),
                    font_size=36).set_color(COLOR_ESCALAR)
        VGroup(cond, cond2).arrange(DOWN, buff=0.2).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""Resumamos. Las combinaciones lineales de un vector <bookmark mark='r'/> forman una recta que pasa por el origen; las del vector nulo, <bookmark mark='n'/> un solo punto. Con dos vectores <bookmark mark='p'/> podemos obtener un plano, y con tres, <bookmark mark='e'/> todo el espacio.<bookmark mark='v2'/>""",
                                    """Let us sum up. The linear combinations of one vector <bookmark mark='r'/> form a line through the origin; those of the zero vector form <bookmark mark='n'/> a single point. With two vectors <bookmark mark='p'/> we can get a plane, and with three, <bookmark mark='e'/> the whole space.<bookmark mark='v3'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            for m, j in zip("rnpe", (1, 0, 2, 3)):
                self.wait_until_bookmark(m)
                self.play(FadeIn(figs[j]), FadeIn(rots[j]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada vector nuevo solo añade una dirección <bookmark mark='c'/> si no es combinación lineal de los anteriores.""",
                                    """Each new vector only adds a direction <bookmark mark='c'/> if it is not a linear combination of the previous ones.""")) as tracker:
            self.play(FadeIn(cond), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(cond2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos una forma compacta de escribir una combinación lineal: el producto de una matriz por un vector.<bookmark mark='v2'/>""",
                                    """In the next video we will see a compact way of writing a linear combination: the product of a matrix and a vector.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
