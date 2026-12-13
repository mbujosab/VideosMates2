from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Combinaciones lineales", "Linear combinations")

A_V, B_V = [4, 1], [1, 3]   # lo que avanzan en una hora la alfombra y la escoba: km al este, km al norte (2026-12-09)
# la letra de cada vector es la inicial de su vehículo en cada idioma (Marcos, 2026-12-09): alfombra y escoba, carpet y broomstick
VA, VB = tr(r"\Vect{a}", r"\Vect{c}"), tr(r"\Vect{e}", r"\Vect{b}")
X_EJ, Y_EJ, Z_EJ = [1, 1, -2], [1, -2, 1], [-2, 1, 1]   # Ejercicio del libro: 2x + 2y + 2z = 0


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def con_nombre(tex, mob, font_size=48):
    return VGroup(MathTex(tex, tex_template=myTemplate, font_size=font_size), mob).arrange(RIGHT, buff=0.2)


def leyenda(rotulos, v, x_der, font_size=30):
    """Rótulos alineados a la derecha en x_der, cada uno a la altura de su componente de v (como en V08)."""
    filas = VGroup(*[Tex(r, font_size=font_size) for r in rotulos])
    for f, e in zip(filas, v.get_entries()):
        f.move_to([x_der - f.width/2, e.get_y(), 0])
    return filas


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def resalta(escena, mobs, color=COLOR_ESCALAR, factor=1.3, run_time=0.3):
    """Resaltado inmediato y sostenido (color y tamaño), sin la subida lenta de Indicate."""
    escena.play(*[x.animate.set_color(color).scale(factor) for x in mobs], run_time=run_time)


def apaga(escena, mobs, color=WHITE, factor=1.3, run_time=0.3):
    escena.play(*[x.animate.set_color(color).scale(1/factor) for x in mobs], run_time=run_time)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.06):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (coeficiente y su vector)."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def cuenta_vectores(k1, n1, c1, v1, k2, n2, c2, v2, escala=0.8):
    """k1 n1 + k2 n2 = (k1 v1) + (k2 v2) = (resultado): piezas de una cuenta concreta.
    Índices: 0 k1, 1 n1, 2 +, 3 k2, 4 n2, 5 =, 6 vector, 7 +, 8 vector, 9 =, 10 resultado."""
    p1 = [k1*x for x in v1]; p2 = [k2*x for x in v2]
    r = [a + b for a, b in zip(p1, p2)]
    piezas = [tx(str(k1), COLOR_ESCALAR), tx(n1, c1), tx("+"), tx(str(k2), COLOR_ESCALAR), tx(n2, c2), tx("="),
              vector_col(p1, escala=escala), tx("+"), vector_col(p2, escala=escala), tx("="), vector_col(r, escala=escala)]
    return fila(piezas, pegados=(0, 3))

