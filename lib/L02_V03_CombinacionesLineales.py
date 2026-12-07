from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Combinaciones lineales", "Linear combinations")

T_EJ = [2, 1, 3]    # una ración de tortilla: patatas, huevos, cucharadas de aceite (Marcos, 2026-12-03)
E_EJ = [1, 1, 2]    # una ración de ensalada campera
X_EJ, Y_EJ, Z_EJ = [1, 1, -2], [1, -2, 1], [-2, 1, 1]   # Ejercicio del libro: 2x + 2y + 2z = 0
A_PL, B_PL = [4, 2], [-1, 2]                            # transparencia de clase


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
        VT, VE = r"\Vect{t}", r"\Vect{e}"
        t, e = vector_col(T_EJ, COLOR_A), vector_col(E_EJ, COLOR_B)
        nt, ne = con_nombre(VT + "=", t), con_nombre(VE + "=", e)
        nt[0].set_color(COLOR_A); ne[0].set_color(COLOR_B)
        VGroup(nt, ne).arrange(RIGHT, buff=1.6).move_to([0.6, 1.2, 0])
        ley = leyenda([tr("patatas", "potatoes"), tr("huevos", "eggs"), tr("aceite (cucharadas)", "oil (tablespoons)")],
                      t, nt.get_left()[0] - 0.3, font_size=34)
        rot_t = Tex(tr("tortilla", "Spanish tortilla"), font_size=36).set_color(COLOR_A).next_to(t, UP, buff=0.25)
        rot_e = Tex(tr("ensalada campera", "potato salad"), font_size=36).set_color(COLOR_B).next_to(e, UP, buff=0.25)
        rot_e.align_to(rot_t, DOWN)
        por_r = Tex(tr("por ración", "per serving"), font_size=36)
        por_r.move_to([ley.get_left()[0] + por_r.width/2, rot_t.get_y(), 0])   # a la izquierda: pegado a «tortilla» se leía seguido (2026-12-07)   # sobre la leyenda, a la altura de los nombres
        om = omega("normal", mira=UL).to_corner(DR, buff=0.4)
        c23 = cuenta_vectores(2, VT, COLOR_A, T_EJ, 3, VE, COLOR_B, E_EJ).move_to([-0.7, -1.75, 0])
        c31 = cuenta_vectores(3, VT, COLOR_A, T_EJ, 1, VE, COLOR_B, E_EJ)   # H2, auditoría 2: con 3 y 1 se ve multiplicar
        c31.shift(c23[5].get_center() - c31[5].get_center())   # mismos tamaños: glifo a glifo sobre c23
        cesta = Tex(tr("ingredientes", "ingredients"), font_size=36).next_to(c23[10], UP, buff=0.2)   # no es lo que compran (Marcos, 2026-12-04)
        cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR)
        llave = Brace(VGroup(*c31[0:5]), DOWN, color=COLOR_ESCALAR)
        cl.next_to(llave, DOWN, buff=0.15)
        
        with self.voiceover(text=tr("""En este vídeo veremos la operación más importante de este curso: la combinación lineal de vectores.""",
                                    """In this video we will look at the most important operation in this course: the linear combination of vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            entra(self, om)   # H5 de la auditoría 3: Omega entra con el arranque (la pantalla solo tenía el título)
        self.wait(0.8)   # respiro tras el arranque
        
        # recetas de una ración, con unidades realistas (Marcos, 2026-12-03): se dice que son por ración; las cucharadas solo
        # en pantalla (decirlas distraía; misma locución en V03 y V04)
        with self.voiceover(text=tr("""Omega y sus amigos preparan una cena con dos platos: <bookmark mark='t'/> tortilla de patatas <bookmark mark='e'/> y ensalada campera. <bookmark mark='v'/> Cada receta es un vector, con la cantidad de cada ingrediente <bookmark mark='r'/> para una ración.<bookmark mark='v2'/>""",
                                    """Omega and friends are cooking a dinner with two dishes: <bookmark mark='t'/> Spanish tortilla <bookmark mark='e'/> and potato salad. <bookmark mark='v'/> Each recipe is a vector, with the quantity of each ingredient <bookmark mark='r'/> for one serving.""")) as tracker:
            cambia(self, om, "alegria")   # Marcos, 2026-12-07: Omega ya está; se alegra de la cena al nombrarla
            self.wait_until_bookmark("t")
            cambia(self, om, "normal")
            self.play(FadeIn(nt), FadeIn(rot_t), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ne), FadeIn(rot_e), run_time=0.8)
            self.wait_until_bookmark("v")
            self.play(FadeIn(ley), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(por_r), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si preparan dos raciones de tortilla y tres de ensalada, <bookmark mark='m'/> multiplicamos cada receta por su número <bookmark mark='s'/> y sumamos los resultados. <bookmark mark='c'/> Este vector da los ingredientes que necesitan para la cena.""",
                                    """If they make two servings of tortilla and three of salad, <bookmark mark='m'/> we multiply each recipe by its number of servings <bookmark mark='s'/> and add the results. <bookmark mark='c'/> This vector gives the ingredients they need for the dinner.""")) as tracker:
            self.play(FadeIn(c23[0]), TransformFromCopy(nt[0][0][0], c23[1]), FadeIn(c23[2]),
                      FadeIn(c23[3]), TransformFromCopy(ne[0][0][0], c23[4]), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(c23[5]), FadeIn(c23[6].get_brackets()), FadeIn(c23[8].get_brackets()), FadeIn(c23[7]),
                      *[TransformFromCopy(t.get_entries()[k], c23[6].get_entries()[k]) for k in range(3)],
                      *[TransformFromCopy(e.get_entries()[k], c23[8].get_entries()[k]) for k in range(3)], run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(c23[9]), FadeIn(c23[10].get_brackets()),
                      *[TransformFromCopy(VGroup(c23[6].get_entries()[k], c23[8].get_entries()[k]), c23[10].get_entries()[k])
                        for k in range(3)], run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(cesta), run_time=0.5)
            cambia(self, om, "alegria")
            self.wait(0.8)
            cambia(self, om, "normal", mira=UL)   # la alegría dura un instante
        self.wait(1.0)
        
        # una cuenta por estado: cambian los coeficientes y las componentes que no coinciden; signos, letras, paréntesis
        # y el 0 de la ensalada se quedan
        with self.voiceover(text=tr("""Con otro número de raciones, <bookmark mark='o'/> necesitan otras cantidades.<bookmark mark='v2'/>""",
                                    """With a different number of servings, <bookmark mark='o'/> they need different quantities.""")) as tracker:
            # H1, auditoría 2: mientras los coeficientes nuevos conviven con los vectores viejos, lo que hay a la derecha del
            # primer igual queda al 30 % (sin igualdad falsa); en «obtenemos» cambian las componentes y todo vuelve al 100 %
            self.play(FadeTransform(c23[0], c31[0]), FadeTransform(c23[3], c31[3]),
                      *[c23[k].animate.set_opacity(0.3) for k in range(5, 11)], run_time=0.6)
            self.wait_until_bookmark("o")
            anims, quedan = [], [c23[5], c23[7], c23[9]] + [c23[k].get_brackets() for k in (6, 8, 10)]
            for k in (6, 8, 10):
                for x, y in zip(c23[k].get_entries(), c31[k].get_entries()):
                    if x.get_value() != y.get_value():
                        anims.append(FadeTransform(x, y))
                    else:
                        quedan.append(x)
            self.play(*anims, *[m.animate.set_opacity(1) for m in quedan], run_time=0.9)
        # la cuenta en pantalla pasa a ser c31 (sin que nada se mueva: mismas posiciones)
        familia = set(c23.get_family())   # también los grupos sueltos (get_brackets() de un FadeIn) con piezas de c23
        self.remove(*[m for m in self.mobjects if any(x in familia for x in m.get_family())])
        self.add(c31)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Hemos multiplicado <bookmark mark='d'/> cada vector por un número y <bookmark mark='h'/> hemos sumado los resultados. <bookmark mark='n'/> Esta operación es una combinación lineal de los dos vectores.""",
                                    """We have multiplied <bookmark mark='d'/> each vector by a number and <bookmark mark='h'/> added the results. <bookmark mark='n'/> This operation is a linear combination of the two vectors.""")) as tracker:
            self.wait_until_bookmark("d")
            m1, m2 = marco(VGroup(c31[0], c31[1])), marco(VGroup(c31[3], c31[4]))
            self.play(Create(m1), Create(m2), run_time=0.4)
            self.wait_until_bookmark("h")
            # H3 de la auditoría 3: el más y el resultado no son parejas; crecen en amarillo, sin recuadro
            for x in (c31[2], c31[10]):
                x.save_state()
            self.play(FadeOut(m1), FadeOut(m2), c31[2].animate.set_color(COLOR_ESCALAR).scale(1.4),
                      c31[10].animate.set_color(COLOR_ESCALAR).scale(1.12), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(Restore(c31[2]), Restore(c31[10]), GrowFromCenter(llave), FadeIn(cl), run_time=0.7)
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
        cabecera = Tex(tr("En el plano", "In the plane"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ejes = NumberPlane(x_range=(-4, 6, 1), y_range=(-1.5, 6.5, 1), x_length=7.8, y_length=6.24,
                           background_line_style={"stroke_width": 3, "stroke_opacity": 0.4}).add_coordinates(font_size=30)
        ejes.move_to([-2.5, -0.55, 0])   # mayor (auditoría H5); la fórmula sigue a la derecha
        O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        def flecha(ini, fin, color, ancho=5):
            return Arrow(ini, fin, buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12, tip_length=0.22)
        
        fa, fb = flecha(O, p(A_PL), COLOR_A), flecha(O, p(B_PL), COLOR_B)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), RIGHT, buff=0.12)
        lb = tx(r"\Vect{b}", COLOR_B, 44).next_to(fb.get_end(), LEFT, buff=0.12)
        s, t = ValueTracker(1), ValueTracker(2)
        
        with self.voiceover(text=tr("""Con vectores de dos componentes podemos construir una combinación lineal con flechas. <bookmark mark='e'/> Multiplicar un vector por un número estira o encoge su flecha, <bookmark mark='s'/> y para sumar dos vectores colocamos una flecha a continuación de la otra.<bookmark mark='v3'/>""",
                                    """When the vectors have two components, we can build a linear combination with arrows. <bookmark mark='e'/> Multiplying a vector by a number stretches or shrinks its arrow, <bookmark mark='s'/> and to add two vectors we place one arrow after the other.""")) as tracker:
            self.play(Write(cabecera), FadeIn(ejes), run_time=1)
            self.play(GrowArrow(fa), GrowArrow(fb), FadeIn(la), FadeIn(lb), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(Transform(fb, flecha(O, p([2*v for v in B_PL]), COLOR_B), rate_func=there_and_back_with_pause), run_time=2)
            self.wait_until_bookmark("s")
            copia = fb.copy()
            self.play(copia.animate.shift(p(A_PL) - O), rate_func=there_and_back_with_pause, run_time=2.2)
            self.remove(copia)
        self.wait(0.8)
        
        # la fórmula con los coeficientes a la vista: s a + t b = (resultado)
        def decimal(v):
            """Un entero sin decimales (2, no 2,0); si no, una cifra decimal, en español con coma (0,5), en inglés con punto.
            En las paradas solo hay enteros y medios; los demás decimales solo se ven mientras se mueve (auditoría H2)."""
            if abs(v - round(v)) < 0.05:
                return str(int(round(v)))
            t = f"{v:.1f}"
            return t.replace(".", "{,}") if LANG == "es" else t
        def num(tr_):
            v = tr_.get_value()   # un coeficiente negativo, entre paréntesis (nunca «+ −0,2»)
            return tx(decimal(v) if v > -0.05 else rf"({decimal(v)})", COLOR_ESCALAR)
        def formula():
            g = VGroup(num(s), tx(r"\Vect{a}", COLOR_A), tx("+"), num(t), tx(r"\Vect{b}", COLOR_B))
            fila(list(g), pegados=(0, 3))
            return g.move_to([4.3, 1.6, 0])
        def resultado_tex():
            v = [s.get_value()*a_ + t.get_value()*b_ for a_, b_ in zip(A_PL, B_PL)]
            m = Matrix([[decimal(v[0])], [decimal(v[1])]], v_buff=0.7, left_bracket="(", right_bracket=")",
                       element_alignment_corner=RIGHT).scale(0.8)
            return VGroup(tx("="), m).arrange(RIGHT, buff=0.2).move_to([4.3, 0.1, 0])
        def tramos():
            sa = [s.get_value()*v for v in A_PL]
            fin = [sa_ + t.get_value()*b_ for sa_, b_ in zip(sa, B_PL)]
            fa_, fb_ = flecha(O, p(sa), COLOR_A), flecha(p(sa), p(fin), COLOR_B)
            # H3, auditoría 2: cada tramo conserva su letra, junto a su punta, por fuera del triángulo que forma con el
            # resultado (a un lado u otro según el sentido del recorrido)
            letras = []
            lado = 1 if s.get_value()*t.get_value() >= 0 else -1
            for f_, l_, c_ in ((fa_, r"\Vect{a}", COLOR_A), (fb_, r"\Vect{b}", COLOR_B)):
                d = f_.get_end() - f_.get_start()
                if np.linalg.norm(d) > 0.15:
                    u = d/np.linalg.norm(d)
                    letras.append(tx(l_, c_, 40).move_to(f_.get_end() - 0.25*u + lado*0.3*np.array([u[1], -u[0], 0])))
            return (fa_, fb_, flecha(O, p(fin), COLOR_RESULTADO, 6), *letras)
        
        F = formula(); R = resultado_tex()
        f2b = flecha(p(A_PL), p([a_ + 2*b_ for a_, b_ in zip(A_PL, B_PL)]), COLOR_B)
        fr = flecha(O, p([2, 6]), COLOR_RESULTADO, 6)
        coord = tx(r"(2,\,6)", COLOR_RESULTADO, 36).next_to(fr.get_end(), RIGHT, buff=0.15)
        
        with self.voiceover(text=tr("""Esta combinación lineal, <bookmark mark='c'/> el primer vector más dos veces el segundo, <bookmark mark='r'/> llega a este punto.""",
                                    """This linear combination, <bookmark mark='c'/> the first vector plus twice the second, <bookmark mark='r'/> reaches this point.""")) as tracker:
            self.play(FadeIn(F), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(Transform(fb, f2b), FadeOut(lb), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(GrowArrow(fr), FadeIn(R), FadeIn(coord), run_time=0.8)
        self.wait(1.0)
        
        # desde aquí todo sigue a los dos coeficientes
        self.remove(fa, fb, fr, F, R, coord, la)
        sigue = always_redraw(lambda: VGroup(*tramos()))
        F_v = always_redraw(formula)
        R_v = always_redraw(resultado_tex)
        self.add(sigue, F_v, R_v)
        # Marcos, 2026-12-07: «coeficientes» con flechas a los dos números, para que la vista vaya también a ellos
        rot_cf = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).move_to([4.3, 2.85, 0])
        def flechas_cf():
            g = formula()
            return VGroup(*[Arrow(rot_cf.get_bottom() + 0.08*DOWN, g[k].get_top() + 0.12*UP, buff=0, color=COLOR_ESCALAR,
                                  stroke_width=3, tip_length=0.16, max_tip_length_to_length_ratio=0.35) for k in (0, 3)])
        fl_cf = always_redraw(flechas_cf)
        
        with self.voiceover(text=tr("""Al cambiar los coeficientes, la combinación lineal llega a otros puntos del plano.""",
                                    """As the coefficients change, the linear combination reaches other points in the plane.""")) as tracker:
            # H3, auditoría 2: tres paradas de 1,3 s (sin (1, 1)); H4 (b): sin la locución «Más adelante...» ni su tarjeta
            self.play(FadeIn(rot_cf), FadeIn(fl_cf), run_time=0.5)
            for s_, t_ in ((0.5, -1), (-0.5, 1), (0.5, 0.5)):   # H1 de la auditoría 3: (1, -1) daba (5, 0), sobre el eje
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
        with self.voiceover(text=tr("""En el próximo vídeo veremos la figura que forman todas las combinaciones lineales de unos vectores.<bookmark mark='v2'/>""",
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

class L02_V03_E01_Cena(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        VT, VE = r"\Vect{t}", r"\Vect{e}"
        t, e = vector_col(T_EJ, COLOR_A), vector_col(E_EJ, COLOR_B)
        nt, ne = con_nombre(VT + "=", t), con_nombre(VE + "=", e)
        nt[0].set_color(COLOR_A); ne[0].set_color(COLOR_B)
        VGroup(nt, ne).arrange(RIGHT, buff=1.6).move_to([0.6, 1.2, 0])
        ley = leyenda([tr("patatas", "potatoes"), tr("huevos", "eggs"), tr("aceite (cucharadas)", "oil (tablespoons)")],
                      t, nt.get_left()[0] - 0.3, font_size=34)
        rot_t = Tex(tr("tortilla", "Spanish tortilla"), font_size=36).set_color(COLOR_A).next_to(t, UP, buff=0.25)
        rot_e = Tex(tr("ensalada campera", "potato salad"), font_size=36).set_color(COLOR_B).next_to(e, UP, buff=0.25)
        rot_e.align_to(rot_t, DOWN)
        por_r = Tex(tr("por ración", "per serving"), font_size=36)
        por_r.move_to([ley.get_left()[0] + por_r.width/2, rot_t.get_y(), 0])   # a la izquierda: pegado a «tortilla» se leía seguido (2026-12-07)   # sobre la leyenda, a la altura de los nombres
        om = omega("normal", mira=UL).to_corner(DR, buff=0.4)
        c23 = cuenta_vectores(2, VT, COLOR_A, T_EJ, 3, VE, COLOR_B, E_EJ).move_to([-0.7, -1.75, 0])
        c31 = cuenta_vectores(3, VT, COLOR_A, T_EJ, 1, VE, COLOR_B, E_EJ)   # H2, auditoría 2: con 3 y 1 se ve multiplicar
        c31.shift(c23[5].get_center() - c31[5].get_center())   # mismos tamaños: glifo a glifo sobre c23
        cesta = Tex(tr("ingredientes", "ingredients"), font_size=36).next_to(c23[10], UP, buff=0.2)   # no es lo que compran (Marcos, 2026-12-04)
        cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR)
        llave = Brace(VGroup(*c31[0:5]), DOWN, color=COLOR_ESCALAR)
        cl.next_to(llave, DOWN, buff=0.15)
        
        with self.voiceover(text=tr("""En este vídeo veremos la operación más importante de este curso: la combinación lineal de vectores.""",
                                    """In this video we will look at the most important operation in this course: the linear combination of vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            entra(self, om)   # H5 de la auditoría 3: Omega entra con el arranque (la pantalla solo tenía el título)
        self.wait(0.8)   # respiro tras el arranque
        
        # recetas de una ración, con unidades realistas (Marcos, 2026-12-03): se dice que son por ración; las cucharadas solo
        # en pantalla (decirlas distraía; misma locución en V03 y V04)
        with self.voiceover(text=tr("""Omega y sus amigos preparan una cena con dos platos: <bookmark mark='t'/> tortilla de patatas <bookmark mark='e'/> y ensalada campera. <bookmark mark='v'/> Cada receta es un vector, con la cantidad de cada ingrediente <bookmark mark='r'/> para una ración.<bookmark mark='v2'/>""",
                                    """Omega and friends are cooking a dinner with two dishes: <bookmark mark='t'/> Spanish tortilla <bookmark mark='e'/> and potato salad. <bookmark mark='v'/> Each recipe is a vector, with the quantity of each ingredient <bookmark mark='r'/> for one serving.""")) as tracker:
            cambia(self, om, "alegria")   # Marcos, 2026-12-07: Omega ya está; se alegra de la cena al nombrarla
            self.wait_until_bookmark("t")
            cambia(self, om, "normal")
            self.play(FadeIn(nt), FadeIn(rot_t), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ne), FadeIn(rot_e), run_time=0.8)
            self.wait_until_bookmark("v")
            self.play(FadeIn(ley), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(por_r), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si preparan dos raciones de tortilla y tres de ensalada, <bookmark mark='m'/> multiplicamos cada receta por su número <bookmark mark='s'/> y sumamos los resultados. <bookmark mark='c'/> Este vector da los ingredientes que necesitan para la cena.""",
                                    """If they make two servings of tortilla and three of salad, <bookmark mark='m'/> we multiply each recipe by its number of servings <bookmark mark='s'/> and add the results. <bookmark mark='c'/> This vector gives the ingredients they need for the dinner.""")) as tracker:
            self.play(FadeIn(c23[0]), TransformFromCopy(nt[0][0][0], c23[1]), FadeIn(c23[2]),
                      FadeIn(c23[3]), TransformFromCopy(ne[0][0][0], c23[4]), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(c23[5]), FadeIn(c23[6].get_brackets()), FadeIn(c23[8].get_brackets()), FadeIn(c23[7]),
                      *[TransformFromCopy(t.get_entries()[k], c23[6].get_entries()[k]) for k in range(3)],
                      *[TransformFromCopy(e.get_entries()[k], c23[8].get_entries()[k]) for k in range(3)], run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(c23[9]), FadeIn(c23[10].get_brackets()),
                      *[TransformFromCopy(VGroup(c23[6].get_entries()[k], c23[8].get_entries()[k]), c23[10].get_entries()[k])
                        for k in range(3)], run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(cesta), run_time=0.5)
            cambia(self, om, "alegria")
            self.wait(0.8)
            cambia(self, om, "normal", mira=UL)   # la alegría dura un instante
        self.wait(1.0)
        
        # una cuenta por estado: cambian los coeficientes y las componentes que no coinciden; signos, letras, paréntesis
        # y el 0 de la ensalada se quedan
        with self.voiceover(text=tr("""Con otro número de raciones, <bookmark mark='o'/> necesitan otras cantidades.<bookmark mark='v2'/>""",
                                    """With a different number of servings, <bookmark mark='o'/> they need different quantities.""")) as tracker:
            # H1, auditoría 2: mientras los coeficientes nuevos conviven con los vectores viejos, lo que hay a la derecha del
            # primer igual queda al 30 % (sin igualdad falsa); en «obtenemos» cambian las componentes y todo vuelve al 100 %
            self.play(FadeTransform(c23[0], c31[0]), FadeTransform(c23[3], c31[3]),
                      *[c23[k].animate.set_opacity(0.3) for k in range(5, 11)], run_time=0.6)
            self.wait_until_bookmark("o")
            anims, quedan = [], [c23[5], c23[7], c23[9]] + [c23[k].get_brackets() for k in (6, 8, 10)]
            for k in (6, 8, 10):
                for x, y in zip(c23[k].get_entries(), c31[k].get_entries()):
                    if x.get_value() != y.get_value():
                        anims.append(FadeTransform(x, y))
                    else:
                        quedan.append(x)
            self.play(*anims, *[m.animate.set_opacity(1) for m in quedan], run_time=0.9)
        # la cuenta en pantalla pasa a ser c31 (sin que nada se mueva: mismas posiciones)
        familia = set(c23.get_family())   # también los grupos sueltos (get_brackets() de un FadeIn) con piezas de c23
        self.remove(*[m for m in self.mobjects if any(x in familia for x in m.get_family())])
        self.add(c31)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Hemos multiplicado <bookmark mark='d'/> cada vector por un número y <bookmark mark='h'/> hemos sumado los resultados. <bookmark mark='n'/> Esta operación es una combinación lineal de los dos vectores.""",
                                    """We have multiplied <bookmark mark='d'/> each vector by a number and <bookmark mark='h'/> added the results. <bookmark mark='n'/> This operation is a linear combination of the two vectors.""")) as tracker:
            self.wait_until_bookmark("d")
            m1, m2 = marco(VGroup(c31[0], c31[1])), marco(VGroup(c31[3], c31[4]))
            self.play(Create(m1), Create(m2), run_time=0.4)
            self.wait_until_bookmark("h")
            # H3 de la auditoría 3: el más y el resultado no son parejas; crecen en amarillo, sin recuadro
            for x in (c31[2], c31[10]):
                x.save_state()
            self.play(FadeOut(m1), FadeOut(m2), c31[2].animate.set_color(COLOR_ESCALAR).scale(1.4),
                      c31[10].animate.set_color(COLOR_ESCALAR).scale(1.12), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(Restore(c31[2]), Restore(c31[10]), GrowFromCenter(llave), FadeIn(cl), run_time=0.7)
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

class L02_V03_E04_Plano(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("En el plano", "In the plane"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ejes = NumberPlane(x_range=(-4, 6, 1), y_range=(-1.5, 6.5, 1), x_length=7.8, y_length=6.24,
                           background_line_style={"stroke_width": 3, "stroke_opacity": 0.4}).add_coordinates(font_size=30)
        ejes.move_to([-2.5, -0.55, 0])   # mayor (auditoría H5); la fórmula sigue a la derecha
        O = ejes.c2p(0, 0)
        def p(v): return ejes.c2p(*v)
        def flecha(ini, fin, color, ancho=5):
            return Arrow(ini, fin, buff=0, color=color, stroke_width=ancho, max_tip_length_to_length_ratio=0.12, tip_length=0.22)
        
        fa, fb = flecha(O, p(A_PL), COLOR_A), flecha(O, p(B_PL), COLOR_B)
        la = tx(r"\Vect{a}", COLOR_A, 44).next_to(fa.get_end(), RIGHT, buff=0.12)
        lb = tx(r"\Vect{b}", COLOR_B, 44).next_to(fb.get_end(), LEFT, buff=0.12)
        s, t = ValueTracker(1), ValueTracker(2)
        
        with self.voiceover(text=tr("""Con vectores de dos componentes podemos construir una combinación lineal con flechas. <bookmark mark='e'/> Multiplicar un vector por un número estira o encoge su flecha, <bookmark mark='s'/> y para sumar dos vectores colocamos una flecha a continuación de la otra.<bookmark mark='v3'/>""",
                                    """When the vectors have two components, we can build a linear combination with arrows. <bookmark mark='e'/> Multiplying a vector by a number stretches or shrinks its arrow, <bookmark mark='s'/> and to add two vectors we place one arrow after the other.""")) as tracker:
            self.play(Write(cabecera), FadeIn(ejes), run_time=1)
            self.play(GrowArrow(fa), GrowArrow(fb), FadeIn(la), FadeIn(lb), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(Transform(fb, flecha(O, p([2*v for v in B_PL]), COLOR_B), rate_func=there_and_back_with_pause), run_time=2)
            self.wait_until_bookmark("s")
            copia = fb.copy()
            self.play(copia.animate.shift(p(A_PL) - O), rate_func=there_and_back_with_pause, run_time=2.2)
            self.remove(copia)
        self.wait(0.8)
        
        # la fórmula con los coeficientes a la vista: s a + t b = (resultado)
        def decimal(v):
            """Un entero sin decimales (2, no 2,0); si no, una cifra decimal, en español con coma (0,5), en inglés con punto.
            En las paradas solo hay enteros y medios; los demás decimales solo se ven mientras se mueve (auditoría H2)."""
            if abs(v - round(v)) < 0.05:
                return str(int(round(v)))
            t = f"{v:.1f}"
            return t.replace(".", "{,}") if LANG == "es" else t
        def num(tr_):
            v = tr_.get_value()   # un coeficiente negativo, entre paréntesis (nunca «+ −0,2»)
            return tx(decimal(v) if v > -0.05 else rf"({decimal(v)})", COLOR_ESCALAR)
        def formula():
            g = VGroup(num(s), tx(r"\Vect{a}", COLOR_A), tx("+"), num(t), tx(r"\Vect{b}", COLOR_B))
            fila(list(g), pegados=(0, 3))
            return g.move_to([4.3, 1.6, 0])
        def resultado_tex():
            v = [s.get_value()*a_ + t.get_value()*b_ for a_, b_ in zip(A_PL, B_PL)]
            m = Matrix([[decimal(v[0])], [decimal(v[1])]], v_buff=0.7, left_bracket="(", right_bracket=")",
                       element_alignment_corner=RIGHT).scale(0.8)
            return VGroup(tx("="), m).arrange(RIGHT, buff=0.2).move_to([4.3, 0.1, 0])
        def tramos():
            sa = [s.get_value()*v for v in A_PL]
            fin = [sa_ + t.get_value()*b_ for sa_, b_ in zip(sa, B_PL)]
            fa_, fb_ = flecha(O, p(sa), COLOR_A), flecha(p(sa), p(fin), COLOR_B)
            # H3, auditoría 2: cada tramo conserva su letra, junto a su punta, por fuera del triángulo que forma con el
            # resultado (a un lado u otro según el sentido del recorrido)
            letras = []
            lado = 1 if s.get_value()*t.get_value() >= 0 else -1
            for f_, l_, c_ in ((fa_, r"\Vect{a}", COLOR_A), (fb_, r"\Vect{b}", COLOR_B)):
                d = f_.get_end() - f_.get_start()
                if np.linalg.norm(d) > 0.15:
                    u = d/np.linalg.norm(d)
                    letras.append(tx(l_, c_, 40).move_to(f_.get_end() - 0.25*u + lado*0.3*np.array([u[1], -u[0], 0])))
            return (fa_, fb_, flecha(O, p(fin), COLOR_RESULTADO, 6), *letras)
        
        F = formula(); R = resultado_tex()
        f2b = flecha(p(A_PL), p([a_ + 2*b_ for a_, b_ in zip(A_PL, B_PL)]), COLOR_B)
        fr = flecha(O, p([2, 6]), COLOR_RESULTADO, 6)
        coord = tx(r"(2,\,6)", COLOR_RESULTADO, 36).next_to(fr.get_end(), RIGHT, buff=0.15)
        
        with self.voiceover(text=tr("""Esta combinación lineal, <bookmark mark='c'/> el primer vector más dos veces el segundo, <bookmark mark='r'/> llega a este punto.""",
                                    """This linear combination, <bookmark mark='c'/> the first vector plus twice the second, <bookmark mark='r'/> reaches this point.""")) as tracker:
            self.play(FadeIn(F), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(Transform(fb, f2b), FadeOut(lb), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(GrowArrow(fr), FadeIn(R), FadeIn(coord), run_time=0.8)
        self.wait(1.0)
        
        # desde aquí todo sigue a los dos coeficientes
        self.remove(fa, fb, fr, F, R, coord, la)
        sigue = always_redraw(lambda: VGroup(*tramos()))
        F_v = always_redraw(formula)
        R_v = always_redraw(resultado_tex)
        self.add(sigue, F_v, R_v)
        # Marcos, 2026-12-07: «coeficientes» con flechas a los dos números, para que la vista vaya también a ellos
        rot_cf = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).move_to([4.3, 2.85, 0])
        def flechas_cf():
            g = formula()
            return VGroup(*[Arrow(rot_cf.get_bottom() + 0.08*DOWN, g[k].get_top() + 0.12*UP, buff=0, color=COLOR_ESCALAR,
                                  stroke_width=3, tip_length=0.16, max_tip_length_to_length_ratio=0.35) for k in (0, 3)])
        fl_cf = always_redraw(flechas_cf)
        
        with self.voiceover(text=tr("""Al cambiar los coeficientes, la combinación lineal llega a otros puntos del plano.""",
                                    """As the coefficients change, the linear combination reaches other points in the plane.""")) as tracker:
            # H3, auditoría 2: tres paradas de 1,3 s (sin (1, 1)); H4 (b): sin la locución «Más adelante...» ni su tarjeta
            self.play(FadeIn(rot_cf), FadeIn(fl_cf), run_time=0.5)
            for s_, t_ in ((0.5, -1), (-0.5, 1), (0.5, 0.5)):   # H1 de la auditoría 3: (1, -1) daba (5, 0), sobre el eje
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
        with self.voiceover(text=tr("""En el próximo vídeo veremos la figura que forman todas las combinaciones lineales de unos vectores.<bookmark mark='v2'/>""",
                                    """In the next video we will see the shape formed by all the linear combinations of some vectors.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
