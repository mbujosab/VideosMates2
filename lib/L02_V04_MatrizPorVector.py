from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Matriz por vector", "Matrix times vector")

T_EJ = [2, 1, 3]    # una ración de tortilla: patatas, huevos, cucharadas de aceite (V03; Marcos, 2026-12-03)
E_EJ = [1, 1, 2]    # una ración de ensalada campera
A_COLS = [[1, 1, 1], [1, 0, 1], [-2, 2, 1]]   # el ejemplo del libro: columnas de A
B_EJ = [1, 2, -3]                             # y b; A b = (9, -5, 0)
V_ID = [5, 7, 9]                              # el vector que multiplica la identidad
IDENT = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def matriz(columnas, colores=None, escala=0.8, h_buff=0.95):
    """Una matriz numérica dada por sus columnas, entre corchetes (filas a la altura de las de vector_col)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=0.62, h_buff=h_buff, left_bracket="[", right_bracket="]")
    for col, c in zip(m.get_columns(), colores or []):
        col.set_color(c)
    return m.scale(escala)


def vector_sim(textos, color=WHITE, escala=0.8):
    """Un vector de componentes simbólicas (b_1, ..., b_n) en vertical, entre paréntesis."""
    v = Matrix([[t] for t in textos], v_buff=0.62, left_bracket="(", right_bracket=")",
               element_to_mobject=lambda t: MathTex(t, tex_template=myTemplate))
    v.get_entries().set_color(color)
    return v.scale(escala)


def con_nombre(tex, mob, font_size=48):
    return VGroup(MathTex(tex, tex_template=myTemplate, font_size=font_size), mob).arrange(RIGHT, buff=0.2)


def leyenda(rotulos, v, x_der, font_size=34):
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


def senala(escena, mobs, factor=1.2, run_time=0.25):
    """La indicación habitual de la serie (más grande y en amarillo, sin recuadro). Devuelve copias del estado anterior
    para que suelta() devuelva a cada pieza su color y su tamaño (también a las columnas de colores)."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.set_color(COLOR_ESCALAR).scale(factor) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def coef(k, font_size=48):
    """Un coeficiente numérico; si es negativo, entre paréntesis (nunca «+ −3»)."""
    return tx(str(k) if k >= 0 else rf"({k})", COLOR_ESCALAR, font_size)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):   # 0.12: el coeficiente no toca el paréntesis (auditoría 2, H7)
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (columna y su coeficiente)."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def bajo(piezas, ref, y):
    """Una fila que continúa otra: su primer glifo (un igual) queda bajo ref, a la altura y."""
    g = VGroup(*piezas).set_y(y)
    g.shift((ref.get_x() - piezas[0].get_x())*RIGHT)
    return g


def nace_vector(origenes, destino, run_time=1.0):
    """Las componentes de destino nacen de copias de las de los origenes (una lista de mobjects por componente) y
    sus paréntesis aparecen."""
    return [FadeIn(destino.get_brackets())] + [TransformFromCopy(VGroup(*o), d)
                                               for o, d in zip(origenes, destino.get_entries())]