class L02_V03_CombinacionesLineales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        # el mapa, a la izquierda
        mapa = NumberPlane(x_range=(-1, 10, 1), y_range=(-1, 8, 1), x_length=6.05, y_length=4.95,
                           background_line_style={"stroke_width": 3, "stroke_opacity": 0.4}).add_coordinates(font_size=22)
        mapa.move_to([-3.7, -0.75, 0])   # H4 (auditoría 4): margen a la izquierda
        O = mapa.c2p(0, 0)
        def p(v): return mapa.c2p(*v)
        def flecha(ini, fin, color, ancho=5):
            return Arrow(ini, fin, buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12, tip_length=0.22)
        def junto(f, lado, d=0.28):
            """Posición de la letra de una flecha: junto a su centro, a un lado."""
            u = f.get_end() - f.get_start(); u = u/np.linalg.norm(u)
            return f.get_center() + lado*d*np.array([-u[1], u[0], 0])
        este = Tex(tr("este", "east"), font_size=32).next_to(p([10, 0]), UP, buff=0.1).shift(0.35*LEFT)
        norte = Tex(tr("norte", "north"), font_size=32).next_to(p([0, 8]), RIGHT, buff=0.3).shift(0.2*DOWN)
        A2 = [2*x for x in A_V]; LL1 = [x + y for x, y in zip(A2, B_V)]          # 2a + 1b
        LL2 = [x + 2*y for x, y in zip(A_V, B_V)]                                 # 1a + 2b
        fa, fb = flecha(O, p(A_V), COLOR_A), flecha(O, p(B_V), COLOR_B)
        la = tx(VA, COLOR_A, 36).move_to(junto(fa, 1)); lb = tx(VB, COLOR_B, 36).move_to(junto(fb, -1))
        fa2, fb1 = flecha(O, p(A2), COLOR_A), flecha(p(A2), p(LL1), COLOR_B)
        fr = flecha(O, p(LL1), COLOR_RESULTADO, 6)
        fa1, fb2 = flecha(O, p(A_V), COLOR_A), flecha(p(A_V), p(LL2), COLOR_B)
        fr2 = flecha(O, p(LL2), COLOR_RESULTADO, 6)
        # los vectores y la cuenta, a la derecha
        a, b = vector_col(A_V, COLOR_A, 0.75), vector_col(B_V, COLOR_B, 0.75)
        na, nb = con_nombre(VA + "=", a, 44), con_nombre(VB + "=", b, 44)
        na[0].set_color(COLOR_A); nb[0].set_color(COLOR_B)
        VGroup(na, nb).arrange(RIGHT, buff=0.7).move_to([0, 1.3, 0]).to_edge(RIGHT, buff=0.6)
        ley = leyenda([tr("km al este", "km east"), tr("km al norte", "km north")], a, na.get_left()[0] - 0.25, font_size=32)
        rot_a = Tex(tr("alfombra", "carpet"), font_size=34).set_color(COLOR_A).next_to(a, UP, buff=0.25)
        rot_b = Tex(tr("escoba", "broomstick"), font_size=34).set_color(COLOR_B).next_to(b, UP, buff=0.25)
        rot_b.align_to(rot_a, DOWN)
        en_1h = Tex(tr("en una hora", "in one hour"), font_size=32)
        en_1h.move_to([ley.get_right()[0] - en_1h.width/2, rot_a.get_y(), 0])
        om = omega("normal", alto=1.2, mira=UL).to_corner(DR, buff=0.3)
        c21 = cuenta_vectores(2, VA, COLOR_A, A_V, 1, VB, COLOR_B, B_V)
        c12 = cuenta_vectores(1, VA, COLOR_A, A_V, 2, VB, COLOR_B, B_V)
        for c in (c21, c12):
            c.scale(min(1, 6.7/c.width))
        c21.move_to([3.05, -1.1, 0])
        c12.shift(c21[5].get_center() - c12[5].get_center())   # mismos tamaños: glifo a glifo sobre c21
        cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR)
        llave = Brace(VGroup(*c12[0:5]), DOWN, color=COLOR_ESCALAR)
        cl.next_to(llave, DOWN, buff=0.15).align_to(llave, LEFT)   # H4: no roza el «este» del mapa
        
        with self.voiceover(text=tr("""En este vídeo veremos la operación más importante de este curso: la combinación lineal de vectores.""",
                                    """In this video we will look at the most important operation in this course: the linear combination of vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            entra(self, om)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Omega tiene dos vehículos: <bookmark mark='a'/> una alfombra voladora <bookmark mark='b'/> y una escoba mágica. <bookmark mark='v'/> El vector de cada uno indica su avance <bookmark mark='r'/> hacia el este y hacia el norte <bookmark mark='h'/> tras una hora de viaje.<bookmark mark='v2'/>""",
                                    """Omega has two vehicles: <bookmark mark='a'/> a flying carpet <bookmark mark='b'/> and a magic broomstick. <bookmark mark='v'/> The vector for each vehicle tells us <bookmark mark='r'/> how far that vehicle travels east and north <bookmark mark='h'/> in one hour.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(mapa), FadeIn(este), FadeIn(norte), run_time=0.8)
            self.wait_until_bookmark("a")
            cambia(self, om, "alegria", run_time=0.3)
            self.play(GrowArrow(fa), FadeIn(la), FadeIn(rot_a), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(GrowArrow(fb), FadeIn(lb), FadeIn(rot_b), run_time=0.7)
            cambia(self, om, "normal", run_time=0.3)
            self.wait_until_bookmark("v")
            self.play(FadeIn(na), FadeIn(nb), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ley), run_time=0.6)
            self.wait_until_bookmark("h")
            self.play(FadeIn(en_1h), run_time=0.5)
        self.wait(0.8)
        
        # Marcos, 2026-12-09: aunque sean mágicos, cada vehículo se mueve siempre a lo largo de la dirección de su flecha
        dir_a = DashedLine(p([-1, -0.25]), p([10, 2.5]), color=COLOR_A, stroke_width=3, dash_length=0.12).set_opacity(0.7)
        dir_b = DashedLine(p([-1/3, -1]), p([8/3, 8]), color=COLOR_B, stroke_width=3, dash_length=0.12).set_opacity(0.7)
        with self.voiceover(text=tr("""Aunque son mágicos, cada vehículo vuela siempre <bookmark mark='d'/> en la misma dirección: la que señala su flecha.<bookmark mark='v2'/>""",
                                    """Although they are magic, each vehicle always flies <bookmark mark='d'/> along the same line: the line of its arrow.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(Create(dir_a), Create(dir_b), run_time=1.0)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si Omega vuela <bookmark mark='d2'/> dos horas en la alfombra y <bookmark mark='u1'/> una en la escoba, <bookmark mark='m'/> multiplicamos cada vector por su número de horas <bookmark mark='s'/> y sumamos los resultados. <bookmark mark='c'/> Este vector dice adónde llega.<bookmark mark='v3'/>""",
                                    """Suppose Omega flies for <bookmark mark='d2'/> two hours on the carpet and <bookmark mark='u1'/> one hour on the broomstick. <bookmark mark='m'/> We multiply each vector by its number of hours <bookmark mark='s'/> and add the results. <bookmark mark='c'/> This vector tells us where Omega ends up.""")) as tracker:
            self.play(FadeIn(c21[0]), TransformFromCopy(na[0][0][0], c21[1]), FadeIn(c21[2]),
                      FadeIn(c21[3]), TransformFromCopy(nb[0][0][0], c21[4]), run_time=0.6)
            # H6 de la auditoría 4: el 2 y el 1 se señalan en «dos» y en «una» (marcas d2, u1 injertadas)
            self.wait_until_bookmark("d2")
            self.play(c21[0].animate(rate_func=there_and_back).scale(1.5), run_time=0.6)
            self.wait_until_bookmark("u1")
            self.play(c21[3].animate(rate_func=there_and_back).scale(1.5), run_time=0.6)
            self.wait_until_bookmark("m")
            # los productos: en la cuenta, cada vector nace del suyo; en el mapa, la flecha de la alfombra se estira al doble
            self.play(FadeIn(c21[5]), FadeIn(c21[6].get_brackets()), FadeIn(c21[8].get_brackets()), FadeIn(c21[7]),
                      *[TransformFromCopy(a.get_entries()[k], c21[6].get_entries()[k]) for k in range(2)],
                      *[TransformFromCopy(b.get_entries()[k], c21[8].get_entries()[k]) for k in range(2)],
                      Transform(fa, fa2), la.animate.move_to(junto(fa2, 1)), run_time=1.2)
            self.wait_until_bookmark("s")
            # la suma: la flecha de la escoba, a continuación de la otra
            self.play(FadeIn(c21[9]), FadeIn(c21[10].get_brackets()),
                      *[TransformFromCopy(VGroup(c21[6].get_entries()[k], c21[8].get_entries()[k]), c21[10].get_entries()[k])
                        for k in range(2)],
                      Transform(fb, fb1), lb.animate.move_to(junto(fb1, -1)), FadeOut(dir_a), FadeOut(dir_b), run_time=1.2)
            self.wait_until_bookmark("c")
            self.play(GrowArrow(fr), c21[10].animate.set_color(COLOR_ESCALAR), run_time=0.7)
            cambia(self, om, "alegria")
            self.wait(0.8)
            self.play(c21[10].animate.set_color(WHITE), run_time=0.3)
            cambia(self, om, "normal", mira=UL)   # la alegría dura un instante
        self.wait(1.0)
        
        # una cuenta por estado: cambian los coeficientes y las componentes; signos, letras y paréntesis se quedan
        with self.voiceover(text=tr("""Con otros tiempos de vuelo, <bookmark mark='o'/> llega a otro sitio.""",
                                    """With different flying times, <bookmark mark='o'/> Omega ends up somewhere else.""")) as tracker:
            # mientras los coeficientes nuevos conviven con los vectores viejos, lo que hay a la derecha del primer igual y la
            # flecha del resultado quedan al 30 % (sin igualdad falsa)
            self.play(FadeTransform(c21[0], c12[0]), FadeTransform(c21[3], c12[3]),
                      *[c21[k].animate.set_opacity(0.3) for k in range(5, 11)],
                      *[m.animate.set_opacity(0.3) for m in (fr, fa, fb, la, lb)], run_time=0.6)   # H6 (auditoría 4): también las flechas
            self.wait_until_bookmark("o")
            anims, quedan = [], [c21[5], c21[7], c21[9]] + [c21[k].get_brackets() for k in (6, 8, 10)]
            for k in (6, 8, 10):
                for x, y in zip(c21[k].get_entries(), c12[k].get_entries()):
                    if x.get_value() != y.get_value():
                        anims.append(FadeTransform(x, y))
                    else:
                        quedan.append(x)
            self.play(*anims, *[m.animate.set_opacity(1) for m in quedan],
                      Transform(fa, fa1), la.animate.move_to(junto(fa1, 1)).set_opacity(1),
                      Transform(fb, fb2), lb.animate.move_to(junto(fb2, -1)).set_opacity(1), Transform(fr, fr2), run_time=1.2)
        # la cuenta en pantalla pasa a ser c12 (sin que nada se mueva: mismas posiciones)
        familia = set(c21.get_family())   # también los grupos sueltos (get_brackets() de un FadeIn) con piezas de c21
        self.remove(*[m for m in self.mobjects if any(x in familia for x in m.get_family())])
        self.add(c12)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Hemos multiplicado <bookmark mark='d'/> cada vector por un número y <bookmark mark='h'/> hemos sumado los resultados. <bookmark mark='n'/> Esta operación es una combinación lineal de los dos vectores.""",
                                    """We have multiplied <bookmark mark='d'/> each vector by a number and <bookmark mark='h'/> added the results. <bookmark mark='n'/> This operation is a linear combination of the two vectors.""")) as tracker:
            self.wait_until_bookmark("d")
            m1, m2 = marco(VGroup(c12[0], c12[1])), marco(VGroup(c12[3], c12[4]))
            self.play(Create(m1), Create(m2), run_time=0.4)
            self.wait_until_bookmark("h")
            for x in (c12[2], c12[10]):
                x.save_state()
            self.play(FadeOut(m1), FadeOut(m2), c12[2].animate.set_color(COLOR_ESCALAR).scale(1.4),
                      c12[10].animate.set_color(COLOR_ESCALAR).scale(1.12), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(Restore(c12[2]), Restore(c12[10]), GrowFromCenter(llave), FadeIn(cl), run_time=0.7)
        self.wait(1.5)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        vs = [tx(r"\Vect[1]{b}"), tx(r","), tx(r"\Vect[2]{b}"), tx(r","), tx(r"\ldots"), tx(r","), tx(r"\Vect[p]{b}")]
        fila(vs, buff=0.3).move_to([0, 1.9, 0])
        for k in (1, 3, 5):
            vs[k].align_to(vs[0], DOWN)
        ks = [tx(f"a_{k}", COLOR_ESCALAR) for k in ("1", "2", "p")]
        for kk, v in zip(ks, (vs[0], vs[2], vs[6])):
            kk.next_to(v, DOWN, buff=0.45)
        # la combinación: a1 b1 + a2 b2 + ... + ap bp
        CL = MathTex("a_1", r"\Vect[1]{b}", "+", "a_2", r"\Vect[2]{b}", "+", r"\cdots", "+", "a_p", r"\Vect[p]{b}",
                     tex_template=myTemplate, font_size=52).move_to([0, -1.2, 0])   # sitio para las flechas de los coeficientes
        for k in (0, 3, 8):
            CL[k].set_color(COLOR_ESCALAR)
        rot_cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR).next_to(CL, DOWN, buff=0.5)
        rot_co = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).next_to(CL, UP, buff=0.95)
        flechas = VGroup(*[Arrow(rot_co.get_bottom() + 0.08*DOWN, CL[k].get_top() + 0.15*UP, buff=0, color=COLOR_ESCALAR,
                                 stroke_width=3, tip_length=0.18, max_tip_length_to_length_ratio=0.3) for k in (0, 3, 8)])
        
        with self.voiceover(text=tr("""En general, tomemos <bookmark mark='v'/> varios vectores con la misma cantidad de componentes, <bookmark mark='k'/> y un número para cada uno.""",
                                    """In general, take <bookmark mark='v'/> several vectors with the same number of components, <bookmark mark='k'/> and a number for each vector.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("v")
            self.play(FadeIn(VGroup(*vs)), run_time=0.8)
            self.wait_until_bookmark("k")
            self.play(FadeIn(VGroup(*ks)), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multiplicamos <bookmark mark='m'/> cada vector por su número <bookmark mark='s'/> y sumamos los resultados. <bookmark mark='r'/> El vector que obtenemos es una combinación lineal de esos vectores.""",
                                    """We multiply <bookmark mark='m'/> each vector by its number <bookmark mark='s'/> and add the results. <bookmark mark='r'/> The vector we get is a linear combination of those vectors.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(*[TransformFromCopy(o, CL[d]) for o, d in ((ks[0], 0), (vs[0], 1), (ks[1], 3), (vs[2], 4), (vs[4], 6),
                                                                 (ks[2], 8), (vs[6], 9))], run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(CL[k]) for k in (2, 5, 7)], run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(rot_cl), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Los números son <bookmark mark='c'/> los coeficientes de la combinación lineal.""",
                                    """The numbers are <bookmark mark='c'/> the coefficients of the linear combination.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(rot_co), *[GrowArrow(f) for f in flechas],
                      *[CL[k].animate.scale(1.25) for k in (0, 3, 8)], run_time=0.5)
        self.wait(0.6)
        self.play(*[CL[k].animate.scale(1/1.25) for k in (0, 3, 8)], run_time=0.3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Una combinación lineal solo usa dos operaciones: <bookmark mark='p'/> el producto de un vector por un escalar <bookmark mark='s'/> y la suma de vectores.<bookmark mark='v2'/>""",
                                    """A linear combination uses only two operations: <bookmark mark='p'/> multiplying a vector by a scalar, <bookmark mark='s'/> and adding vectors.""")) as tracker:
            self.wait_until_bookmark("p")
            # Marcos, 2026-12-07: recuadros en los tres productos y después en los tres signos más (el más crecido en
            # amarillo, H3 de la auditoría 3, se veía peor que el recuadro de los productos)
            m1 = VGroup(*[marco(VGroup(CL[i], CL[i + 1])) for i in (0, 3, 8)])
            self.play(Create(m1), run_time=0.4)
            self.wait_until_bookmark("s")
            m2 = VGroup(*[marco(CL[i]) for i in (2, 5, 7)])
            self.play(FadeOut(m1), Create(m2), run_time=0.4)
        self.wait(0.8)
        self.play(FadeOut(m2), run_time=0.3)
        
        # el ejemplo del libro: los vectores de arriba dejan su sitio al ejemplo
        EJ = MathTex("3", r"\Vect{u}", "+", r"\Vect{v}", "-", "7", r"\Vect{w}", "+", "2", r"\Vect{z}",   # otras letras que las de la definición (auditoría H1)
                     tex_template=myTemplate, font_size=52).move_to([0, 1.75, 0])
        for k, c in ((1, COLOR_A), (3, COLOR_B), (6, COLOR_C)):
            EJ[k].set_color(c)
        coef = {k: tx(t, COLOR_ESCALAR, 40) for k, t in ((1, "3"), (3, "1"), (6, "-7"), (9, "2"))}
        for k, m in coef.items():
            m.next_to(EJ[k], DOWN, buff=0.35)
        coef[6].next_to(VGroup(EJ[5], EJ[6]), DOWN, buff=0.35)
        for m in coef.values():
            m.align_to(coef[1], DOWN)
        rot_co2 = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR)   # H4 de la auditoría 3
        rot_co2.next_to(coef[1], LEFT, buff=0.7)
        
        with self.voiceover(text=tr("""Un vector sin número delante <bookmark mark='u'/> tiene coeficiente uno, <bookmark mark='r'/> y un vector que se resta, <bookmark mark='n'/> coeficiente negativo.""",
                                    """A vector with no number in front <bookmark mark='u'/> has coefficient one, <bookmark mark='r'/> and a vector that is subtracted <bookmark mark='n'/> has a negative coefficient.""")) as tracker:
            self.play(FadeOut(VGroup(*vs, *ks)), FadeOut(rot_co), FadeOut(flechas), FadeIn(EJ), run_time=0.8)
            self.wait_until_bookmark("u")
            resalta(self, [EJ[3]], color=COLOR_B, factor=1.25)
            self.play(FadeIn(coef[3], shift=0.2*DOWN), FadeIn(rot_co2), run_time=0.4)
            self.wait_until_bookmark("r")   # auditoría del inglés, 2026-12-07: el recuadro, en «un vector que se resta»
            apaga(self, [EJ[3]], color=COLOR_B, factor=1.25)
            self.play(Create(marco(VGroup(EJ[4], EJ[5], EJ[6]))), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeIn(coef[6], shift=0.2*DOWN), FadeIn(coef[1]), FadeIn(coef[9]), run_time=0.6)
        self.wait(1.5)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un ejercicio", "An exercise"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        VX, VY, VZ = r"\Vect{x}", r"\Vect{y}", r"\Vect{z}"
        x, y, z = vector_col(X_EJ, COLOR_A), vector_col(Y_EJ, COLOR_B), vector_col(Z_EJ, COLOR_C)
        nx, ny, nz = con_nombre(VX + "=", x), con_nombre(VY + "=", y), con_nombre(VZ + "=", z)
        for n_, col in ((nx, COLOR_A), (ny, COLOR_B), (nz, COLOR_C)):
            n_[0].set_color(col)
        VGroup(nx, ny, nz).arrange(RIGHT, buff=1.2).move_to([0, 1.5, 0])
        dos = [tx("2", COLOR_ESCALAR) for _ in range(3)]
        piezas = [dos[0], tx(VX, COLOR_A), tx("+"), dos[1], tx(VY, COLOR_B), tx("+"), dos[2], tx(VZ, COLOR_C), tx("="),
                  vector_col([2*v for v in X_EJ]), tx("+"), vector_col([2*v for v in Y_EJ]), tx("+"), vector_col([2*v for v in Z_EJ]),
                  tx("="), vector_col([0, 0, 0]), tx("="), tx(r"\Vect{0}")]
        cuenta = fila(piezas, pegados=(0, 3, 6), buff=0.18)
        cuenta.scale_to_fit_width(min(cuenta.width, 12.4)).move_to([-0.3, -1.0, 0])   # H6, auditoría 2: margen a la derecha
        
        with self.voiceover(text=tr("""Tomemos estos tres vectores.""",
                                    """Take these three vectors.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nx), FadeIn(ny), FadeIn(nz), run_time=1)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $2\Vect{x}+2\Vect{y}+2\Vect{z}$.", r"Calculate $2\Vect{x}+2\Vect{y}+2\Vect{z}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule esta combinación lineal.",
                                                 "Pause the video and calculate this linear combination."),
                               al_invitar=lambda: self.play(*[FadeIn(piezas[k]) for k in range(8)], run_time=0.6))
        
        with self.voiceover(text=tr("""Multiplicamos <bookmark mark='m'/> cada vector por dos <bookmark mark='s'/> y sumamos componente a componente. <bookmark mark='r'/> El resultado es el vector nulo.""",
                                    """We multiply <bookmark mark='m'/> each vector by two <bookmark mark='s'/> and add component by component. <bookmark mark='r'/> The result is the zero vector.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(piezas[8]), FadeIn(piezas[10]), FadeIn(piezas[12]),
                      *[FadeIn(piezas[k].get_brackets()) for k in (9, 11, 13)],
                      *[TransformFromCopy(v.get_entries()[i], piezas[k].get_entries()[i]) for v, k in ((x, 9), (y, 11), (z, 13))
                        for i in range(3)], run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(piezas[14]), FadeIn(piezas[15].get_brackets()),
                      *[TransformFromCopy(VGroup(*[piezas[k].get_entries()[i] for k in (9, 11, 13)]), piezas[15].get_entries()[i])
                        for i in range(3)], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(piezas[16]), FadeIn(piezas[17]), run_time=0.5)
        self.wait(1.0)
        
        # H2 de la auditoría 3 («Con todos los coeficientes cero, cualquier combinación lineal da el vector nulo. Esta lo da
        # con coeficientes distintos de cero.») probada y descartada por Marcos el 2026-12-07: pausa antes de «cero», que
        # sonaba suelto, y la narración quedaba mal hilada. Vuelve la frase anterior, con su toma.
        with self.voiceover(text=tr("""Una combinación lineal puede dar el vector nulo sin que sus coeficientes sean cero.""",
                                    """A linear combination can give the zero vector even when its coefficients are not zero.""")) as tracker:
            resalta(self, dos, factor=1.15)   # 1,3 pisaba las letras (auditoría 3)
            self.play(piezas[17].animate.set_color(COLOR_ESCALAR).scale(1.15), run_time=0.4)   # H3 de la auditoría 3: sin recuadro
        self.wait(1.5)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Otros coeficientes", "Other coefficients"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # H3 (auditoría 4): desde -3, para que la parada con la alfombra hacia atrás no quede pegada al borde
        ejes = NumberPlane(x_range=(-3, 10, 1), y_range=(-3, 6, 1), x_length=7.15, y_length=4.95,
                           background_line_style={"stroke_width": 3, "stroke_opacity": 0.4}).add_coordinates(font_size=22)
        ejes.move_to([-3.15, -0.65, 0])
        O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        def flecha(ini, fin, color, ancho=5):
            return Arrow(ini, fin, buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12, tip_length=0.22)
        este = Tex(tr("este", "east"), font_size=32).next_to(p([10, 0]), UP, buff=0.1).shift(0.35*LEFT)
        norte = Tex(tr("norte", "north"), font_size=32).next_to(p([0, 6]), RIGHT, buff=0.3).shift(0.2*DOWN)
        s, t = ValueTracker(2), ValueTracker(1)   # el viaje de la escena 1
        
        # la fórmula con los coeficientes a la vista: s a + t b = (resultado)
        def decimal(v):
            """Un entero sin decimales (2, no 2,0); si no, una cifra decimal, en español con coma (0,5), en inglés con punto.
            En las paradas solo hay enteros y medios; los demás decimales solo se ven mientras se mueve."""
            if abs(v - round(v)) < 0.05:
                return str(int(round(v)))
            t = f"{v:.1f}"
            return t.replace(".", "{,}") if LANG == "es" else t
        def num(tr_):
            v = tr_.get_value()   # un coeficiente negativo, entre paréntesis (nunca «+ −0,2»)
            return tx(decimal(v) if v > -0.05 else rf"({decimal(v)})", COLOR_ESCALAR)
        def formula():
            g = VGroup(num(s), tx(VA, COLOR_A), tx("+"), num(t), tx(VB, COLOR_B))
            fila(list(g), pegados=(0, 3))
            return g.move_to([4.3, 1.6, 0])
        def resultado_tex():
            v = [s.get_value()*a_ + t.get_value()*b_ for a_, b_ in zip(A_V, B_V)]
            m = Matrix([[decimal(v[0])], [decimal(v[1])]], v_buff=0.7, left_bracket="(", right_bracket=")",
                       element_alignment_corner=RIGHT).scale(0.8)
            return VGroup(tx("="), m).arrange(RIGHT, buff=0.2).move_to([4.3, 0.1, 0])
        def tramos():
            sa = [s.get_value()*v for v in A_V]
            fin = [sa_ + t.get_value()*b_ for sa_, b_ in zip(sa, B_V)]
            fa_, fb_ = flecha(O, p(sa), COLOR_A), flecha(p(sa), p(fin), COLOR_B)
            # cada tramo conserva su letra, junto a su punta, por fuera del triángulo que forma con el resultado
            letras = []
            lado = 1 if s.get_value()*t.get_value() >= 0 else -1
            for f_, l_, c_ in ((fa_, VA, COLOR_A), (fb_, VB, COLOR_B)):
                d = f_.get_end() - f_.get_start()
                if np.linalg.norm(d) > 0.15:
                    u = d/np.linalg.norm(d)
                    letras.append(tx(l_, c_, 40).move_to(f_.get_end() - 0.25*u + lado*0.3*np.array([u[1], -u[0], 0])))
            return (fa_, fb_, flecha(O, p(fin), COLOR_RESULTADO, 6), *letras)
        
        rot_cf = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).move_to([4.3, 2.85, 0])
        def flechas_cf():
            g = formula()
            return VGroup(*[Arrow(rot_cf.get_bottom() + 0.08*DOWN, g[k].get_top() + 0.12*UP, buff=0, color=COLOR_ESCALAR,
                                  stroke_width=3, tip_length=0.16, max_tip_length_to_length_ratio=0.35) for k in (0, 3)])
        # qué es cada vector (el vídeo se sostiene escena a escena)
        quien = VGroup(VGroup(tx(VA, COLOR_A, 36), Tex(tr("alfombra", "carpet"), font_size=32).set_color(COLOR_A)).arrange(RIGHT, buff=0.25),
                       VGroup(tx(VB, COLOR_B, 36), Tex(tr("escoba", "broomstick"), font_size=32).set_color(COLOR_B)).arrange(RIGHT, buff=0.25))
        quien.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.3, -2.3, 0])
        ini = VGroup(*tramos(), formula(), resultado_tex())   # estado inicial, fijo, para que entre con un fundido
        fl_ini = flechas_cf()
        
        # Marcos, 2026-12-09: faltaba decir qué son los coeficientes en el viaje (la escena 1 decía «su número de horas» y la 2,
        # «coeficientes», sin unirlos); en una frase propia, antes de los dos casos
        with self.voiceover(text=tr("""En el viaje de Omega, <bookmark mark='k'/> los coeficientes son las horas de vuelo de cada vehículo.""",
                                    """On Omega's trip, <bookmark mark='k'/> the coefficients are the flying times of the two vehicles, in hours.""")) as tracker:
            self.play(Write(cabecera), FadeIn(ejes), FadeIn(este), FadeIn(norte), FadeIn(quien), run_time=0.7)
            self.play(FadeIn(ini), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(FadeIn(rot_cf), FadeIn(fl_ini), run_time=0.5)
        # desde aquí todo sigue a los dos coeficientes
        self.remove(ini, fl_ini)
        sigue = always_redraw(lambda: VGroup(*tramos()))
        F_v = always_redraw(formula)
        R_v = always_redraw(resultado_tex)
        fl_cf = always_redraw(flechas_cf)
        self.add(sigue, F_v, R_v, fl_cf)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con media hora de alfombra, <bookmark mark='h'/> el coeficiente es un medio. <bookmark mark='n'/> Y si la escoba vuela hacia atrás, su coeficiente es negativo.<bookmark mark='v3'/>""",
                                    """With half an hour on the carpet, <bookmark mark='h'/> the carpet's coefficient is one half. <bookmark mark='n'/> And if the broomstick flies backwards, its coefficient is negative.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(s.animate.set_value(0.5), run_time=1.2)
            self.wait_until_bookmark("n")
            # H6 (auditoría 4): la línea de trazos de la escoba, por la punta de la alfombra: «la misma dirección» de la escena 1
            sa = [0.5*v for v in A_V]
            dir_b = DashedLine(p([sa[0] - 1.1*B_V[0], sa[1] - 1.1*B_V[1]]), p([sa[0] + 1.5*B_V[0], sa[1] + 1.5*B_V[1]]),
                               color=COLOR_B, stroke_width=3, dash_length=0.12).set_opacity(0.7)
            self.play(t.animate.set_value(-1), Create(dir_b), run_time=1.2)
        self.play(FadeOut(dir_b), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Al cambiar los coeficientes, la combinación lineal llega a otros puntos del plano.""",
                                    """As the coefficients change, the linear combination reaches other points in the plane.""")) as tracker:
            for s_, t_ in ((-0.5, 1), (1.5, 0.5), (1, 1)):
                self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=1.5)
                self.wait(1.3)
        # sin pausa al final (Marcos, 2026-12-04): la voz acabó durante las paradas y el resumen sigue sin más

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        CL = MathTex("a_1", r"\Vect[1]{b}", "+", "a_2", r"\Vect[2]{b}", "+", r"\cdots", "+", "a_p", r"\Vect[p]{b}",
                     tex_template=myTemplate, font_size=60).move_to([0, -0.4, 0])   # centrado en altura (auditoría H5)
        rot_cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR).next_to(CL, DOWN, buff=0.5)
        rot_co = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).next_to(CL, UP, buff=1.0)
        flechas = VGroup(*[Arrow(rot_co.get_bottom() + 0.08*DOWN, CL[k].get_top() + 0.15*UP, buff=0, color=COLOR_ESCALAR,
                                 stroke_width=3, tip_length=0.18, max_tip_length_to_length_ratio=0.3) for k in (0, 3, 8)])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='k'/> Una combinación lineal de varios vectores es <bookmark mark='s'/> la suma de esos vectores, cada uno multiplicado por un número. <bookmark mark='c'/> Esos números son sus coeficientes.""",
                                    """Let us sum up. <bookmark mark='k'/> A linear combination of several vectors is <bookmark mark='s'/> the sum of those vectors, each one multiplied by a number. <bookmark mark='c'/> Those numbers are its coefficients.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            # H5 de la auditoría 3: la fórmula entra al nombrarla (marca k injertada); en «la suma», los signos más
            self.wait_until_bookmark("k")
            self.play(FadeIn(CL), FadeIn(rot_cl), run_time=0.6)
            self.wait_until_bookmark("s")
            mas = [CL[k] for k in (2, 5, 7)]
            for x in mas:
                x.save_state()
            self.play(*[x.animate.set_color(COLOR_ESCALAR).scale(1.25) for x in mas], run_time=0.25)
            self.wait_until_bookmark("c")
            self.play(*[Restore(x) for x in mas], *[CL[k].animate.set_color(COLOR_ESCALAR) for k in (0, 3, 8)], FadeIn(rot_co),
                      *[GrowArrow(f) for f in flechas], run_time=0.6)
        self.wait(1.0)
        
        # anuncia «Rectas y planos» (L02-V04 desde el 2026-12-03); el anuncio de matriz por vector pasa al final de ese vídeo
        with self.voiceover(text=tr("""En el próximo vídeo veremos la forma geométrica del conjunto de todas las combinaciones lineales de unos vectores.""",
                                    """In the next video we will see the shape formed by all the linear combinations of some vectors.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V03_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V03_E01_Viaje(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        # el mapa, a la izquierda
        mapa = NumberPlane(x_range=(-1, 10, 1), y_range=(-1, 8, 1), x_length=6.05, y_length=4.95,
                           background_line_style={"stroke_width": 3, "stroke_opacity": 0.4}).add_coordinates(font_size=22)
        mapa.move_to([-3.7, -0.75, 0])   # H4 (auditoría 4): margen a la izquierda
        O = mapa.c2p(0, 0)
        def p(v): return mapa.c2p(*v)
        def flecha(ini, fin, color, ancho=5):
            return Arrow(ini, fin, buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12, tip_length=0.22)
        def junto(f, lado, d=0.28):
            """Posición de la letra de una flecha: junto a su centro, a un lado."""
            u = f.get_end() - f.get_start(); u = u/np.linalg.norm(u)
            return f.get_center() + lado*d*np.array([-u[1], u[0], 0])
        este = Tex(tr("este", "east"), font_size=32).next_to(p([10, 0]), UP, buff=0.1).shift(0.35*LEFT)
        norte = Tex(tr("norte", "north"), font_size=32).next_to(p([0, 8]), RIGHT, buff=0.3).shift(0.2*DOWN)
        A2 = [2*x for x in A_V]; LL1 = [x + y for x, y in zip(A2, B_V)]          # 2a + 1b
        LL2 = [x + 2*y for x, y in zip(A_V, B_V)]                                 # 1a + 2b
        fa, fb = flecha(O, p(A_V), COLOR_A), flecha(O, p(B_V), COLOR_B)
        la = tx(VA, COLOR_A, 36).move_to(junto(fa, 1)); lb = tx(VB, COLOR_B, 36).move_to(junto(fb, -1))
        fa2, fb1 = flecha(O, p(A2), COLOR_A), flecha(p(A2), p(LL1), COLOR_B)
        fr = flecha(O, p(LL1), COLOR_RESULTADO, 6)
        fa1, fb2 = flecha(O, p(A_V), COLOR_A), flecha(p(A_V), p(LL2), COLOR_B)
        fr2 = flecha(O, p(LL2), COLOR_RESULTADO, 6)
        # los vectores y la cuenta, a la derecha
        a, b = vector_col(A_V, COLOR_A, 0.75), vector_col(B_V, COLOR_B, 0.75)
        na, nb = con_nombre(VA + "=", a, 44), con_nombre(VB + "=", b, 44)
        na[0].set_color(COLOR_A); nb[0].set_color(COLOR_B)
        VGroup(na, nb).arrange(RIGHT, buff=0.7).move_to([0, 1.3, 0]).to_edge(RIGHT, buff=0.6)
        ley = leyenda([tr("km al este", "km east"), tr("km al norte", "km north")], a, na.get_left()[0] - 0.25, font_size=32)
        rot_a = Tex(tr("alfombra", "carpet"), font_size=34).set_color(COLOR_A).next_to(a, UP, buff=0.25)
        rot_b = Tex(tr("escoba", "broomstick"), font_size=34).set_color(COLOR_B).next_to(b, UP, buff=0.25)
        rot_b.align_to(rot_a, DOWN)
        en_1h = Tex(tr("en una hora", "in one hour"), font_size=32)
        en_1h.move_to([ley.get_right()[0] - en_1h.width/2, rot_a.get_y(), 0])
        om = omega("normal", alto=1.2, mira=UL).to_corner(DR, buff=0.3)
        c21 = cuenta_vectores(2, VA, COLOR_A, A_V, 1, VB, COLOR_B, B_V)
        c12 = cuenta_vectores(1, VA, COLOR_A, A_V, 2, VB, COLOR_B, B_V)
        for c in (c21, c12):
            c.scale(min(1, 6.7/c.width))
        c21.move_to([3.05, -1.1, 0])
        c12.shift(c21[5].get_center() - c12[5].get_center())   # mismos tamaños: glifo a glifo sobre c21
        cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR)
        llave = Brace(VGroup(*c12[0:5]), DOWN, color=COLOR_ESCALAR)
        cl.next_to(llave, DOWN, buff=0.15).align_to(llave, LEFT)   # H4: no roza el «este» del mapa
        
        with self.voiceover(text=tr("""En este vídeo veremos la operación más importante de este curso: la combinación lineal de vectores.""",
                                    """In this video we will look at the most important operation in this course: the linear combination of vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            entra(self, om)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Omega tiene dos vehículos: <bookmark mark='a'/> una alfombra voladora <bookmark mark='b'/> y una escoba mágica. <bookmark mark='v'/> El vector de cada uno indica su avance <bookmark mark='r'/> hacia el este y hacia el norte <bookmark mark='h'/> tras una hora de viaje.<bookmark mark='v2'/>""",
                                    """Omega has two vehicles: <bookmark mark='a'/> a flying carpet <bookmark mark='b'/> and a magic broomstick. <bookmark mark='v'/> The vector for each vehicle tells us <bookmark mark='r'/> how far that vehicle travels east and north <bookmark mark='h'/> in one hour.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(mapa), FadeIn(este), FadeIn(norte), run_time=0.8)
            self.wait_until_bookmark("a")
            cambia(self, om, "alegria", run_time=0.3)
            self.play(GrowArrow(fa), FadeIn(la), FadeIn(rot_a), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(GrowArrow(fb), FadeIn(lb), FadeIn(rot_b), run_time=0.7)
            cambia(self, om, "normal", run_time=0.3)
            self.wait_until_bookmark("v")
            self.play(FadeIn(na), FadeIn(nb), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ley), run_time=0.6)
            self.wait_until_bookmark("h")
            self.play(FadeIn(en_1h), run_time=0.5)
        self.wait(0.8)
        
        # Marcos, 2026-12-09: aunque sean mágicos, cada vehículo se mueve siempre a lo largo de la dirección de su flecha
        dir_a = DashedLine(p([-1, -0.25]), p([10, 2.5]), color=COLOR_A, stroke_width=3, dash_length=0.12).set_opacity(0.7)
        dir_b = DashedLine(p([-1/3, -1]), p([8/3, 8]), color=COLOR_B, stroke_width=3, dash_length=0.12).set_opacity(0.7)
        with self.voiceover(text=tr("""Aunque son mágicos, cada vehículo vuela siempre <bookmark mark='d'/> en la misma dirección: la que señala su flecha.<bookmark mark='v2'/>""",
                                    """Although they are magic, each vehicle always flies <bookmark mark='d'/> along the same line: the line of its arrow.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(Create(dir_a), Create(dir_b), run_time=1.0)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si Omega vuela <bookmark mark='d2'/> dos horas en la alfombra y <bookmark mark='u1'/> una en la escoba, <bookmark mark='m'/> multiplicamos cada vector por su número de horas <bookmark mark='s'/> y sumamos los resultados. <bookmark mark='c'/> Este vector dice adónde llega.<bookmark mark='v3'/>""",
                                    """Suppose Omega flies for <bookmark mark='d2'/> two hours on the carpet and <bookmark mark='u1'/> one hour on the broomstick. <bookmark mark='m'/> We multiply each vector by its number of hours <bookmark mark='s'/> and add the results. <bookmark mark='c'/> This vector tells us where Omega ends up.""")) as tracker:
            self.play(FadeIn(c21[0]), TransformFromCopy(na[0][0][0], c21[1]), FadeIn(c21[2]),
                      FadeIn(c21[3]), TransformFromCopy(nb[0][0][0], c21[4]), run_time=0.6)
            # H6 de la auditoría 4: el 2 y el 1 se señalan en «dos» y en «una» (marcas d2, u1 injertadas)
            self.wait_until_bookmark("d2")
            self.play(c21[0].animate(rate_func=there_and_back).scale(1.5), run_time=0.6)
            self.wait_until_bookmark("u1")
            self.play(c21[3].animate(rate_func=there_and_back).scale(1.5), run_time=0.6)
            self.wait_until_bookmark("m")
            # los productos: en la cuenta, cada vector nace del suyo; en el mapa, la flecha de la alfombra se estira al doble
            self.play(FadeIn(c21[5]), FadeIn(c21[6].get_brackets()), FadeIn(c21[8].get_brackets()), FadeIn(c21[7]),
                      *[TransformFromCopy(a.get_entries()[k], c21[6].get_entries()[k]) for k in range(2)],
                      *[TransformFromCopy(b.get_entries()[k], c21[8].get_entries()[k]) for k in range(2)],
                      Transform(fa, fa2), la.animate.move_to(junto(fa2, 1)), run_time=1.2)
            self.wait_until_bookmark("s")
            # la suma: la flecha de la escoba, a continuación de la otra
            self.play(FadeIn(c21[9]), FadeIn(c21[10].get_brackets()),
                      *[TransformFromCopy(VGroup(c21[6].get_entries()[k], c21[8].get_entries()[k]), c21[10].get_entries()[k])
                        for k in range(2)],
                      Transform(fb, fb1), lb.animate.move_to(junto(fb1, -1)), FadeOut(dir_a), FadeOut(dir_b), run_time=1.2)
            self.wait_until_bookmark("c")
            self.play(GrowArrow(fr), c21[10].animate.set_color(COLOR_ESCALAR), run_time=0.7)
            cambia(self, om, "alegria")
            self.wait(0.8)
            self.play(c21[10].animate.set_color(WHITE), run_time=0.3)
            cambia(self, om, "normal", mira=UL)   # la alegría dura un instante
        self.wait(1.0)
        
        # una cuenta por estado: cambian los coeficientes y las componentes; signos, letras y paréntesis se quedan
        with self.voiceover(text=tr("""Con otros tiempos de vuelo, <bookmark mark='o'/> llega a otro sitio.""",
                                    """With different flying times, <bookmark mark='o'/> Omega ends up somewhere else.""")) as tracker:
            # mientras los coeficientes nuevos conviven con los vectores viejos, lo que hay a la derecha del primer igual y la
            # flecha del resultado quedan al 30 % (sin igualdad falsa)
            self.play(FadeTransform(c21[0], c12[0]), FadeTransform(c21[3], c12[3]),
                      *[c21[k].animate.set_opacity(0.3) for k in range(5, 11)],
                      *[m.animate.set_opacity(0.3) for m in (fr, fa, fb, la, lb)], run_time=0.6)   # H6 (auditoría 4): también las flechas
            self.wait_until_bookmark("o")
            anims, quedan = [], [c21[5], c21[7], c21[9]] + [c21[k].get_brackets() for k in (6, 8, 10)]
            for k in (6, 8, 10):
                for x, y in zip(c21[k].get_entries(), c12[k].get_entries()):
                    if x.get_value() != y.get_value():
                        anims.append(FadeTransform(x, y))
                    else:
                        quedan.append(x)
            self.play(*anims, *[m.animate.set_opacity(1) for m in quedan],
                      Transform(fa, fa1), la.animate.move_to(junto(fa1, 1)).set_opacity(1),
                      Transform(fb, fb2), lb.animate.move_to(junto(fb2, -1)).set_opacity(1), Transform(fr, fr2), run_time=1.2)
        # la cuenta en pantalla pasa a ser c12 (sin que nada se mueva: mismas posiciones)
        familia = set(c21.get_family())   # también los grupos sueltos (get_brackets() de un FadeIn) con piezas de c21
        self.remove(*[m for m in self.mobjects if any(x in familia for x in m.get_family())])
        self.add(c12)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Hemos multiplicado <bookmark mark='d'/> cada vector por un número y <bookmark mark='h'/> hemos sumado los resultados. <bookmark mark='n'/> Esta operación es una combinación lineal de los dos vectores.""",
                                    """We have multiplied <bookmark mark='d'/> each vector by a number and <bookmark mark='h'/> added the results. <bookmark mark='n'/> This operation is a linear combination of the two vectors.""")) as tracker:
            self.wait_until_bookmark("d")
            m1, m2 = marco(VGroup(c12[0], c12[1])), marco(VGroup(c12[3], c12[4]))
            self.play(Create(m1), Create(m2), run_time=0.4)
            self.wait_until_bookmark("h")
            for x in (c12[2], c12[10]):
                x.save_state()
            self.play(FadeOut(m1), FadeOut(m2), c12[2].animate.set_color(COLOR_ESCALAR).scale(1.4),
                      c12[10].animate.set_color(COLOR_ESCALAR).scale(1.12), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(Restore(c12[2]), Restore(c12[10]), GrowFromCenter(llave), FadeIn(cl), run_time=0.7)
        self.wait(1.5)
        
        self.pausa_media()

class L02_V03_E02_Definicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        vs = [tx(r"\Vect[1]{b}"), tx(r","), tx(r"\Vect[2]{b}"), tx(r","), tx(r"\ldots"), tx(r","), tx(r"\Vect[p]{b}")]
        fila(vs, buff=0.3).move_to([0, 1.9, 0])
        for k in (1, 3, 5):
            vs[k].align_to(vs[0], DOWN)
        ks = [tx(f"a_{k}", COLOR_ESCALAR) for k in ("1", "2", "p")]
        for kk, v in zip(ks, (vs[0], vs[2], vs[6])):
            kk.next_to(v, DOWN, buff=0.45)
        # la combinación: a1 b1 + a2 b2 + ... + ap bp
        CL = MathTex("a_1", r"\Vect[1]{b}", "+", "a_2", r"\Vect[2]{b}", "+", r"\cdots", "+", "a_p", r"\Vect[p]{b}",
                     tex_template=myTemplate, font_size=52).move_to([0, -1.2, 0])   # sitio para las flechas de los coeficientes
        for k in (0, 3, 8):
            CL[k].set_color(COLOR_ESCALAR)
        rot_cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR).next_to(CL, DOWN, buff=0.5)
        rot_co = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).next_to(CL, UP, buff=0.95)
        flechas = VGroup(*[Arrow(rot_co.get_bottom() + 0.08*DOWN, CL[k].get_top() + 0.15*UP, buff=0, color=COLOR_ESCALAR,
                                 stroke_width=3, tip_length=0.18, max_tip_length_to_length_ratio=0.3) for k in (0, 3, 8)])
        
        with self.voiceover(text=tr("""En general, tomemos <bookmark mark='v'/> varios vectores con la misma cantidad de componentes, <bookmark mark='k'/> y un número para cada uno.""",
                                    """In general, take <bookmark mark='v'/> several vectors with the same number of components, <bookmark mark='k'/> and a number for each vector.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("v")
            self.play(FadeIn(VGroup(*vs)), run_time=0.8)
            self.wait_until_bookmark("k")
            self.play(FadeIn(VGroup(*ks)), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Multiplicamos <bookmark mark='m'/> cada vector por su número <bookmark mark='s'/> y sumamos los resultados. <bookmark mark='r'/> El vector que obtenemos es una combinación lineal de esos vectores.""",
                                    """We multiply <bookmark mark='m'/> each vector by its number <bookmark mark='s'/> and add the results. <bookmark mark='r'/> The vector we get is a linear combination of those vectors.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(*[TransformFromCopy(o, CL[d]) for o, d in ((ks[0], 0), (vs[0], 1), (ks[1], 3), (vs[2], 4), (vs[4], 6),
                                                                 (ks[2], 8), (vs[6], 9))], run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(CL[k]) for k in (2, 5, 7)], run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(rot_cl), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Los números son <bookmark mark='c'/> los coeficientes de la combinación lineal.""",
                                    """The numbers are <bookmark mark='c'/> the coefficients of the linear combination.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(rot_co), *[GrowArrow(f) for f in flechas],
                      *[CL[k].animate.scale(1.25) for k in (0, 3, 8)], run_time=0.5)
        self.wait(0.6)
        self.play(*[CL[k].animate.scale(1/1.25) for k in (0, 3, 8)], run_time=0.3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Una combinación lineal solo usa dos operaciones: <bookmark mark='p'/> el producto de un vector por un escalar <bookmark mark='s'/> y la suma de vectores.<bookmark mark='v2'/>""",
                                    """A linear combination uses only two operations: <bookmark mark='p'/> multiplying a vector by a scalar, <bookmark mark='s'/> and adding vectors.""")) as tracker:
            self.wait_until_bookmark("p")
            # Marcos, 2026-12-07: recuadros en los tres productos y después en los tres signos más (el más crecido en
            # amarillo, H3 de la auditoría 3, se veía peor que el recuadro de los productos)
            m1 = VGroup(*[marco(VGroup(CL[i], CL[i + 1])) for i in (0, 3, 8)])
            self.play(Create(m1), run_time=0.4)
            self.wait_until_bookmark("s")
            m2 = VGroup(*[marco(CL[i]) for i in (2, 5, 7)])
            self.play(FadeOut(m1), Create(m2), run_time=0.4)
        self.wait(0.8)
        self.play(FadeOut(m2), run_time=0.3)
        
        # el ejemplo del libro: los vectores de arriba dejan su sitio al ejemplo
        EJ = MathTex("3", r"\Vect{u}", "+", r"\Vect{v}", "-", "7", r"\Vect{w}", "+", "2", r"\Vect{z}",   # otras letras que las de la definición (auditoría H1)
                     tex_template=myTemplate, font_size=52).move_to([0, 1.75, 0])
        for k, c in ((1, COLOR_A), (3, COLOR_B), (6, COLOR_C)):
            EJ[k].set_color(c)
        coef = {k: tx(t, COLOR_ESCALAR, 40) for k, t in ((1, "3"), (3, "1"), (6, "-7"), (9, "2"))}
        for k, m in coef.items():
            m.next_to(EJ[k], DOWN, buff=0.35)
        coef[6].next_to(VGroup(EJ[5], EJ[6]), DOWN, buff=0.35)
        for m in coef.values():
            m.align_to(coef[1], DOWN)
        rot_co2 = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR)   # H4 de la auditoría 3
        rot_co2.next_to(coef[1], LEFT, buff=0.7)
        
        with self.voiceover(text=tr("""Un vector sin número delante <bookmark mark='u'/> tiene coeficiente uno, <bookmark mark='r'/> y un vector que se resta, <bookmark mark='n'/> coeficiente negativo.""",
                                    """A vector with no number in front <bookmark mark='u'/> has coefficient one, <bookmark mark='r'/> and a vector that is subtracted <bookmark mark='n'/> has a negative coefficient.""")) as tracker:
            self.play(FadeOut(VGroup(*vs, *ks)), FadeOut(rot_co), FadeOut(flechas), FadeIn(EJ), run_time=0.8)
            self.wait_until_bookmark("u")
            resalta(self, [EJ[3]], color=COLOR_B, factor=1.25)
            self.play(FadeIn(coef[3], shift=0.2*DOWN), FadeIn(rot_co2), run_time=0.4)
            self.wait_until_bookmark("r")   # auditoría del inglés, 2026-12-07: el recuadro, en «un vector que se resta»
            apaga(self, [EJ[3]], color=COLOR_B, factor=1.25)
            self.play(Create(marco(VGroup(EJ[4], EJ[5], EJ[6]))), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeIn(coef[6], shift=0.2*DOWN), FadeIn(coef[1]), FadeIn(coef[9]), run_time=0.6)
        self.wait(1.5)
        
        self.pausa_media()

