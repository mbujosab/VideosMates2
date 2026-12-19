from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Matriz por vector", "Matrix times vector")

PARCIAL = [3, 4, 5]     # notas del parcial de los tres alumnos (2026-12-09: las notas del curso sustituyen a la cena;
                        # notas cambiadas ese día para que las medias de L02-V09 salgan distintas y enteras)
FINAL = [8, 9, 10]      # notas del final
PESOS = [0.4, 0.6]      # nota del curso (6, 7, 8)
PESOS2 = [0.2, 0.8]     # otros pesos: (7, 8, 9)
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


def decimal(v):
    """Un entero sin decimales (8, no 8,0); si no, una cifra decimal, en español con coma (0,4), en inglés con punto."""
    if abs(v - round(v)) < 0.05:
        return str(int(round(v)))
    t = f"{v:.1f}"
    return t.replace(".", "{,}") if LANG == "es" else t


def nota(pesos):
    """La nota del curso de cada alumno con estos pesos (enteros con los pesos del vídeo)."""
    return [int(round(pesos[0]*a + pesos[1]*b_)) for a, b_ in zip(PARCIAL, FINAL)]


def vector_dec(valores, color=WHITE, escala=0.8):
    """Un vector de números con decimales (los pesos) en vertical, entre paréntesis, como vector_col."""
    v = Matrix([[decimal(x)] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")",
               element_to_mobject=lambda t: MathTex(t, tex_template=myTemplate))
    v.get_entries().set_color(color)
    return v.scale(escala)


# Colores de las letras en las fórmulas generales, como en L02-V06 a V10 (Marcos, 2026-12-14): la matriz en naranja y el
# vector, con sus componentes, en azul (antes blanco y amarillo, que se distinguían poco). Los números de los ejemplos no
# cambian: los coeficientes siguen en amarillo.
COLOR_MAT, COLOR_VEC = COLOR_B, COLOR_A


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


def alumnos(entradas, x_der, alto=0.45):
    """Omega y sus dos amigos (Δ y Θ, Comunes.org) como rótulos de las filas: cada uno alineado a la derecha en x_der,
    a la altura de su componente. No dependen del idioma (2026-12-09, elegidos por Marcos)."""
    g = VGroup(omega(alto=alto), delta(alto=alto), theta(alto=alto))
    for c, e in zip(g, entradas):
        c.move_to([x_der - c[0].width/2, e.get_y(), 0])
    return g


def saluda(escena, criaturas, run_time=0.6):
    """Las criaturas crecen un instante y vuelven (sin cambiar de color: el amarillo es de la indicación habitual)."""
    escena.play(*[c.animate(rate_func=there_and_back).scale(1.3) for c in criaturas], run_time=run_time)


def nace_vector(origenes, destino, run_time=1.0):
    """Las componentes de destino nacen de copias de las de los origenes (una lista de mobjects por componente) y
    sus paréntesis aparecen."""
    return [FadeIn(destino.get_brackets())] + [TransformFromCopy(VGroup(*o), d)
                                               for o, d in zip(origenes, destino.get_entries())]

class L02_V05_MatrizPorVector(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        vp, vf = vector_col(PARCIAL, COLOR_A, escala=1.0), vector_col(FINAL, COLOR_B, escala=1.0)   # filas separadas: caben los personajes
        VGroup(vp, vf).arrange(RIGHT, buff=1.9).move_to([0.9, 1.2, 0])
        rot_p = Tex(tr("parcial", "midterm"), font_size=36).set_color(COLOR_A).next_to(vp, UP, buff=0.25)
        rot_f = Tex(tr("final", "final"), font_size=36).set_color(COLOR_B).next_to(vf, UP, buff=0.25)
        rot_f.align_to(rot_p, DOWN)
        ley = alumnos(vp.get_entries(), vp.get_left()[0] - 0.35, alto=0.55)   # Omega, Δ y Θ como rótulos de fila
        pesos = [VGroup(Tex(tr("peso", "weight"), font_size=34), tx(decimal(x), COLOR_ESCALAR, 40)).arrange(RIGHT, buff=0.15)
                 for x in PESOS]
        for pe, v in zip(pesos, (vp, vf)):
            pe.next_to(v, DOWN, buff=0.25)
        # la fila de abajo: [p f](0,4; 0,6) = p 0,4 + f 0,6 = (6, 7, 8), coeficientes a la derecha de su columna
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B])
        w = vector_dec(PESOS, COLOR_ESCALAR)
        P = [N, w, tx("="), vector_col(PARCIAL, COLOR_A), tx(decimal(PESOS[0]), COLOR_ESCALAR), tx("+"),
             vector_col(FINAL, COLOR_B), tx(decimal(PESOS[1]), COLOR_ESCALAR), tx("="), vector_col(nota(PESOS))]   # (6, 7, 8)
        fila(P, pegados=(0, 3, 6))
        VGroup(*P).scale(1.02).move_to([-0.8, -1.8, 0])   # fila grande (auditoría 5, H4); sitio a la derecha para el rótulo
        llave = Brace(VGroup(*P[3:8]), DOWN, color=COLOR_ESCALAR)
        rot_cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR).next_to(llave, DOWN, buff=0.12)
        rot_nota = VGroup(Tex(tr("nota del", "course"), font_size=34), Tex(tr("curso", "mark"), font_size=34)).arrange(DOWN, buff=0.12).next_to(P[9], RIGHT, buff=0.45)   # en dos líneas y a la derecha (Marcos, 2026-12-10): así cabe con la fila grande
        # los mismos pesos, cambiados (0,2 y 0,8; nota (7, 8, 9)): copias creadas ya en su sitio, destinos de Transform
        w2 = vector_dec(PESOS2, COLOR_ESCALAR).move_to(w)
        k2 = [tx(decimal(x), COLOR_ESCALAR).move_to(P[k]) for x, k in zip(PESOS2, (4, 7))]
        res2 = vector_col(nota(PESOS2)).move_to(P[9])
        # cien alumnos: la matriz crece hacia abajo; debajo, las dos letras
        NG = Matrix([[str(a), str(b_)] for a, b_ in zip(PARCIAL, FINAL)] + [[r"\vdots", r"\vdots"], ["5", "5"]],
                    v_buff=0.62, h_buff=0.95, left_bracket="[", right_bracket="]").scale(0.8)
        for col, c in zip(NG.get_columns(), (COLOR_A, COLOR_B)):
            col.set_color(c)
        wG = vector_dec(PESOS2, COLOR_ESCALAR)
        VGroup(NG, wG).arrange(RIGHT, buff=0.12).move_to([0.6, 0.75, 0])
        llave_g = Brace(NG, LEFT)
        rot_g = Tex(tr("100 alumnos", "100 students"), font_size=36).next_to(llave_g, LEFT, buff=0.15)
        LET = MathTex(tr(r"\Mat{N}", r"\Mat{M}"), tr(r"\Vect{p}", r"\Vect{w}"), tex_template=myTemplate, font_size=80)
        LET.arrange(RIGHT, buff=0.08).move_to([0.6, -2.05, 0])
        LET[1].set_color(COLOR_ESCALAR)   # M blanca (sus columnas ya tienen color) y w amarilla, como el vector de pesos (Marcos, 2026-12-14)
        
        with self.voiceover(text=tr("""En este vídeo veremos una forma compacta de escribir una combinación lineal: el producto de una matriz por un vector.""",
                                    """In this video we will see a compact way of writing a linear combination: the product of a matrix by a vector.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Omega y sus dos amigos han hecho dos exámenes: <bookmark mark='p'/> un parcial <bookmark mark='f'/> y un final. <bookmark mark='v'/> Las notas de cada examen forman un vector, <bookmark mark='a'/> con una componente por alumno.""",
                                    """Omega and two friends have taken two exams: <bookmark mark='p'/> a midterm <bookmark mark='f'/> and a final. <bookmark mark='v'/> The marks of each exam form a vector, <bookmark mark='a'/> with one component per student.""")) as tracker:
            self.play(LaggedStart(*[FadeIn(c, shift=0.3*UP) for c in ley], lag_ratio=0.3), run_time=1.0)
            parpadea(self, ley[0])
            self.wait_until_bookmark("p")
            self.play(FadeIn(vp), FadeIn(rot_p), run_time=0.8)
            self.wait_until_bookmark("f")
            self.play(FadeIn(vf), FadeIn(rot_f), run_time=0.8)
            self.wait_until_bookmark("v")
            v_ = [vp, vf]; a1 = senala(self, v_, factor=1.08)
            self.wait_until_bookmark("a")
            suelta(self, v_, a1)
            saluda(self, ley)
        self.wait(1.0)
        
        # «combinación lineal» y «coeficientes» se construyen aquí: quien llegue suelto no las conoce (auditoría 2, H3)
        with self.voiceover(text=tr("""En la nota del curso, cada examen tiene <bookmark mark='w'/> un peso. <bookmark mark='m'/> Multiplicamos cada vector por su peso <bookmark mark='s'/> y sumamos los resultados: <bookmark mark='l'/> es una combinación lineal de los dos vectores, <bookmark mark='k'/> y los pesos son sus coeficientes.<bookmark mark='v5'/>""",
                                    """For the course mark, each exam carries <bookmark mark='w'/> a weight. <bookmark mark='m'/> We multiply each vector by its weight <bookmark mark='s'/> and add the results: <bookmark mark='l'/> this is a linear combination of the two vectors, <bookmark mark='k'/> and the weights are its coefficients.""")) as tracker:
            self.wait_until_bookmark("w")
            self.play(*[FadeIn(pe) for pe in pesos], run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(TransformFromCopy(vp, P[3]), TransformFromCopy(pesos[0][1], P[4]),
                      TransformFromCopy(vf, P[6]), TransformFromCopy(pesos[1][1], P[7]), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(P[5]), FadeIn(P[8]), FadeIn(rot_nota),
                      *nace_vector([[P[3].get_entries()[i], P[6].get_entries()[i], P[4], P[7]] for i in range(3)], P[9]), run_time=1.0)
            self.wait_until_bookmark("l")
            self.play(GrowFromCenter(llave), FadeIn(rot_cl), run_time=0.6)
            self.wait_until_bookmark("k")
            resalta(self, [P[4], P[7]], factor=1.3)
        self.wait(0.8)
        apaga(self, [P[4], P[7]], color=COLOR_ESCALAR, factor=1.3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Guardemos las notas <bookmark mark='m'/> como columnas de una matriz <bookmark mark='v'/> y los pesos en un vector.<bookmark mark='v3'/>""",
                                    """Let us store the marks <bookmark mark='m'/> as the columns of a matrix <bookmark mark='v'/> and the weights in a vector.""")) as tracker:
            self.play(FadeOut(llave), FadeOut(rot_cl), run_time=0.4)
            self.wait_until_bookmark("m")
            self.play(FadeIn(N.get_brackets()), *[TransformFromCopy(v.get_entries()[k], N.get_columns()[c][k])
                                                  for c, v in ((0, vp), (1, vf)) for k in range(3)], run_time=1.2)
            self.wait_until_bookmark("v")
            self.play(FadeIn(w.get_brackets()), TransformFromCopy(pesos[0][1], w.get_entries()[0]),
                      TransformFromCopy(pesos[1][1], w.get_entries()[1]), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de la matriz por el vector <bookmark mark='d'/> es, por definición, esa misma combinación lineal.""",
                                    """The product of the matrix by the vector <bookmark mark='d'/> is, by definition, that same linear combination.""")) as tracker:
            rv_ = [N, w]; a1 = senala(self, rv_, factor=1.1)
            self.wait_until_bookmark("d")
            suelta(self, rv_, a1)
            cl_ = [VGroup(*P[3:8])]
            self.play(FadeIn(P[2]), run_time=0.5)   # la combinación ya está escrita: solo falta el igual
            a2 = senala(self, cl_, factor=1.0)   # solo color: crecida, tocaba el igual (auditoría 4, H6)
        self.wait(0.8)
        suelta(self, cl_, a2)
        
        # cada columna con su componente y con su sumando, por parejas; después la suma y el resultado
        # recuadros separados: uno juntando la columna y su componente abarcaría también la otra columna
        sumandos = [VGroup(P[3], P[4]), VGroup(P[6], P[7])]
        parejas = [[N.get_columns()[c], w.get_entries()[c]] for c in range(2)]
        with self.voiceover(text=tr("""Cada columna de la matriz se multiplica <bookmark mark='p'/> por la componente correspondiente del vector, <bookmark mark='s'/> y se suman los resultados.""",
                                    """Each column of the matrix is multiplied <bookmark mark='p'/> by the corresponding component of the vector, <bookmark mark='s'/> and the results are added.""")) as tracker:
            # la columna y su componente, enmarcadas; su sumando, con la indicación habitual (Marcos, 2026-12-03)
            cajas = [marco(x) for x in parejas[0]]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.4)
            a1 = senala(self, [sumandos[0]], factor=1.08)
            self.wait_until_bookmark("p")
            nuevas = [marco(x) for x in parejas[1]]
            a2 = [sumandos[1].copy()]   # recuadros y sumando cambian a la vez (auditoría 5, H5)
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], Transform(sumandos[0], a1[0]),
                      sumandos[1].animate.set_color(COLOR_ESCALAR).scale(1.08), run_time=0.4)
            cajas = nuevas
            self.wait_until_bookmark("s")
            self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
            suelta(self, [sumandos[1]], a2)
            fin_ = [P[5], P[9]]; a3 = senala(self, fin_, factor=1.25)
        self.wait(1.5)
        suelta(self, fin_, a3)
        # el resultado, nacido de copias (nace_vector), queda con sus glifos en la escena dos veces y sale en negrita al
        # atenuarlo y volverlo a encender: se cambia por uno limpio en el mismo sitio, sin que se note
        limpio = vector_col(nota(PESOS)).move_to(P[9])
        self.remove(*P[9].get_family()); P[9] = limpio; self.add(limpio)
        self.wait(0.4)
        
        # primera idea (redacción de Marcos, 2026-12-09: «datos» decía poco y «solo cambia el vector» no decía cuál): las notas de
        # los exámenes en la matriz y el criterio de ponderación en el vector; con otra ponderación la matriz es la misma, cambia
        # el vector de pesos (lo de la derecha del igual, al 30 %: sin igualdad falsa) y después las notas del curso
        with self.voiceover(text=tr("""Así, <bookmark mark='d'/> las notas de los exámenes quedan en la matriz <bookmark mark='c'/> y el criterio de ponderación en el vector. Con otra ponderación, <bookmark mark='q'/> la matriz es la misma: <bookmark mark='x'/> cambiamos el vector de pesos <bookmark mark='s'/> y obtenemos otras notas del curso.<bookmark mark='v3'/>""",
                                    """So <bookmark mark='d'/> the exam marks stay in the matrix, <bookmark mark='c'/> and the weights in the vector. With a different weighting, <bookmark mark='q'/> the matrix is the same: <bookmark mark='x'/> we change the vector of weights <bookmark mark='s'/> and get different course marks.<bookmark mark='v3'/>""")) as tracker:
            self.play(*[FadeOut(pe) for pe in pesos], run_time=0.4)   # los pesos de arriba ya están en el vector
            self.wait_until_bookmark("d")
            n_ = [N]; a1 = senala(self, n_, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, n_, a1)
            w_ = [w]; a2 = senala(self, w_, factor=1.15)
            self.wait_until_bookmark("q")
            suelta(self, w_, a2)
            n_ = [N]; a1 = senala(self, n_, factor=1.1)
            self.wait_until_bookmark("x")
            suelta(self, n_, a1)
            der = VGroup(*P[2:])
            self.play(der.animate.set_opacity(0.3), run_time=0.3)
            for m_ in k2 + [res2]:
                m_.set_opacity(0.3)
            self.play(Transform(w, w2), Transform(P[4], k2[0]), Transform(P[7], k2[1]), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(Transform(P[9], res2), run_time=0.5)
            self.play(der.animate.set_opacity(1), run_time=0.3)
            r_ = [P[9]]; a3 = senala(self, r_, factor=1.15)
        self.wait(1.0)
        suelta(self, r_, a3)
        self.wait(0.6)
        
        # segunda idea: con cien alumnos, la misma escritura
        with self.voiceover(text=tr("""Con una clase de <bookmark mark='c'/> cien alumnos, <bookmark mark='g'/> la escritura es la misma: el producto de <bookmark mark='n'/> una matriz de notas por <bookmark mark='p'/> un vector de ponderaciones.<bookmark mark='v3'/>""",
                                    """With a class of <bookmark mark='c'/> a hundred students, <bookmark mark='g'/> the notation is the same: the product of <bookmark mark='n'/> a matrix of marks by <bookmark mark='p'/> a vector of weights.""")) as tracker:
            self.play(*[FadeOut(x) for x in [vp, vf, rot_p, rot_f, ley, rot_nota] + P[2:]], run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(Transform(N, NG), Transform(w, wG), GrowFromCenter(llave_g), FadeIn(rot_g), run_time=1.2)
            self.wait_until_bookmark("g")
            self.play(TransformFromCopy(N, LET[0]), TransformFromCopy(w, LET[1]), run_time=1.0)
            # cada letra en su palabra (auditoría 5, H3; marcas n y p injertadas en la toma que había)
            self.wait_until_bookmark("n")
            # cada una crece hacia fuera, para no pisar a la otra
            n_ = [LET[0]]; a1 = [LET[0].copy()]
            self.play(LET[0].animate.set_color(COLOR_ESCALAR).scale(1.3, about_edge=RIGHT), run_time=0.25)
            self.wait_until_bookmark("p")
            suelta(self, n_, a1)
            l_ = [LET[1]]; a1 = [LET[1].copy()]
            self.play(LET[1].animate.scale(1.3, about_edge=LEFT), run_time=0.25)
        self.wait(1.2)
        suelta(self, l_, a1)
        
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        TA = MathTex(r"\Mat{A}", "=", r"\big[", r"\VectC{A}{1}", r"\;\;\VectC{A}{2}", r"\;\;\cdots", r"\;\;\VectC{A}{n}", r"\big]",
                     tex_template=myTemplate, font_size=50)   # tamaños de la auditoría 1 (H1)
        vb = vector_sim(["b_1", "b_2", r"\vdots", "b_n"], COLOR_VEC, escala=0.85)
        TB = con_nombre(r"\Vect{b}=", vb, font_size=50)
        TB[0][0][0].set_color(COLOR_VEC); TA[0].set_color(COLOR_MAT)
        for k in (3, 4, 6):
            TA[k][0].set_color(COLOR_MAT)
        VGroup(TA, TB).arrange(RIGHT, buff=1.6).move_to([0, 1.95, 0])
        DEF = MathTex(r"\MV{A}{b}", "=", r"\VectC{A}{1}", "b_1", "+", r"\VectC{A}{2}", "b_2", "+", r"\cdots", "+",
                      r"\VectC{A}{n}", "b_n", tex_template=myTemplate, font_size=50).move_to([0, 0.15, 0])
        ALT = MathTex("=", "b_1", r"\VectC{A}{1}", "+", "b_2", r"\VectC{A}{2}", "+", r"\cdots", "+", "b_n",
                      r"\VectC{A}{n}", tex_template=myTemplate, font_size=50)
        bajo(list(ALT), DEF[1], -1.0)
        for k in (3, 6, 11):
            DEF[k].set_color(COLOR_VEC)
        for k in (1, 4, 9):
            ALT[k].set_color(COLOR_VEC)
        DEF[0][0].set_color(COLOR_MAT); DEF[0][1].set_color(COLOR_VEC)
        for k in (2, 5, 10):
            DEF[k][0].set_color(COLOR_MAT); ALT[k][0].set_color(COLOR_MAT)
        # la definición baja un poco: la escena acaba en la igualdad de los dos lados (la condición está en la escena siguiente)
        VGroup(DEF).shift(0.3*DOWN); VGroup(ALT).shift(0.3*DOWN)
        # recuerdo de la regla del escalar a la derecha (L01-V15), bajo la línea de la forma habitual (auditoría 4, H3)
        # con las piezas de la definición (auditoría 5, H2): con b λ = λ b, la b era a la vez el vector de coeficientes y «el vector» de la regla
        REC = MathTex(r"\VectC{A}{j}", "b_j", "=", "b_j", r"\VectC{A}{j}", tex_template=myTemplate, font_size=40).move_to([0, -2.75, 0])
        REC[1].set_color(COLOR_VEC); REC[3].set_color(COLOR_VEC); REC[0][0].set_color(COLOR_MAT); REC[4][0].set_color(COLOR_MAT)
        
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
        
        # primera idea de la escena 1, aquí con la definición (encargo del 2026-12-09): las dos letras del lado izquierdo
        with self.voiceover(text=tr("""Dos letras bastan para indicar toda la operación.<bookmark mark='v3'/>""",
                                    """Two letters are enough to denote the whole operation.""")) as tracker:
            ab_ = [DEF[0]]; a0 = senala(self, ab_, factor=1.25)
        self.wait(0.8)
        suelta(self, ab_, a0)
        self.wait(0.4)
        
        # sin tanto «escribir» (auditoría 3, H3)
        # Marcos, 2026-12-09: sin «y en vertical, para recordar que operamos con las columnas» (aquí solo hay letras y no se
        # entiende; se explicará en el vídeo del vector por una matriz)
        with self.voiceover(text=tr("""El vector <bookmark mark='v'/> va a la derecha de la matriz.<bookmark mark='v3'/>""",
                                    """The vector <bookmark mark='v'/> goes to the right of the matrix.<bookmark mark='v2'/>""")) as tracker:
            self.wait_until_bookmark("v")
            v_ = [vb, DEF[0][1]]; a1 = senala(self, v_, factor=1.15)
        self.wait(0.6)
        suelta(self, v_, a1)
        
        # la razón y la forma habitual, en dos locuciones (propuesta que pasó Marcos el 2026-12-03); la forma de la izquierda
        # nace en «a la izquierda»
        with self.voiceover(text=tr("""Cada coeficiente va también <bookmark mark='c'/> a la derecha de su columna, <bookmark mark='o'/> en el mismo orden que en el producto. <bookmark mark='w'/> Esta escritura nos convendrá en algunas demostraciones.<bookmark mark='v2'/>""",
                                    """Each coefficient also goes <bookmark mark='c'/> to the right of its column, <bookmark mark='o'/> in the same order as in the product. <bookmark mark='w'/> This way of writing will be convenient in some proofs.""")) as tracker:
            k_ = [DEF[k] for k in (3, 6, 11)]; a1 = [x.copy() for x in k_]   # crecen y pasan a amarillo (auditoría 5, H5; azules desde el 2026-12-14);
            self.play(*[x.animate.set_color(COLOR_ESCALAR).scale(1.3, about_edge=LEFT) for x in k_], run_time=0.25)   # hacia la derecha, para no pisar el subíndice de la columna
            self.wait_until_bookmark("c")
            c_ = [DEF[k] for k in (2, 5, 10)]; a2 = senala(self, c_, factor=1.08)   # factores menores: no se pisan (auditoría 4, H6)
            self.wait_until_bookmark("o")
            suelta(self, k_ + c_, a1 + a2)
            ab_ = [DEF[0]]; a3 = senala(self, ab_, factor=1.25)
            # «Esta escritura» es el lado derecho de la definición (auditoría 4, H3); Ab, solo en «en el producto»
            self.wait_until_bookmark("w")
            suelta(self, ab_, a3)
            der_ = [VGroup(*DEF[2:])]; a4 = [der_[0].copy()]
            # crece desde su borde izquierdo: crecido desde el centro tocaba el igual
            self.play(der_[0].animate.set_color(COLOR_ESCALAR).scale(1.08, about_edge=LEFT), run_time=0.25)
        self.wait(0.6)
        suelta(self, der_, a4)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Pero como el escalar puede escribirse <bookmark mark='a'/> a cualquier lado del vector, también podemos escribir los coeficientes <bookmark mark='l'/> a la izquierda, que es la forma habitual.""",
                                    """But since the scalar may be written <bookmark mark='a'/> on either side of the vector, we can also write the coefficients <bookmark mark='l'/> on the left, which is the usual form.""")) as tracker:
            # la regla recordada (auditoría 4, H3), escenificada (Marcos, 2026-12-19): primero A|j b_j; en «a cualquier lado», el
            # igual, y una copia de la columna y otra del escalar se cruzan en arco, una por arriba y la otra por abajo
            self.play(FadeIn(REC[0]), FadeIn(REC[1]), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(REC[2]), run_time=0.3)
            self.play(TransformFromCopy(REC[0], REC[4], path_arc=2.4), TransformFromCopy(REC[1], REC[3], path_arc=-2.8), run_time=1.4)   # los dos van hacia la derecha: arcos de signo contrario
            self.wait_until_bookmark("l")
            # las columnas y los signos bajan; los coeficientes pasan a la izquierda por arriba de su columna
            self.play(FadeIn(ALT[0]), *[TransformFromCopy(DEF[o], ALT[d]) for o, d in ((2, 2), (5, 5), (10, 10), (4, 3), (7, 6), (8, 7), (9, 8))],
                      *[TransformFromCopy(DEF[o], ALT[d], path_arc=-1.2) for o, d in ((3, 1), (6, 4), (11, 9))], run_time=1.4)
        self.wait(0.8)
        
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Cuándo está definido el producto", "When the product is defined"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], escala=0.9); v23 = vector_dec(PESOS, COLOR_ESCALAR, escala=0.9)
        res = vector_col(nota(PESOS), escala=0.9)   # (6, 7, 8): las notas del curso
        FP = [R, v23, tx("="), res]
        fila(FP, pegados=(0,)).move_to([0, 1.55, 0])
        ORD = VGroup(*[MathTex(f, tex_template=myTemplate, font_size=50) for f in
                       (r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[n]", r"\MV{A}{b}\in\R[m]")]).arrange(RIGHT, buff=1.4).move_to([0, -0.35, 0])
        CM = matriz([PARCIAL, FINAL], escala=0.9)
        cv = vector_dec([0.2, 0.3, 0.5], COLOR_ESCALAR, escala=0.9)   # tres pesos para dos exámenes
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
            aspa = Cross(CX, stroke_color=RED, stroke_width=6)
            self.play(Create(aspa), FadeIn(no_def), run_time=0.6)
        self.wait(1.5)
        self.wait(0.5)   # el contraejemplo, justo tras la condición (auditoría 3, H2)
        
        # el contraejemplo se suelta antes de hablar del resultado: si no, «el resultado» tiene dos candidatos (auditoría 4, H2)
        self.play(*[x.animate.set_opacity(0.3) for x in (CM, cv, aspa, no_def)], run_time=0.4)
        
        # las filas, una tras otra con su componente del resultado, enmarcadas como las parejas columna-coeficiente (auditoría 4, H2;
        # marcas n y f injertadas en la toma que había)
        with self.voiceover(text=tr("""El resultado es un vector <bookmark mark='n'/> con tantas componentes <bookmark mark='f'/> como filas tiene la matriz.""",
                                    """The result is a vector <bookmark mark='n'/> with as many components <bookmark mark='f'/> as the matrix has rows.""")) as tracker:
            r_ = [res]; a1 = senala(self, r_, factor=1.15)
            self.wait_until_bookmark("f")
            suelta(self, r_, a1)
            cajas = []
            for i in range(3):
                nuevas = [marco(R.get_rows()[i]), marco(res.get_entries()[i])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.3)
                cajas = nuevas
                self.wait(0.25)
            self.play(*[FadeOut(c_) for c_ in cajas], FadeIn(ORD[2]), run_time=0.4)
            resalta(self, [ORD[0][0][3], ORD[2][0][4]], factor=1.4)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un ejemplo", "An example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS); b = vector_col(B_EJ, COLOR_ESCALAR)
        nA, nb = con_nombre(r"\Mat{A}=", A), con_nombre(r"\Vect{b}=", b)
        VGroup(nA, nb).arrange(RIGHT, buff=1.4).move_to([0, 1.55, 0])
        nb[0][0][0].set_color(COLOR_ESCALAR)   # las letras, con los colores del ejemplo: matriz blanca, vector amarillo (Marcos, 2026-12-17)
        c = [vector_col(col) for col in A_COLS]
        k = [coef(x) for x in B_EJ]
        AB_ = tx(r"\MV{A}{b}"); AB_[0][1].set_color(COLOR_ESCALAR)
        L1 = [AB_, tx("="), c[0], k[0], tx("+"), c[1], k[1], tx("+"), c[2], k[2]]
        fila(L1, pegados=(2, 5, 8)).move_to([-0.4, -0.55, 0])
        p = [vector_col([x*kk for x in col]) for col, kk in zip(A_COLS, B_EJ)]
        res = vector_col([sum(col[i]*kk for col, kk in zip(A_COLS, B_EJ)) for i in range(3)])
        L2 = [tx("="), p[0], tx("+"), p[1], tx("+"), p[2], tx("="), res]
        fila(L2); bajo(L2, L1[1], -2.55)
        
        with self.voiceover(text=tr("""Tomemos ahora esta matriz y este vector.""",
                                    """Now take this matrix and this vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nb), run_time=1)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $\MV{A}{b}$.", r"Calculate $\MV{A}{b}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule el producto de la matriz por el vector.",
                                                 "Pause the video and calculate the product of the matrix by the vector."),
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
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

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
        rv = vector_col(V_ID, COLOR_ESCALAR)   # el mismo vector que v, del mismo color (auditoría 4, H6)
        L2 = [tx("="), pv[0], tx("+"), pv[1], tx("+"), pv[2], tx("="), rv]
        fila(L2); bajo(L2, L1[2], -0.5)
        VGroup(*L1, *L2).set_x(0)   # el caso entero centrado (auditoría H2)
        G1 = tx(r"\MV{I}{a}=\Vect{a}", font_size=56).move_to([0, -2.0, 0])   # más arriba: la condición cabe debajo (auditoría 4, H1)
        cond1 = Tex(tr(r"$\Mat{I}$ de orden $n$, \quad $\Vect{a}\in\R[n]$", r"$\Mat{I}$ of order $n$, \quad $\Vect{a}\in\R[n]$"),
                    tex_template=myTemplate, font_size=40).move_to([0, -2.9, 0])
        # las fórmulas generales, con los colores de los ejemplos (Marcos, 2026-12-17): matrices blancas, vectores amarillos
        G1[0][1].set_color(COLOR_ESCALAR); G1[0][3].set_color(COLOR_ESCALAR); cond1[0][10].set_color(COLOR_ESCALAR)
        # arranque (Marcos, 2026-12-17): las dos operaciones que la voz nombra, cada una en su palabra; después la I se convierte
        # en la identidad de orden tres, la a en el vector del ejemplo, y A(I|j) desaparece
        S1 = tx(r"\MV{I}{a}", font_size=72); S1[0][1].set_color(COLOR_ESCALAR)
        S2 = MathTex(r"\Mat{A}", r"\VectCpE{I}{j}", tex_template=myTemplate, font_size=72); S2[1][1:4].set_color(COLOR_ESCALAR)
        VGroup(S1, S2).arrange(RIGHT, buff=3.0).move_to([0, 0.4, 0])
        
        # transición a los dos casos (Marcos, 2026-12-03)
        with self.voiceover(text=tr("""Veamos ahora dos casos sencillos: <bookmark mark='i'/> la matriz identidad por un vector, <bookmark mark='j'/> y una matriz por una columna de la identidad.<bookmark mark='v2'/>""",
                                    """Let us now look at two simple cases: <bookmark mark='i'/> the identity matrix times a vector, <bookmark mark='j'/> and a matrix times a column of the identity.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(S1), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(S2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos la matriz identidad de orden tres <bookmark mark='v'/> por este vector. <bookmark mark='d'/> Como siempre, es una combinación lineal de las columnas de la matriz.""",
                                    """Let us multiply the identity matrix of order three <bookmark mark='v'/> by this vector. <bookmark mark='d'/> As always, the product is a linear combination of the columns of the matrix.<bookmark mark='v2'/>""")) as tracker:
            # la I se convierte en la matriz, la a va a su lado y A(I|j) se va; en «este vector», la a se convierte en el vector
            self.remove(S1); self.add(*S1[0])
            self.play(ReplacementTransform(S1[0][0], I3), S1[0][1].animate.move_to(v), FadeOut(S2), run_time=1.0)
            self.wait_until_bookmark("v")
            self.play(ReplacementTransform(S1[0][1], v), run_time=0.6)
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
                                    """Each column of the identity has <bookmark mark='u'/> a single component equal to one. When we multiply it by its coefficient, the coefficient <bookmark mark='q'/> ends up in the position of that one, <bookmark mark='z'/> and the other components are zero.""")) as tracker:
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
        
        # sin «En general» (Marcos, 2026-12-12: lo que se dice es cierto siempre); la condición, solo en pantalla (auditoría 4, H1)
        # auditoría 6, H2 (2026-12-13): «= a» entra en «da», como en el segundo enunciado, y las dos a crecen a la vez
        with self.voiceover(text=tr("""La matriz identidad por un vector <bookmark mark='d'/> da ese mismo vector.""",
                                    """The identity matrix times a vector <bookmark mark='d'/> gives that same vector.""")) as tracker:
            self.play(FadeIn(G1[0][:2]), FadeIn(cond1), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(FadeIn(G1[0][2:]), run_time=0.6)
            aa_ = [G1[0][1], G1[0][3]]; a4 = senala(self, aa_, factor=1.2)
        self.wait(0.8)
        suelta(self, aa_, a4)
        self.wait(0.3)
        
        # fuera «Dicho de otro modo, todo vector...» (auditoría 3, H4)
        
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
        # el nombre del vector: atenuado y unido a él por una llave, encima, para que se lea como aclaración y no como otro
        # símbolo de la operación (Marcos, 2026-12-14; como en L02-V10). Encima: debajo se leía I|2 = (2,4,6) (auditoría 2, H1)
        llave_u = Brace(u, UP, buff=0.1, color=GRAY_C).set_stroke(width=0)
        nombre_u = VGroup(llave_u, tx(r"\VectC{I}{2}", font_size=42).set_color(GRAY_C).next_to(llave_u, UP, buff=0.1))
        
        with self.voiceover(text=tr("""Pasemos al segundo caso: multipliquemos esta matriz <bookmark mark='u'/> por la segunda columna de la identidad.""",
                                    """Let us move on to the second case: we multiply this matrix <bookmark mark='u'/> by the second column of the identity.""")) as tracker:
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
                                    """The columns multiplied by zero give the zero vector, <bookmark mark='s'/> so only the column multiplied by one remains: <bookmark mark='e'/> the product selects that column of the matrix.""")) as tracker:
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
        # Auditoría 3, H1: de cuatro locuciones a dos; el ejemplo se queda a su tamaño, debajo la fórmula general grande y la
        # condición de órdenes solo en pantalla, legible; sin el desarrollo general (lo dice el ejemplo).
        G2 = MathTex(r"\Mat{A}", r"\VectCpE{I}{j}", "=", r"\VectC{A}{j}", tex_template=myTemplate, font_size=64).move_to([0, -1.25, 0])
        G2[1][1:4].set_color(COLOR_ESCALAR)   # la columna de la identidad, amarilla como en el ejemplo (Marcos, 2026-12-17)
        cond = Tex(tr(r"$\Mat{A}\in\R[m\times n]$, \quad $\Mat{I}$ de orden $n$", r"$\Mat{A}\in\R[m\times n]$, \quad $\Mat{I}$ of order $n$"),
                   tex_template=myTemplate, font_size=40).move_to([0, -2.65, 0])
        
        # auditoría 6, H3 (2026-12-13): la columna de la identidad se señala en su palabra (marca c), y A|j sigue resaltada
        # hasta «basta multiplicarla» (antes se apagaba un segundo entre las dos locuciones)
        with self.voiceover(text=tr("""Una matriz <bookmark mark='c'/> por una columna de la identidad <bookmark mark='d'/> da la columna correspondiente de la matriz.""",
                                    """A matrix <bookmark mark='c'/> times a column of the identity <bookmark mark='d'/> gives the corresponding column of the matrix.<bookmark mark='v3'/>""")) as tracker:   # sin «En general» (Marcos, 2026-12-12)
            self.play(FadeIn(G2[0]), FadeIn(G2[1]), FadeIn(cond), run_time=0.6)
            self.wait_until_bookmark("c")
            ij_ = [G2[1]]; a0 = senala(self, ij_, factor=1.2)
            self.wait_until_bookmark("d")
            suelta(self, ij_, a0)
            self.play(FadeIn(G2[2]), FadeIn(G2[3]), run_time=0.6)
            aj_ = [G2[3]]; a1 = senala(self, aj_, factor=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='s'/> para seleccionar una columna de una matriz, <bookmark mark='m'/> basta multiplicarla, por la derecha, por la columna correspondiente de la identidad.<bookmark mark='v3'/>""",
                                    """So, <bookmark mark='s'/> to select a column of a matrix, <bookmark mark='m'/> we only need to multiply the matrix, on the right, by the corresponding column of the identity.""")) as tracker:
            self.wait_until_bookmark("m")
            suelta(self, aj_, a1)
            fac_ = [G2[1]]; a2 = senala(self, fac_, factor=1.2)
        self.wait(1.5)
        suelta(self, fac_, a2)
        
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DEF = MathTex(r"\MV{A}{b}", "=", r"\VectC{A}{1}", "b_1", "+", r"\VectC{A}{2}", "b_2", "+", r"\cdots", "+",
                      r"\VectC{A}{n}", "b_n", tex_template=myTemplate, font_size=60).move_to([0, 1.85, 0])   # mayor (auditoría 3, H6)
        for k in (3, 6, 11):
            DEF[k].set_color(COLOR_VEC)
        DEF[0][0].set_color(COLOR_MAT); DEF[0][1].set_color(COLOR_VEC)
        for k in (2, 5, 10):
            DEF[k][0].set_color(COLOR_MAT)
        rot = Tex(tr("combinación lineal de las columnas", "linear combination of the columns"), font_size=44)
        rot.next_to(DEF, DOWN, buff=0.4)   # blanco: el amarillo es el de los coeficientes (auditoría 2, H8)
        ORD = VGroup(*[MathTex(f, tex_template=myTemplate, font_size=54) for f in
                       (r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[n]", r"\MV{A}{b}\in\R[m]")]).arrange(RIGHT, buff=1.3).move_to([0, -0.5, 0])
        G1, G2 = tx(r"\MV{I}{a}=\Vect{a}", font_size=62), tx(r"\Mat{A}\VectCpE{I}{j}=\VectC{A}{j}", font_size=62)
        VGroup(G1, G2).arrange(RIGHT, buff=2.6).move_to([0, -2.45, 0])
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector <bookmark mark='d'/> es la combinación lineal de las columnas de la matriz cuyos coeficientes son las componentes del vector.""",
                                    """Let us sum up. The product of a matrix by a vector <bookmark mark='d'/> is the linear combination of the columns of the matrix whose coefficients are the components of the vector.<bookmark mark='v3'/>""")) as tracker:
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
                                    """In the next video we will see another way of calculating the components of this product: with the dot product.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V05_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V05_E01_Notas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        vp, vf = vector_col(PARCIAL, COLOR_A, escala=1.0), vector_col(FINAL, COLOR_B, escala=1.0)   # filas separadas: caben los personajes
        VGroup(vp, vf).arrange(RIGHT, buff=1.9).move_to([0.9, 1.2, 0])
        rot_p = Tex(tr("parcial", "midterm"), font_size=36).set_color(COLOR_A).next_to(vp, UP, buff=0.25)
        rot_f = Tex(tr("final", "final"), font_size=36).set_color(COLOR_B).next_to(vf, UP, buff=0.25)
        rot_f.align_to(rot_p, DOWN)
        ley = alumnos(vp.get_entries(), vp.get_left()[0] - 0.35, alto=0.55)   # Omega, Δ y Θ como rótulos de fila
        pesos = [VGroup(Tex(tr("peso", "weight"), font_size=34), tx(decimal(x), COLOR_ESCALAR, 40)).arrange(RIGHT, buff=0.15)
                 for x in PESOS]
        for pe, v in zip(pesos, (vp, vf)):
            pe.next_to(v, DOWN, buff=0.25)
        # la fila de abajo: [p f](0,4; 0,6) = p 0,4 + f 0,6 = (6, 7, 8), coeficientes a la derecha de su columna
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B])
        w = vector_dec(PESOS, COLOR_ESCALAR)
        P = [N, w, tx("="), vector_col(PARCIAL, COLOR_A), tx(decimal(PESOS[0]), COLOR_ESCALAR), tx("+"),
             vector_col(FINAL, COLOR_B), tx(decimal(PESOS[1]), COLOR_ESCALAR), tx("="), vector_col(nota(PESOS))]   # (6, 7, 8)
        fila(P, pegados=(0, 3, 6))
        VGroup(*P).scale(1.02).move_to([-0.8, -1.8, 0])   # fila grande (auditoría 5, H4); sitio a la derecha para el rótulo
        llave = Brace(VGroup(*P[3:8]), DOWN, color=COLOR_ESCALAR)
        rot_cl = Tex(tr("combinación lineal", "linear combination"), font_size=36).set_color(COLOR_ESCALAR).next_to(llave, DOWN, buff=0.12)
        rot_nota = VGroup(Tex(tr("nota del", "course"), font_size=34), Tex(tr("curso", "mark"), font_size=34)).arrange(DOWN, buff=0.12).next_to(P[9], RIGHT, buff=0.45)   # en dos líneas y a la derecha (Marcos, 2026-12-10): así cabe con la fila grande
        # los mismos pesos, cambiados (0,2 y 0,8; nota (7, 8, 9)): copias creadas ya en su sitio, destinos de Transform
        w2 = vector_dec(PESOS2, COLOR_ESCALAR).move_to(w)
        k2 = [tx(decimal(x), COLOR_ESCALAR).move_to(P[k]) for x, k in zip(PESOS2, (4, 7))]
        res2 = vector_col(nota(PESOS2)).move_to(P[9])
        # cien alumnos: la matriz crece hacia abajo; debajo, las dos letras
        NG = Matrix([[str(a), str(b_)] for a, b_ in zip(PARCIAL, FINAL)] + [[r"\vdots", r"\vdots"], ["5", "5"]],
                    v_buff=0.62, h_buff=0.95, left_bracket="[", right_bracket="]").scale(0.8)
        for col, c in zip(NG.get_columns(), (COLOR_A, COLOR_B)):
            col.set_color(c)
        wG = vector_dec(PESOS2, COLOR_ESCALAR)
        VGroup(NG, wG).arrange(RIGHT, buff=0.12).move_to([0.6, 0.75, 0])
        llave_g = Brace(NG, LEFT)
        rot_g = Tex(tr("100 alumnos", "100 students"), font_size=36).next_to(llave_g, LEFT, buff=0.15)
        LET = MathTex(tr(r"\Mat{N}", r"\Mat{M}"), tr(r"\Vect{p}", r"\Vect{w}"), tex_template=myTemplate, font_size=80)
        LET.arrange(RIGHT, buff=0.08).move_to([0.6, -2.05, 0])
        LET[1].set_color(COLOR_ESCALAR)   # M blanca (sus columnas ya tienen color) y w amarilla, como el vector de pesos (Marcos, 2026-12-14)
        
        with self.voiceover(text=tr("""En este vídeo veremos una forma compacta de escribir una combinación lineal: el producto de una matriz por un vector.""",
                                    """In this video we will see a compact way of writing a linear combination: the product of a matrix by a vector.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Omega y sus dos amigos han hecho dos exámenes: <bookmark mark='p'/> un parcial <bookmark mark='f'/> y un final. <bookmark mark='v'/> Las notas de cada examen forman un vector, <bookmark mark='a'/> con una componente por alumno.""",
                                    """Omega and two friends have taken two exams: <bookmark mark='p'/> a midterm <bookmark mark='f'/> and a final. <bookmark mark='v'/> The marks of each exam form a vector, <bookmark mark='a'/> with one component per student.""")) as tracker:
            self.play(LaggedStart(*[FadeIn(c, shift=0.3*UP) for c in ley], lag_ratio=0.3), run_time=1.0)
            parpadea(self, ley[0])
            self.wait_until_bookmark("p")
            self.play(FadeIn(vp), FadeIn(rot_p), run_time=0.8)
            self.wait_until_bookmark("f")
            self.play(FadeIn(vf), FadeIn(rot_f), run_time=0.8)
            self.wait_until_bookmark("v")
            v_ = [vp, vf]; a1 = senala(self, v_, factor=1.08)
            self.wait_until_bookmark("a")
            suelta(self, v_, a1)
            saluda(self, ley)
        self.wait(1.0)
        
        # «combinación lineal» y «coeficientes» se construyen aquí: quien llegue suelto no las conoce (auditoría 2, H3)
        with self.voiceover(text=tr("""En la nota del curso, cada examen tiene <bookmark mark='w'/> un peso. <bookmark mark='m'/> Multiplicamos cada vector por su peso <bookmark mark='s'/> y sumamos los resultados: <bookmark mark='l'/> es una combinación lineal de los dos vectores, <bookmark mark='k'/> y los pesos son sus coeficientes.<bookmark mark='v5'/>""",
                                    """For the course mark, each exam carries <bookmark mark='w'/> a weight. <bookmark mark='m'/> We multiply each vector by its weight <bookmark mark='s'/> and add the results: <bookmark mark='l'/> this is a linear combination of the two vectors, <bookmark mark='k'/> and the weights are its coefficients.""")) as tracker:
            self.wait_until_bookmark("w")
            self.play(*[FadeIn(pe) for pe in pesos], run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(TransformFromCopy(vp, P[3]), TransformFromCopy(pesos[0][1], P[4]),
                      TransformFromCopy(vf, P[6]), TransformFromCopy(pesos[1][1], P[7]), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(P[5]), FadeIn(P[8]), FadeIn(rot_nota),
                      *nace_vector([[P[3].get_entries()[i], P[6].get_entries()[i], P[4], P[7]] for i in range(3)], P[9]), run_time=1.0)
            self.wait_until_bookmark("l")
            self.play(GrowFromCenter(llave), FadeIn(rot_cl), run_time=0.6)
            self.wait_until_bookmark("k")
            resalta(self, [P[4], P[7]], factor=1.3)
        self.wait(0.8)
        apaga(self, [P[4], P[7]], color=COLOR_ESCALAR, factor=1.3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Guardemos las notas <bookmark mark='m'/> como columnas de una matriz <bookmark mark='v'/> y los pesos en un vector.<bookmark mark='v3'/>""",
                                    """Let us store the marks <bookmark mark='m'/> as the columns of a matrix <bookmark mark='v'/> and the weights in a vector.""")) as tracker:
            self.play(FadeOut(llave), FadeOut(rot_cl), run_time=0.4)
            self.wait_until_bookmark("m")
            self.play(FadeIn(N.get_brackets()), *[TransformFromCopy(v.get_entries()[k], N.get_columns()[c][k])
                                                  for c, v in ((0, vp), (1, vf)) for k in range(3)], run_time=1.2)
            self.wait_until_bookmark("v")
            self.play(FadeIn(w.get_brackets()), TransformFromCopy(pesos[0][1], w.get_entries()[0]),
                      TransformFromCopy(pesos[1][1], w.get_entries()[1]), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de la matriz por el vector <bookmark mark='d'/> es, por definición, esa misma combinación lineal.""",
                                    """The product of the matrix by the vector <bookmark mark='d'/> is, by definition, that same linear combination.""")) as tracker:
            rv_ = [N, w]; a1 = senala(self, rv_, factor=1.1)
            self.wait_until_bookmark("d")
            suelta(self, rv_, a1)
            cl_ = [VGroup(*P[3:8])]
            self.play(FadeIn(P[2]), run_time=0.5)   # la combinación ya está escrita: solo falta el igual
            a2 = senala(self, cl_, factor=1.0)   # solo color: crecida, tocaba el igual (auditoría 4, H6)
        self.wait(0.8)
        suelta(self, cl_, a2)
        
        # cada columna con su componente y con su sumando, por parejas; después la suma y el resultado
        # recuadros separados: uno juntando la columna y su componente abarcaría también la otra columna
        sumandos = [VGroup(P[3], P[4]), VGroup(P[6], P[7])]
        parejas = [[N.get_columns()[c], w.get_entries()[c]] for c in range(2)]
        with self.voiceover(text=tr("""Cada columna de la matriz se multiplica <bookmark mark='p'/> por la componente correspondiente del vector, <bookmark mark='s'/> y se suman los resultados.""",
                                    """Each column of the matrix is multiplied <bookmark mark='p'/> by the corresponding component of the vector, <bookmark mark='s'/> and the results are added.""")) as tracker:
            # la columna y su componente, enmarcadas; su sumando, con la indicación habitual (Marcos, 2026-12-03)
            cajas = [marco(x) for x in parejas[0]]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.4)
            a1 = senala(self, [sumandos[0]], factor=1.08)
            self.wait_until_bookmark("p")
            nuevas = [marco(x) for x in parejas[1]]
            a2 = [sumandos[1].copy()]   # recuadros y sumando cambian a la vez (auditoría 5, H5)
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], Transform(sumandos[0], a1[0]),
                      sumandos[1].animate.set_color(COLOR_ESCALAR).scale(1.08), run_time=0.4)
            cajas = nuevas
            self.wait_until_bookmark("s")
            self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
            suelta(self, [sumandos[1]], a2)
            fin_ = [P[5], P[9]]; a3 = senala(self, fin_, factor=1.25)
        self.wait(1.5)
        suelta(self, fin_, a3)
        # el resultado, nacido de copias (nace_vector), queda con sus glifos en la escena dos veces y sale en negrita al
        # atenuarlo y volverlo a encender: se cambia por uno limpio en el mismo sitio, sin que se note
        limpio = vector_col(nota(PESOS)).move_to(P[9])
        self.remove(*P[9].get_family()); P[9] = limpio; self.add(limpio)
        self.wait(0.4)
        
        # primera idea (redacción de Marcos, 2026-12-09: «datos» decía poco y «solo cambia el vector» no decía cuál): las notas de
        # los exámenes en la matriz y el criterio de ponderación en el vector; con otra ponderación la matriz es la misma, cambia
        # el vector de pesos (lo de la derecha del igual, al 30 %: sin igualdad falsa) y después las notas del curso
        with self.voiceover(text=tr("""Así, <bookmark mark='d'/> las notas de los exámenes quedan en la matriz <bookmark mark='c'/> y el criterio de ponderación en el vector. Con otra ponderación, <bookmark mark='q'/> la matriz es la misma: <bookmark mark='x'/> cambiamos el vector de pesos <bookmark mark='s'/> y obtenemos otras notas del curso.<bookmark mark='v3'/>""",
                                    """So <bookmark mark='d'/> the exam marks stay in the matrix, <bookmark mark='c'/> and the weights in the vector. With a different weighting, <bookmark mark='q'/> the matrix is the same: <bookmark mark='x'/> we change the vector of weights <bookmark mark='s'/> and get different course marks.<bookmark mark='v3'/>""")) as tracker:
            self.play(*[FadeOut(pe) for pe in pesos], run_time=0.4)   # los pesos de arriba ya están en el vector
            self.wait_until_bookmark("d")
            n_ = [N]; a1 = senala(self, n_, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, n_, a1)
            w_ = [w]; a2 = senala(self, w_, factor=1.15)
            self.wait_until_bookmark("q")
            suelta(self, w_, a2)
            n_ = [N]; a1 = senala(self, n_, factor=1.1)
            self.wait_until_bookmark("x")
            suelta(self, n_, a1)
            der = VGroup(*P[2:])
            self.play(der.animate.set_opacity(0.3), run_time=0.3)
            for m_ in k2 + [res2]:
                m_.set_opacity(0.3)
            self.play(Transform(w, w2), Transform(P[4], k2[0]), Transform(P[7], k2[1]), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(Transform(P[9], res2), run_time=0.5)
            self.play(der.animate.set_opacity(1), run_time=0.3)
            r_ = [P[9]]; a3 = senala(self, r_, factor=1.15)
        self.wait(1.0)
        suelta(self, r_, a3)
        self.wait(0.6)
        
        # segunda idea: con cien alumnos, la misma escritura
        with self.voiceover(text=tr("""Con una clase de <bookmark mark='c'/> cien alumnos, <bookmark mark='g'/> la escritura es la misma: el producto de <bookmark mark='n'/> una matriz de notas por <bookmark mark='p'/> un vector de ponderaciones.<bookmark mark='v3'/>""",
                                    """With a class of <bookmark mark='c'/> a hundred students, <bookmark mark='g'/> the notation is the same: the product of <bookmark mark='n'/> a matrix of marks by <bookmark mark='p'/> a vector of weights.""")) as tracker:
            self.play(*[FadeOut(x) for x in [vp, vf, rot_p, rot_f, ley, rot_nota] + P[2:]], run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(Transform(N, NG), Transform(w, wG), GrowFromCenter(llave_g), FadeIn(rot_g), run_time=1.2)
            self.wait_until_bookmark("g")
            self.play(TransformFromCopy(N, LET[0]), TransformFromCopy(w, LET[1]), run_time=1.0)
            # cada letra en su palabra (auditoría 5, H3; marcas n y p injertadas en la toma que había)
            self.wait_until_bookmark("n")
            # cada una crece hacia fuera, para no pisar a la otra
            n_ = [LET[0]]; a1 = [LET[0].copy()]
            self.play(LET[0].animate.set_color(COLOR_ESCALAR).scale(1.3, about_edge=RIGHT), run_time=0.25)
            self.wait_until_bookmark("p")
            suelta(self, n_, a1)
            l_ = [LET[1]]; a1 = [LET[1].copy()]
            self.play(LET[1].animate.scale(1.3, about_edge=LEFT), run_time=0.25)
        self.wait(1.2)
        suelta(self, l_, a1)
        
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V05_E02_Definicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        TA = MathTex(r"\Mat{A}", "=", r"\big[", r"\VectC{A}{1}", r"\;\;\VectC{A}{2}", r"\;\;\cdots", r"\;\;\VectC{A}{n}", r"\big]",
                     tex_template=myTemplate, font_size=50)   # tamaños de la auditoría 1 (H1)
        vb = vector_sim(["b_1", "b_2", r"\vdots", "b_n"], COLOR_VEC, escala=0.85)
        TB = con_nombre(r"\Vect{b}=", vb, font_size=50)
        TB[0][0][0].set_color(COLOR_VEC); TA[0].set_color(COLOR_MAT)
        for k in (3, 4, 6):
            TA[k][0].set_color(COLOR_MAT)
        VGroup(TA, TB).arrange(RIGHT, buff=1.6).move_to([0, 1.95, 0])
        DEF = MathTex(r"\MV{A}{b}", "=", r"\VectC{A}{1}", "b_1", "+", r"\VectC{A}{2}", "b_2", "+", r"\cdots", "+",
                      r"\VectC{A}{n}", "b_n", tex_template=myTemplate, font_size=50).move_to([0, 0.15, 0])
        ALT = MathTex("=", "b_1", r"\VectC{A}{1}", "+", "b_2", r"\VectC{A}{2}", "+", r"\cdots", "+", "b_n",
                      r"\VectC{A}{n}", tex_template=myTemplate, font_size=50)
        bajo(list(ALT), DEF[1], -1.0)
        for k in (3, 6, 11):
            DEF[k].set_color(COLOR_VEC)
        for k in (1, 4, 9):
            ALT[k].set_color(COLOR_VEC)
        DEF[0][0].set_color(COLOR_MAT); DEF[0][1].set_color(COLOR_VEC)
        for k in (2, 5, 10):
            DEF[k][0].set_color(COLOR_MAT); ALT[k][0].set_color(COLOR_MAT)
        # la definición baja un poco: la escena acaba en la igualdad de los dos lados (la condición está en la escena siguiente)
        VGroup(DEF).shift(0.3*DOWN); VGroup(ALT).shift(0.3*DOWN)
        # recuerdo de la regla del escalar a la derecha (L01-V15), bajo la línea de la forma habitual (auditoría 4, H3)
        # con las piezas de la definición (auditoría 5, H2): con b λ = λ b, la b era a la vez el vector de coeficientes y «el vector» de la regla
        REC = MathTex(r"\VectC{A}{j}", "b_j", "=", "b_j", r"\VectC{A}{j}", tex_template=myTemplate, font_size=40).move_to([0, -2.75, 0])
        REC[1].set_color(COLOR_VEC); REC[3].set_color(COLOR_VEC); REC[0][0].set_color(COLOR_MAT); REC[4][0].set_color(COLOR_MAT)
        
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
        
        # primera idea de la escena 1, aquí con la definición (encargo del 2026-12-09): las dos letras del lado izquierdo
        with self.voiceover(text=tr("""Dos letras bastan para indicar toda la operación.<bookmark mark='v3'/>""",
                                    """Two letters are enough to denote the whole operation.""")) as tracker:
            ab_ = [DEF[0]]; a0 = senala(self, ab_, factor=1.25)
        self.wait(0.8)
        suelta(self, ab_, a0)
        self.wait(0.4)
        
        # sin tanto «escribir» (auditoría 3, H3)
        # Marcos, 2026-12-09: sin «y en vertical, para recordar que operamos con las columnas» (aquí solo hay letras y no se
        # entiende; se explicará en el vídeo del vector por una matriz)
        with self.voiceover(text=tr("""El vector <bookmark mark='v'/> va a la derecha de la matriz.<bookmark mark='v3'/>""",
                                    """The vector <bookmark mark='v'/> goes to the right of the matrix.<bookmark mark='v2'/>""")) as tracker:
            self.wait_until_bookmark("v")
            v_ = [vb, DEF[0][1]]; a1 = senala(self, v_, factor=1.15)
        self.wait(0.6)
        suelta(self, v_, a1)
        
        # la razón y la forma habitual, en dos locuciones (propuesta que pasó Marcos el 2026-12-03); la forma de la izquierda
        # nace en «a la izquierda»
        with self.voiceover(text=tr("""Cada coeficiente va también <bookmark mark='c'/> a la derecha de su columna, <bookmark mark='o'/> en el mismo orden que en el producto. <bookmark mark='w'/> Esta escritura nos convendrá en algunas demostraciones.<bookmark mark='v2'/>""",
                                    """Each coefficient also goes <bookmark mark='c'/> to the right of its column, <bookmark mark='o'/> in the same order as in the product. <bookmark mark='w'/> This way of writing will be convenient in some proofs.""")) as tracker:
            k_ = [DEF[k] for k in (3, 6, 11)]; a1 = [x.copy() for x in k_]   # crecen y pasan a amarillo (auditoría 5, H5; azules desde el 2026-12-14);
            self.play(*[x.animate.set_color(COLOR_ESCALAR).scale(1.3, about_edge=LEFT) for x in k_], run_time=0.25)   # hacia la derecha, para no pisar el subíndice de la columna
            self.wait_until_bookmark("c")
            c_ = [DEF[k] for k in (2, 5, 10)]; a2 = senala(self, c_, factor=1.08)   # factores menores: no se pisan (auditoría 4, H6)
            self.wait_until_bookmark("o")
            suelta(self, k_ + c_, a1 + a2)
            ab_ = [DEF[0]]; a3 = senala(self, ab_, factor=1.25)
            # «Esta escritura» es el lado derecho de la definición (auditoría 4, H3); Ab, solo en «en el producto»
            self.wait_until_bookmark("w")
            suelta(self, ab_, a3)
            der_ = [VGroup(*DEF[2:])]; a4 = [der_[0].copy()]
            # crece desde su borde izquierdo: crecido desde el centro tocaba el igual
            self.play(der_[0].animate.set_color(COLOR_ESCALAR).scale(1.08, about_edge=LEFT), run_time=0.25)
        self.wait(0.6)
        suelta(self, der_, a4)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Pero como el escalar puede escribirse <bookmark mark='a'/> a cualquier lado del vector, también podemos escribir los coeficientes <bookmark mark='l'/> a la izquierda, que es la forma habitual.""",
                                    """But since the scalar may be written <bookmark mark='a'/> on either side of the vector, we can also write the coefficients <bookmark mark='l'/> on the left, which is the usual form.""")) as tracker:
            # la regla recordada (auditoría 4, H3), escenificada (Marcos, 2026-12-19): primero A|j b_j; en «a cualquier lado», el
            # igual, y una copia de la columna y otra del escalar se cruzan en arco, una por arriba y la otra por abajo
            self.play(FadeIn(REC[0]), FadeIn(REC[1]), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(REC[2]), run_time=0.3)
            self.play(TransformFromCopy(REC[0], REC[4], path_arc=2.4), TransformFromCopy(REC[1], REC[3], path_arc=-2.8), run_time=1.4)   # los dos van hacia la derecha: arcos de signo contrario
            self.wait_until_bookmark("l")
            # las columnas y los signos bajan; los coeficientes pasan a la izquierda por arriba de su columna
            self.play(FadeIn(ALT[0]), *[TransformFromCopy(DEF[o], ALT[d]) for o, d in ((2, 2), (5, 5), (10, 10), (4, 3), (7, 6), (8, 7), (9, 8))],
                      *[TransformFromCopy(DEF[o], ALT[d], path_arc=-1.2) for o, d in ((3, 1), (6, 4), (11, 9))], run_time=1.4)
        self.wait(0.8)
        
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V05_E03_Condicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Cuándo está definido el producto", "When the product is defined"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], escala=0.9); v23 = vector_dec(PESOS, COLOR_ESCALAR, escala=0.9)
        res = vector_col(nota(PESOS), escala=0.9)   # (6, 7, 8): las notas del curso
        FP = [R, v23, tx("="), res]
        fila(FP, pegados=(0,)).move_to([0, 1.55, 0])
        ORD = VGroup(*[MathTex(f, tex_template=myTemplate, font_size=50) for f in
                       (r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[n]", r"\MV{A}{b}\in\R[m]")]).arrange(RIGHT, buff=1.4).move_to([0, -0.35, 0])
        CM = matriz([PARCIAL, FINAL], escala=0.9)
        cv = vector_dec([0.2, 0.3, 0.5], COLOR_ESCALAR, escala=0.9)   # tres pesos para dos exámenes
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
            aspa = Cross(CX, stroke_color=RED, stroke_width=6)
            self.play(Create(aspa), FadeIn(no_def), run_time=0.6)
        self.wait(1.5)
        self.wait(0.5)   # el contraejemplo, justo tras la condición (auditoría 3, H2)
        
        # el contraejemplo se suelta antes de hablar del resultado: si no, «el resultado» tiene dos candidatos (auditoría 4, H2)
        self.play(*[x.animate.set_opacity(0.3) for x in (CM, cv, aspa, no_def)], run_time=0.4)
        
        # las filas, una tras otra con su componente del resultado, enmarcadas como las parejas columna-coeficiente (auditoría 4, H2;
        # marcas n y f injertadas en la toma que había)
        with self.voiceover(text=tr("""El resultado es un vector <bookmark mark='n'/> con tantas componentes <bookmark mark='f'/> como filas tiene la matriz.""",
                                    """The result is a vector <bookmark mark='n'/> with as many components <bookmark mark='f'/> as the matrix has rows.""")) as tracker:
            r_ = [res]; a1 = senala(self, r_, factor=1.15)
            self.wait_until_bookmark("f")
            suelta(self, r_, a1)
            cajas = []
            for i in range(3):
                nuevas = [marco(R.get_rows()[i]), marco(res.get_entries()[i])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.3)
                cajas = nuevas
                self.wait(0.25)
            self.play(*[FadeOut(c_) for c_ in cajas], FadeIn(ORD[2]), run_time=0.4)
            resalta(self, [ORD[0][0][3], ORD[2][0][4]], factor=1.4)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V05_E04_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un ejemplo", "An example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS); b = vector_col(B_EJ, COLOR_ESCALAR)
        nA, nb = con_nombre(r"\Mat{A}=", A), con_nombre(r"\Vect{b}=", b)
        VGroup(nA, nb).arrange(RIGHT, buff=1.4).move_to([0, 1.55, 0])
        nb[0][0][0].set_color(COLOR_ESCALAR)   # las letras, con los colores del ejemplo: matriz blanca, vector amarillo (Marcos, 2026-12-17)
        c = [vector_col(col) for col in A_COLS]
        k = [coef(x) for x in B_EJ]
        AB_ = tx(r"\MV{A}{b}"); AB_[0][1].set_color(COLOR_ESCALAR)
        L1 = [AB_, tx("="), c[0], k[0], tx("+"), c[1], k[1], tx("+"), c[2], k[2]]
        fila(L1, pegados=(2, 5, 8)).move_to([-0.4, -0.55, 0])
        p = [vector_col([x*kk for x in col]) for col, kk in zip(A_COLS, B_EJ)]
        res = vector_col([sum(col[i]*kk for col, kk in zip(A_COLS, B_EJ)) for i in range(3)])
        L2 = [tx("="), p[0], tx("+"), p[1], tx("+"), p[2], tx("="), res]
        fila(L2); bajo(L2, L1[1], -2.55)
        
        with self.voiceover(text=tr("""Tomemos ahora esta matriz y este vector.""",
                                    """Now take this matrix and this vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nb), run_time=1)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $\MV{A}{b}$.", r"Calculate $\MV{A}{b}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule el producto de la matriz por el vector.",
                                                 "Pause the video and calculate the product of the matrix by the vector."),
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
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V05_E05_Casos(MiEscenaConVoz):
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
        rv = vector_col(V_ID, COLOR_ESCALAR)   # el mismo vector que v, del mismo color (auditoría 4, H6)
        L2 = [tx("="), pv[0], tx("+"), pv[1], tx("+"), pv[2], tx("="), rv]
        fila(L2); bajo(L2, L1[2], -0.5)
        VGroup(*L1, *L2).set_x(0)   # el caso entero centrado (auditoría H2)
        G1 = tx(r"\MV{I}{a}=\Vect{a}", font_size=56).move_to([0, -2.0, 0])   # más arriba: la condición cabe debajo (auditoría 4, H1)
        cond1 = Tex(tr(r"$\Mat{I}$ de orden $n$, \quad $\Vect{a}\in\R[n]$", r"$\Mat{I}$ of order $n$, \quad $\Vect{a}\in\R[n]$"),
                    tex_template=myTemplate, font_size=40).move_to([0, -2.9, 0])
        # las fórmulas generales, con los colores de los ejemplos (Marcos, 2026-12-17): matrices blancas, vectores amarillos
        G1[0][1].set_color(COLOR_ESCALAR); G1[0][3].set_color(COLOR_ESCALAR); cond1[0][10].set_color(COLOR_ESCALAR)
        # arranque (Marcos, 2026-12-17): las dos operaciones que la voz nombra, cada una en su palabra; después la I se convierte
        # en la identidad de orden tres, la a en el vector del ejemplo, y A(I|j) desaparece
        S1 = tx(r"\MV{I}{a}", font_size=72); S1[0][1].set_color(COLOR_ESCALAR)
        S2 = MathTex(r"\Mat{A}", r"\VectCpE{I}{j}", tex_template=myTemplate, font_size=72); S2[1][1:4].set_color(COLOR_ESCALAR)
        VGroup(S1, S2).arrange(RIGHT, buff=3.0).move_to([0, 0.4, 0])
        
        # transición a los dos casos (Marcos, 2026-12-03)
        with self.voiceover(text=tr("""Veamos ahora dos casos sencillos: <bookmark mark='i'/> la matriz identidad por un vector, <bookmark mark='j'/> y una matriz por una columna de la identidad.<bookmark mark='v2'/>""",
                                    """Let us now look at two simple cases: <bookmark mark='i'/> the identity matrix times a vector, <bookmark mark='j'/> and a matrix times a column of the identity.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(S1), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(S2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos la matriz identidad de orden tres <bookmark mark='v'/> por este vector. <bookmark mark='d'/> Como siempre, es una combinación lineal de las columnas de la matriz.""",
                                    """Let us multiply the identity matrix of order three <bookmark mark='v'/> by this vector. <bookmark mark='d'/> As always, the product is a linear combination of the columns of the matrix.<bookmark mark='v2'/>""")) as tracker:
            # la I se convierte en la matriz, la a va a su lado y A(I|j) se va; en «este vector», la a se convierte en el vector
            self.remove(S1); self.add(*S1[0])
            self.play(ReplacementTransform(S1[0][0], I3), S1[0][1].animate.move_to(v), FadeOut(S2), run_time=1.0)
            self.wait_until_bookmark("v")
            self.play(ReplacementTransform(S1[0][1], v), run_time=0.6)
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
                                    """Each column of the identity has <bookmark mark='u'/> a single component equal to one. When we multiply it by its coefficient, the coefficient <bookmark mark='q'/> ends up in the position of that one, <bookmark mark='z'/> and the other components are zero.""")) as tracker:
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
        
        # sin «En general» (Marcos, 2026-12-12: lo que se dice es cierto siempre); la condición, solo en pantalla (auditoría 4, H1)
        # auditoría 6, H2 (2026-12-13): «= a» entra en «da», como en el segundo enunciado, y las dos a crecen a la vez
        with self.voiceover(text=tr("""La matriz identidad por un vector <bookmark mark='d'/> da ese mismo vector.""",
                                    """The identity matrix times a vector <bookmark mark='d'/> gives that same vector.""")) as tracker:
            self.play(FadeIn(G1[0][:2]), FadeIn(cond1), run_time=0.8)
            self.wait_until_bookmark("d")
            self.play(FadeIn(G1[0][2:]), run_time=0.6)
            aa_ = [G1[0][1], G1[0][3]]; a4 = senala(self, aa_, factor=1.2)
        self.wait(0.8)
        suelta(self, aa_, a4)
        self.wait(0.3)
        
        # fuera «Dicho de otro modo, todo vector...» (auditoría 3, H4)
        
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
        # el nombre del vector: atenuado y unido a él por una llave, encima, para que se lea como aclaración y no como otro
        # símbolo de la operación (Marcos, 2026-12-14; como en L02-V10). Encima: debajo se leía I|2 = (2,4,6) (auditoría 2, H1)
        llave_u = Brace(u, UP, buff=0.1, color=GRAY_C).set_stroke(width=0)
        nombre_u = VGroup(llave_u, tx(r"\VectC{I}{2}", font_size=42).set_color(GRAY_C).next_to(llave_u, UP, buff=0.1))
        
        with self.voiceover(text=tr("""Pasemos al segundo caso: multipliquemos esta matriz <bookmark mark='u'/> por la segunda columna de la identidad.""",
                                    """Let us move on to the second case: we multiply this matrix <bookmark mark='u'/> by the second column of the identity.""")) as tracker:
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
                                    """The columns multiplied by zero give the zero vector, <bookmark mark='s'/> so only the column multiplied by one remains: <bookmark mark='e'/> the product selects that column of the matrix.""")) as tracker:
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
        # Auditoría 3, H1: de cuatro locuciones a dos; el ejemplo se queda a su tamaño, debajo la fórmula general grande y la
        # condición de órdenes solo en pantalla, legible; sin el desarrollo general (lo dice el ejemplo).
        G2 = MathTex(r"\Mat{A}", r"\VectCpE{I}{j}", "=", r"\VectC{A}{j}", tex_template=myTemplate, font_size=64).move_to([0, -1.25, 0])
        G2[1][1:4].set_color(COLOR_ESCALAR)   # la columna de la identidad, amarilla como en el ejemplo (Marcos, 2026-12-17)
        cond = Tex(tr(r"$\Mat{A}\in\R[m\times n]$, \quad $\Mat{I}$ de orden $n$", r"$\Mat{A}\in\R[m\times n]$, \quad $\Mat{I}$ of order $n$"),
                   tex_template=myTemplate, font_size=40).move_to([0, -2.65, 0])
        
        # auditoría 6, H3 (2026-12-13): la columna de la identidad se señala en su palabra (marca c), y A|j sigue resaltada
        # hasta «basta multiplicarla» (antes se apagaba un segundo entre las dos locuciones)
        with self.voiceover(text=tr("""Una matriz <bookmark mark='c'/> por una columna de la identidad <bookmark mark='d'/> da la columna correspondiente de la matriz.""",
                                    """A matrix <bookmark mark='c'/> times a column of the identity <bookmark mark='d'/> gives the corresponding column of the matrix.<bookmark mark='v3'/>""")) as tracker:   # sin «En general» (Marcos, 2026-12-12)
            self.play(FadeIn(G2[0]), FadeIn(G2[1]), FadeIn(cond), run_time=0.6)
            self.wait_until_bookmark("c")
            ij_ = [G2[1]]; a0 = senala(self, ij_, factor=1.2)
            self.wait_until_bookmark("d")
            suelta(self, ij_, a0)
            self.play(FadeIn(G2[2]), FadeIn(G2[3]), run_time=0.6)
            aj_ = [G2[3]]; a1 = senala(self, aj_, factor=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='s'/> para seleccionar una columna de una matriz, <bookmark mark='m'/> basta multiplicarla, por la derecha, por la columna correspondiente de la identidad.<bookmark mark='v3'/>""",
                                    """So, <bookmark mark='s'/> to select a column of a matrix, <bookmark mark='m'/> we only need to multiply the matrix, on the right, by the corresponding column of the identity.""")) as tracker:
            self.wait_until_bookmark("m")
            suelta(self, aj_, a1)
            fac_ = [G2[1]]; a2 = senala(self, fac_, factor=1.2)
        self.wait(1.5)
        suelta(self, fac_, a2)
        
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V05_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DEF = MathTex(r"\MV{A}{b}", "=", r"\VectC{A}{1}", "b_1", "+", r"\VectC{A}{2}", "b_2", "+", r"\cdots", "+",
                      r"\VectC{A}{n}", "b_n", tex_template=myTemplate, font_size=60).move_to([0, 1.85, 0])   # mayor (auditoría 3, H6)
        for k in (3, 6, 11):
            DEF[k].set_color(COLOR_VEC)
        DEF[0][0].set_color(COLOR_MAT); DEF[0][1].set_color(COLOR_VEC)
        for k in (2, 5, 10):
            DEF[k][0].set_color(COLOR_MAT)
        rot = Tex(tr("combinación lineal de las columnas", "linear combination of the columns"), font_size=44)
        rot.next_to(DEF, DOWN, buff=0.4)   # blanco: el amarillo es el de los coeficientes (auditoría 2, H8)
        ORD = VGroup(*[MathTex(f, tex_template=myTemplate, font_size=54) for f in
                       (r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[n]", r"\MV{A}{b}\in\R[m]")]).arrange(RIGHT, buff=1.3).move_to([0, -0.5, 0])
        G1, G2 = tx(r"\MV{I}{a}=\Vect{a}", font_size=62), tx(r"\Mat{A}\VectCpE{I}{j}=\VectC{A}{j}", font_size=62)
        VGroup(G1, G2).arrange(RIGHT, buff=2.6).move_to([0, -2.45, 0])
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector <bookmark mark='d'/> es la combinación lineal de las columnas de la matriz cuyos coeficientes son las componentes del vector.""",
                                    """Let us sum up. The product of a matrix by a vector <bookmark mark='d'/> is the linear combination of the columns of the matrix whose coefficients are the components of the vector.<bookmark mark='v3'/>""")) as tracker:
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
                                    """In the next video we will see another way of calculating the components of this product: with the dot product.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