class L02_V04_MatrizPorVector(MiEscenaConVoz):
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
        VGroup(nt, ne).arrange(RIGHT, buff=1.6).move_to([0.6, 1.15, 0])
        ley = leyenda([tr("patatas", "potatoes"), tr("huevos", "eggs"), tr("aceite (cucharadas)", "oil (tablespoons)")],
                      t, nt.get_left()[0] - 0.3)
        rot_t = Tex(tr("tortilla", "Spanish tortilla"), font_size=36).set_color(COLOR_A).next_to(t, UP, buff=0.25)
        rot_e = Tex(tr("ensalada campera", "potato salad"), font_size=36).set_color(COLOR_B).next_to(e, UP, buff=0.25)
        rot_e.align_to(rot_t, DOWN)
        por_r = Tex(tr("por ración", "per serving"), font_size=36)
        por_r.move_to([ley.get_right()[0] - por_r.width/2, rot_t.get_y(), 0])   # sobre la leyenda, a la altura de los nombres
        om = omega("normal", mira=UL).to_corner(DR, buff=0.4)
        # la fila de abajo: [t e](2, 3) = 2t + 3e = (7, 5, 12)
        R = matriz([T_EJ, E_EJ], [COLOR_A, COLOR_B])
        v23 = vector_col([2, 3], COLOR_ESCALAR)
        # entre el producto y 2t + 3e, la combinación lineal con las columnas a la vista (Marcos, 2026-12-03): coeficientes a la
        # izquierda, como en 2t + 3e; el paso a la derecha se cuenta en la escena 2
        P = [R, v23, tx("="), tx("2", COLOR_ESCALAR), vector_col(T_EJ, COLOR_A), tx("+"), tx("3", COLOR_ESCALAR), vector_col(E_EJ, COLOR_B),
             tx("="), tx("2", COLOR_ESCALAR), tx(VT, COLOR_A), tx("+"), tx("3", COLOR_ESCALAR), tx(VE, COLOR_B), tx("="),
             vector_col([2*a + 3*b_ for a, b_ in zip(T_EJ, E_EJ)])]   # (7, 5, 12)
        fila(P, pegados=(0, 3, 6, 9, 12))
        VGroup(*P).scale_to_fit_width(min(VGroup(*P).width, 10.4)).move_to([-0.95, -1.75, 0])
        llave = Brace(VGroup(*P[9:14]), DOWN, color=COLOR_ESCALAR)
        rot_cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR).next_to(llave, DOWN, buff=0.12)
        
        with self.voiceover(text=tr("""En este vídeo veremos una forma compacta de escribir una combinación lineal: el producto de una matriz por un vector.""",
                                    """In this video we will see a compact way of writing a linear combination: the product of a matrix and a vector.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        # la misma locución que en V03 (conserva su toma)
        # recetas de una ración, con unidades realistas (Marcos, 2026-12-03): se dice que son por ración; las cucharadas solo
        # en pantalla (decirlas distraía; misma locución en V03 y V04)
        with self.voiceover(text=tr("""Omega y sus amigos preparan una cena con dos platos: <bookmark mark='t'/> tortilla de patatas <bookmark mark='e'/> y ensalada campera. <bookmark mark='v'/> Cada receta es un vector, con la cantidad de cada ingrediente <bookmark mark='r'/> para una ración.<bookmark mark='v2'/>""",
                                    """Omega and friends are cooking a dinner with two dishes: <bookmark mark='t'/> Spanish tortilla <bookmark mark='e'/> and potato salad. <bookmark mark='v'/> Each recipe is a vector, with the quantity of each ingredient <bookmark mark='r'/> for one serving.""")) as tracker:
            entra(self, om)
            self.wait_until_bookmark("t")
            self.play(FadeIn(nt), FadeIn(rot_t), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ne), FadeIn(rot_e), run_time=0.8)
            self.wait_until_bookmark("v")
            self.play(FadeIn(ley), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(por_r), run_time=0.6)
        self.wait(1.0)
        
        # «combinación lineal» y «coeficientes» se construyen aquí: quien llegue suelto no las conoce (auditoría 2, H3)
        with self.voiceover(text=tr("""Para hacer dos raciones de tortilla y tres de ensalada <bookmark mark='c'/> necesitan dos veces la primera receta y tres veces la segunda. <bookmark mark='l'/> Es una combinación lineal de las dos recetas, <bookmark mark='k'/> y el dos y el tres son sus coeficientes.<bookmark mark='v2'/>""",
                                    """To make two servings of tortilla and three of salad <bookmark mark='c'/> they need the first recipe twice and the second one three times. <bookmark mark='l'/> It is a linear combination of the two recipes, <bookmark mark='k'/> and the two and the three are its coefficients.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(P[9]), TransformFromCopy(nt[0][0][0], P[10]), FadeIn(P[11]), FadeIn(P[12]),
                      TransformFromCopy(ne[0][0][0], P[13]), FadeIn(P[14]), FadeIn(P[15]), run_time=1.0)
            self.wait_until_bookmark("l")
            self.play(GrowFromCenter(llave), FadeIn(rot_cl), run_time=0.6)
            self.wait_until_bookmark("k")
            resalta(self, [P[9], P[12]], factor=1.3)
        self.wait(0.8)
        apaga(self, [P[9], P[12]], color=COLOR_ESCALAR, factor=1.3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Guardemos las dos recetas <bookmark mark='m'/> como columnas de una matriz, <bookmark mark='v'/> y las raciones de cada una en un vector.""",
                                    """Let us store the two recipes <bookmark mark='m'/> as the columns of a matrix, <bookmark mark='v'/> and the number of servings of each in a vector.""")) as tracker:
            self.play(FadeOut(llave), FadeOut(rot_cl), run_time=0.4)
            self.wait_until_bookmark("m")
            self.play(FadeIn(R.get_brackets()), *[TransformFromCopy(v.get_entries()[k], R.get_columns()[c][k])
                                                  for c, v in ((0, t), (1, e)) for k in range(3)], run_time=1.2)
            self.wait_until_bookmark("v")
            self.play(FadeIn(v23.get_brackets()), TransformFromCopy(P[9], v23.get_entries()[0]),
                      TransformFromCopy(P[12], v23.get_entries()[1]), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de la matriz por el vector <bookmark mark='d'/> es, por definición, esa misma combinación lineal.""",
                                    """The product of the matrix and the vector <bookmark mark='d'/> is, by definition, that same linear combination.""")) as tracker:
            rv_ = [R, v23]; a1 = senala(self, rv_, factor=1.1)
            self.wait_until_bookmark("d")
            suelta(self, rv_, a1)
            cl_ = [VGroup(*P[3:8])]
            self.play(FadeIn(P[2]), FadeIn(P[5]), FadeIn(P[8]),
                      *[TransformFromCopy(R.get_columns()[c], P[d].get_entries()) for c, d in ((0, 4), (1, 7))],
                      *[FadeIn(P[d].get_brackets()) for d in (4, 7)],
                      *[TransformFromCopy(v23.get_entries()[c], P[d]) for c, d in ((0, 3), (1, 6))], run_time=1.2)
            a2 = senala(self, cl_, factor=1.1)
        self.wait(0.8)
        suelta(self, cl_, a2)
        
        # cada columna con su componente y con su sumando, por parejas; después la suma y el resultado
        # recuadros separados: uno juntando la columna y su componente abarcaría también la otra columna
        sumandos = [VGroup(P[3], P[4]), VGroup(P[6], P[7])]
        parejas = [[R.get_columns()[c], v23.get_entries()[c], sumandos[c]] for c in range(2)]
        with self.voiceover(text=tr("""Cada columna de la matriz se multiplica <bookmark mark='p'/> por la componente correspondiente del vector, <bookmark mark='s'/> y se suman los resultados.""",
                                    """Each column of the matrix is multiplied <bookmark mark='p'/> by the corresponding component of the vector, <bookmark mark='s'/> and the results are added.""")) as tracker:
            # primera columna con la primera componente; en «por la componente correspondiente», las dos cambian a la vez a la segunda pareja
            # la columna y su componente, enmarcadas; su sumando, con la indicación habitual (Marcos, 2026-12-03)
            cajas = [marco(x) for x in parejas[0][:2]]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.4)
            a1 = senala(self, [sumandos[0]], factor=1.15)
            self.wait_until_bookmark("p")
            nuevas = [marco(x) for x in parejas[1][:2]]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
            suelta(self, [sumandos[0]], a1); a2 = senala(self, [sumandos[1]], factor=1.15)
            cajas = nuevas
            self.wait_until_bookmark("s")
            self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
            suelta(self, [sumandos[1]], a2)
            fin_ = [P[5], P[15]]; a3 = senala(self, fin_, factor=1.25)
        self.wait(1.5)
        suelta(self, fin_, a3)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        TA = MathTex(r"\Mat{A}", "=", r"\big[", r"\VectC{A}{1}", r"\;\;\VectC{A}{2}", r"\;\;\cdots", r"\;\;\VectC{A}{n}", r"\big]",
                     tex_template=myTemplate, font_size=50)   # tamaños de la auditoría 1 (H1)
        vb = vector_sim(["b_1", "b_2", r"\vdots", "b_n"], COLOR_ESCALAR, escala=0.85)
        TB = con_nombre(r"\Vect{b}=", vb, font_size=50)
        VGroup(TA, TB).arrange(RIGHT, buff=1.6).move_to([0, 1.95, 0])
        DEF = MathTex(r"\MV{A}{b}", "=", r"\VectCpE{A}{1}", "b_1", "+", r"\VectCpE{A}{2}", "b_2", "+", r"\cdots", "+",
                      r"\VectCpE{A}{n}", "b_n", tex_template=myTemplate, font_size=50).move_to([0, 0.15, 0])
        ALT = MathTex("=", "b_1", r"\VectCpE{A}{1}", "+", "b_2", r"\VectCpE{A}{2}", "+", r"\cdots", "+", "b_n",
                      r"\VectCpE{A}{n}", tex_template=myTemplate, font_size=50)
        bajo(list(ALT), DEF[1], -1.0)
        for k in (3, 6, 11):
            DEF[k].set_color(COLOR_ESCALAR)
        for k in (1, 4, 9):
            ALT[k].set_color(COLOR_ESCALAR)
        # la definición baja un poco: la escena acaba en la igualdad de los dos lados (la condición está en la escena siguiente)
        VGroup(DEF).shift(0.3*DOWN); VGroup(ALT).shift(0.3*DOWN)
        
        with self.voiceover(text=tr("""Tomemos una matriz <bookmark mark='b'/> y un vector.""",
                                    """Take a matrix <bookmark mark='b'/> and a vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(TA), run_time=1)
            self.wait_until_bookmark("b")
            self.play(FadeIn(TB), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su producto <bookmark mark='d'/> es la combinación lineal de las columnas de la matriz <bookmark mark='c'/> cuyos coeficientes son las componentes del vector.""",
                                    """Their product <bookmark mark='d'/> is the linear combination of the columns of the matrix <bookmark mark='c'/> whose coefficients are the components of the vector.""")) as tracker:
            # sin el igual ni los «+» y con las columnas atenuadas hasta que llegan los coeficientes: «Ab = (A|1) + ...» sola se
            # leería como una igualdad falsa (auditoría 2, H1)
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF[0]), *[TransformFromCopy(TA[o], DEF[d]) for o, d in ((3, 2), (4, 5), (5, 8), (6, 10))], run_time=1.2)
            self.play(*[DEF[k].animate.set_opacity(0.4) for k in (2, 5, 8, 10)], run_time=0.3)
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(vb.get_entries()[o], DEF[d]) for o, d in ((0, 3), (1, 6), (3, 11))],
                      *[DEF[k].animate.set_opacity(1) for k in (2, 5, 8, 10)], *[FadeIn(DEF[k]) for k in (1, 4, 7, 9)], run_time=1.2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Escribimos el vector <bookmark mark='v'/> a la derecha de la matriz, y lo escribimos <bookmark mark='h'/> en vertical para recordar que operamos <bookmark mark='r'/> con las columnas.<bookmark mark='v3'/>""",
                                    """We write the vector <bookmark mark='v'/> to the right of the matrix, and we write it <bookmark mark='h'/> vertically to remember that we operate <bookmark mark='r'/> with the columns.""")) as tracker:
            self.wait_until_bookmark("v")
            v_ = [vb, DEF[0][1]]; a1 = senala(self, v_, factor=1.15)
            self.wait_until_bookmark("h")
            suelta(self, v_, a1)
            v_ = [vb]; a1 = senala(self, v_, factor=1.25)
            self.wait_until_bookmark("r")
            suelta(self, v_, a1)
            cols_ = [TA[k] for k in (3, 4, 6)]; a2 = senala(self, cols_)
        self.wait(0.6)
        suelta(self, cols_, a2)
        
        # la razón y la forma habitual, en dos locuciones (propuesta que pasó Marcos el 2026-12-03); la forma de la izquierda
        # nace en «a la izquierda»
        with self.voiceover(text=tr("""Escribimos también cada coeficiente <bookmark mark='c'/> a la derecha de su columna, <bookmark mark='o'/> en el mismo orden que en el producto. Este orden en la escritura nos convendrá en algunas demostraciones.<bookmark mark='v2'/>""",
                                    """We also write each coefficient <bookmark mark='c'/> to the right of its column, <bookmark mark='o'/> in the same order as in the product. This order in the writing will be convenient in some proofs.""")) as tracker:
            k_ = [DEF[k] for k in (3, 6, 11)]; a1 = senala(self, k_, factor=1.3)
            self.wait_until_bookmark("c")
            c_ = [DEF[k] for k in (2, 5, 10)]; a2 = senala(self, c_, factor=1.15)
            self.wait_until_bookmark("o")
            suelta(self, k_ + c_, a1 + a2)
            ab_ = [DEF[0]]; a3 = senala(self, ab_, factor=1.25)
        self.wait(0.6)
        suelta(self, ab_, a3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Pero como el escalar puede escribirse a cualquier lado del vector, también podemos escribir los coeficientes <bookmark mark='l'/> a la izquierda, que es la forma más habitual.<bookmark mark='v2'/>""",
                                    """But since the scalar may be written on either side of the vector, we can also write the coefficients <bookmark mark='l'/> on the left, which is the more usual form.""")) as tracker:
            self.wait_until_bookmark("l")
            # las columnas y los signos bajan; los coeficientes pasan a la izquierda por arriba de su columna
            self.play(FadeIn(ALT[0]), *[TransformFromCopy(DEF[o], ALT[d]) for o, d in ((2, 2), (5, 5), (10, 10), (4, 3), (7, 6), (8, 7), (9, 8))],
                      *[TransformFromCopy(DEF[o], ALT[d], path_arc=-1.2) for o, d in ((3, 1), (6, 4), (11, 9))], run_time=1.4)
        self.wait(0.8)
        
        self.wait(0.7)
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Cuándo está definido el producto", "When the product is defined"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R = matriz([T_EJ, E_EJ], [COLOR_A, COLOR_B], escala=0.9); v23 = vector_col([2, 3], COLOR_ESCALAR, escala=0.9)
        res = vector_col([2*a + 3*b_ for a, b_ in zip(T_EJ, E_EJ)], escala=0.9)   # (7, 5, 12)
        FP = [R, v23, tx("="), res]
        fila(FP, pegados=(0,)).move_to([0, 1.55, 0])
        ORD = VGroup(*[MathTex(f, tex_template=myTemplate, font_size=50) for f in
                       (r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[n]", r"\MV{A}{b}\in\R[m]")]).arrange(RIGHT, buff=1.4).move_to([0, -0.35, 0])
        CM = matriz([T_EJ, E_EJ], escala=0.9)
        cv = vector_col([1, 2, 3], COLOR_ESCALAR, escala=0.9)
        CX = VGroup(CM, cv).arrange(RIGHT, buff=0.08).move_to([-1.2, -2.35, 0])
        no_def = Tex(tr("no está definido", "not defined"), font_size=44).set_color(RED).next_to(CX, RIGHT, buff=0.7)
        
        with self.voiceover(text=tr("""Para que el producto esté definido, <bookmark mark='k'/> la matriz debe tener tantas columnas <bookmark mark='q'/> como componentes tiene el vector: <bookmark mark='u'/> un coeficiente por cada columna.""",
                                    """For the product to be defined, <bookmark mark='k'/> the matrix must have as many columns <bookmark mark='q'/> as the vector has components: <bookmark mark='u'/> one coefficient for each column.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(*FP)), run_time=1)
            self.wait_until_bookmark("k")
            cl_ = list(R.get_columns()); a1 = senala(self, cl_, factor=1.15)
            self.play(FadeIn(ORD[0]), run_time=0.4)
            resalta(self, [ORD[0][0][5]], factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, cl_, a1)
            en_ = list(v23.get_entries()); a2 = senala(self, en_, factor=1.3)
            self.play(FadeIn(ORD[1]), run_time=0.4)
            resalta(self, [ORD[1][0][3]], factor=1.4)
            self.wait_until_bookmark("u")
            suelta(self, en_, a2)
            cajas = []
            for j in range(2):   # cada columna con su coeficiente, una pareja tras otra (enmarcadas, como en la escena 1)
                nuevas = [marco(R.get_columns()[j]), marco(v23.get_entries()[j])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.wait(0.3)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""El resultado es un vector con tantas componentes como filas tiene la matriz.""",
                                    """The result is a vector with as many components as the matrix has rows.""")) as tracker:
            r_ = [res]; a1 = senala(self, r_, factor=1.15)
            self.wait(0.6)
            fl_ = list(R.get_rows()); a2 = senala(self, fl_, factor=1.15)
            self.play(FadeIn(ORD[2]), run_time=0.4)
            resalta(self, [ORD[0][0][3], ORD[2][0][4]], factor=1.4)
        self.wait(0.8)
        suelta(self, r_ + fl_, a1 + a2)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con dos columnas <bookmark mark='t'/> y tres coeficientes, en cambio, <bookmark mark='u'/> un coeficiente se queda sin columna, <bookmark mark='x'/> así que el producto no está definido.""",
                                    """With two columns <bookmark mark='t'/> and three coefficients, on the other hand, <bookmark mark='u'/> one coefficient is left without a column, <bookmark mark='x'/> so the product is not defined.""")) as tracker:
            self.play(FadeIn(CM), run_time=0.4)
            cm_ = list(CM.get_columns()); a1 = senala(self, cm_, factor=1.15)
            self.wait_until_bookmark("t")
            suelta(self, cm_, a1)
            self.play(FadeIn(cv), run_time=0.5)
            self.wait_until_bookmark("u")
            sobra_ = [cv.get_entries()[2]]; a2 = senala(self, sobra_, factor=1.4)   # el tercer coeficiente, sin columna
            self.wait_until_bookmark("x")
            suelta(self, sobra_, a2)
            self.play(Create(Cross(CX, stroke_color=RED, stroke_width=6)), FadeIn(no_def), run_time=0.6)
        self.wait(1.5)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un ejemplo", "An example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS); b = vector_col(B_EJ, COLOR_ESCALAR)
        nA, nb = con_nombre(r"\Mat{A}=", A), con_nombre(r"\Vect{b}=", b)
        VGroup(nA, nb).arrange(RIGHT, buff=1.4).move_to([0, 1.55, 0])
        c = [vector_col(col) for col in A_COLS]
        k = [coef(x) for x in B_EJ]
        L1 = [tx(r"\MV{A}{b}"), tx("="), c[0], k[0], tx("+"), c[1], k[1], tx("+"), c[2], k[2]]
        fila(L1, pegados=(2, 5, 8)).move_to([-0.4, -0.55, 0])
        p = [vector_col([x*kk for x in col]) for col, kk in zip(A_COLS, B_EJ)]
        res = vector_col([sum(col[i]*kk for col, kk in zip(A_COLS, B_EJ)) for i in range(3)])
        L2 = [tx("="), p[0], tx("+"), p[1], tx("+"), p[2], tx("="), res]
        fila(L2); bajo(L2, L1[1], -2.55)
        
        with self.voiceover(text=tr("""Tomemos ahora esta matriz y este vector.""",
                                    """Now take this matrix and this vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nb), run_time=1)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $\MV{A}{b}$.", r"Compute $\MV{A}{b}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule el producto de la matriz por el vector.",
                                                 "Pause the video and compute the product of the matrix and the vector."),
                               al_invitar=lambda: self.play(FadeIn(L1[0]), run_time=0.5))
        
        with self.voiceover(text=tr("""El producto es la combinación lineal <bookmark mark='c'/> de las tres columnas de la matriz, <bookmark mark='k'/> con las componentes del vector como coeficientes.""",
                                    """The product is the linear combination <bookmark mark='c'/> of the three columns of the matrix, <bookmark mark='k'/> with the components of the vector as coefficients.""")) as tracker:
            # como en la definición: columnas atenuadas, sin el igual ni los «+», hasta que llegan los coeficientes (auditoría 2, H1)
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(cc.get_brackets()) for cc in c],
                      *[TransformFromCopy(A.get_columns()[j][i], c[j].get_entries()[i]) for j in range(3) for i in range(3)],
                      run_time=1.2)
            self.play(*[cc.animate.set_opacity(0.4) for cc in c], run_time=0.3)
            self.wait_until_bookmark("k")
            self.play(*[TransformFromCopy(b.get_entries()[j], k[j]) for j in range(3)], *[cc.animate.set_opacity(1) for cc in c],
                      FadeIn(L1[1]), FadeIn(L1[4]), FadeIn(L1[7]), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicamos <bookmark mark='m'/> cada columna por su coeficiente <bookmark mark='s'/> y sumamos componente a componente.""",
                                    """We multiply <bookmark mark='m'/> each column by its coefficient <bookmark mark='s'/> and add component by component.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(L2[0]), FadeIn(L2[2]), FadeIn(L2[4]),
                      *sum([nace_vector([[c[j].get_entries()[i], k[j]] for i in range(3)], p[j]) for j in range(3)], []), run_time=1.2)
            self.wait_until_bookmark("s")
            self.play(FadeIn(L2[6]), *nace_vector([[p[j].get_entries()[i] for j in range(3)] for i in range(3)], res), run_time=1.0)
        self.wait(1.5)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos casos sencillos", "Two simple cases"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        I3 = matriz(IDENT); v = vector_col(V_ID, COLOR_ESCALAR)
        e_ = [vector_col(col) for col in IDENT]
        kv = [coef(x) for x in V_ID]
        L1 = [I3, v, tx("="), e_[0], kv[0], tx("+"), e_[1], kv[1], tx("+"), e_[2], kv[2]]
        fila(L1, pegados=(0, 3, 6, 9)).move_to([0, 1.45, 0])
        pv = [vector_col([x*kk for x in col]) for col, kk in zip(IDENT, V_ID)]
        rv = vector_col(V_ID)
        L2 = [tx("="), pv[0], tx("+"), pv[1], tx("+"), pv[2], tx("="), rv]
        fila(L2); bajo(L2, L1[2], -0.5)
        VGroup(*L1, *L2).set_x(0)   # el caso entero centrado (auditoría H2)
        G1 = tx(r"\MV{I}{a}=\Vect{a}", font_size=56).move_to([0, -2.45, 0])
        
        # transición a los dos casos (Marcos, 2026-12-03)
        with self.voiceover(text=tr("""Veamos ahora dos casos sencillos: <bookmark mark='i'/> la matriz identidad por un vector, y una matriz por una columna de la identidad.<bookmark mark='v2'/>""",
                                    """Let us now look at two simple cases: <bookmark mark='i'/> the identity matrix times a vector, and a matrix times a column of the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3), run_time=0.8)   # la escena no empieza vacía
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos la matriz identidad de orden tres <bookmark mark='v'/> por este vector. <bookmark mark='d'/> Como siempre, es una combinación lineal de las columnas de la matriz.""",
                                    """Let us multiply the identity matrix of order three <bookmark mark='v'/> by this vector. <bookmark mark='d'/> As always, it is a linear combination of the columns of the matrix.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(v), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(L1[2]), FadeIn(L1[5]), FadeIn(L1[8]), *[FadeIn(x.get_brackets()) for x in e_],
                      *[TransformFromCopy(I3.get_columns()[j][i], e_[j].get_entries()[i]) for j in range(3) for i in range(3)],
                      *[TransformFromCopy(v.get_entries()[j], kv[j]) for j in range(3)], run_time=1.2)
        self.wait(0.8)
        
        # lo que se ve en las dos líneas, paso a paso (propuesta que pasó Marcos el 2026-12-03; antes «coloca un coeficiente en
        # su posición, y obtenemos el mismo vector», que se entendía mal)
        unos_ = [e_[j].get_entries()[j] for j in range(3)]
        ceros_ = [pv[j].get_entries()[i] for j in range(3) for i in range(3) if i != j]
        with self.voiceover(text=tr("""Cada columna de la identidad tiene <bookmark mark='u'/> un solo uno. Al multiplicarla por su coeficiente, el coeficiente <bookmark mark='q'/> queda en la posición de ese uno, <bookmark mark='z'/> y las demás componentes son cero.""",
                                    """Each column of the identity has <bookmark mark='u'/> a single one. When we multiply it by its coefficient, the coefficient <bookmark mark='q'/> ends up in the position of that one, <bookmark mark='z'/> and the other components are zero.""")) as tracker:
            self.wait_until_bookmark("u")
            a1 = senala(self, unos_, factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, unos_, a1)
            self.play(FadeIn(L2[0]), FadeIn(L2[2]), FadeIn(L2[4]),
                      *sum([nace_vector([[e_[j].get_entries()[i], kv[j]] for i in range(3)], pv[j]) for j in range(3)], []), run_time=1.2)
            self.wait_until_bookmark("z")
            a2 = senala(self, ceros_, factor=1.3)
        self.wait(0.6)
        suelta(self, ceros_, a2)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Al sumar los tres vectores, <bookmark mark='o'/> obtenemos el vector de partida.<bookmark mark='v3'/>""",
                                    """Adding the three vectors, <bookmark mark='o'/> we get the vector we started with.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(L2[6]), *nace_vector([[pv[j].get_entries()[i] for j in range(3)] for i in range(3)], rv), run_time=1.0)
            vv_ = [v, rv]; a3 = senala(self, vv_, factor=1.15)
        self.wait(0.8)
        suelta(self, vv_, a3)
        
        # reducida a la conclusión (Marcos, 2026-12-03): un trozo de la toma anterior
        with self.voiceover(text=tr("""La matriz identidad por un vector da ese mismo vector.""",
                                    """The identity matrix times a vector gives that same vector.""")) as tracker:
            self.play(FadeIn(G1), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Dicho de otro modo, <bookmark mark='c'/> todo vector es combinación lineal de las columnas de la matriz identidad, <bookmark mark='k'/> y los coeficientes son sus componentes.""",
                                    """In other words, <bookmark mark='c'/> every vector is a linear combination of the columns of the identity matrix, <bookmark mark='k'/> and the coefficients are its components.""")) as tracker:
            self.wait_until_bookmark("c")
            a1 = senala(self, e_, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, e_, a1)
            resalta(self, kv, factor=1.3)
        self.wait(0.8)
        apaga(self, kv, color=COLOR_ESCALAR, factor=1.3)
        self.wait(0.6)
        
        # segundo caso: una matriz de columnas fáciles de distinguir (unos, pares, múltiplos de tres; Marcos, 2026-12-02)
        # por la segunda columna de la identidad
        A_SEL = [[1, 1, 1], [2, 4, 6], [3, 6, 9]]
        A2 = matriz(A_SEL); u = vector_col([0, 1, 0], COLOR_ESCALAR)
        c = [vector_col(col) for col in A_SEL]
        ku = [coef(x) for x in (0, 1, 0)]
        M1 = [A2, u, tx("="), c[0], ku[0], tx("+"), c[1], ku[1], tx("+"), c[2], ku[2]]
        M2 = [tx("="), vector_col(A_SEL[1])]
        # el resultado en la misma línea (Marcos, 2026-12-03): aquí no hay paso intermedio que pida una segunda línea
        fila(M1 + M2, pegados=(0, 3, 6, 9)).move_to([0, 1.2, 0])
        nombre_u = tx(r"\VectC{I}{2}", font_size=46).next_to(u, UP, buff=0.25)   # encima: debajo, con «= (2,4,6)» al lado, se leía I|2 = (2,4,6) (auditoría 2, H1)
        G2 = tx(r"\Mat{A}\VectCpE{I}{j}=\VectC{A}{j}", font_size=56).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Pasemos al segundo caso: multipliquemos esta matriz <bookmark mark='u'/> por la segunda columna de la identidad.""",
                                    """Let us move on to the second case: let us multiply this matrix <bookmark mark='u'/> by the second column of the identity.""")) as tracker:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.5)
            self.play(FadeIn(A2), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(u), FadeIn(nombre_u), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su producto es esta combinación lineal de las columnas de la matriz.""",
                                    """Their product is this linear combination of the columns of the matrix.""")) as tracker:
            self.play(FadeIn(M1[2]), FadeIn(M1[5]), FadeIn(M1[8]), *[FadeIn(x.get_brackets()) for x in c],
                      *[TransformFromCopy(A2.get_columns()[j][i], c[j].get_entries()[i]) for j in range(3) for i in range(3)],
                      *[TransformFromCopy(u.get_entries()[j], ku[j]) for j in range(3)], run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las columnas multiplicadas por cero dan el vector nulo, <bookmark mark='s'/> así que solo queda la que se multiplica por uno: <bookmark mark='e'/> el producto selecciona esa columna de la matriz.""",
                                    """The columns multiplied by zero give the zero vector, <bookmark mark='s'/> so only the one multiplied by one remains: <bookmark mark='e'/> the product selects that column of the matrix.""")) as tracker:
            self.play(*[x.animate.set_opacity(0.55) for x in (c[0], ku[0], c[2], ku[2])], run_time=0.6)
            self.wait_until_bookmark("s")
            queda_ = [VGroup(c[1], ku[1])]; a1 = senala(self, queda_, factor=1.15)
            self.wait_until_bookmark("e")
            suelta(self, queda_, a1)
            self.play(FadeIn(M2[0]), *nace_vector([[c[1].get_entries()[i]] for i in range(3)], M2[1]), run_time=1.0)
            col_ = [A2.get_columns()[1]]; a2 = senala(self, col_, factor=1.15)
        self.wait(1.0)
        suelta(self, col_, a2)
        
        # Cierre paralelo al de L02-V01 (Marcos, 2026-12-02): allí el producto punto por una columna de la identidad selecciona una
        # componente; aquí el producto de la matriz por ella selecciona una columna, que es aplicar el selector por la derecha.
        # Lo general repite visualmente el ejemplo (Marcos, 2026-12-03): el ejemplo sube, pequeño, y debajo la matriz escrita por
        # columnas, con la columna j en medio, por la columna j de la identidad, con su uno en medio; la combinación lineal nace de
        # ellas y solo queda el sumando de la columna j.
        numerico = VGroup(*[m for m in self.mobjects if m not in sello and m is not cabecera and isinstance(m, VMobject)])
        destino = numerico.copy().scale(0.75)
        destino.move_to([0, 3.05 - destino.height/2 - 0.55, 0])   # bajo la cabecera, sin pisarla
        GM = MathTex(r"\big[", r"\VectC{A}{1}", r"\;\cdots", r"\;\VectC{A}{j}", r"\;\cdots", r"\;\VectC{A}{n}", r"\big]",
                     tex_template=myTemplate, font_size=44)
        GU = vector_sim(["0", r"\vdots", "1", r"\vdots", "0"], COLOR_ESCALAR, escala=0.62)
        jl = MathTex("j", font_size=30).set_color(COLOR_ESCALAR)
        SUM = MathTex("=", r"\VectCpE{A}{1}", "0", "+", r"\cdots", "+", r"\VectCpE{A}{j}", "1", "+", r"\cdots", "+",
                      r"\VectCpE{A}{n}", "0", tex_template=myTemplate, font_size=44)
        for k in (2, 7, 12):
            SUM[k].set_color(COLOR_ESCALAR)
        L = [GM, GU, jl, SUM]
        fila(L, pegados=(0, 1))
        jl.set_y(GU.get_entries()[2].get_y())
        g_ = VGroup(*L); g_.scale_to_fit_width(min(g_.width, 12.2)).set_x(0).set_y(-0.9)
        FIN = [tx("=", font_size=44), tx(r"\VectC{A}{j}", font_size=44)]
        fila(FIN); bajo(FIN, SUM[0], -2.15)
        cond_A = MathTex(r"\Mat{A}\in\R[m\times n]", tex_template=myTemplate, font_size=40).move_to([-4.6, -3.15, 0])
        cond_I = Tex(tr(r"$\Mat{I}$ de orden $n$", r"$\Mat{I}$ of order $n$"), tex_template=myTemplate, font_size=40).move_to([4.6, -3.15, 0])
        G2.move_to([0, -3.15, 0])
        
        with self.voiceover(text=tr("""El mismo razonamiento vale para <bookmark mark='c'/> una matriz con cualquier número de columnas <bookmark mark='n'/> y cualquier columna de una matriz identidad con ese mismo número de columnas.<bookmark mark='v3'/>""",
                                    """The same reasoning works for <bookmark mark='c'/> a matrix with any number of columns <bookmark mark='n'/> and any column of an identity matrix with that same number of columns.""")) as tracker:
            self.play(Transform(numerico, destino), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(GM), FadeIn(cond_A), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(GU), FadeIn(jl), FadeIn(cond_I), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su producto es, como antes, una combinación lineal de las columnas de la matriz, <bookmark mark='k'/> y solo la columna correspondiente se multiplica por uno.""",
                                    """Their product is, as before, a linear combination of the columns of the matrix, <bookmark mark='k'/> and only the corresponding column is multiplied by one.""")) as tracker:
            eg = GU.get_entries()
            self.play(*[TransformFromCopy(GM[o], SUM[d]) for o, d in ((1, 1), (2, 4), (3, 6), (4, 9), (5, 11))],
                      *[TransformFromCopy(eg[o], SUM[d]) for o, d in ((0, 2), (2, 7), (4, 12))],
                      *[FadeIn(SUM[k]) for k in (0, 3, 5, 8, 10)], run_time=1.2)
            self.wait_until_bookmark("k")
            self.play(*[SUM[k].animate.set_opacity(0.55) for k in (1, 2, 4, 9, 11, 12)], run_time=0.4)
            sj_ = [VGroup(SUM[6], SUM[7])]; a1 = senala(self, sj_, factor=1.15)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que el producto por ella selecciona la columna correspondiente de la matriz.""",
                                    """So the product by it selects the corresponding column of the matrix.""")) as tracker:
            suelta(self, sj_, a1)
            self.play(FadeIn(FIN[0]), TransformFromCopy(SUM[6], FIN[1]), run_time=0.8)
            cj_ = [GM[3]]; a2 = senala(self, cj_, factor=1.2)
        self.wait(1.0)
        suelta(self, cj_, a2)
        
        with self.voiceover(text=tr("""Por tanto, seleccionar una columna de una matriz, <bookmark mark='s'/> con el selector a la derecha, <bookmark mark='m'/> es lo mismo que multiplicar la matriz, por la derecha, por la columna correspondiente de la identidad.<bookmark mark='v5'/>""",
                                    """So selecting a column of a matrix, <bookmark mark='s'/> with the selector on the right, <bookmark mark='m'/> is the same as multiplying the matrix, on the right, by the corresponding column of the identity.""")) as tracker:
            self.play(FadeIn(G2), run_time=0.6)
            self.wait_until_bookmark("s")
            resalta(self, list(G2[0][8:10]), factor=1.3)
            self.wait_until_bookmark("m")
            apaga(self, list(G2[0][8:10]), factor=1.3)
            resalta(self, list(G2[0][1:6]), factor=1.2)
        self.wait(1.5)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DEF = MathTex(r"\MV{A}{b}", "=", r"\VectCpE{A}{1}", "b_1", "+", r"\VectCpE{A}{2}", "b_2", "+", r"\cdots", "+",
                      r"\VectCpE{A}{n}", "b_n", tex_template=myTemplate, font_size=54).move_to([0, 1.75, 0])
        for k in (3, 6, 11):
            DEF[k].set_color(COLOR_ESCALAR)
        rot = Tex(tr("combinación lineal de las columnas", "linear combination of the columns"), font_size=40)
        rot.next_to(DEF, DOWN, buff=0.4)   # blanco: el amarillo es el de los coeficientes (auditoría 2, H8)
        ORD = VGroup(*[MathTex(f, tex_template=myTemplate, font_size=48) for f in
                       (r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[n]", r"\MV{A}{b}\in\R[m]")]).arrange(RIGHT, buff=1.2).move_to([0, -0.35, 0])
        G1, G2 = tx(r"\MV{I}{a}=\Vect{a}", font_size=54), tx(r"\Mat{A}\VectCpE{I}{j}=\VectC{A}{j}", font_size=54)
        VGroup(G1, G2).arrange(RIGHT, buff=2.4).move_to([0, -2.25, 0])
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector <bookmark mark='d'/> es la combinación lineal de las columnas de la matriz cuyos coeficientes son las componentes del vector.""",
                                    """Let us sum up. The product of a matrix and a vector <bookmark mark='d'/> is the linear combination of the columns of the matrix whose coefficients are the components of the vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(DEF[0]), run_time=1)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*DEF[1:])), FadeIn(rot), run_time=0.8)
        self.wait(1.0)
        
        # la condición de órdenes también en el resumen: V05, V06 y la lección 3 la dan por sabida (auditoría 2, H8)
        with self.voiceover(text=tr("""Para que el producto esté definido, la matriz debe tener tantas columnas como componentes tiene el vector.<bookmark mark='v3'/>""",
                                    """For the product to be defined, the matrix must have as many columns as the vector has components.""")) as tracker:
            self.play(FadeIn(ORD), run_time=0.8)
            resalta(self, [ORD[0][0][5], ORD[1][0][3]], factor=1.4)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La matriz identidad por un vector da ese mismo vector, <bookmark mark='j'/> y una matriz por una columna de la identidad selecciona la columna correspondiente de la matriz.<bookmark mark='v3'/>""",
                                    """The identity matrix times a vector gives that same vector, <bookmark mark='j'/> and a matrix times a column of the identity selects the corresponding column of the matrix.""")) as tracker:
            self.play(FadeIn(G1), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(G2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos otra manera de calcular las componentes de este producto: con el producto punto.""",
                                    """In the next video we will see another way of computing the components of this product: with the dot product.""")) as tracker:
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

class L02_V04_E01_Cena(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        VT, VE = r"\Vect{t}", r"\Vect{e}"
        t, e = vector_col(T_EJ, COLOR_A), vector_col(E_EJ, COLOR_B)
        nt, ne = con_nombre(VT + "=", t), con_nombre(VE + "=", e)
        nt[0].set_color(COLOR_A); ne[0].set_color(COLOR_B)
        VGroup(nt, ne).arrange(RIGHT, buff=1.6).move_to([0.6, 1.15, 0])
        ley = leyenda([tr("patatas", "potatoes"), tr("huevos", "eggs"), tr("aceite (cucharadas)", "oil (tablespoons)")],
                      t, nt.get_left()[0] - 0.3)
        rot_t = Tex(tr("tortilla", "Spanish tortilla"), font_size=36).set_color(COLOR_A).next_to(t, UP, buff=0.25)
        rot_e = Tex(tr("ensalada campera", "potato salad"), font_size=36).set_color(COLOR_B).next_to(e, UP, buff=0.25)
        rot_e.align_to(rot_t, DOWN)
        por_r = Tex(tr("por ración", "per serving"), font_size=36)
        por_r.move_to([ley.get_right()[0] - por_r.width/2, rot_t.get_y(), 0])   # sobre la leyenda, a la altura de los nombres
        om = omega("normal", mira=UL).to_corner(DR, buff=0.4)
        # la fila de abajo: [t e](2, 3) = 2t + 3e = (7, 5, 12)
        R = matriz([T_EJ, E_EJ], [COLOR_A, COLOR_B])
        v23 = vector_col([2, 3], COLOR_ESCALAR)
        # entre el producto y 2t + 3e, la combinación lineal con las columnas a la vista (Marcos, 2026-12-03): coeficientes a la
        # izquierda, como en 2t + 3e; el paso a la derecha se cuenta en la escena 2
        P = [R, v23, tx("="), tx("2", COLOR_ESCALAR), vector_col(T_EJ, COLOR_A), tx("+"), tx("3", COLOR_ESCALAR), vector_col(E_EJ, COLOR_B),
             tx("="), tx("2", COLOR_ESCALAR), tx(VT, COLOR_A), tx("+"), tx("3", COLOR_ESCALAR), tx(VE, COLOR_B), tx("="),
             vector_col([2*a + 3*b_ for a, b_ in zip(T_EJ, E_EJ)])]   # (7, 5, 12)
        fila(P, pegados=(0, 3, 6, 9, 12))
        VGroup(*P).scale_to_fit_width(min(VGroup(*P).width, 10.4)).move_to([-0.95, -1.75, 0])
        llave = Brace(VGroup(*P[9:14]), DOWN, color=COLOR_ESCALAR)
        rot_cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR).next_to(llave, DOWN, buff=0.12)
        
        with self.voiceover(text=tr("""En este vídeo veremos una forma compacta de escribir una combinación lineal: el producto de una matriz por un vector.""",
                                    """In this video we will see a compact way of writing a linear combination: the product of a matrix and a vector.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        # la misma locución que en V03 (conserva su toma)
        # recetas de una ración, con unidades realistas (Marcos, 2026-12-03): se dice que son por ración; las cucharadas solo
        # en pantalla (decirlas distraía; misma locución en V03 y V04)
        with self.voiceover(text=tr("""Omega y sus amigos preparan una cena con dos platos: <bookmark mark='t'/> tortilla de patatas <bookmark mark='e'/> y ensalada campera. <bookmark mark='v'/> Cada receta es un vector, con la cantidad de cada ingrediente <bookmark mark='r'/> para una ración.<bookmark mark='v2'/>""",
                                    """Omega and friends are cooking a dinner with two dishes: <bookmark mark='t'/> Spanish tortilla <bookmark mark='e'/> and potato salad. <bookmark mark='v'/> Each recipe is a vector, with the quantity of each ingredient <bookmark mark='r'/> for one serving.""")) as tracker:
            entra(self, om)
            self.wait_until_bookmark("t")
            self.play(FadeIn(nt), FadeIn(rot_t), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ne), FadeIn(rot_e), run_time=0.8)
            self.wait_until_bookmark("v")
            self.play(FadeIn(ley), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(por_r), run_time=0.6)
        self.wait(1.0)
        
        # «combinación lineal» y «coeficientes» se construyen aquí: quien llegue suelto no las conoce (auditoría 2, H3)
        with self.voiceover(text=tr("""Para hacer dos raciones de tortilla y tres de ensalada <bookmark mark='c'/> necesitan dos veces la primera receta y tres veces la segunda. <bookmark mark='l'/> Es una combinación lineal de las dos recetas, <bookmark mark='k'/> y el dos y el tres son sus coeficientes.<bookmark mark='v2'/>""",
                                    """To make two servings of tortilla and three of salad <bookmark mark='c'/> they need the first recipe twice and the second one three times. <bookmark mark='l'/> It is a linear combination of the two recipes, <bookmark mark='k'/> and the two and the three are its coefficients.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(P[9]), TransformFromCopy(nt[0][0][0], P[10]), FadeIn(P[11]), FadeIn(P[12]),
                      TransformFromCopy(ne[0][0][0], P[13]), FadeIn(P[14]), FadeIn(P[15]), run_time=1.0)
            self.wait_until_bookmark("l")
            self.play(GrowFromCenter(llave), FadeIn(rot_cl), run_time=0.6)
            self.wait_until_bookmark("k")
            resalta(self, [P[9], P[12]], factor=1.3)
        self.wait(0.8)
        apaga(self, [P[9], P[12]], color=COLOR_ESCALAR, factor=1.3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Guardemos las dos recetas <bookmark mark='m'/> como columnas de una matriz, <bookmark mark='v'/> y las raciones de cada una en un vector.""",
                                    """Let us store the two recipes <bookmark mark='m'/> as the columns of a matrix, <bookmark mark='v'/> and the number of servings of each in a vector.""")) as tracker:
            self.play(FadeOut(llave), FadeOut(rot_cl), run_time=0.4)
            self.wait_until_bookmark("m")
            self.play(FadeIn(R.get_brackets()), *[TransformFromCopy(v.get_entries()[k], R.get_columns()[c][k])
                                                  for c, v in ((0, t), (1, e)) for k in range(3)], run_time=1.2)
            self.wait_until_bookmark("v")
            self.play(FadeIn(v23.get_brackets()), TransformFromCopy(P[9], v23.get_entries()[0]),
                      TransformFromCopy(P[12], v23.get_entries()[1]), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de la matriz por el vector <bookmark mark='d'/> es, por definición, esa misma combinación lineal.""",
                                    """The product of the matrix and the vector <bookmark mark='d'/> is, by definition, that same linear combination.""")) as tracker:
            rv_ = [R, v23]; a1 = senala(self, rv_, factor=1.1)
            self.wait_until_bookmark("d")
            suelta(self, rv_, a1)
            cl_ = [VGroup(*P[3:8])]
            self.play(FadeIn(P[2]), FadeIn(P[5]), FadeIn(P[8]),
                      *[TransformFromCopy(R.get_columns()[c], P[d].get_entries()) for c, d in ((0, 4), (1, 7))],
                      *[FadeIn(P[d].get_brackets()) for d in (4, 7)],
                      *[TransformFromCopy(v23.get_entries()[c], P[d]) for c, d in ((0, 3), (1, 6))], run_time=1.2)
            a2 = senala(self, cl_, factor=1.1)
        self.wait(0.8)
        suelta(self, cl_, a2)
        
        # cada columna con su componente y con su sumando, por parejas; después la suma y el resultado
        # recuadros separados: uno juntando la columna y su componente abarcaría también la otra columna
        sumandos = [VGroup(P[3], P[4]), VGroup(P[6], P[7])]
        parejas = [[R.get_columns()[c], v23.get_entries()[c], sumandos[c]] for c in range(2)]
        with self.voiceover(text=tr("""Cada columna de la matriz se multiplica <bookmark mark='p'/> por la componente correspondiente del vector, <bookmark mark='s'/> y se suman los resultados.""",
                                    """Each column of the matrix is multiplied <bookmark mark='p'/> by the corresponding component of the vector, <bookmark mark='s'/> and the results are added.""")) as tracker:
            # primera columna con la primera componente; en «por la componente correspondiente», las dos cambian a la vez a la segunda pareja
            # la columna y su componente, enmarcadas; su sumando, con la indicación habitual (Marcos, 2026-12-03)
            cajas = [marco(x) for x in parejas[0][:2]]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.4)
            a1 = senala(self, [sumandos[0]], factor=1.15)
            self.wait_until_bookmark("p")
            nuevas = [marco(x) for x in parejas[1][:2]]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
            suelta(self, [sumandos[0]], a1); a2 = senala(self, [sumandos[1]], factor=1.15)
            cajas = nuevas
            self.wait_until_bookmark("s")
            self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
            suelta(self, [sumandos[1]], a2)
            fin_ = [P[5], P[15]]; a3 = senala(self, fin_, factor=1.25)
        self.wait(1.5)
        suelta(self, fin_, a3)
        
        self.pausa_media()

class L02_V04_E02_Definicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        TA = MathTex(r"\Mat{A}", "=", r"\big[", r"\VectC{A}{1}", r"\;\;\VectC{A}{2}", r"\;\;\cdots", r"\;\;\VectC{A}{n}", r"\big]",
                     tex_template=myTemplate, font_size=50)   # tamaños de la auditoría 1 (H1)
        vb = vector_sim(["b_1", "b_2", r"\vdots", "b_n"], COLOR_ESCALAR, escala=0.85)
        TB = con_nombre(r"\Vect{b}=", vb, font_size=50)
        VGroup(TA, TB).arrange(RIGHT, buff=1.6).move_to([0, 1.95, 0])
        DEF = MathTex(r"\MV{A}{b}", "=", r"\VectCpE{A}{1}", "b_1", "+", r"\VectCpE{A}{2}", "b_2", "+", r"\cdots", "+",
                      r"\VectCpE{A}{n}", "b_n", tex_template=myTemplate, font_size=50).move_to([0, 0.15, 0])
        ALT = MathTex("=", "b_1", r"\VectCpE{A}{1}", "+", "b_2", r"\VectCpE{A}{2}", "+", r"\cdots", "+", "b_n",
                      r"\VectCpE{A}{n}", tex_template=myTemplate, font_size=50)
        bajo(list(ALT), DEF[1], -1.0)
        for k in (3, 6, 11):
            DEF[k].set_color(COLOR_ESCALAR)
        for k in (1, 4, 9):
            ALT[k].set_color(COLOR_ESCALAR)
        # la definición baja un poco: la escena acaba en la igualdad de los dos lados (la condición está en la escena siguiente)
        VGroup(DEF).shift(0.3*DOWN); VGroup(ALT).shift(0.3*DOWN)
        
        with self.voiceover(text=tr("""Tomemos una matriz <bookmark mark='b'/> y un vector.""",
                                    """Take a matrix <bookmark mark='b'/> and a vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(TA), run_time=1)
            self.wait_until_bookmark("b")
            self.play(FadeIn(TB), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su producto <bookmark mark='d'/> es la combinación lineal de las columnas de la matriz <bookmark mark='c'/> cuyos coeficientes son las componentes del vector.""",
                                    """Their product <bookmark mark='d'/> is the linear combination of the columns of the matrix <bookmark mark='c'/> whose coefficients are the components of the vector.""")) as tracker:
            # sin el igual ni los «+» y con las columnas atenuadas hasta que llegan los coeficientes: «Ab = (A|1) + ...» sola se
            # leería como una igualdad falsa (auditoría 2, H1)
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF[0]), *[TransformFromCopy(TA[o], DEF[d]) for o, d in ((3, 2), (4, 5), (5, 8), (6, 10))], run_time=1.2)
            self.play(*[DEF[k].animate.set_opacity(0.4) for k in (2, 5, 8, 10)], run_time=0.3)
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(vb.get_entries()[o], DEF[d]) for o, d in ((0, 3), (1, 6), (3, 11))],
                      *[DEF[k].animate.set_opacity(1) for k in (2, 5, 8, 10)], *[FadeIn(DEF[k]) for k in (1, 4, 7, 9)], run_time=1.2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Escribimos el vector <bookmark mark='v'/> a la derecha de la matriz, y lo escribimos <bookmark mark='h'/> en vertical para recordar que operamos <bookmark mark='r'/> con las columnas.<bookmark mark='v3'/>""",
                                    """We write the vector <bookmark mark='v'/> to the right of the matrix, and we write it <bookmark mark='h'/> vertically to remember that we operate <bookmark mark='r'/> with the columns.""")) as tracker:
            self.wait_until_bookmark("v")
            v_ = [vb, DEF[0][1]]; a1 = senala(self, v_, factor=1.15)
            self.wait_until_bookmark("h")
            suelta(self, v_, a1)
            v_ = [vb]; a1 = senala(self, v_, factor=1.25)
            self.wait_until_bookmark("r")
            suelta(self, v_, a1)
            cols_ = [TA[k] for k in (3, 4, 6)]; a2 = senala(self, cols_)
        self.wait(0.6)
        suelta(self, cols_, a2)
        
        # la razón y la forma habitual, en dos locuciones (propuesta que pasó Marcos el 2026-12-03); la forma de la izquierda
        # nace en «a la izquierda»
        with self.voiceover(text=tr("""Escribimos también cada coeficiente <bookmark mark='c'/> a la derecha de su columna, <bookmark mark='o'/> en el mismo orden que en el producto. Este orden en la escritura nos convendrá en algunas demostraciones.<bookmark mark='v2'/>""",
                                    """We also write each coefficient <bookmark mark='c'/> to the right of its column, <bookmark mark='o'/> in the same order as in the product. This order in the writing will be convenient in some proofs.""")) as tracker:
            k_ = [DEF[k] for k in (3, 6, 11)]; a1 = senala(self, k_, factor=1.3)
            self.wait_until_bookmark("c")
            c_ = [DEF[k] for k in (2, 5, 10)]; a2 = senala(self, c_, factor=1.15)
            self.wait_until_bookmark("o")
            suelta(self, k_ + c_, a1 + a2)
            ab_ = [DEF[0]]; a3 = senala(self, ab_, factor=1.25)
        self.wait(0.6)
        suelta(self, ab_, a3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Pero como el escalar puede escribirse a cualquier lado del vector, también podemos escribir los coeficientes <bookmark mark='l'/> a la izquierda, que es la forma más habitual.<bookmark mark='v2'/>""",
                                    """But since the scalar may be written on either side of the vector, we can also write the coefficients <bookmark mark='l'/> on the left, which is the more usual form.""")) as tracker:
            self.wait_until_bookmark("l")
            # las columnas y los signos bajan; los coeficientes pasan a la izquierda por arriba de su columna
            self.play(FadeIn(ALT[0]), *[TransformFromCopy(DEF[o], ALT[d]) for o, d in ((2, 2), (5, 5), (10, 10), (4, 3), (7, 6), (8, 7), (9, 8))],
                      *[TransformFromCopy(DEF[o], ALT[d], path_arc=-1.2) for o, d in ((3, 1), (6, 4), (11, 9))], run_time=1.4)
        self.wait(0.8)
        
        self.wait(0.7)
        self.pausa_media()

class L02_V04_E03_Condicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Cuándo está definido el producto", "When the product is defined"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R = matriz([T_EJ, E_EJ], [COLOR_A, COLOR_B], escala=0.9); v23 = vector_col([2, 3], COLOR_ESCALAR, escala=0.9)
        res = vector_col([2*a + 3*b_ for a, b_ in zip(T_EJ, E_EJ)], escala=0.9)   # (7, 5, 12)
        FP = [R, v23, tx("="), res]
        fila(FP, pegados=(0,)).move_to([0, 1.55, 0])
        ORD = VGroup(*[MathTex(f, tex_template=myTemplate, font_size=50) for f in
                       (r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[n]", r"\MV{A}{b}\in\R[m]")]).arrange(RIGHT, buff=1.4).move_to([0, -0.35, 0])
        CM = matriz([T_EJ, E_EJ], escala=0.9)
        cv = vector_col([1, 2, 3], COLOR_ESCALAR, escala=0.9)
        CX = VGroup(CM, cv).arrange(RIGHT, buff=0.08).move_to([-1.2, -2.35, 0])
        no_def = Tex(tr("no está definido", "not defined"), font_size=44).set_color(RED).next_to(CX, RIGHT, buff=0.7)
        
        with self.voiceover(text=tr("""Para que el producto esté definido, <bookmark mark='k'/> la matriz debe tener tantas columnas <bookmark mark='q'/> como componentes tiene el vector: <bookmark mark='u'/> un coeficiente por cada columna.""",
                                    """For the product to be defined, <bookmark mark='k'/> the matrix must have as many columns <bookmark mark='q'/> as the vector has components: <bookmark mark='u'/> one coefficient for each column.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(*FP)), run_time=1)
            self.wait_until_bookmark("k")
            cl_ = list(R.get_columns()); a1 = senala(self, cl_, factor=1.15)
            self.play(FadeIn(ORD[0]), run_time=0.4)
            resalta(self, [ORD[0][0][5]], factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, cl_, a1)
            en_ = list(v23.get_entries()); a2 = senala(self, en_, factor=1.3)
            self.play(FadeIn(ORD[1]), run_time=0.4)
            resalta(self, [ORD[1][0][3]], factor=1.4)
            self.wait_until_bookmark("u")
            suelta(self, en_, a2)
            cajas = []
            for j in range(2):   # cada columna con su coeficiente, una pareja tras otra (enmarcadas, como en la escena 1)
                nuevas = [marco(R.get_columns()[j]), marco(v23.get_entries()[j])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.wait(0.3)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""El resultado es un vector con tantas componentes como filas tiene la matriz.""",
                                    """The result is a vector with as many components as the matrix has rows.""")) as tracker:
            r_ = [res]; a1 = senala(self, r_, factor=1.15)
            self.wait(0.6)
            fl_ = list(R.get_rows()); a2 = senala(self, fl_, factor=1.15)
            self.play(FadeIn(ORD[2]), run_time=0.4)
            resalta(self, [ORD[0][0][3], ORD[2][0][4]], factor=1.4)
        self.wait(0.8)
        suelta(self, r_ + fl_, a1 + a2)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con dos columnas <bookmark mark='t'/> y tres coeficientes, en cambio, <bookmark mark='u'/> un coeficiente se queda sin columna, <bookmark mark='x'/> así que el producto no está definido.""",
                                    """With two columns <bookmark mark='t'/> and three coefficients, on the other hand, <bookmark mark='u'/> one coefficient is left without a column, <bookmark mark='x'/> so the product is not defined.""")) as tracker:
            self.play(FadeIn(CM), run_time=0.4)
            cm_ = list(CM.get_columns()); a1 = senala(self, cm_, factor=1.15)
            self.wait_until_bookmark("t")
            suelta(self, cm_, a1)
            self.play(FadeIn(cv), run_time=0.5)
            self.wait_until_bookmark("u")
            sobra_ = [cv.get_entries()[2]]; a2 = senala(self, sobra_, factor=1.4)   # el tercer coeficiente, sin columna
            self.wait_until_bookmark("x")
            suelta(self, sobra_, a2)
            self.play(Create(Cross(CX, stroke_color=RED, stroke_width=6)), FadeIn(no_def), run_time=0.6)
        self.wait(1.5)
        
        self.pausa_media()