class L02_V03_E03_Ejercicio(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un ejercicio", "An exercise"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        VX, VY, VZ = r"\Vect{x}", r"\Vect{y}", r"\Vect{z}"
        x, y, z = vector_col(X_EJ, COLOR_A), vector_col(Y_EJ, COLOR_B), vector_col(Z_EJ, COLOR_C)
        nx, ny, nz = con_nombre(VX + "=", x), con_nombre(VY + "=", y), con_nombre(VZ + "=", z)
        for n_, col in ((nx, COLOR_A), (ny, COLOR_B), (nz, COLOR_C)):
            n_[0].set_color(col)
        VGroup(nx, ny, nz).arrange(RIGHT, buff=1.2).move_to([0, 1.5, 0])
        dos = [tx("2", COLOR_ESCALAR) for _ in range(3)]
        piezas = [dos[0], tx(VX, COLOR_A), tx("+"), dos[1], tx(VY, COLOR_B), tx("+"), dos[2], tx(VZ, COLOR_C), tx("="),
                  vector_col([2*v for v in X_EJ]), tx("+"), vector_col([2*v for v in Y_EJ]), tx("+"), vector_col([2*v for v in Z_EJ]),
                  tx("="), vector_col([0, 0, 0]), tx("="), tx(r"\Vect{0}")]
        cuenta = fila(piezas, pegados=(0, 3, 6), buff=0.18)
        cuenta.scale_to_fit_width(min(cuenta.width, 12.4)).move_to([-0.3, -1.0, 0])   # H6, auditoría 2: margen a la derecha
        
        with self.voiceover(text=tr("""Tomemos estos tres vectores.""",
                                    """Take these three vectors.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nx), FadeIn(ny), FadeIn(nz), run_time=1)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $2\Vect{x}+2\Vect{y}+2\Vect{z}$.", r"Calculate $2\Vect{x}+2\Vect{y}+2\Vect{z}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule esta combinación lineal.",
                                                 "Pause the video and calculate this linear combination."),
                               al_invitar=lambda: self.play(*[FadeIn(piezas[k]) for k in range(8)], run_time=0.6))
        
        with self.voiceover(text=tr("""Multiplicamos <bookmark mark='m'/> cada vector por dos <bookmark mark='s'/> y sumamos componente a componente. <bookmark mark='r'/> El resultado es el vector nulo.""",
                                    """We multiply <bookmark mark='m'/> each vector by two <bookmark mark='s'/> and add component by component. <bookmark mark='r'/> The result is the zero vector.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(piezas[8]), FadeIn(piezas[10]), FadeIn(piezas[12]),
                      *[FadeIn(piezas[k].get_brackets()) for k in (9, 11, 13)],
                      *[TransformFromCopy(v.get_entries()[i], piezas[k].get_entries()[i]) for v, k in ((x, 9), (y, 11), (z, 13))
                        for i in range(3)], run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(piezas[14]), FadeIn(piezas[15].get_brackets()),
                      *[TransformFromCopy(VGroup(*[piezas[k].get_entries()[i] for k in (9, 11, 13)]), piezas[15].get_entries()[i])
                        for i in range(3)], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(piezas[16]), FadeIn(piezas[17]), run_time=0.5)
        self.wait(1.0)
        
        # H2 de la auditoría 3 («Con todos los coeficientes cero, cualquier combinación lineal da el vector nulo. Esta lo da
        # con coeficientes distintos de cero.») probada y descartada por Marcos el 2026-12-07: pausa antes de «cero», que
        # sonaba suelto, y la narración quedaba mal hilada. Vuelve la frase anterior, con su toma.
        with self.voiceover(text=tr("""Una combinación lineal puede dar el vector nulo sin que sus coeficientes sean cero.""",
                                    """A linear combination can give the zero vector even when its coefficients are not zero.""")) as tracker:
            resalta(self, dos, factor=1.15)   # 1,3 pisaba las letras (auditoría 3)
            self.play(piezas[17].animate.set_color(COLOR_ESCALAR).scale(1.15), run_time=0.4)   # H3 de la auditoría 3: sin recuadro
        self.wait(1.5)
        
        self.pausa_media()

class L02_V03_E04_Coeficientes(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Otros coeficientes", "Other coefficients"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # H3 (auditoría 4): desde -3, para que la parada con la alfombra hacia atrás no quede pegada al borde
        ejes = NumberPlane(x_range=(-3, 10, 1), y_range=(-3, 6, 1), x_length=7.15, y_length=4.95,
                           background_line_style={"stroke_width": 3, "stroke_opacity": 0.4}).add_coordinates(font_size=22)
        ejes.move_to([-3.15, -0.65, 0])
        O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        def flecha(ini, fin, color, ancho=5):
            return Arrow(ini, fin, buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12, tip_length=0.22)
        este = Tex(tr("este", "east"), font_size=32).next_to(p([10, 0]), UP, buff=0.1).shift(0.35*LEFT)
        norte = Tex(tr("norte", "north"), font_size=32).next_to(p([0, 6]), RIGHT, buff=0.3).shift(0.2*DOWN)
        s, t = ValueTracker(2), ValueTracker(1)   # el viaje de la escena 1
        
        # la fórmula con los coeficientes a la vista: s a + t b = (resultado)
        def decimal(v):
            """Un entero sin decimales (2, no 2,0); si no, una cifra decimal, en español con coma (0,5), en inglés con punto.
            En las paradas solo hay enteros y medios; los demás decimales solo se ven mientras se mueve."""
            if abs(v - round(v)) < 0.05:
                return str(int(round(v)))
            t = f"{v:.1f}"
            return t.replace(".", "{,}") if LANG == "es" else t
        def num(tr_):
            v = tr_.get_value()   # un coeficiente negativo, entre paréntesis (nunca «+ −0,2»)
            return tx(decimal(v) if v > -0.05 else rf"({decimal(v)})", COLOR_ESCALAR)
        def formula():
            g = VGroup(num(s), tx(VA, COLOR_A), tx("+"), num(t), tx(VB, COLOR_B))
            fila(list(g), pegados=(0, 3))
            return g.move_to([4.3, 1.6, 0])
        def resultado_tex():
            v = [s.get_value()*a_ + t.get_value()*b_ for a_, b_ in zip(A_V, B_V)]
            m = Matrix([[decimal(v[0])], [decimal(v[1])]], v_buff=0.7, left_bracket="(", right_bracket=")",
                       element_alignment_corner=RIGHT).scale(0.8)
            return VGroup(tx("="), m).arrange(RIGHT, buff=0.2).move_to([4.3, 0.1, 0])
        def tramos():
            sa = [s.get_value()*v for v in A_V]
            fin = [sa_ + t.get_value()*b_ for sa_, b_ in zip(sa, B_V)]
            fa_, fb_ = flecha(O, p(sa), COLOR_A), flecha(p(sa), p(fin), COLOR_B)
            # cada tramo conserva su letra, junto a su punta, por fuera del triángulo que forma con el resultado
            letras = []
            lado = 1 if s.get_value()*t.get_value() >= 0 else -1
            for f_, l_, c_ in ((fa_, VA, COLOR_A), (fb_, VB, COLOR_B)):
                d = f_.get_end() - f_.get_start()
                if np.linalg.norm(d) > 0.15:
                    u = d/np.linalg.norm(d)
                    letras.append(tx(l_, c_, 40).move_to(f_.get_end() - 0.25*u + lado*0.3*np.array([u[1], -u[0], 0])))
            return (fa_, fb_, flecha(O, p(fin), COLOR_RESULTADO, 6), *letras)
        
        rot_cf = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).move_to([4.3, 2.85, 0])
        def flechas_cf():
            g = formula()
            return VGroup(*[Arrow(rot_cf.get_bottom() + 0.08*DOWN, g[k].get_top() + 0.12*UP, buff=0, color=COLOR_ESCALAR,
                                  stroke_width=3, tip_length=0.16, max_tip_length_to_length_ratio=0.35) for k in (0, 3)])
        # qué es cada vector (el vídeo se sostiene escena a escena)
        quien = VGroup(VGroup(tx(VA, COLOR_A, 36), Tex(tr("alfombra", "carpet"), font_size=32).set_color(COLOR_A)).arrange(RIGHT, buff=0.25),
                       VGroup(tx(VB, COLOR_B, 36), Tex(tr("escoba", "broomstick"), font_size=32).set_color(COLOR_B)).arrange(RIGHT, buff=0.25))
        quien.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.3, -2.3, 0])
        ini = VGroup(*tramos(), formula(), resultado_tex())   # estado inicial, fijo, para que entre con un fundido
        fl_ini = flechas_cf()
        
        # Marcos, 2026-12-09: faltaba decir qué son los coeficientes en el viaje (la escena 1 decía «su número de horas» y la 2,
        # «coeficientes», sin unirlos); en una frase propia, antes de los dos casos
        with self.voiceover(text=tr("""En el viaje de Omega, <bookmark mark='k'/> los coeficientes son las horas de vuelo de cada vehículo.""",
                                    """On Omega's trip, <bookmark mark='k'/> the coefficients are the flying times of the two vehicles, in hours.""")) as tracker:
            self.play(Write(cabecera), FadeIn(ejes), FadeIn(este), FadeIn(norte), FadeIn(quien), run_time=0.7)
            self.play(FadeIn(ini), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(FadeIn(rot_cf), FadeIn(fl_ini), run_time=0.5)
        # desde aquí todo sigue a los dos coeficientes
        self.remove(ini, fl_ini)
        sigue = always_redraw(lambda: VGroup(*tramos()))
        F_v = always_redraw(formula)
        R_v = always_redraw(resultado_tex)
        fl_cf = always_redraw(flechas_cf)
        self.add(sigue, F_v, R_v, fl_cf)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con media hora de alfombra, <bookmark mark='h'/> el coeficiente es un medio. <bookmark mark='n'/> Y si la escoba vuela hacia atrás, su coeficiente es negativo.<bookmark mark='v3'/>""",
                                    """With half an hour on the carpet, <bookmark mark='h'/> the carpet's coefficient is one half. <bookmark mark='n'/> And if the broomstick flies backwards, its coefficient is negative.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(s.animate.set_value(0.5), run_time=1.2)
            self.wait_until_bookmark("n")
            # H6 (auditoría 4): la línea de trazos de la escoba, por la punta de la alfombra: «la misma dirección» de la escena 1
            sa = [0.5*v for v in A_V]
            dir_b = DashedLine(p([sa[0] - 1.1*B_V[0], sa[1] - 1.1*B_V[1]]), p([sa[0] + 1.5*B_V[0], sa[1] + 1.5*B_V[1]]),
                               color=COLOR_B, stroke_width=3, dash_length=0.12).set_opacity(0.7)
            self.play(t.animate.set_value(-1), Create(dir_b), run_time=1.2)
        self.play(FadeOut(dir_b), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Al cambiar los coeficientes, la combinación lineal llega a otros puntos del plano.""",
                                    """As the coefficients change, the linear combination reaches other points in the plane.""")) as tracker:
            for s_, t_ in ((-0.5, 1), (1.5, 0.5), (1, 1)):
                self.play(s.animate.set_value(s_), t.animate.set_value(t_), run_time=1.5)
                self.wait(1.3)
        # sin pausa al final (Marcos, 2026-12-04): la voz acabó durante las paradas y el resumen sigue sin más

class L02_V03_E05_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        CL = MathTex("a_1", r"\Vect[1]{b}", "+", "a_2", r"\Vect[2]{b}", "+", r"\cdots", "+", "a_p", r"\Vect[p]{b}",
                     tex_template=myTemplate, font_size=60).move_to([0, -0.4, 0])   # centrado en altura (auditoría H5)
        rot_cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR).next_to(CL, DOWN, buff=0.5)
        rot_co = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).next_to(CL, UP, buff=1.0)
        flechas = VGroup(*[Arrow(rot_co.get_bottom() + 0.08*DOWN, CL[k].get_top() + 0.15*UP, buff=0, color=COLOR_ESCALAR,
                                 stroke_width=3, tip_length=0.18, max_tip_length_to_length_ratio=0.3) for k in (0, 3, 8)])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='k'/> Una combinación lineal de varios vectores es <bookmark mark='s'/> la suma de esos vectores, cada uno multiplicado por un número. <bookmark mark='c'/> Esos números son sus coeficientes.""",
                                    """Let us sum up. <bookmark mark='k'/> A linear combination of several vectors is <bookmark mark='s'/> the sum of those vectors, each one multiplied by a number. <bookmark mark='c'/> Those numbers are its coefficients.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            # H5 de la auditoría 3: la fórmula entra al nombrarla (marca k injertada); en «la suma», los signos más
            self.wait_until_bookmark("k")
            self.play(FadeIn(CL), FadeIn(rot_cl), run_time=0.6)
            self.wait_until_bookmark("s")
            mas = [CL[k] for k in (2, 5, 7)]
            for x in mas:
                x.save_state()
            self.play(*[x.animate.set_color(COLOR_ESCALAR).scale(1.25) for x in mas], run_time=0.25)
            self.wait_until_bookmark("c")
            self.play(*[Restore(x) for x in mas], *[CL[k].animate.set_color(COLOR_ESCALAR) for k in (0, 3, 8)], FadeIn(rot_co),
                      *[GrowArrow(f) for f in flechas], run_time=0.6)
        self.wait(1.0)
        
        # anuncia «Rectas y planos» (L02-V04 desde el 2026-12-03); el anuncio de matriz por vector pasa al final de ese vídeo
        with self.voiceover(text=tr("""En el próximo vídeo veremos la forma geométrica del conjunto de todas las combinaciones lineales de unos vectores.""",
                                    """In the next video we will see the shape formed by all the linear combinations of some vectors.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
