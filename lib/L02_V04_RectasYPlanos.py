from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Rectas y planos", "Lines and planes")

A_PL, B_PL = [4, 2], [-1, 2]     # los vectores de V03 (transparencia de clase)
B_RECTA = [-2, -1]               # el segundo vector, sobre la recta del primero
U3, V3 = [1, 0, 1], [0, 1, 1]    # en el espacio: el plano z = x + y
W_FUERA, W_DENTRO = [1, -1, 1], [1, 1, 2]   # un tercero fuera del plano y otro dentro (u + v)
V5 = [1, 0, 2, -1, 3]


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


def espacio3d():
    return ThreeDAxes(x_range=(-3, 3, 1), y_range=(-3, 3, 1), z_range=(-3, 3, 1), x_length=6, y_length=6, z_length=6,
                      axis_config={"stroke_opacity": 0.6})


def flecha3d(ejes, v, color):
    fin = ejes.c2p(*v)
    if np.linalg.norm(fin - ejes.c2p(0, 0, 0)) < 0.08:
        return Dot3D(ejes.c2p(0, 0, 0), radius=0.08, color=color)
    return Arrow3D(ejes.c2p(0, 0, 0), fin, color=color, thickness=0.025, height=0.25, base_radius=0.07)


def plano3d(ejes, u, v, lado=1.6, opacidad=0.45):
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
        cosa = Line(P(*[-2.2*x for x in U3]), P(*[2.2*x for x in U3]), color=COLOR_A, stroke_width=6)
    elif tipo == "plano":
        cosa = Polygon(*[P(*[s*x + t*y for x, y in zip(U3, V3)]) for s, t in ((-1.6, -1.6), (1.6, -1.6), (1.6, 1.6), (-1.6, 1.6))],
                       color=BLUE_D, fill_opacity=0.5, stroke_width=2)
    else:
        l = 1.7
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
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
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
            g = VGroup(num(s), tx(r"\Vect{0}" if modo["nulo"] else r"\Vect{a}", COLOR_RESULTADO if modo["nulo"] else COLOR_A))
            fila(list(g), pegados=() if modo["nulo"] else (0,))   # «1,6 0» pegado se leería 1,60
            g.move_to([-4.7, 1.55, 0])
            return VGroup(BackgroundRectangle(g, fill_opacity=0.9, buff=0.15), g)
        fa = flecha(O, p(A_PL), COLOR_A)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), UP, buff=0.12)
        
        with self.voiceover(text=tr("""En este vídeo veremos el dibujo que forman todas las combinaciones lineales de unos vectores.""",
                                    """In this video we will see the picture formed by all the linear combinations of some vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.play(FadeIn(ejes), FadeIn(ilustra), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos con un solo vector. <bookmark mark='p'/> Sus combinaciones lineales son sus productos por un número.""",
                                    """Let us start with a single vector. <bookmark mark='p'/> Its linear combinations are its products by a number.""")) as tracker:
            self.play(GrowArrow(fa), FadeIn(la), run_time=0.8)
            self.wait_until_bookmark("p")
            self.remove(fa)
            F = always_redraw(formula); dib = always_redraw(dibujo)
            huella = rastro(punta, COLOR_A)
            self.add(dib, huella, F)
            self.play(FadeOut(la), run_time=0.4)
            for v_ in (1.6, 0.5, -1.0, -1.6, 1.0):
                self.play(s.animate.set_value(v_), run_time=1.0 + 0.5*abs(v_ - s.get_value()))
            huella.clear_updaters()
        self.wait(0.6)
        
        recta = Line(p([-1.75*x for x in A_PL]), p([1.75*x for x in A_PL]), color=COLOR_A, stroke_width=5)
        origen = Dot(O, radius=0.11, color=COLOR_ESCALAR)
        with self.voiceover(text=tr("""Todas ellas forman <bookmark mark='r'/> una recta que pasa <bookmark mark='o'/> por el origen.<bookmark mark='v2'/>""",
                                    """All of them form <bookmark mark='r'/> a line through <bookmark mark='o'/> the origin.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(Create(recta), FadeOut(huella), run_time=1.0)
            self.wait_until_bookmark("o")
            self.play(GrowFromCenter(origen), run_time=0.4)
            self.play(origen.animate.scale(1.6), rate_func=there_and_back, run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pasa por el origen porque con el coeficiente cero <bookmark mark='c'/> obtenemos el vector nulo.<bookmark mark='v2'/>""",
                                    """It goes through the origin because with coefficient zero <bookmark mark='c'/> we get the zero vector.""")) as tracker:
            self.play(FadeOut(origen), run_time=0.3)
            self.wait_until_bookmark("c")
            self.play(s.animate.set_value(0), run_time=1.2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con el vector nulo, en cambio, <bookmark mark='n'/> no salimos del origen: <bookmark mark='u'/> sus combinaciones lineales forman un solo punto.""",
                                    """With the zero vector, on the other hand, <bookmark mark='n'/> we never leave the origin: <bookmark mark='u'/> its linear combinations form a single point.""")) as tracker:
            self.play(FadeOut(recta), run_time=0.5)
            s.set_value(1); modo["nulo"] = True
            self.wait_until_bookmark("n")
            for v_ in (1.6, -1.2, 1.0):
                self.play(s.animate.set_value(v_), run_time=1.0)
            self.wait_until_bookmark("u")
            self.remove(dib); punto = Dot(O, radius=0.1, color=COLOR_RESULTADO); self.add(punto)
            self.play(punto.animate.scale(1.8).set_color(COLOR_ESCALAR), run_time=0.3)
        self.wait(1.2)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos vectores", "Two vectors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        pregunta = aviso("pregunta", tr("¿A qué vectores\\\\podemos llegar?", "Which vectors\\\\can we reach?"), font_size=32)
        pregunta.to_corner(DR, buff=0.35)
        ejes = plano2d(); O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        s, t, k = ValueTracker(1), ValueTracker(1), ValueTracker(0)   # k: de b = (−1, 2) a (−2, −1)
        def bv(): return [(1 - k.get_value())*x + k.get_value()*y for x, y in zip(B_PL, B_RECTA)]
        def fin(): return [s.get_value()*x + t.get_value()*y for x, y in zip(A_PL, bv())]
        def tramos():
            sa = [s.get_value()*x for x in A_PL]
            g = VGroup()
            if abs(s.get_value()) > 0.04: g.add(flecha(O, p(sa), COLOR_A))
            if abs(t.get_value()) > 0.04: g.add(flecha(p(sa), p(fin()), COLOR_B))
            if np.linalg.norm(fin()) > 0.1: g.add(flecha(O, p(fin()), COLOR_RESULTADO, 6))
            return g
        def formula():
            g = VGroup(num(s), tx(r"\Vect{a}", COLOR_A), tx("+"), num(t), tx(r"\Vect{b}", COLOR_B))
            fila(list(g), pegados=(0, 3)); g.move_to([-4.3, 1.55, 0])
            return VGroup(BackgroundRectangle(g, fill_opacity=0.9, buff=0.15), g)
        def dentro(q): return abs(q[0] - O[0]) <= 5.6 and abs(q[1] - O[1]) <= 2.8
        fa, fb = flecha(O, p(A_PL), COLOR_A), flecha(O, p(B_PL), COLOR_B)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), UP, buff=0.12)
        lb = tx(r"\Vect{b}", COLOR_B, 44).next_to(fb.get_end(), LEFT, buff=0.12)
        
        with self.voiceover(text=tr("""Con dos vectores podemos movernos <bookmark mark='d'/> en dos direcciones.""",
                                    """With two vectors we can move <bookmark mark='d'/> in two directions.""")) as tracker:
            self.play(Write(cabecera), FadeIn(ejes), FadeIn(pregunta), run_time=1)
            self.play(GrowArrow(fa), GrowArrow(fb), FadeIn(la), FadeIn(lb), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(Transform(fa, flecha(O, p([1.5*x for x in A_PL]), COLOR_A), rate_func=there_and_back_with_pause), run_time=1.6)
            self.play(Transform(fb, flecha(O, p([1.5*x for x in B_PL]), COLOR_B), rate_func=there_and_back_with_pause), run_time=1.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sus combinaciones lineales <bookmark mark='l'/> llenan todo el plano.""",
                                    """Their linear combinations <bookmark mark='l'/> fill the whole plane.""")) as tracker:
            self.wait_until_bookmark("l")
            self.remove(fa, fb); self.play(FadeOut(la), FadeOut(lb), run_time=0.3)
            dib = always_redraw(tramos); F = always_redraw(formula)
            # barrido en zigzag por filas del resultado (x, y), que así no sale de la cuadrícula:
            # s = (y + 2x)/10, t = 4s − x (las flechas intermedias tampoco salen)
            def st(x, y): s_ = (y + 2*x)/10; return s_, 4*s_ - x
            s0, t0 = st(-6.5, -3); s.set_value(s0); t.set_value(t0)
            huella = rastro(lambda: p(fin()), cada=0.025, dentro=dentro)
            self.add(dib, huella, F)   # sin FadeIn: always_redraw cambia de número de piezas
            for j, y_ in enumerate(np.linspace(-3, 3, 9)):
                xa, xb = (-6.5, 6.5) if j % 2 == 0 else (6.5, -6.5)
                s_, t_ = st(xa, y_); self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=0.2, rate_func=linear)
                s_, t_ = st(xb, y_); self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=0.75, rate_func=linear)
            huella.clear_updaters()
            color_plano = Rectangle(width=ejes.width, height=ejes.height, stroke_width=0, fill_color=COLOR_RESULTADO,
                                    fill_opacity=0.22).move_to(ejes)
            self.play(FadeIn(color_plano), FadeOut(huella), run_time=0.8)
        self.wait(0.8)
        
        P_EJ = [6, -2]   # = 1·a + (−2)·b
        punto = Dot(p(P_EJ), radius=0.11, color=COLOR_ESCALAR)
        coord = tx(r"(6,\,-2)", COLOR_ESCALAR, 36).next_to(punto, RIGHT, buff=0.15)
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='p'/> a este punto <bookmark mark='c'/> llegamos con estos coeficientes.""",
                                    """For example, <bookmark mark='p'/> we reach this point <bookmark mark='c'/> with these coefficients.""")) as tracker:
            self.play(FadeOut(color_plano), s.animate.set_value(1), t.animate.set_value(1), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(GrowFromCenter(punto), FadeIn(coord), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(t.animate.set_value(-2), run_time=1.2)
            self.remove(F); F_fijo = formula(); self.add(F_fijo)
            self.play(*[F_fijo[1][j].animate.scale(1.2) for j in (0, 3)], run_time=0.3)
        self.wait(1.0)
        self.play(*[F_fijo[1][j].animate.scale(1/1.2) for j in (0, 3)], run_time=0.3)
        
        recta_a = DashedLine(p([-1.75*x for x in A_PL]), p([1.75*x for x in A_PL]), color=COLOR_A, stroke_width=3)
        with self.voiceover(text=tr("""Pero si el segundo vector <bookmark mark='s'/> está en la recta del primero, no ganamos nada: <bookmark mark='t'/> seguimos en esa recta.""",
                                    """But if the second vector <bookmark mark='s'/> lies on the line of the first, we gain nothing: <bookmark mark='t'/> we stay on that line.""")) as tracker:
            self.play(FadeOut(punto), FadeOut(coord), FadeOut(F_fijo), run_time=0.4)
            F = always_redraw(formula); self.add(F)
            self.play(s.animate.set_value(1), t.animate.set_value(1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(Create(recta_a), k.animate.set_value(1), run_time=1.2)
            self.wait_until_bookmark("t")
            huella = rastro(lambda: p(fin()), cada=0.03, dentro=dentro); self.add(huella)
            for s_, t_ in ((1.2, -1.0), (-1.0, 1.0), (-1.2, -1.0), (1.0, 1.0)):
                self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=1.2)
            huella.clear_updaters()
        self.wait(1.5)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("En el espacio", "In space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        self.add_fixed_in_frame_mobjects(cabecera); self.remove(cabecera)
        self.set_camera_orientation(phi=68*DEGREES, theta=-135*DEGREES, zoom=0.95)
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
            recta = Line3D(p3([-2.4*x for x in U3]), p3([2.4*x for x in U3]), color=COLOR_A, thickness=0.02)
            self.play(FadeIn(recta), FadeOut(huella), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las de dos vectores <bookmark mark='v'/> que no están en la misma recta <bookmark mark='p'/> forman un plano que pasa por el origen.<bookmark mark='v2'/>""",
                                    """Those of two vectors <bookmark mark='v'/> that are not on the same line <bookmark mark='p'/> form a plane through the origin.""")) as tracker:
            self.wait_until_bookmark("v")
            fv = flecha3d(ejes, V3, COLOR_B)
            self.play(FadeIn(fv), run_time=0.6)
            self.wait_until_bookmark("p")
            self.remove(fu); fr = always_redraw(lambda: flecha3d(ejes, fin(), COLOR_RESULTADO)); self.add(fr)
            huella = rastro(lambda: p3(fin()), cada=0.025, dot=pto); self.add(huella)
            s.set_value(-1.6); t.set_value(-1.6)
            for j, t_ in enumerate(np.linspace(-1.6, 1.6, 9)):
                self.play(t.animate.set_value(t_), run_time=0.15)
                self.play(s.animate.set_value(1.6 if j % 2 == 0 else -1.6), run_time=0.6, rate_func=linear)
            huella.clear_updaters()
            plano = plano3d(ejes, U3, V3)
            self.play(FadeIn(plano), FadeOut(huella), FadeOut(fr), FadeOut(recta), run_time=1.0)
            fu = flecha3d(ejes, U3, COLOR_A); self.add(fu)
        self.wait(0.6)
        # el plano de canto: la cámara mira en la dirección de u, que está en el plano
        self.stop_ambient_camera_rotation()
        self.move_camera(phi=45*DEGREES, theta=0*DEGREES, run_time=2.0)
        self.wait(1.5)
        self.move_camera(phi=68*DEGREES, theta=-135*DEGREES, run_time=2.0)
        self.wait(0.8)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un tercer vector", "A third vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        self.add_fixed_in_frame_mobjects(cabecera); self.remove(cabecera)
        self.set_camera_orientation(phi=68*DEGREES, theta=-135*DEGREES, zoom=0.72)
        ejes = espacio3d()
        plano = plano3d(ejes, U3, V3)
        fu, fv = flecha3d(ejes, U3, COLOR_A), flecha3d(ejes, V3, COLOR_B)
        fw = flecha3d(ejes, W_FUERA, COLOR_C)
        copias = VGroup(*[plano3d(ejes, U3, V3, opacidad=0.18).shift(ejes.c2p(*[c*x for x in W_FUERA]) - ejes.c2p(0, 0, 0))
                          for c in (-1.6, -0.8, 0.8, 1.6)])
        cubo = Cube(side_length=4.4, fill_opacity=0.08, fill_color=BLUE_D, stroke_width=1, stroke_color=BLUE_D).move_to(ejes.c2p(0, 0, 0))
        
        self.play(Write(cabecera), FadeIn(ejes), FadeIn(plano), FadeIn(fu), FadeIn(fv), run_time=1.0)
        self.begin_ambient_camera_rotation(rate=0.05)
        with self.voiceover(text=tr("""Si añadimos un tercer vector <bookmark mark='w'/> que no está en ese plano, podemos salir de él: <bookmark mark='s'/> las combinaciones lineales de los tres llenan todo el espacio.""",
                                    """If we add a third vector <bookmark mark='w'/> that is not in that plane, we can leave it: <bookmark mark='s'/> the linear combinations of the three fill the whole space.""")) as tracker:
            self.wait_until_bookmark("w")
            self.play(FadeIn(fw), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(LaggedStart(*[FadeIn(c_) for c_ in copias], lag_ratio=0.3), run_time=1.6)
            self.play(FadeIn(cubo), run_time=0.8)
        self.wait(1.2)
        
        fw_d = flecha3d(ejes, W_DENTRO, COLOR_C)
        with self.voiceover(text=tr("""Si el tercero <bookmark mark='e'/> ya está en el plano, seguimos en el mismo plano.""",
                                    """If the third one <bookmark mark='e'/> is already in the plane, we stay in the same plane.""")) as tracker:
            self.play(FadeOut(copias), FadeOut(cubo), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(Transform(fw, fw_d), run_time=1.0)
            self.play(plano.animate.set_fill(opacity=0.7), rate_func=there_and_back, run_time=1.0)
        self.wait(1.5)
        self.stop_ambient_camera_rotation()
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo
        self.stop_ambient_camera_rotation(); self.set_camera_orientation(phi=0, theta=-90*DEGREES, zoom=1)

        self.creditos()
        cabecera = Tex(tr("Con más componentes", "With more components"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        v5 = IntegerMatrix([[x] for x in V5], v_buff=0.62, left_bracket="(", right_bracket=")").scale(0.8)
        v5.get_entries().set_color(COLOR_A)
        v5.move_to([-3.8, -0.3, 0])
        r1 = Tex(tr(r"1 vector $\to$ una recta", r"1 vector $\to$ a line"), font_size=40)
        r2 = Tex(tr(r"2 vectores $\to$ un plano", r"2 vectors $\to$ a plane"), font_size=40)
        r3 = Tex(tr(r"3 vectores $\to$ \dots", r"3 vectors $\to$ \dots"), font_size=40)
        VGroup(r1, r2, r3).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([2.2, -0.3, 0])
        
        with self.voiceover(text=tr("""Con vectores de más de tres componentes ya no podemos dibujarlo, pero la idea es la misma: <bookmark mark='r'/> un vector da una recta, <bookmark mark='n'/> y cada vector nuevo añade una dirección, siempre que no esté ya entre las combinaciones lineales de los anteriores.""",
                                    """With vectors of more than three components we can no longer draw it, but the idea is the same: <bookmark mark='r'/> one vector gives a line, <bookmark mark='n'/> and each new vector adds a direction, as long as it is not already among the linear combinations of the previous ones.""")) as tracker:
            self.play(Write(cabecera), FadeIn(v5), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(r1), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r2), run_time=0.6)
            self.wait(0.5)
            self.play(FadeIn(r3), run_time=0.6)
        self.wait(1.5)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        xs = (-5.1, -1.7, 1.7, 5.1)
        figs = [figura(tp, [x, 0.5, 0]) for tp, x in zip(("punto", "recta", "plano", "espacio"), xs)]
        textos = (tr("vector nulo", "zero vector"), tr("un vector", "one vector"), tr("dos vectores", "two vectors"), tr("tres vectores", "three vectors"))
        dan = (tr("un punto", "a point"), tr("una recta", "a line"), tr("un plano", "a plane"), tr("todo el espacio", "the whole space"))
        rots = [VGroup(Tex(a_, font_size=36).set_color(GRAY_B), Tex(b_, font_size=40)).arrange(DOWN, buff=0.2).move_to([x, -2.1, 0])
                for a_, b_, x in zip(textos, dan, xs)]
        
        with self.voiceover(text=tr("""Resumamos. Las combinaciones lineales del vector nulo <bookmark mark='n'/> forman un punto; las de otro vector, <bookmark mark='r'/> una recta que pasa por el origen. Con dos vectores <bookmark mark='p'/> podemos obtener un plano, y con tres, <bookmark mark='e'/> todo el espacio.""",
                                    """Let us sum up. The linear combinations of the zero vector <bookmark mark='n'/> form a point; those of another vector, <bookmark mark='r'/> a line through the origin. With two vectors <bookmark mark='p'/> we can get a plane, and with three, <bookmark mark='e'/> the whole space.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            for m, f_, r_ in zip("nrpe", figs, rots):
                self.wait_until_bookmark(m)
                self.play(FadeIn(f_), FadeIn(r_), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo escribiremos las combinaciones lineales de forma compacta: como el producto de una matriz por un vector.<bookmark mark='v2'/>""",
                                    """In the next video we will write linear combinations in a compact form: as the product of a matrix and a vector.""")) as tracker:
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
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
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
            g = VGroup(num(s), tx(r"\Vect{0}" if modo["nulo"] else r"\Vect{a}", COLOR_RESULTADO if modo["nulo"] else COLOR_A))
            fila(list(g), pegados=() if modo["nulo"] else (0,))   # «1,6 0» pegado se leería 1,60
            g.move_to([-4.7, 1.55, 0])
            return VGroup(BackgroundRectangle(g, fill_opacity=0.9, buff=0.15), g)
        fa = flecha(O, p(A_PL), COLOR_A)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), UP, buff=0.12)
        
        with self.voiceover(text=tr("""En este vídeo veremos el dibujo que forman todas las combinaciones lineales de unos vectores.""",
                                    """In this video we will see the picture formed by all the linear combinations of some vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.play(FadeIn(ejes), FadeIn(ilustra), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos con un solo vector. <bookmark mark='p'/> Sus combinaciones lineales son sus productos por un número.""",
                                    """Let us start with a single vector. <bookmark mark='p'/> Its linear combinations are its products by a number.""")) as tracker:
            self.play(GrowArrow(fa), FadeIn(la), run_time=0.8)
            self.wait_until_bookmark("p")
            self.remove(fa)
            F = always_redraw(formula); dib = always_redraw(dibujo)
            huella = rastro(punta, COLOR_A)
            self.add(dib, huella, F)
            self.play(FadeOut(la), run_time=0.4)
            for v_ in (1.6, 0.5, -1.0, -1.6, 1.0):
                self.play(s.animate.set_value(v_), run_time=1.0 + 0.5*abs(v_ - s.get_value()))
            huella.clear_updaters()
        self.wait(0.6)
        
        recta = Line(p([-1.75*x for x in A_PL]), p([1.75*x for x in A_PL]), color=COLOR_A, stroke_width=5)
        origen = Dot(O, radius=0.11, color=COLOR_ESCALAR)
        with self.voiceover(text=tr("""Todas ellas forman <bookmark mark='r'/> una recta que pasa <bookmark mark='o'/> por el origen.<bookmark mark='v2'/>""",
                                    """All of them form <bookmark mark='r'/> a line through <bookmark mark='o'/> the origin.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(Create(recta), FadeOut(huella), run_time=1.0)
            self.wait_until_bookmark("o")
            self.play(GrowFromCenter(origen), run_time=0.4)
            self.play(origen.animate.scale(1.6), rate_func=there_and_back, run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pasa por el origen porque con el coeficiente cero <bookmark mark='c'/> obtenemos el vector nulo.<bookmark mark='v2'/>""",
                                    """It goes through the origin because with coefficient zero <bookmark mark='c'/> we get the zero vector.""")) as tracker:
            self.play(FadeOut(origen), run_time=0.3)
            self.wait_until_bookmark("c")
            self.play(s.animate.set_value(0), run_time=1.2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con el vector nulo, en cambio, <bookmark mark='n'/> no salimos del origen: <bookmark mark='u'/> sus combinaciones lineales forman un solo punto.""",
                                    """With the zero vector, on the other hand, <bookmark mark='n'/> we never leave the origin: <bookmark mark='u'/> its linear combinations form a single point.""")) as tracker:
            self.play(FadeOut(recta), run_time=0.5)
            s.set_value(1); modo["nulo"] = True
            self.wait_until_bookmark("n")
            for v_ in (1.6, -1.2, 1.0):
                self.play(s.animate.set_value(v_), run_time=1.0)
            self.wait_until_bookmark("u")
            self.remove(dib); punto = Dot(O, radius=0.1, color=COLOR_RESULTADO); self.add(punto)
            self.play(punto.animate.scale(1.8).set_color(COLOR_ESCALAR), run_time=0.3)
        self.wait(1.2)
        
        self.pausa_media()

class L02_V04_E02_DosVectores(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos vectores", "Two vectors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        pregunta = aviso("pregunta", tr("¿A qué vectores\\\\podemos llegar?", "Which vectors\\\\can we reach?"), font_size=32)
        pregunta.to_corner(DR, buff=0.35)
        ejes = plano2d(); O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        s, t, k = ValueTracker(1), ValueTracker(1), ValueTracker(0)   # k: de b = (−1, 2) a (−2, −1)
        def bv(): return [(1 - k.get_value())*x + k.get_value()*y for x, y in zip(B_PL, B_RECTA)]
        def fin(): return [s.get_value()*x + t.get_value()*y for x, y in zip(A_PL, bv())]
        def tramos():
            sa = [s.get_value()*x for x in A_PL]
            g = VGroup()
            if abs(s.get_value()) > 0.04: g.add(flecha(O, p(sa), COLOR_A))
            if abs(t.get_value()) > 0.04: g.add(flecha(p(sa), p(fin()), COLOR_B))
            if np.linalg.norm(fin()) > 0.1: g.add(flecha(O, p(fin()), COLOR_RESULTADO, 6))
            return g
        def formula():
            g = VGroup(num(s), tx(r"\Vect{a}", COLOR_A), tx("+"), num(t), tx(r"\Vect{b}", COLOR_B))
            fila(list(g), pegados=(0, 3)); g.move_to([-4.3, 1.55, 0])
            return VGroup(BackgroundRectangle(g, fill_opacity=0.9, buff=0.15), g)
        def dentro(q): return abs(q[0] - O[0]) <= 5.6 and abs(q[1] - O[1]) <= 2.8
        fa, fb = flecha(O, p(A_PL), COLOR_A), flecha(O, p(B_PL), COLOR_B)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), UP, buff=0.12)
        lb = tx(r"\Vect{b}", COLOR_B, 44).next_to(fb.get_end(), LEFT, buff=0.12)
        
        with self.voiceover(text=tr("""Con dos vectores podemos movernos <bookmark mark='d'/> en dos direcciones.""",
                                    """With two vectors we can move <bookmark mark='d'/> in two directions.""")) as tracker:
            self.play(Write(cabecera), FadeIn(ejes), FadeIn(pregunta), run_time=1)
            self.play(GrowArrow(fa), GrowArrow(fb), FadeIn(la), FadeIn(lb), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(Transform(fa, flecha(O, p([1.5*x for x in A_PL]), COLOR_A), rate_func=there_and_back_with_pause), run_time=1.6)
            self.play(Transform(fb, flecha(O, p([1.5*x for x in B_PL]), COLOR_B), rate_func=there_and_back_with_pause), run_time=1.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sus combinaciones lineales <bookmark mark='l'/> llenan todo el plano.""",
                                    """Their linear combinations <bookmark mark='l'/> fill the whole plane.""")) as tracker:
            self.wait_until_bookmark("l")
            self.remove(fa, fb); self.play(FadeOut(la), FadeOut(lb), run_time=0.3)
            dib = always_redraw(tramos); F = always_redraw(formula)
            # barrido en zigzag por filas del resultado (x, y), que así no sale de la cuadrícula:
            # s = (y + 2x)/10, t = 4s − x (las flechas intermedias tampoco salen)
            def st(x, y): s_ = (y + 2*x)/10; return s_, 4*s_ - x
            s0, t0 = st(-6.5, -3); s.set_value(s0); t.set_value(t0)
            huella = rastro(lambda: p(fin()), cada=0.025, dentro=dentro)
            self.add(dib, huella, F)   # sin FadeIn: always_redraw cambia de número de piezas
            for j, y_ in enumerate(np.linspace(-3, 3, 9)):
                xa, xb = (-6.5, 6.5) if j % 2 == 0 else (6.5, -6.5)
                s_, t_ = st(xa, y_); self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=0.2, rate_func=linear)
                s_, t_ = st(xb, y_); self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=0.75, rate_func=linear)
            huella.clear_updaters()
            color_plano = Rectangle(width=ejes.width, height=ejes.height, stroke_width=0, fill_color=COLOR_RESULTADO,
                                    fill_opacity=0.22).move_to(ejes)
            self.play(FadeIn(color_plano), FadeOut(huella), run_time=0.8)
        self.wait(0.8)
        
        P_EJ = [6, -2]   # = 1·a + (−2)·b
        punto = Dot(p(P_EJ), radius=0.11, color=COLOR_ESCALAR)
        coord = tx(r"(6,\,-2)", COLOR_ESCALAR, 36).next_to(punto, RIGHT, buff=0.15)
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='p'/> a este punto <bookmark mark='c'/> llegamos con estos coeficientes.""",
                                    """For example, <bookmark mark='p'/> we reach this point <bookmark mark='c'/> with these coefficients.""")) as tracker:
            self.play(FadeOut(color_plano), s.animate.set_value(1), t.animate.set_value(1), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(GrowFromCenter(punto), FadeIn(coord), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(t.animate.set_value(-2), run_time=1.2)
            self.remove(F); F_fijo = formula(); self.add(F_fijo)
            self.play(*[F_fijo[1][j].animate.scale(1.2) for j in (0, 3)], run_time=0.3)
        self.wait(1.0)
        self.play(*[F_fijo[1][j].animate.scale(1/1.2) for j in (0, 3)], run_time=0.3)
        
        recta_a = DashedLine(p([-1.75*x for x in A_PL]), p([1.75*x for x in A_PL]), color=COLOR_A, stroke_width=3)
        with self.voiceover(text=tr("""Pero si el segundo vector <bookmark mark='s'/> está en la recta del primero, no ganamos nada: <bookmark mark='t'/> seguimos en esa recta.""",
                                    """But if the second vector <bookmark mark='s'/> lies on the line of the first, we gain nothing: <bookmark mark='t'/> we stay on that line.""")) as tracker:
            self.play(FadeOut(punto), FadeOut(coord), FadeOut(F_fijo), run_time=0.4)
            F = always_redraw(formula); self.add(F)
            self.play(s.animate.set_value(1), t.animate.set_value(1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(Create(recta_a), k.animate.set_value(1), run_time=1.2)
            self.wait_until_bookmark("t")
            huella = rastro(lambda: p(fin()), cada=0.03, dentro=dentro); self.add(huella)
            for s_, t_ in ((1.2, -1.0), (-1.0, 1.0), (-1.2, -1.0), (1.0, 1.0)):
                self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=1.2)
            huella.clear_updaters()
        self.wait(1.5)
        
        self.pausa_media()

class L02_V04_E03_Espacio(MiEscena3DConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("En el espacio", "In space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        self.add_fixed_in_frame_mobjects(cabecera); self.remove(cabecera)
        self.set_camera_orientation(phi=68*DEGREES, theta=-135*DEGREES, zoom=0.95)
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
            recta = Line3D(p3([-2.4*x for x in U3]), p3([2.4*x for x in U3]), color=COLOR_A, thickness=0.02)
            self.play(FadeIn(recta), FadeOut(huella), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las de dos vectores <bookmark mark='v'/> que no están en la misma recta <bookmark mark='p'/> forman un plano que pasa por el origen.<bookmark mark='v2'/>""",
                                    """Those of two vectors <bookmark mark='v'/> that are not on the same line <bookmark mark='p'/> form a plane through the origin.""")) as tracker:
            self.wait_until_bookmark("v")
            fv = flecha3d(ejes, V3, COLOR_B)
            self.play(FadeIn(fv), run_time=0.6)
            self.wait_until_bookmark("p")
            self.remove(fu); fr = always_redraw(lambda: flecha3d(ejes, fin(), COLOR_RESULTADO)); self.add(fr)
            huella = rastro(lambda: p3(fin()), cada=0.025, dot=pto); self.add(huella)
            s.set_value(-1.6); t.set_value(-1.6)
            for j, t_ in enumerate(np.linspace(-1.6, 1.6, 9)):
                self.play(t.animate.set_value(t_), run_time=0.15)
                self.play(s.animate.set_value(1.6 if j % 2 == 0 else -1.6), run_time=0.6, rate_func=linear)
            huella.clear_updaters()
            plano = plano3d(ejes, U3, V3)
            self.play(FadeIn(plano), FadeOut(huella), FadeOut(fr), FadeOut(recta), run_time=1.0)
            fu = flecha3d(ejes, U3, COLOR_A); self.add(fu)
        self.wait(0.6)
        # el plano de canto: la cámara mira en la dirección de u, que está en el plano
        self.stop_ambient_camera_rotation()
        self.move_camera(phi=45*DEGREES, theta=0*DEGREES, run_time=2.0)
        self.wait(1.5)
        self.move_camera(phi=68*DEGREES, theta=-135*DEGREES, run_time=2.0)
        self.wait(0.8)
        
        self.pausa_media()