class L02_V04_E04_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un ejemplo", "An example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS); b = vector_col(B_EJ, COLOR_ESCALAR)
        nA, nb = con_nombre(r"\Mat{A}=", A), con_nombre(r"\Vect{b}=", b)
        VGroup(nA, nb).arrange(RIGHT, buff=1.4).move_to([0, 1.55, 0])
        c = [vector_col(col) for col in A_COLS]
        k = [coef(x) for x in B_EJ]
        L1 = [tx(r"\MV{A}{b}"), tx("="), c[0], k[0], tx("+"), c[1], k[1], tx("+"), c[2], k[2]]
        fila(L1, pegados=(2, 5, 8)).move_to([-0.4, -0.55, 0])
        p = [vector_col([x*kk for x in col]) for col, kk in zip(A_COLS, B_EJ)]
        res = vector_col([sum(col[i]*kk for col, kk in zip(A_COLS, B_EJ)) for i in range(3)])
        L2 = [tx("="), p[0], tx("+"), p[1], tx("+"), p[2], tx("="), res]
        fila(L2); bajo(L2, L1[1], -2.55)
        
        with self.voiceover(text=tr("""Tomemos ahora esta matriz y este vector.""",
                                    """Now take this matrix and this vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nb), run_time=1)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $\MV{A}{b}$.", r"Compute $\MV{A}{b}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule el producto de la matriz por el vector.",
                                                 "Pause the video and compute the product of the matrix and the vector."),
                               al_invitar=lambda: self.play(FadeIn(L1[0]), run_time=0.5))
        
        with self.voiceover(text=tr("""El producto es la combinación lineal <bookmark mark='c'/> de las tres columnas de la matriz, <bookmark mark='k'/> con las componentes del vector como coeficientes.""",
                                    """The product is the linear combination <bookmark mark='c'/> of the three columns of the matrix, <bookmark mark='k'/> with the components of the vector as coefficients.""")) as tracker:
            # como en la definición: columnas atenuadas, sin el igual ni los «+», hasta que llegan los coeficientes (auditoría 2, H1)
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(cc.get_brackets()) for cc in c],
                      *[TransformFromCopy(A.get_columns()[j][i], c[j].get_entries()[i]) for j in range(3) for i in range(3)],
                      run_time=1.2)
            self.play(*[cc.animate.set_opacity(0.4) for cc in c], run_time=0.3)
            self.wait_until_bookmark("k")
            self.play(*[TransformFromCopy(b.get_entries()[j], k[j]) for j in range(3)], *[cc.animate.set_opacity(1) for cc in c],
                      FadeIn(L1[1]), FadeIn(L1[4]), FadeIn(L1[7]), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicamos <bookmark mark='m'/> cada columna por su coeficiente <bookmark mark='s'/> y sumamos componente a componente.""",
                                    """We multiply <bookmark mark='m'/> each column by its coefficient <bookmark mark='s'/> and add component by component.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(L2[0]), FadeIn(L2[2]), FadeIn(L2[4]),
                      *sum([nace_vector([[c[j].get_entries()[i], k[j]] for i in range(3)], p[j]) for j in range(3)], []), run_time=1.2)
            self.wait_until_bookmark("s")
            self.play(FadeIn(L2[6]), *nace_vector([[p[j].get_entries()[i] for j in range(3)] for i in range(3)], res), run_time=1.0)
        self.wait(1.5)
        
        self.pausa_media()

class L02_V04_E05_Casos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos casos sencillos", "Two simple cases"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        I3 = matriz(IDENT); v = vector_col(V_ID, COLOR_ESCALAR)
        e_ = [vector_col(col) for col in IDENT]
        kv = [coef(x) for x in V_ID]
        L1 = [I3, v, tx("="), e_[0], kv[0], tx("+"), e_[1], kv[1], tx("+"), e_[2], kv[2]]
        fila(L1, pegados=(0, 3, 6, 9)).move_to([0, 1.45, 0])
        pv = [vector_col([x*kk for x in col]) for col, kk in zip(IDENT, V_ID)]
        rv = vector_col(V_ID)
        L2 = [tx("="), pv[0], tx("+"), pv[1], tx("+"), pv[2], tx("="), rv]
        fila(L2); bajo(L2, L1[2], -0.5)
        VGroup(*L1, *L2).set_x(0)   # el caso entero centrado (auditoría H2)
        G1 = tx(r"\MV{I}{a}=\Vect{a}", font_size=56).move_to([0, -2.45, 0])
        
        # transición a los dos casos (Marcos, 2026-12-03)
        with self.voiceover(text=tr("""Veamos ahora dos casos sencillos: <bookmark mark='i'/> la matriz identidad por un vector, y una matriz por una columna de la identidad.<bookmark mark='v2'/>""",
                                    """Let us now look at two simple cases: <bookmark mark='i'/> the identity matrix times a vector, and a matrix times a column of the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3), run_time=0.8)   # la escena no empieza vacía
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos la matriz identidad de orden tres <bookmark mark='v'/> por este vector. <bookmark mark='d'/> Como siempre, es una combinación lineal de las columnas de la matriz.""",
                                    """Let us multiply the identity matrix of order three <bookmark mark='v'/> by this vector. <bookmark mark='d'/> As always, it is a linear combination of the columns of the matrix.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(v), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(L1[2]), FadeIn(L1[5]), FadeIn(L1[8]), *[FadeIn(x.get_brackets()) for x in e_],
                      *[TransformFromCopy(I3.get_columns()[j][i], e_[j].get_entries()[i]) for j in range(3) for i in range(3)],
                      *[TransformFromCopy(v.get_entries()[j], kv[j]) for j in range(3)], run_time=1.2)
        self.wait(0.8)
        
        # lo que se ve en las dos líneas, paso a paso (propuesta que pasó Marcos el 2026-12-03; antes «coloca un coeficiente en
        # su posición, y obtenemos el mismo vector», que se entendía mal)
        unos_ = [e_[j].get_entries()[j] for j in range(3)]
        ceros_ = [pv[j].get_entries()[i] for j in range(3) for i in range(3) if i != j]
        with self.voiceover(text=tr("""Cada columna de la identidad tiene <bookmark mark='u'/> un solo uno. Al multiplicarla por su coeficiente, el coeficiente <bookmark mark='q'/> queda en la posición de ese uno, <bookmark mark='z'/> y las demás componentes son cero.""",
                                    """Each column of the identity has <bookmark mark='u'/> a single one. When we multiply it by its coefficient, the coefficient <bookmark mark='q'/> ends up in the position of that one, <bookmark mark='z'/> and the other components are zero.""")) as tracker:
            self.wait_until_bookmark("u")
            a1 = senala(self, unos_, factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, unos_, a1)
            self.play(FadeIn(L2[0]), FadeIn(L2[2]), FadeIn(L2[4]),
                      *sum([nace_vector([[e_[j].get_entries()[i], kv[j]] for i in range(3)], pv[j]) for j in range(3)], []), run_time=1.2)
            self.wait_until_bookmark("z")
            a2 = senala(self, ceros_, factor=1.3)
        self.wait(0.6)
        suelta(self, ceros_, a2)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Al sumar los tres vectores, <bookmark mark='o'/> obtenemos el vector de partida.<bookmark mark='v3'/>""",
                                    """Adding the three vectors, <bookmark mark='o'/> we get the vector we started with.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(L2[6]), *nace_vector([[pv[j].get_entries()[i] for j in range(3)] for i in range(3)], rv), run_time=1.0)
            vv_ = [v, rv]; a3 = senala(self, vv_, factor=1.15)
        self.wait(0.8)
        suelta(self, vv_, a3)
        
        # reducida a la conclusión (Marcos, 2026-12-03): un trozo de la toma anterior
        with self.voiceover(text=tr("""La matriz identidad por un vector da ese mismo vector.""",
                                    """The identity matrix times a vector gives that same vector.""")) as tracker:
            self.play(FadeIn(G1), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Dicho de otro modo, <bookmark mark='c'/> todo vector es combinación lineal de las columnas de la matriz identidad, <bookmark mark='k'/> y los coeficientes son sus componentes.""",
                                    """In other words, <bookmark mark='c'/> every vector is a linear combination of the columns of the identity matrix, <bookmark mark='k'/> and the coefficients are its components.""")) as tracker:
            self.wait_until_bookmark("c")
            a1 = senala(self, e_, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, e_, a1)
            resalta(self, kv, factor=1.3)
        self.wait(0.8)
        apaga(self, kv, color=COLOR_ESCALAR, factor=1.3)
        self.wait(0.6)
        
        # segundo caso: una matriz de columnas fáciles de distinguir (unos, pares, múltiplos de tres; Marcos, 2026-12-02)
        # por la segunda columna de la identidad
        A_SEL = [[1, 1, 1], [2, 4, 6], [3, 6, 9]]
        A2 = matriz(A_SEL); u = vector_col([0, 1, 0], COLOR_ESCALAR)
        c = [vector_col(col) for col in A_SEL]
        ku = [coef(x) for x in (0, 1, 0)]
        M1 = [A2, u, tx("="), c[0], ku[0], tx("+"), c[1], ku[1], tx("+"), c[2], ku[2]]
        M2 = [tx("="), vector_col(A_SEL[1])]
        # el resultado en la misma línea (Marcos, 2026-12-03): aquí no hay paso intermedio que pida una segunda línea
        fila(M1 + M2, pegados=(0, 3, 6, 9)).move_to([0, 1.2, 0])
        nombre_u = tx(r"\VectC{I}{2}", font_size=46).next_to(u, UP, buff=0.25)   # encima: debajo, con «= (2,4,6)» al lado, se leía I|2 = (2,4,6) (auditoría 2, H1)
        G2 = tx(r"\Mat{A}\VectCpE{I}{j}=\VectC{A}{j}", font_size=56).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Pasemos al segundo caso: multipliquemos esta matriz <bookmark mark='u'/> por la segunda columna de la identidad.""",
                                    """Let us move on to the second case: let us multiply this matrix <bookmark mark='u'/> by the second column of the identity.""")) as tracker:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.5)
            self.play(FadeIn(A2), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(u), FadeIn(nombre_u), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su producto es esta combinación lineal de las columnas de la matriz.""",
                                    """Their product is this linear combination of the columns of the matrix.""")) as tracker:
            self.play(FadeIn(M1[2]), FadeIn(M1[5]), FadeIn(M1[8]), *[FadeIn(x.get_brackets()) for x in c],
                      *[TransformFromCopy(A2.get_columns()[j][i], c[j].get_entries()[i]) for j in range(3) for i in range(3)],
                      *[TransformFromCopy(u.get_entries()[j], ku[j]) for j in range(3)], run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las columnas multiplicadas por cero dan el vector nulo, <bookmark mark='s'/> así que solo queda la que se multiplica por uno: <bookmark mark='e'/> el producto selecciona esa columna de la matriz.""",
                                    """The columns multiplied by zero give the zero vector, <bookmark mark='s'/> so only the one multiplied by one remains: <bookmark mark='e'/> the product selects that column of the matrix.""")) as tracker:
            self.play(*[x.animate.set_opacity(0.55) for x in (c[0], ku[0], c[2], ku[2])], run_time=0.6)
            self.wait_until_bookmark("s")
            queda_ = [VGroup(c[1], ku[1])]; a1 = senala(self, queda_, factor=1.15)
            self.wait_until_bookmark("e")
            suelta(self, queda_, a1)
            self.play(FadeIn(M2[0]), *nace_vector([[c[1].get_entries()[i]] for i in range(3)], M2[1]), run_time=1.0)
            col_ = [A2.get_columns()[1]]; a2 = senala(self, col_, factor=1.15)
        self.wait(1.0)
        suelta(self, col_, a2)
        
        # Cierre paralelo al de L02-V01 (Marcos, 2026-12-02): allí el producto punto por una columna de la identidad selecciona una
        # componente; aquí el producto de la matriz por ella selecciona una columna, que es aplicar el selector por la derecha.
        # Lo general repite visualmente el ejemplo (Marcos, 2026-12-03): el ejemplo sube, pequeño, y debajo la matriz escrita por
        # columnas, con la columna j en medio, por la columna j de la identidad, con su uno en medio; la combinación lineal nace de
        # ellas y solo queda el sumando de la columna j.
        numerico = VGroup(*[m for m in self.mobjects if m not in sello and m is not cabecera and isinstance(m, VMobject)])
        destino = numerico.copy().scale(0.75)
        destino.move_to([0, 3.05 - destino.height/2 - 0.55, 0])   # bajo la cabecera, sin pisarla
        GM = MathTex(r"\big[", r"\VectC{A}{1}", r"\;\cdots", r"\;\VectC{A}{j}", r"\;\cdots", r"\;\VectC{A}{n}", r"\big]",
                     tex_template=myTemplate, font_size=44)
        GU = vector_sim(["0", r"\vdots", "1", r"\vdots", "0"], COLOR_ESCALAR, escala=0.62)
        jl = MathTex("j", font_size=30).set_color(COLOR_ESCALAR)
        SUM = MathTex("=", r"\VectCpE{A}{1}", "0", "+", r"\cdots", "+", r"\VectCpE{A}{j}", "1", "+", r"\cdots", "+",
                      r"\VectCpE{A}{n}", "0", tex_template=myTemplate, font_size=44)
        for k in (2, 7, 12):
            SUM[k].set_color(COLOR_ESCALAR)
        L = [GM, GU, jl, SUM]
        fila(L, pegados=(0, 1))
        jl.set_y(GU.get_entries()[2].get_y())
        g_ = VGroup(*L); g_.scale_to_fit_width(min(g_.width, 12.2)).set_x(0).set_y(-0.9)
        FIN = [tx("=", font_size=44), tx(r"\VectC{A}{j}", font_size=44)]
        fila(FIN); bajo(FIN, SUM[0], -2.15)
        cond_A = MathTex(r"\Mat{A}\in\R[m\times n]", tex_template=myTemplate, font_size=40).move_to([-4.6, -3.15, 0])
        cond_I = Tex(tr(r"$\Mat{I}$ de orden $n$", r"$\Mat{I}$ of order $n$"), tex_template=myTemplate, font_size=40).move_to([4.6, -3.15, 0])
        G2.move_to([0, -3.15, 0])
        
        with self.voiceover(text=tr("""El mismo razonamiento vale para <bookmark mark='c'/> una matriz con cualquier número de columnas <bookmark mark='n'/> y cualquier columna de una matriz identidad con ese mismo número de columnas.<bookmark mark='v3'/>""",
                                    """The same reasoning works for <bookmark mark='c'/> a matrix with any number of columns <bookmark mark='n'/> and any column of an identity matrix with that same number of columns.""")) as tracker:
            self.play(Transform(numerico, destino), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(GM), FadeIn(cond_A), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(GU), FadeIn(jl), FadeIn(cond_I), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su producto es, como antes, una combinación lineal de las columnas de la matriz, <bookmark mark='k'/> y solo la columna correspondiente se multiplica por uno.""",
                                    """Their product is, as before, a linear combination of the columns of the matrix, <bookmark mark='k'/> and only the corresponding column is multiplied by one.""")) as tracker:
            eg = GU.get_entries()
            self.play(*[TransformFromCopy(GM[o], SUM[d]) for o, d in ((1, 1), (2, 4), (3, 6), (4, 9), (5, 11))],
                      *[TransformFromCopy(eg[o], SUM[d]) for o, d in ((0, 2), (2, 7), (4, 12))],
                      *[FadeIn(SUM[k]) for k in (0, 3, 5, 8, 10)], run_time=1.2)
            self.wait_until_bookmark("k")
            self.play(*[SUM[k].animate.set_opacity(0.55) for k in (1, 2, 4, 9, 11, 12)], run_time=0.4)
            sj_ = [VGroup(SUM[6], SUM[7])]; a1 = senala(self, sj_, factor=1.15)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que el producto por ella selecciona la columna correspondiente de la matriz.""",
                                    """So the product by it selects the corresponding column of the matrix.""")) as tracker:
            suelta(self, sj_, a1)
            self.play(FadeIn(FIN[0]), TransformFromCopy(SUM[6], FIN[1]), run_time=0.8)
            cj_ = [GM[3]]; a2 = senala(self, cj_, factor=1.2)
        self.wait(1.0)
        suelta(self, cj_, a2)
        
        with self.voiceover(text=tr("""Por tanto, seleccionar una columna de una matriz, <bookmark mark='s'/> con el selector a la derecha, <bookmark mark='m'/> es lo mismo que multiplicar la matriz, por la derecha, por la columna correspondiente de la identidad.<bookmark mark='v5'/>""",
                                    """So selecting a column of a matrix, <bookmark mark='s'/> with the selector on the right, <bookmark mark='m'/> is the same as multiplying the matrix, on the right, by the corresponding column of the identity.""")) as tracker:
            self.play(FadeIn(G2), run_time=0.6)
            self.wait_until_bookmark("s")
            resalta(self, list(G2[0][8:10]), factor=1.3)
            self.wait_until_bookmark("m")
            apaga(self, list(G2[0][8:10]), factor=1.3)
            resalta(self, list(G2[0][1:6]), factor=1.2)
        self.wait(1.5)
        
        self.pausa_media()

class L02_V04_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DEF = MathTex(r"\MV{A}{b}", "=", r"\VectCpE{A}{1}", "b_1", "+", r"\VectCpE{A}{2}", "b_2", "+", r"\cdots", "+",
                      r"\VectCpE{A}{n}", "b_n", tex_template=myTemplate, font_size=54).move_to([0, 1.75, 0])
        for k in (3, 6, 11):
            DEF[k].set_color(COLOR_ESCALAR)
        rot = Tex(tr("combinación lineal de las columnas", "linear combination of the columns"), font_size=40)
        rot.next_to(DEF, DOWN, buff=0.4)   # blanco: el amarillo es el de los coeficientes (auditoría 2, H8)
        ORD = VGroup(*[MathTex(f, tex_template=myTemplate, font_size=48) for f in
                       (r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[n]", r"\MV{A}{b}\in\R[m]")]).arrange(RIGHT, buff=1.2).move_to([0, -0.35, 0])
        G1, G2 = tx(r"\MV{I}{a}=\Vect{a}", font_size=54), tx(r"\Mat{A}\VectCpE{I}{j}=\VectC{A}{j}", font_size=54)
        VGroup(G1, G2).arrange(RIGHT, buff=2.4).move_to([0, -2.25, 0])
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector <bookmark mark='d'/> es la combinación lineal de las columnas de la matriz cuyos coeficientes son las componentes del vector.""",
                                    """Let us sum up. The product of a matrix and a vector <bookmark mark='d'/> is the linear combination of the columns of the matrix whose coefficients are the components of the vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(DEF[0]), run_time=1)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*DEF[1:])), FadeIn(rot), run_time=0.8)
        self.wait(1.0)
        
        # la condición de órdenes también en el resumen: V05, V06 y la lección 3 la dan por sabida (auditoría 2, H8)
        with self.voiceover(text=tr("""Para que el producto esté definido, la matriz debe tener tantas columnas como componentes tiene el vector.<bookmark mark='v3'/>""",
                                    """For the product to be defined, the matrix must have as many columns as the vector has components.""")) as tracker:
            self.play(FadeIn(ORD), run_time=0.8)
            resalta(self, [ORD[0][0][5], ORD[1][0][3]], factor=1.4)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La matriz identidad por un vector da ese mismo vector, <bookmark mark='j'/> y una matriz por una columna de la identidad selecciona la columna correspondiente de la matriz.<bookmark mark='v3'/>""",
                                    """The identity matrix times a vector gives that same vector, <bookmark mark='j'/> and a matrix times a column of the identity selects the corresponding column of the matrix.""")) as tracker:
            self.play(FadeIn(G1), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(G2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos otra manera de calcular las componentes de este producto: con el producto punto.""",
                                    """In the next video we will see another way of computing the components of this product: with the dot product.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