class L02_V04_E04_TercerVector(MiEscena3DConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un tercer vector", "A third vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        self.add_fixed_in_frame_mobjects(cabecera); self.remove(cabecera)
        self.set_camera_orientation(phi=68*DEGREES, theta=-135*DEGREES, zoom=0.72)
        ejes = espacio3d()
        plano = plano3d(ejes, U3, V3)
        fu, fv = flecha3d(ejes, U3, COLOR_A), flecha3d(ejes, V3, COLOR_B)
        fw = flecha3d(ejes, W_FUERA, COLOR_C)
        copias = VGroup(*[plano3d(ejes, U3, V3, opacidad=0.18).shift(ejes.c2p(*[c*x for x in W_FUERA]) - ejes.c2p(0, 0, 0))
                          for c in (-1.6, -0.8, 0.8, 1.6)])
        cubo = Cube(side_length=4.4, fill_opacity=0.08, fill_color=BLUE_D, stroke_width=1, stroke_color=BLUE_D).move_to(ejes.c2p(0, 0, 0))
        
        self.play(Write(cabecera), FadeIn(ejes), FadeIn(plano), FadeIn(fu), FadeIn(fv), run_time=1.0)
        self.begin_ambient_camera_rotation(rate=0.05)
        with self.voiceover(text=tr("""Si añadimos un tercer vector <bookmark mark='w'/> que no está en ese plano, podemos salir de él: <bookmark mark='s'/> las combinaciones lineales de los tres llenan todo el espacio.""",
                                    """If we add a third vector <bookmark mark='w'/> that is not in that plane, we can leave it: <bookmark mark='s'/> the linear combinations of the three fill the whole space.""")) as tracker:
            self.wait_until_bookmark("w")
            self.play(FadeIn(fw), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(LaggedStart(*[FadeIn(c_) for c_ in copias], lag_ratio=0.3), run_time=1.6)
            self.play(FadeIn(cubo), run_time=0.8)
        self.wait(1.2)
        
        fw_d = flecha3d(ejes, W_DENTRO, COLOR_C)
        with self.voiceover(text=tr("""Si el tercero <bookmark mark='e'/> ya está en el plano, seguimos en el mismo plano.""",
                                    """If the third one <bookmark mark='e'/> is already in the plane, we stay in the same plane.""")) as tracker:
            self.play(FadeOut(copias), FadeOut(cubo), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(Transform(fw, fw_d), run_time=1.0)
            self.play(plano.animate.set_fill(opacity=0.7), rate_func=there_and_back, run_time=1.0)
        self.wait(1.5)
        self.stop_ambient_camera_rotation()
        
        self.pausa_media()

class L02_V04_E05_MasComponentes(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Con más componentes", "With more components"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        v5 = IntegerMatrix([[x] for x in V5], v_buff=0.62, left_bracket="(", right_bracket=")").scale(0.8)
        v5.get_entries().set_color(COLOR_A)
        v5.move_to([-3.8, -0.3, 0])
        r1 = Tex(tr(r"1 vector $\to$ una recta", r"1 vector $\to$ a line"), font_size=40)
        r2 = Tex(tr(r"2 vectores $\to$ un plano", r"2 vectors $\to$ a plane"), font_size=40)
        r3 = Tex(tr(r"3 vectores $\to$ \dots", r"3 vectors $\to$ \dots"), font_size=40)
        VGroup(r1, r2, r3).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([2.2, -0.3, 0])
        
        with self.voiceover(text=tr("""Con vectores de más de tres componentes ya no podemos dibujarlo, pero la idea es la misma: <bookmark mark='r'/> un vector da una recta, <bookmark mark='n'/> y cada vector nuevo añade una dirección, siempre que no esté ya entre las combinaciones lineales de los anteriores.""",
                                    """With vectors of more than three components we can no longer draw it, but the idea is the same: <bookmark mark='r'/> one vector gives a line, <bookmark mark='n'/> and each new vector adds a direction, as long as it is not already among the linear combinations of the previous ones.""")) as tracker:
            self.play(Write(cabecera), FadeIn(v5), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(r1), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r2), run_time=0.6)
            self.wait(0.5)
            self.play(FadeIn(r3), run_time=0.6)
        self.wait(1.5)
        
        self.pausa_media()

class L02_V04_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        xs = (-5.1, -1.7, 1.7, 5.1)
        figs = [figura(tp, [x, 0.5, 0]) for tp, x in zip(("punto", "recta", "plano", "espacio"), xs)]
        textos = (tr("vector nulo", "zero vector"), tr("un vector", "one vector"), tr("dos vectores", "two vectors"), tr("tres vectores", "three vectors"))
        dan = (tr("un punto", "a point"), tr("una recta", "a line"), tr("un plano", "a plane"), tr("todo el espacio", "the whole space"))
        rots = [VGroup(Tex(a_, font_size=36).set_color(GRAY_B), Tex(b_, font_size=40)).arrange(DOWN, buff=0.2).move_to([x, -2.1, 0])
                for a_, b_, x in zip(textos, dan, xs)]
        
        with self.voiceover(text=tr("""Resumamos. Las combinaciones lineales del vector nulo <bookmark mark='n'/> forman un punto; las de otro vector, <bookmark mark='r'/> una recta que pasa por el origen. Con dos vectores <bookmark mark='p'/> podemos obtener un plano, y con tres, <bookmark mark='e'/> todo el espacio.""",
                                    """Let us sum up. The linear combinations of the zero vector <bookmark mark='n'/> form a point; those of another vector, <bookmark mark='r'/> a line through the origin. With two vectors <bookmark mark='p'/> we can get a plane, and with three, <bookmark mark='e'/> the whole space.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            for m, f_, r_ in zip("nrpe", figs, rots):
                self.wait_until_bookmark(m)
                self.play(FadeIn(f_), FadeIn(r_), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo escribiremos las combinaciones lineales de forma compacta: como el producto de una matriz por un vector.<bookmark mark='v2'/>""",
                                    """In the next video we will write linear combinations in a compact form: as the product of a matrix and a vector.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
