from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Sistemas de ecuaciones lineales", "Systems of linear equations")

# --- Colores de la lección 7 (los del plan) ---
VERDE_VIVO = ManimColor("#57E05A")
COLOR_CONJ = ManimColor("#F48FB1")      # conjuntos: rosa claro (lección 6)
COLOR_MA   = COLOR_B                    # matriz de coeficientes: naranja
COLOR_X    = COLOR_A                    # incógnitas, vector de incógnitas y soluciones: azul
COLOR_LD   = VERDE_VIVO                 # vector del lado derecho: verde vivo

# --- El ejemplo: la matriz de coeficientes del libro (Sección 7.1) con otro lado derecho (decisión 3) ---
VARS    = ["x", "y", "z"]
A_FILAS = [[1, 1, -2], [1, -2, 1], [-2, 1, 1]]
B_LD    = [1, -2, 1]
A_COLS  = [list(c) for c in zip(*A_FILAS)]
SOL1, SOL2 = [1, 2, 1], [0, 1, 0]       # dos soluciones
ECS = [([(a, v) for a, v in zip(f, VARS)], b) for f, b in zip(A_FILAS, B_LD)]
REORDEN = [(1, [0, 2, 1]), (0, [1, 0, 2]), (2, [2, 1, 0])]     # (ecuación de origen, orden de sus sumandos)
ECS2 = [([ECS[i][0][j] for j in js], ECS[i][1]) for i, js in REORDEN]


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


assert por(A_COLS, SOL1) == B_LD and por(A_COLS, SOL2) == B_LD and A_COLS[1] == B_LD


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def vector_col(valores, color=WHITE, escala=0.8, v_buff=0.62):
    """Un vector numérico en columna, entre paréntesis (L02-V06)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def vector_inc(letras=VARS, escala=0.8, v_buff=0.62):
    """El vector de incógnitas, en columna y en azul."""
    v = Matrix([[x] for x in letras], v_buff=v_buff, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(COLOR_X)
    return v.scale(escala)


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
    if mobs:
        escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def nombra(escena, pasos, factor=1.25):
    """Indicación sostenida de varias cosas dentro de una locución: pasos = [(marca, [objetos]), ...]. En cada marca
    crecen (con su color) los objetos de ese paso y vuelven a su tamaño los del anterior. Devuelve (objetos, copias)
    del último paso, para soltarlo al acabar la frase: suelta(escena, *ultimo)."""
    mobs, antes = [], []
    for marca, nuevos in pasos:
        escena.wait_until_bookmark(marca)
        vuelven = [Transform(x, a) for x, a in zip(mobs, antes)]
        mobs = list(nuevos); antes = [x.copy() for x in mobs]
        escena.play(*vuelven, *[x.animate.scale(factor) for x in mobs], run_time=0.25)
    return mobs, antes


def franja(mob, color=COLOR_ESCALAR, buff=0.12):
    """Franja translúcida sobre un objeto cualquiera (una ecuación, un vector, una columna de incógnitas)."""
    return Rectangle(width=mob.width + 2*buff, height=mob.height + 2*buff, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to(mob)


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


# --- Sistemas de ecuaciones escritos a partir de sus coeficientes ---
def _termino(j, a):
    """El signo (u operador) y las cifras del término j, de coeficiente a."""
    assert a != 0
    signo = ("-" if a < 0 else "") if j == 0 else ("-" if a < 0 else "+")
    return signo, ("" if abs(a) == 1 else str(abs(a)))


def _lado(terminos):
    """Las celdas del lado izquierdo de una ecuación y, por término, (glifos del signo, glifos de las cifras)."""
    celdas, info = [], []
    for j, (a, v) in enumerate(terminos):
        s, d = _termino(j, a)
        celdas += [s + d + v] if j == 0 else [s, d + v]
        info.append((len(s), len(d)))
    return celdas, info


def _izq(m, g, k, info):
    """Reparte los glifos de un lado izquierdo, que empieza en el glifo k; devuelve el índice siguiente."""
    k0, sig, dig, var = k, [], [], []
    for s, d in info:
        sig.append(g[k:k+s]); k += s
        dig.append(g[k:k+d]); k += d
        var.append(g[k]); k += 1
    m.sig.append(sig); m.dig.append(dig); m.var.append(var); m.izq.append(g[k0:k])
    return k


def sistema(ecs, llave=True, vector=False, font_size=48):
    """Un sistema de ecuaciones (o una ecuación suelta, con llave=False) en una sola MathTex, con las incógnitas en
    columnas. ecs = [(términos, lado derecho), ...] y términos = [(coeficiente, variable), ...]. Con vector=True, el
    vector de los lados izquierdos igualado al vector de los lados derechos. Reparte los glifos en .llave, .sig,
    .dig, .var, .izq, .ig, .ld (y .par, los cuatro paréntesis, si vector)."""
    lados = [_lado(t) for t, _ in ecs]
    n, bs = len(ecs[0][0]), [str(b) for _, b in ecs]
    cols = "rc"*(n - 1) + "r"
    if vector:
        cuerpo = (r"\left(\begin{array}{" + cols + "}" + r"\\ ".join("&".join(c) for c, _ in lados)
                  + r"\end{array}\right)=\left(\begin{array}{r}" + r"\\ ".join(bs) + r"\end{array}\right)")
    else:
        filas = r"\\ ".join("&".join(c + ["=", b]) for (c, _), b in zip(lados, bs))
        cuerpo = (r"\left\{" if llave else "") + r"\begin{array}{" + cols + "cr}" + filas + r"\end{array}" + (r"\right." if llave else "")
    m = MathTex(r"{\arraycolsep=2pt " + cuerpo + "}", tex_template=myTemplate, font_size=font_size)
    g = m[0]
    contenido = sum(s + d + 1 for _, info in lados for s, d in info) + sum(len(b) for b in bs) + (1 if vector else len(ecs))
    resto = len(g) - contenido              # glifos de la llave o de los cuatro paréntesis
    m.coefs = [[a for a, _ in t] for t, _ in ecs]
    m.sig, m.dig, m.var, m.izq, m.ld = [], [], [], [], []
    if vector:
        d = resto // 4
        assert d >= 1 and resto == 4*d, (len(g), contenido)
        m.par, k = [g[0:d]], d
        for _, info in lados:
            k = _izq(m, g, k, info)
        m.par.append(g[k:k+d]); k += d
        m.ig = g[k]; k += 1
        m.par.append(g[k:k+d]); k += d
        for b in bs:
            m.ld.append(g[k:k+len(b)]); k += len(b)
        m.par.append(g[k:k+d]); k += d
    else:
        assert (resto >= 1) if llave else (resto == 0), (len(g), contenido)
        m.llave, m.ig, k = g[0:resto], [], resto
        for (_, info), b in zip(lados, bs):
            k = _izq(m, g, k, info)
            m.ig.append(g[k]); k += 1
            m.ld.append(g[k:k+len(b)]); k += len(b)
    assert k == len(g)
    for vs in m.var:
        for v in vs:
            v.set_color(COLOR_X)
    return m


def coef(S, i, j):
    """Los glifos del coeficiente del término j de la ecuación i: su signo menos, si lo tiene, y sus cifras
    (ninguno si el coeficiente es 1)."""
    return VGroup(*(S.sig[i][j] if S.coefs[i][j] < 0 else []), *S.dig[i][j])


def ecuacion(S, i):
    """Todos los glifos de la ecuación i de un sistema."""
    return VGroup(*S.izq[i], S.ig[i], *S.ld[i])


def variables(S):
    """Todas las incógnitas de un sistema, glifo a glifo."""
    return [v for vs in S.var for v in vs]


def sustituida(terminos, b, valores, font_size=44):
    """La igualdad numérica que queda al reemplazar cada variable por su valor (valores: diccionario; los valores,
    en azul): 1+2-2·1=1. Glifos en .sig, .dig, .pto, .val (por término), .ig y .ld."""
    tex, plan = "", []
    for j, (a, v) in enumerate(terminos):
        s, d = _termino(j, a)
        val = str(valores[v]); assert valores[v] >= 0
        tex += s + d + (r"\cdot " if d else "") + val
        plan.append((len(s), len(d), 1 if d else 0, len(val)))
    m = tx(tex + "=" + str(b), font_size=font_size)
    g, k = m[0], 0
    m.sig, m.dig, m.pto, m.val = [], [], [], []
    for s, d, p, w in plan:
        m.sig.append(g[k:k+s]); k += s
        m.dig.append(g[k:k+d]); k += d
        m.pto.append(g[k:k+p]); k += p
        m.val.append(g[k:k+w].set_color(COLOR_X)); k += w
    m.ig, m.ld = g[k], g[k+1:]
    assert len(m.ld) == len(str(b)), (tex, len(g))
    return m


def anims_sustitucion(S, i, L):
    """La igualdad L (de sustituida) nace de la ecuación i de S: signos, cifras, igual y lado derecho se copian, y
    cada variable se convierte en su valor."""
    an = []
    for j in range(len(L.val)):
        for o, d in ((S.sig[i][j], L.sig[j]), (S.dig[i][j], L.dig[j])):
            if len(d):
                an.append(TransformFromCopy(o, d))
        if len(L.pto[j]):
            an.append(FadeIn(L.pto[j]))
        an.append(TransformFromCopy(S.var[i][j], L.val[j]))
    return an + [TransformFromCopy(S.ig[i], L.ig), TransformFromCopy(S.ld[i], L.ld)]


def anims_reorden(S, S2, reorden):
    """El sistema S2 nace de S: reorden[i2] = (ecuación de S de la que sale la ecuación i2, orden de sus sumandos)."""
    an = [TransformFromCopy(S.llave, S2.llave)]
    for i2, (i, js) in enumerate(reorden):
        for j2, j in enumerate(js):
            an.append(TransformFromCopy(S.var[i][j], S2.var[i2][j2]))
            if len(S2.dig[i2][j2]):
                an.append(TransformFromCopy(S.dig[i][j], S2.dig[i2][j2]))
            if len(S2.sig[i2][j2]):   # un «+» que antes no se escribía, aparece
                an.append(TransformFromCopy(S.sig[i][j], S2.sig[i2][j2]) if len(S.sig[i][j]) else FadeIn(S2.sig[i2][j2]))
        an += [TransformFromCopy(S.ig[i], S2.ig[i2]), TransformFromCopy(S.ld[i], S2.ld[i2])]
    return an


def ec_matricial(centro, escala=0.8):
    """La igualdad del ejemplo con números: la matriz de coeficientes, el vector de incógnitas, el igual y el vector
    del lado derecho, en fila y centrados en `centro`."""
    MA, VX, IG, VB = matriz(A_COLS, escala=escala), vector_inc(escala=escala), tx("=", font_size=60*escala), vector_col(B_LD, escala=escala)
    fila([MA, VX, IG, VB], pegados=(0,)).move_to(centro)
    return MA, VX, IG, VB


def combinacion(y, escala=0.8):
    """La combinación lineal de las columnas de la matriz del ejemplo, cada una con su incógnita a la derecha,
    igualada al vector del lado derecho: (columnas, incógnitas, signos más, igual, vector)."""
    cols = [vector_col(c, escala=escala) for c in A_COLS]
    ks = [tx(v, COLOR_X) for v in VARS]
    mas, ig, vb = [tx("+"), tx("+")], tx("="), vector_col(B_LD, escala=escala)
    fila([cols[0], ks[0], mas[0], cols[1], ks[1], mas[1], cols[2], ks[2], ig, vb], pegados=(0, 3, 6)).move_to([0, y, 0])
    return cols, ks, mas, ig, vb


def etiqueta(letra, color, nombres, arriba=False, font_size=28):
    """La letra de una pieza y, en dos líneas, su nombre, con su color. Se coloca bajo la pieza (o sobre ella, y
    entonces la letra queda abajo, junto a la pieza). [0] es la letra y [1] el nombre."""
    l = tx(letra, color, 44)
    n = VGroup(*[Tex(t, font_size=font_size).set_color(color) for t in nombres]).arrange(DOWN, buff=0.08)
    g = VGroup(l, n)
    n.next_to(l, UP if arriba else DOWN, buff=0.14)
    return g


def sel_ab(font_size=72):
    """La ecuación matricial A x = b, con los colores de la lección: [0][0] A, [0][1] x, [0][2] =, [0][3] b."""
    return colorea(tx(r"\Mat{A}\Vect{x}=\Vect{b}", font_size=font_size), {0: COLOR_MA, 1: COLOR_X, 3: COLOR_LD}, 4)


def comb_general(font_size=48):
    """A|1 x_1 + ... + A|n x_n = b (17 glifos: A | 1 x 1 + · · · + A | n x n = b)."""
    return colorea(tx(r"\VectC{A}{1}x_1+\cdots+\VectC{A}{n}x_n=\Vect{b}", font_size=font_size),
                   {0: COLOR_MA, (3, 5): COLOR_X, 10: COLOR_MA, (13, 15): COLOR_X, 16: COLOR_LD}, 17)


def rotulo_resolver(font_size=34):
    """«Resolver el sistema: encontrar el conjunto de todas sus soluciones», con «conjunto» en el color de los conjuntos."""
    r = Tex(tr(r"\textbf{Resolver} el sistema: encontrar el ", r"\textbf{Solving} the system: finding the "),
            tr("conjunto", "set"), tr(" de todas sus soluciones", " of all its solutions"), font_size=font_size)
    r[1].set_color(COLOR_CONJ)
    return r

class L07_V01_SistemasDeEcuaciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        SEL = sel_ab(font_size=96).move_to([0, -0.3, 0])
        
        with self.voiceover(text=tr("""Con este vídeo empieza la lección siete. Veremos los sistemas de ecuaciones lineales, <bookmark mark='m'/> y los escribiremos con una matriz y dos vectores.""",
                                    """This video begins lecture seven. We will look at systems of linear equations, <bookmark mark='m'/> and we will write them with a matrix and two vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("m")
            self.play(FadeIn(SEL), run_time=0.8)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Ecuaciones lineales", "Linear equations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E1 = sistema([ECS[0]], llave=False, font_size=56).move_to([0, 2.1, 0])
        E1c = colorea(tx(r"1x+1y+(-2)z=1", font_size=56), {1: COLOR_X, 4: COLOR_X, 10: COLOR_X}, 13).move_to([0, 1.1, 0])
        # glifos de E1c: 0 1, 1 x, 2 +, 3 1, 4 y, 5 +, 6 (, 7 -, 8 2, 9 ), 10 z, 11 =, 12 1
        coefs1 = [E1c[0][0:1], E1c[0][3:4], E1c[0][6:10]]
        GEN = colorea(tx(r"a_1x_1+\cdots+a_nx_n=b", font_size=56),
                      {(0, 2): COLOR_MA, (2, 4): COLOR_X, (9, 11): COLOR_MA, (11, 13): COLOR_X, 14: COLOR_LD}, 15).move_to([0, -0.25, 0])
        ASG = colorea(tx(r"x=1,\quad y=2,\quad z=1", font_size=48), {k: COLOR_X for k in (0, 2, 4, 6, 8, 10)}, 11).move_to([0, -1.65, 0])
        S1 = sustituida(ECS[0][0], ECS[0][1], dict(zip(VARS, SOL1)), font_size=56).move_to([0, -2.7, 0])
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo. <bookmark mark='e'/> En esta ecuación hay tres variables: <bookmark mark='v'/> son letras que esperan ser reemplazadas por números.""",
                                    """Let us start with an example. <bookmark mark='e'/> This equation has three variables: <bookmark mark='v'/> they are letters waiting to be replaced by numbers.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E1), run_time=0.6)
            self.wait_until_bookmark("v")
            antes = destaca(self, E1.var[0])
        suelta(self, E1.var[0], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Cada variable está multiplicada por un número, que es su coeficiente: <bookmark mark='c'/> aquí son uno, uno y menos dos. Los productos se suman, <bookmark mark='b'/> y la suma es igual al número de la derecha.""",
                                    """Each variable is multiplied by a number, which is its coefficient: <bookmark mark='c'/> here they are one, one and minus two. The products are added, <bookmark mark='b'/> and the sum is equal to the number on the right.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(TransformFromCopy(E1.var[0][0], E1c[0][1]), TransformFromCopy(E1.sig[0][1], E1c[0][2:3]),
                      TransformFromCopy(E1.var[0][1], E1c[0][4]), TransformFromCopy(E1.sig[0][2], E1c[0][7:8]),
                      TransformFromCopy(E1.dig[0][2], E1c[0][8:9]), TransformFromCopy(E1.var[0][2], E1c[0][10]),
                      TransformFromCopy(E1.ig[0], E1c[0][11]), TransformFromCopy(E1.ld[0], E1c[0][12:13]),
                      *[FadeIn(E1c[0][k]) for k in (0, 3, 5, 6, 9)], run_time=0.9)
            self.remove(*E1c[0]); self.add(E1c)
            antes = resalta(self, coefs1, factor=1.2)
            self.wait_until_bookmark("b")
            suelta(self, coefs1, antes)
            derecha = [E1.ld[0], E1c[0][12:13]]
            antes = resalta(self, derecha)
        suelta(self, derecha, antes)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Las ecuaciones <bookmark mark='g'/> que se pueden escribir de esta forma se llaman ecuaciones lineales. <bookmark mark='a'/> Los coeficientes <bookmark mark='b'/> y el número de la derecha son números fijos, <bookmark mark='x'/> y las variables se distinguen por su subíndice.""",
                                    """The equations <bookmark mark='g'/> that can be written in this form are called linear equations. <bookmark mark='a'/> The coefficients <bookmark mark='b'/> and the number on the right are fixed numbers, <bookmark mark='x'/> and the variables are told apart by their subscript.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(GEN), run_time=0.6)
            ultimo = nombra(self, [("a", [GEN[0][0:2], GEN[0][9:11]]), ("b", [GEN[0][14:15]]), ("x", [GEN[0][2:4], GEN[0][11:13]])])
        suelta(self, *ultimo)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Una solución de la ecuación es una lista de números que, puestos en el lugar de las variables, hace cierta la igualdad. <bookmark mark='s'/> Con estos tres números, por ejemplo, <bookmark mark='k'/> la igualdad se cumple.""",
                                    """A solution of the equation is a list of numbers that, put in the place of the variables, makes the equality true. <bookmark mark='s'/> With these three numbers, for example, <bookmark mark='k'/> the equality holds.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(ASG), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(*anims_sustitucion(E1, 0, S1), run_time=1.2)
            self.remove(*S1[0]); self.add(S1)
        self.wait(1.6)   # un respiro para comprobarlo, y entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sistemas de ecuaciones lineales", "Systems of linear equations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = sistema(ECS, font_size=48).move_to([-3.5, 0.5, 0])
        ASG = colorea(tx(r"x=1,\quad y=2,\quad z=1", font_size=44), {k: COLOR_X for k in (0, 2, 4, 6, 8, 10)}, 11).move_to([3.3, 2.2, 0])
        Ls = [sustituida(t, b, dict(zip(VARS, SOL1)), font_size=44) for t, b in ECS]
        for i, L in enumerate(Ls):     # los iguales en columna, cada igualdad a la altura de su ecuación
            L.shift(np.array([4.0, S.ig[i].get_y(), 0]) - L.ig.get_center())
        S2 = sistema(ECS2, font_size=48).move_to([3.5, 0.5, 0])
        mismo = Tex(tr("el mismo sistema", "the same system"), font_size=34).set_color(GRAY_A).next_to(S2, DOWN, buff=0.45)
        frs = [franja(ecuacion(S, i), buff=0.08) for i in range(3)]
        
        with self.voiceover(text=tr("""Un sistema de ecuaciones lineales <bookmark mark='s'/> es una colección de ecuaciones lineales con las mismas variables. <bookmark mark='e'/> Este tiene tres ecuaciones <bookmark mark='v'/> y tres variables, que también se llaman incógnitas.""",
                                    """A system of linear equations <bookmark mark='s'/> is a collection of linear equations with the same variables. <bookmark mark='e'/> This one has three equations <bookmark mark='v'/> and three variables, which are also called unknowns.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(LaggedStart(*[FadeIn(f) for f in frs], lag_ratio=0.5), run_time=0.9)
            self.wait_until_bookmark("v")
            self.play(*[FadeOut(f) for f in frs], run_time=0.25)
            antes = destaca(self, variables(S))
        suelta(self, variables(S), antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La llave <bookmark mark='l'/> indica que cada incógnita se reemplaza por el mismo número en todas las ecuaciones.""",
                                    """The brace <bookmark mark='l'/> indicates that each unknown is replaced by the same number in all the equations.""")) as tracker:
            self.wait_until_bookmark("l")
            antes = resalta(self, [S.llave], factor=1.1)
        suelta(self, [S.llave], antes)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Una solución del sistema es una lista de números <bookmark mark='a'/> que hace ciertas todas las ecuaciones a la vez. <bookmark mark='c'/> Con esta lista se cumplen las tres.""",
                                    """A solution of the system is a list of numbers <bookmark mark='a'/> that makes all the equations true at once. <bookmark mark='c'/> With this list, all three hold.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ASG), run_time=0.6)
            self.wait_until_bookmark("c")
            for i, L in enumerate(Ls):
                self.play(*anims_sustitucion(S, i, L), run_time=0.7)
                self.remove(*L[0]); self.add(L)
        self.wait(1.4)   # un respiro para comprobarlo
        
        with self.voiceover(text=tr("""En esta escritura no hay un orden. <bookmark mark='o'/> Podemos cambiar de sitio las ecuaciones, y también los sumandos de cada una, <bookmark mark='m'/> y el sistema sigue siendo el mismo.""",
                                    """This way of writing has no order. <bookmark mark='o'/> We can move the equations around, and also the terms of each one, <bookmark mark='m'/> and the system is still the same.""")) as tracker:
            self.play(FadeOut(ASG), *[FadeOut(L) for L in Ls], run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(*anims_reorden(S, S2, REORDEN), run_time=2.2)
            self.remove(*S2[0]); self.add(S2)
            self.wait_until_bookmark("m")
            self.play(FadeIn(mismo), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa libertad no ayuda a trabajar con los sistemas. Por eso vamos a escribirlos de otra manera.""",
                                    """That freedom does not help when working with systems. That is why we are going to write them in another way.""")) as tracker:
            pass
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Notación matricial", "Matrix notation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = sistema(ECS, font_size=44).move_to([-4.1, 0.5, 0])
        MA, VX, IG, VB = ec_matricial([3.0, 0.5, 0])
        eA = etiqueta(r"\Mat{A}", COLOR_MA, tr(("matriz de", "coeficientes"), ("coefficient", "matrix")))
        eA.shift(MA.get_bottom() + 0.3*DOWN - eA.get_top())
        eX = etiqueta(r"\Vect{x}", COLOR_X, tr(("vector de", "incógnitas"), ("vector of", "unknowns")), arriba=True)
        eX.shift(VX.get_top() + 0.25*UP - eX.get_bottom())
        eB = etiqueta(r"\Vect{b}", COLOR_LD, tr(("vector del", "lado derecho"), ("right-hand", "side vector")))
        eB.shift(VB.get_bottom() + 0.3*DOWN - eB.get_top())
        SEL = sel_ab(font_size=80).move_to([3.0, -2.85, 0])
        
        with self.voiceover(text=tr("""Volvamos al sistema del ejemplo, <bookmark mark='o'/> y fijemos un orden para sus incógnitas. <bookmark mark='x'/> Con ellas, en ese orden, formamos el vector de incógnitas.""",
                                    """Let us go back to the system of the example, <bookmark mark='o'/> and fix an order for its unknowns. <bookmark mark='x'/> With them, in that order, we form the vector of unknowns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=1.0)
            self.wait_until_bookmark("o")
            antes = destaca(self, variables(S))
            self.wait_until_bookmark("x")
            suelta(self, variables(S), antes)
            self.play(FadeIn(VX.get_brackets()), *[TransformFromCopy(S.var[0][j], VX.get_entries()[j]) for j in range(3)],
                      FadeIn(eX), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Fijemos también el orden de las ecuaciones. Con los coeficientes de la primera <bookmark mark='f0'/> formamos la primera fila de una matriz; <bookmark mark='f1'/> con los de la segunda, la segunda fila; <bookmark mark='f2'/> y con los de la tercera, la tercera.""",
                                    """Let us also fix the order of the equations. With the coefficients of the first one <bookmark mark='f0'/> we form the first row of a matrix; <bookmark mark='f1'/> with those of the second one, the second row; <bookmark mark='f2'/> and with those of the third one, the third.""")) as tracker:
            fe, fm = franja(S.izq[0], buff=0.08), franja_fila(MA, 0)
            for i in range(3):
                self.wait_until_bookmark(f"f{i}")
                viajan = []
                for j in range(3):
                    c, ent = coef(S, i, j), MA.get_rows()[i][j]
                    # un uno que no está escrito aparece junto a su incógnita y viaja desde ella
                    viajan.append(TransformFromCopy(c, ent) if len(c) else FadeIn(ent, target_position=S.var[i][j].get_center()))
                if i == 0:
                    self.play(FadeIn(fe), FadeIn(fm), FadeIn(MA.get_brackets()), *viajan, run_time=1.1)
                else:
                    self.play(fe.animate.become(franja(S.izq[i], buff=0.08)), fm.animate.become(franja_fila(MA, i)), *viajan, run_time=1.1)
            self.wait(0.5)
            self.play(FadeOut(fe), FadeOut(fm), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esta matriz <bookmark mark='m'/> es la matriz de coeficientes. <bookmark mark='f'/> Cada fila corresponde a una ecuación, <bookmark mark='c'/> y cada columna a una incógnita.""",
                                    """This matrix <bookmark mark='m'/> is the coefficient matrix. <bookmark mark='f'/> Each row corresponds to an equation, <bookmark mark='c'/> and each column to an unknown.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(eA), run_time=0.5)
            self.wait_until_bookmark("f")
            fe, fm = franja(ecuacion(S, 0), buff=0.08), franja_fila(MA, 0)
            self.play(FadeIn(fe), FadeIn(fm), run_time=0.3)
            self.wait_until_bookmark("c")
            fx = franja(VGroup(*[S.var[i][0] for i in range(3)], *coef(S, 2, 0)), buff=0.08)
            fc = franja_columna(MA, 0)
            self.play(FadeOut(fe), FadeOut(fm), FadeIn(fx), FadeIn(fc), run_time=0.3)
        self.play(FadeOut(fx), FadeOut(fc), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y con los números de la derecha, <bookmark mark='b'/> en el orden de las ecuaciones, formamos el vector del lado derecho.""",
                                    """And with the numbers on the right, <bookmark mark='b'/> in the order of the equations, we form the right-hand side vector.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(IG), FadeIn(VB.get_brackets()), *[TransformFromCopy(S.ld[i], VB.get_entries()[i]) for i in range(3)],
                      FadeIn(eB), run_time=1.0)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Con estas tres piezas, el sistema entero <bookmark mark='e'/> se escribe con una sola igualdad: <bookmark mark='A'/> la matriz de coeficientes, por <bookmark mark='x'/> el vector de incógnitas, es igual <bookmark mark='b'/> al vector del lado derecho.""",
                                    """With these three pieces, the whole system <bookmark mark='e'/> is written as a single equality: <bookmark mark='A'/> the coefficient matrix, times <bookmark mark='x'/> the vector of unknowns, is equal <bookmark mark='b'/> to the right-hand side vector.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(TransformFromCopy(eA[0][0][0], SEL[0][0]), TransformFromCopy(eX[0][0][0], SEL[0][1]),
                      TransformFromCopy(eB[0][0][0], SEL[0][3]), FadeIn(SEL[0][2]), run_time=0.9)
            self.remove(*SEL[0]); self.add(SEL)
            ultimo = nombra(self, [("A", [SEL[0][0], eA]), ("x", [SEL[0][1], eX]), ("b", [SEL[0][3], eB])], factor=1.2)
        suelta(self, *ultimo)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Componente a componente", "Component by component"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA, VX, IG, VB = ec_matricial([0, 1.8, 0], escala=0.68)
        PF = sistema(ECS, vector=True, font_size=44).move_to([0, -0.45, 0])
        S = sistema(ECS, font_size=44).move_to(PF)
        S.shift(PF.var[0][0].get_center() - S.var[0][0].get_center() + 0.3*RIGHT)
        G1 = colorea(tx(r"\Mat{A}\in\R[m\times n]", font_size=42), {0: COLOR_MA}, 6)
        G2 = colorea(tx(r"\Vect{b}\in\R[m]", font_size=42), {0: COLOR_LD}, 4)
        VGroup(G1, G2).arrange(RIGHT, buff=1.2).move_to([0, -2.2, 0])
        G3 = sel_ab(font_size=48)
        T = Tex(r"$m$", tr(" ecuaciones,", " equations,"), r" $n$", tr(" incógnitas", " unknowns"), font_size=42)
        VGroup(G3, T).arrange(RIGHT, buff=0.9).move_to([0, -3.05, 0])
        
        with self.voiceover(text=tr("""Veamos que esta igualdad dice lo mismo que el sistema. Ya sabemos que cada componente del producto de una matriz por un vector <bookmark mark='r'/> es el producto punto de una fila de la matriz por el vector.""",
                                    """Let us see that this equality says the same as the system. We already know that each component of the product of a matrix by a vector <bookmark mark='r'/> is the dot product of a row of the matrix and the vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(VB), run_time=1.0)
            self.wait_until_bookmark("r")
            fm, fv = franja_fila(MA, 0), franja(VX.get_entries(), buff=0.1)
            self.play(FadeIn(fm), FadeIn(fv), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con la primera fila <bookmark mark='f0'/> obtenemos el lado izquierdo de la primera ecuación; <bookmark mark='f1'/> con la segunda, el de la segunda; <bookmark mark='f2'/> y con la tercera, el de la tercera.""",
                                    """With the first row <bookmark mark='f0'/> we get the left-hand side of the first equation; <bookmark mark='f1'/> with the second row, that of the second one; <bookmark mark='f2'/> and with the third row, that of the third.""")) as tracker:
            for i in range(3):
                self.wait_until_bookmark(f"f{i}")
                nacen = []
                for j in range(3):
                    c = coef(PF, i, j)
                    if len(c):     # el coeficiente baja desde la fila de la matriz (un uno no se escribe)
                        nacen.append(TransformFromCopy(MA.get_rows()[i][j], c))
                    if len(PF.sig[i][j]) and PF.coefs[i][j] > 0:
                        nacen.append(FadeIn(PF.sig[i][j]))
                    nacen.append(TransformFromCopy(VX.get_entries()[j], PF.var[i][j]))
                extra = [FadeIn(PF.par[0]), FadeIn(PF.par[1])] if i == 0 else [fm.animate.become(franja_fila(MA, i))]
                self.play(*extra, *nacen, run_time=1.0)
            self.wait(0.4)
            self.play(FadeOut(fm), FadeOut(fv), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El producto <bookmark mark='b'/> es igual al vector del lado derecho, y dos vectores son iguales si lo son <bookmark mark='c'/> componente a componente: <bookmark mark='s'/> son las tres ecuaciones del sistema.""",
                                    """The product <bookmark mark='b'/> is equal to the right-hand side vector, and two vectors are equal if they are equal <bookmark mark='c'/> component by component: <bookmark mark='s'/> these are the three equations of the system.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(PF.ig), FadeIn(PF.par[2]), FadeIn(PF.par[3]),
                      *[TransformFromCopy(VB.get_entries()[i], PF.ld[i]) for i in range(3)], run_time=0.9)
            self.wait_until_bookmark("c")
            frs = [franja(VGroup(*PF.izq[i], *PF.ld[i]), buff=0.06) for i in range(3)]
            self.play(LaggedStart(*[FadeIn(f) for f in frs], lag_ratio=0.5), run_time=1.0)
            self.wait_until_bookmark("s")
            # el vector de productos se convierte en el sistema: se van los paréntesis, entra la llave y cada fila recibe su igual
            self.play(*[FadeOut(f) for f in frs], *[FadeOut(p) for p in PF.par],
                      *[ReplacementTransform(PF.izq[i], S.izq[i]) for i in range(3)],
                      *[ReplacementTransform(PF.ld[i], S.ld[i]) for i in range(3)],
                      ReplacementTransform(PF.ig, S.ig[1]), FadeIn(S.ig[0]), FadeIn(S.ig[2]), FadeIn(S.llave), run_time=1.3)
            self.remove(*PF[0], *S[0]); self.add(S)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='A'/> una matriz, <bookmark mark='b'/> y un vector con tantas componentes como filas tiene la matriz, definen <bookmark mark='e'/> un sistema de ecuaciones lineales, con una ecuación por cada fila, <bookmark mark='i'/> y una incógnita por cada columna.""",
                                    """So, <bookmark mark='A'/> a matrix, <bookmark mark='b'/> and a vector with as many components as the matrix has rows, define <bookmark mark='e'/> a system of linear equations, with one equation for each row, <bookmark mark='i'/> and one unknown for each column.""")) as tracker:
            self.wait_until_bookmark("A")
            self.play(FadeIn(G1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(G2), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(G3), FadeIn(T[0:2]), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(T[2:]), run_time=0.5)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una combinación lineal de las columnas", "A linear combination of the columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA, VX, IG, VB = ec_matricial([0, 1.7, 0], escala=0.68)
        cols, ks, mas, ig, vb = combinacion(-0.75)
        GENC = comb_general(font_size=50).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""Hay otra manera de leer la misma igualdad. Por la definición del producto de una matriz por un vector, <bookmark mark='c'/> el lado izquierdo es una combinación lineal de las columnas de la matriz: <bookmark mark='k'/> cada columna, multiplicada por una incógnita.""",
                                    """There is another way of reading the same equality. By the definition of the product of a matrix by a vector, <bookmark mark='c'/> the left-hand side is a linear combination of the columns of the matrix: <bookmark mark='k'/> each column, multiplied by one unknown.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(VB), run_time=1.0)
            self.wait_until_bookmark("c")
            fc = franja_columna(MA, 0)
            for j in range(3):
                self.play(FadeIn(fc) if j == 0 else fc.animate.become(franja_columna(MA, j)), FadeIn(cols[j].get_brackets()),
                          *[TransformFromCopy(MA.get_columns()[j][i], cols[j].get_entries()[i]) for i in range(3)], run_time=0.8)
            self.play(FadeOut(fc), run_time=0.3)
            self.wait_until_bookmark("k")
            self.play(*[TransformFromCopy(VX.get_entries()[j], ks[j]) for j in range(3)], *[FadeIn(m) for m in mas], run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El sistema pide que esa combinación <bookmark mark='b'/> sea igual al vector del lado derecho.""",
                                    """The system asks for that combination <bookmark mark='b'/> to be equal to the right-hand side vector.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(ig), TransformFromCopy(VB, vb), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Lo mismo ocurre con cualquier sistema: <bookmark mark='g'/> cada columna de la matriz de coeficientes va multiplicada por <bookmark mark='x'/> una componente del vector de incógnitas.""",
                                    """The same happens with any system: <bookmark mark='g'/> each column of the coefficient matrix is multiplied by <bookmark mark='x'/> one component of the vector of unknowns.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(GENC), run_time=0.6)
            antes = destaca(self, [GENC[0][0:3], GENC[0][10:13]], factor=1.2)
            self.wait_until_bookmark("x")
            suelta(self, [GENC[0][0:3], GENC[0][10:13]], antes)
            equis = [GENC[0][3:5], GENC[0][13:15]]
            antes = destaca(self, equis, factor=1.2)
        suelta(self, equis, antes)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Soluciones del sistema", "Solutions of the system"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA, VX, IG, VB = ec_matricial([0, 1.7, 0], escala=0.68)
        cols, ks, mas, ig, vb = combinacion(-0.75)
        ents = list(VX.get_entries())
        def numeros(sol):
            """Los números de una solución, en azul, en el sitio de las incógnitas: en el vector y en la combinación."""
            return ([tx(str(v), COLOR_X).scale(0.68).move_to(e) for v, e in zip(sol, ents)],
                    [tx(str(v), COLOR_X).move_to(k) for v, k in zip(sol, ks)])
        RES = rotulo_resolver().move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Una solución del sistema es un vector que, puesto en el lugar del vector de incógnitas, hace cierta la igualdad.""",
                                    """A solution of the system is a vector that, put in the place of the vector of unknowns, makes the equality true.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(VB),
                      *[FadeIn(x) for x in (*cols, *ks, *mas, ig, vb)], run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Este vector, <bookmark mark='s'/> por ejemplo, es una solución: <bookmark mark='k'/> con sus componentes, la combinación lineal de las columnas da el vector del lado derecho.""",
                                    """This vector, <bookmark mark='s'/> for example, is a solution: <bookmark mark='k'/> with its components, the linear combination of the columns gives the right-hand side vector.""")) as tracker:
            arriba, abajo = numeros(SOL1)
            self.wait_until_bookmark("s")
            self.play(*[Transform(e, n) for e, n in zip(ents, arriba)], run_time=0.8)
            self.wait_until_bookmark("k")
            self.play(*[Transform(k, n) for k, n in zip(ks, abajo)], run_time=0.8)
        self.wait(1.6)   # un respiro para comprobarlo
        
        with self.voiceover(text=tr("""Este otro vector <bookmark mark='o'/> también es una solución: <bookmark mark='p'/> la segunda columna, sola, ya es el vector del lado derecho.""",
                                    """This other vector <bookmark mark='o'/> is also a solution: <bookmark mark='p'/> the second column, on its own, already is the right-hand side vector.""")) as tracker:
            arriba, abajo = numeros(SOL2)
            self.wait_until_bookmark("o")
            self.play(*[Transform(e, n) for e, n in zip(ents, arriba)], *[Transform(k, n) for k, n in zip(ks, abajo)], run_time=0.8)
            self.wait_until_bookmark("p")
            crecen, apagados = [cols[1], vb], [cols[0], ks[0], mas[0], mas[1], cols[2], ks[2]]
            antes = destaca(self, crecen, atenua=apagados, factor=1.12)
        self.wait(0.8)
        suelta(self, [*crecen, *apagados], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Un sistema puede tener más de una solución. Resolver un sistema <bookmark mark='r'/> es encontrar el conjunto de todas sus soluciones.""",
                                    """A system can have more than one solution. Solving a system <bookmark mark='r'/> means finding the set of all its solutions.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(RES), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        SEL = sel_ab(font_size=80).move_to([0, 2.15, 0])
        def pieza(letra, color, nombre_):
            t = Tex(letra, nombre_, tex_template=myTemplate, font_size=38)
            t[0].set_color(color)
            return t
        N = VGroup(pieza(r"$\Mat{A}$", COLOR_MA, tr(": matriz de coeficientes", ": coefficient matrix")),
                   pieza(r"$\Vect{x}$", COLOR_X, tr(": vector de incógnitas", ": vector of unknowns")),
                   pieza(r"$\Vect{b}$", COLOR_LD, tr(": vector del lado derecho", ": right-hand side vector")))
        N.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, 0.55, 0])
        GENC = comb_general(font_size=50).move_to([0, -1.3, 0])
        RES = rotulo_resolver().move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Resumamos. Un sistema de ecuaciones lineales <bookmark mark='e'/> se escribe con una matriz y dos vectores: <bookmark mark='A'/> la matriz de coeficientes, <bookmark mark='x'/> el vector de incógnitas, <bookmark mark='b'/> y el vector del lado derecho.""",
                                    """Let us sum up. A system of linear equations <bookmark mark='e'/> is written with a matrix and two vectors: <bookmark mark='A'/> the coefficient matrix, <bookmark mark='x'/> the vector of unknowns, <bookmark mark='b'/> and the right-hand side vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(SEL), run_time=0.6)
            for marca, n in zip("Axb", N):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(n), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su lado izquierdo <bookmark mark='c'/> es una combinación lineal de las columnas de la matriz. <bookmark mark='r'/> Y resolver el sistema es encontrar el conjunto de todas sus soluciones.""",
                                    """Its left-hand side <bookmark mark='c'/> is a linear combination of the columns of the matrix. <bookmark mark='r'/> And solving the system means finding the set of all its solutions.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(GENC), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(RES), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Para resolver los sistemas usaremos el método de eliminación de la lección cuatro. Si usted ya conoce otro método, déjelo a un lado por el momento.""",
                                    """To solve systems we will use the elimination method of lecture four. If you already know another method, set it aside for the moment.""")) as tracker:
            pass
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos los sistemas homogéneos: aquellos en los que el vector del lado derecho es un vector nulo.""",
                                    """In the next video we will look at homogeneous systems: those in which the right-hand side vector is a zero vector.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L07_V01_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L07_V01_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        SEL = sel_ab(font_size=96).move_to([0, -0.3, 0])
        
        with self.voiceover(text=tr("""Con este vídeo empieza la lección siete. Veremos los sistemas de ecuaciones lineales, <bookmark mark='m'/> y los escribiremos con una matriz y dos vectores.""",
                                    """This video begins lecture seven. We will look at systems of linear equations, <bookmark mark='m'/> and we will write them with a matrix and two vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("m")
            self.play(FadeIn(SEL), run_time=0.8)
        self.wait(1.4)   # entre escenas

class L07_V01_E02_EcuacionLineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Ecuaciones lineales", "Linear equations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E1 = sistema([ECS[0]], llave=False, font_size=56).move_to([0, 2.1, 0])
        E1c = colorea(tx(r"1x+1y+(-2)z=1", font_size=56), {1: COLOR_X, 4: COLOR_X, 10: COLOR_X}, 13).move_to([0, 1.1, 0])
        # glifos de E1c: 0 1, 1 x, 2 +, 3 1, 4 y, 5 +, 6 (, 7 -, 8 2, 9 ), 10 z, 11 =, 12 1
        coefs1 = [E1c[0][0:1], E1c[0][3:4], E1c[0][6:10]]
        GEN = colorea(tx(r"a_1x_1+\cdots+a_nx_n=b", font_size=56),
                      {(0, 2): COLOR_MA, (2, 4): COLOR_X, (9, 11): COLOR_MA, (11, 13): COLOR_X, 14: COLOR_LD}, 15).move_to([0, -0.25, 0])
        ASG = colorea(tx(r"x=1,\quad y=2,\quad z=1", font_size=48), {k: COLOR_X for k in (0, 2, 4, 6, 8, 10)}, 11).move_to([0, -1.65, 0])
        S1 = sustituida(ECS[0][0], ECS[0][1], dict(zip(VARS, SOL1)), font_size=56).move_to([0, -2.7, 0])
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo. <bookmark mark='e'/> En esta ecuación hay tres variables: <bookmark mark='v'/> son letras que esperan ser reemplazadas por números.""",
                                    """Let us start with an example. <bookmark mark='e'/> This equation has three variables: <bookmark mark='v'/> they are letters waiting to be replaced by numbers.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E1), run_time=0.6)
            self.wait_until_bookmark("v")
            antes = destaca(self, E1.var[0])
        suelta(self, E1.var[0], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Cada variable está multiplicada por un número, que es su coeficiente: <bookmark mark='c'/> aquí son uno, uno y menos dos. Los productos se suman, <bookmark mark='b'/> y la suma es igual al número de la derecha.""",
                                    """Each variable is multiplied by a number, which is its coefficient: <bookmark mark='c'/> here they are one, one and minus two. The products are added, <bookmark mark='b'/> and the sum is equal to the number on the right.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(TransformFromCopy(E1.var[0][0], E1c[0][1]), TransformFromCopy(E1.sig[0][1], E1c[0][2:3]),
                      TransformFromCopy(E1.var[0][1], E1c[0][4]), TransformFromCopy(E1.sig[0][2], E1c[0][7:8]),
                      TransformFromCopy(E1.dig[0][2], E1c[0][8:9]), TransformFromCopy(E1.var[0][2], E1c[0][10]),
                      TransformFromCopy(E1.ig[0], E1c[0][11]), TransformFromCopy(E1.ld[0], E1c[0][12:13]),
                      *[FadeIn(E1c[0][k]) for k in (0, 3, 5, 6, 9)], run_time=0.9)
            self.remove(*E1c[0]); self.add(E1c)
            antes = resalta(self, coefs1, factor=1.2)
            self.wait_until_bookmark("b")
            suelta(self, coefs1, antes)
            derecha = [E1.ld[0], E1c[0][12:13]]
            antes = resalta(self, derecha)
        suelta(self, derecha, antes)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Las ecuaciones <bookmark mark='g'/> que se pueden escribir de esta forma se llaman ecuaciones lineales. <bookmark mark='a'/> Los coeficientes <bookmark mark='b'/> y el número de la derecha son números fijos, <bookmark mark='x'/> y las variables se distinguen por su subíndice.""",
                                    """The equations <bookmark mark='g'/> that can be written in this form are called linear equations. <bookmark mark='a'/> The coefficients <bookmark mark='b'/> and the number on the right are fixed numbers, <bookmark mark='x'/> and the variables are told apart by their subscript.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(GEN), run_time=0.6)
            ultimo = nombra(self, [("a", [GEN[0][0:2], GEN[0][9:11]]), ("b", [GEN[0][14:15]]), ("x", [GEN[0][2:4], GEN[0][11:13]])])
        suelta(self, *ultimo)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Una solución de la ecuación es una lista de números que, puestos en el lugar de las variables, hace cierta la igualdad. <bookmark mark='s'/> Con estos tres números, por ejemplo, <bookmark mark='k'/> la igualdad se cumple.""",
                                    """A solution of the equation is a list of numbers that, put in the place of the variables, makes the equality true. <bookmark mark='s'/> With these three numbers, for example, <bookmark mark='k'/> the equality holds.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(ASG), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(*anims_sustitucion(E1, 0, S1), run_time=1.2)
            self.remove(*S1[0]); self.add(S1)
        self.wait(1.6)   # un respiro para comprobarlo, y entre escenas

class L07_V01_E03_Sistema(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sistemas de ecuaciones lineales", "Systems of linear equations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = sistema(ECS, font_size=48).move_to([-3.5, 0.5, 0])
        ASG = colorea(tx(r"x=1,\quad y=2,\quad z=1", font_size=44), {k: COLOR_X for k in (0, 2, 4, 6, 8, 10)}, 11).move_to([3.3, 2.2, 0])
        Ls = [sustituida(t, b, dict(zip(VARS, SOL1)), font_size=44) for t, b in ECS]
        for i, L in enumerate(Ls):     # los iguales en columna, cada igualdad a la altura de su ecuación
            L.shift(np.array([4.0, S.ig[i].get_y(), 0]) - L.ig.get_center())
        S2 = sistema(ECS2, font_size=48).move_to([3.5, 0.5, 0])
        mismo = Tex(tr("el mismo sistema", "the same system"), font_size=34).set_color(GRAY_A).next_to(S2, DOWN, buff=0.45)
        frs = [franja(ecuacion(S, i), buff=0.08) for i in range(3)]
        
        with self.voiceover(text=tr("""Un sistema de ecuaciones lineales <bookmark mark='s'/> es una colección de ecuaciones lineales con las mismas variables. <bookmark mark='e'/> Este tiene tres ecuaciones <bookmark mark='v'/> y tres variables, que también se llaman incógnitas.""",
                                    """A system of linear equations <bookmark mark='s'/> is a collection of linear equations with the same variables. <bookmark mark='e'/> This one has three equations <bookmark mark='v'/> and three variables, which are also called unknowns.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(LaggedStart(*[FadeIn(f) for f in frs], lag_ratio=0.5), run_time=0.9)
            self.wait_until_bookmark("v")
            self.play(*[FadeOut(f) for f in frs], run_time=0.25)
            antes = destaca(self, variables(S))
        suelta(self, variables(S), antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La llave <bookmark mark='l'/> indica que cada incógnita se reemplaza por el mismo número en todas las ecuaciones.""",
                                    """The brace <bookmark mark='l'/> indicates that each unknown is replaced by the same number in all the equations.""")) as tracker:
            self.wait_until_bookmark("l")
            antes = resalta(self, [S.llave], factor=1.1)
        suelta(self, [S.llave], antes)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Una solución del sistema es una lista de números <bookmark mark='a'/> que hace ciertas todas las ecuaciones a la vez. <bookmark mark='c'/> Con esta lista se cumplen las tres.""",
                                    """A solution of the system is a list of numbers <bookmark mark='a'/> that makes all the equations true at once. <bookmark mark='c'/> With this list, all three hold.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ASG), run_time=0.6)
            self.wait_until_bookmark("c")
            for i, L in enumerate(Ls):
                self.play(*anims_sustitucion(S, i, L), run_time=0.7)
                self.remove(*L[0]); self.add(L)
        self.wait(1.4)   # un respiro para comprobarlo
        
        with self.voiceover(text=tr("""En esta escritura no hay un orden. <bookmark mark='o'/> Podemos cambiar de sitio las ecuaciones, y también los sumandos de cada una, <bookmark mark='m'/> y el sistema sigue siendo el mismo.""",
                                    """This way of writing has no order. <bookmark mark='o'/> We can move the equations around, and also the terms of each one, <bookmark mark='m'/> and the system is still the same.""")) as tracker:
            self.play(FadeOut(ASG), *[FadeOut(L) for L in Ls], run_time=0.6)
            self.wait_until_bookmark("o")
            self.play(*anims_reorden(S, S2, REORDEN), run_time=2.2)
            self.remove(*S2[0]); self.add(S2)
            self.wait_until_bookmark("m")
            self.play(FadeIn(mismo), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa libertad no ayuda a trabajar con los sistemas. Por eso vamos a escribirlos de otra manera.""",
                                    """That freedom does not help when working with systems. That is why we are going to write them in another way.""")) as tracker:
            pass
        self.wait(1.4)   # entre escenas

class L07_V01_E04_NotacionMatricial(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Notación matricial", "Matrix notation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = sistema(ECS, font_size=44).move_to([-4.1, 0.5, 0])
        MA, VX, IG, VB = ec_matricial([3.0, 0.5, 0])
        eA = etiqueta(r"\Mat{A}", COLOR_MA, tr(("matriz de", "coeficientes"), ("coefficient", "matrix")))
        eA.shift(MA.get_bottom() + 0.3*DOWN - eA.get_top())
        eX = etiqueta(r"\Vect{x}", COLOR_X, tr(("vector de", "incógnitas"), ("vector of", "unknowns")), arriba=True)
        eX.shift(VX.get_top() + 0.25*UP - eX.get_bottom())
        eB = etiqueta(r"\Vect{b}", COLOR_LD, tr(("vector del", "lado derecho"), ("right-hand", "side vector")))
        eB.shift(VB.get_bottom() + 0.3*DOWN - eB.get_top())
        SEL = sel_ab(font_size=80).move_to([3.0, -2.85, 0])
        
        with self.voiceover(text=tr("""Volvamos al sistema del ejemplo, <bookmark mark='o'/> y fijemos un orden para sus incógnitas. <bookmark mark='x'/> Con ellas, en ese orden, formamos el vector de incógnitas.""",
                                    """Let us go back to the system of the example, <bookmark mark='o'/> and fix an order for its unknowns. <bookmark mark='x'/> With them, in that order, we form the vector of unknowns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=1.0)
            self.wait_until_bookmark("o")
            antes = destaca(self, variables(S))
            self.wait_until_bookmark("x")
            suelta(self, variables(S), antes)
            self.play(FadeIn(VX.get_brackets()), *[TransformFromCopy(S.var[0][j], VX.get_entries()[j]) for j in range(3)],
                      FadeIn(eX), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Fijemos también el orden de las ecuaciones. Con los coeficientes de la primera <bookmark mark='f0'/> formamos la primera fila de una matriz; <bookmark mark='f1'/> con los de la segunda, la segunda fila; <bookmark mark='f2'/> y con los de la tercera, la tercera.""",
                                    """Let us also fix the order of the equations. With the coefficients of the first one <bookmark mark='f0'/> we form the first row of a matrix; <bookmark mark='f1'/> with those of the second one, the second row; <bookmark mark='f2'/> and with those of the third one, the third.""")) as tracker:
            fe, fm = franja(S.izq[0], buff=0.08), franja_fila(MA, 0)
            for i in range(3):
                self.wait_until_bookmark(f"f{i}")
                viajan = []
                for j in range(3):
                    c, ent = coef(S, i, j), MA.get_rows()[i][j]
                    # un uno que no está escrito aparece junto a su incógnita y viaja desde ella
                    viajan.append(TransformFromCopy(c, ent) if len(c) else FadeIn(ent, target_position=S.var[i][j].get_center()))
                if i == 0:
                    self.play(FadeIn(fe), FadeIn(fm), FadeIn(MA.get_brackets()), *viajan, run_time=1.1)
                else:
                    self.play(fe.animate.become(franja(S.izq[i], buff=0.08)), fm.animate.become(franja_fila(MA, i)), *viajan, run_time=1.1)
            self.wait(0.5)
            self.play(FadeOut(fe), FadeOut(fm), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esta matriz <bookmark mark='m'/> es la matriz de coeficientes. <bookmark mark='f'/> Cada fila corresponde a una ecuación, <bookmark mark='c'/> y cada columna a una incógnita.""",
                                    """This matrix <bookmark mark='m'/> is the coefficient matrix. <bookmark mark='f'/> Each row corresponds to an equation, <bookmark mark='c'/> and each column to an unknown.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(eA), run_time=0.5)
            self.wait_until_bookmark("f")
            fe, fm = franja(ecuacion(S, 0), buff=0.08), franja_fila(MA, 0)
            self.play(FadeIn(fe), FadeIn(fm), run_time=0.3)
            self.wait_until_bookmark("c")
            fx = franja(VGroup(*[S.var[i][0] for i in range(3)], *coef(S, 2, 0)), buff=0.08)
            fc = franja_columna(MA, 0)
            self.play(FadeOut(fe), FadeOut(fm), FadeIn(fx), FadeIn(fc), run_time=0.3)
        self.play(FadeOut(fx), FadeOut(fc), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y con los números de la derecha, <bookmark mark='b'/> en el orden de las ecuaciones, formamos el vector del lado derecho.""",
                                    """And with the numbers on the right, <bookmark mark='b'/> in the order of the equations, we form the right-hand side vector.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(IG), FadeIn(VB.get_brackets()), *[TransformFromCopy(S.ld[i], VB.get_entries()[i]) for i in range(3)],
                      FadeIn(eB), run_time=1.0)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Con estas tres piezas, el sistema entero <bookmark mark='e'/> se escribe con una sola igualdad: <bookmark mark='A'/> la matriz de coeficientes, por <bookmark mark='x'/> el vector de incógnitas, es igual <bookmark mark='b'/> al vector del lado derecho.""",
                                    """With these three pieces, the whole system <bookmark mark='e'/> is written as a single equality: <bookmark mark='A'/> the coefficient matrix, times <bookmark mark='x'/> the vector of unknowns, is equal <bookmark mark='b'/> to the right-hand side vector.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(TransformFromCopy(eA[0][0][0], SEL[0][0]), TransformFromCopy(eX[0][0][0], SEL[0][1]),
                      TransformFromCopy(eB[0][0][0], SEL[0][3]), FadeIn(SEL[0][2]), run_time=0.9)
            self.remove(*SEL[0]); self.add(SEL)
            ultimo = nombra(self, [("A", [SEL[0][0], eA]), ("x", [SEL[0][1], eX]), ("b", [SEL[0][3], eB])], factor=1.2)
        suelta(self, *ultimo)
        self.wait(1.5)   # entre escenas

class L07_V01_E05_ComponenteAComponente(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Componente a componente", "Component by component"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA, VX, IG, VB = ec_matricial([0, 1.8, 0], escala=0.68)
        PF = sistema(ECS, vector=True, font_size=44).move_to([0, -0.45, 0])
        S = sistema(ECS, font_size=44).move_to(PF)
        S.shift(PF.var[0][0].get_center() - S.var[0][0].get_center() + 0.3*RIGHT)
        G1 = colorea(tx(r"\Mat{A}\in\R[m\times n]", font_size=42), {0: COLOR_MA}, 6)
        G2 = colorea(tx(r"\Vect{b}\in\R[m]", font_size=42), {0: COLOR_LD}, 4)
        VGroup(G1, G2).arrange(RIGHT, buff=1.2).move_to([0, -2.2, 0])
        G3 = sel_ab(font_size=48)
        T = Tex(r"$m$", tr(" ecuaciones,", " equations,"), r" $n$", tr(" incógnitas", " unknowns"), font_size=42)
        VGroup(G3, T).arrange(RIGHT, buff=0.9).move_to([0, -3.05, 0])
        
        with self.voiceover(text=tr("""Veamos que esta igualdad dice lo mismo que el sistema. Ya sabemos que cada componente del producto de una matriz por un vector <bookmark mark='r'/> es el producto punto de una fila de la matriz por el vector.""",
                                    """Let us see that this equality says the same as the system. We already know that each component of the product of a matrix by a vector <bookmark mark='r'/> is the dot product of a row of the matrix and the vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(VB), run_time=1.0)
            self.wait_until_bookmark("r")
            fm, fv = franja_fila(MA, 0), franja(VX.get_entries(), buff=0.1)
            self.play(FadeIn(fm), FadeIn(fv), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con la primera fila <bookmark mark='f0'/> obtenemos el lado izquierdo de la primera ecuación; <bookmark mark='f1'/> con la segunda, el de la segunda; <bookmark mark='f2'/> y con la tercera, el de la tercera.""",
                                    """With the first row <bookmark mark='f0'/> we get the left-hand side of the first equation; <bookmark mark='f1'/> with the second row, that of the second one; <bookmark mark='f2'/> and with the third row, that of the third.""")) as tracker:
            for i in range(3):
                self.wait_until_bookmark(f"f{i}")
                nacen = []
                for j in range(3):
                    c = coef(PF, i, j)
                    if len(c):     # el coeficiente baja desde la fila de la matriz (un uno no se escribe)
                        nacen.append(TransformFromCopy(MA.get_rows()[i][j], c))
                    if len(PF.sig[i][j]) and PF.coefs[i][j] > 0:
                        nacen.append(FadeIn(PF.sig[i][j]))
                    nacen.append(TransformFromCopy(VX.get_entries()[j], PF.var[i][j]))
                extra = [FadeIn(PF.par[0]), FadeIn(PF.par[1])] if i == 0 else [fm.animate.become(franja_fila(MA, i))]
                self.play(*extra, *nacen, run_time=1.0)
            self.wait(0.4)
            self.play(FadeOut(fm), FadeOut(fv), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El producto <bookmark mark='b'/> es igual al vector del lado derecho, y dos vectores son iguales si lo son <bookmark mark='c'/> componente a componente: <bookmark mark='s'/> son las tres ecuaciones del sistema.""",
                                    """The product <bookmark mark='b'/> is equal to the right-hand side vector, and two vectors are equal if they are equal <bookmark mark='c'/> component by component: <bookmark mark='s'/> these are the three equations of the system.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(PF.ig), FadeIn(PF.par[2]), FadeIn(PF.par[3]),
                      *[TransformFromCopy(VB.get_entries()[i], PF.ld[i]) for i in range(3)], run_time=0.9)
            self.wait_until_bookmark("c")
            frs = [franja(VGroup(*PF.izq[i], *PF.ld[i]), buff=0.06) for i in range(3)]
            self.play(LaggedStart(*[FadeIn(f) for f in frs], lag_ratio=0.5), run_time=1.0)
            self.wait_until_bookmark("s")
            # el vector de productos se convierte en el sistema: se van los paréntesis, entra la llave y cada fila recibe su igual
            self.play(*[FadeOut(f) for f in frs], *[FadeOut(p) for p in PF.par],
                      *[ReplacementTransform(PF.izq[i], S.izq[i]) for i in range(3)],
                      *[ReplacementTransform(PF.ld[i], S.ld[i]) for i in range(3)],
                      ReplacementTransform(PF.ig, S.ig[1]), FadeIn(S.ig[0]), FadeIn(S.ig[2]), FadeIn(S.llave), run_time=1.3)
            self.remove(*PF[0], *S[0]); self.add(S)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='A'/> una matriz, <bookmark mark='b'/> y un vector con tantas componentes como filas tiene la matriz, definen <bookmark mark='e'/> un sistema de ecuaciones lineales, con una ecuación por cada fila, <bookmark mark='i'/> y una incógnita por cada columna.""",
                                    """So, <bookmark mark='A'/> a matrix, <bookmark mark='b'/> and a vector with as many components as the matrix has rows, define <bookmark mark='e'/> a system of linear equations, with one equation for each row, <bookmark mark='i'/> and one unknown for each column.""")) as tracker:
            self.wait_until_bookmark("A")
            self.play(FadeIn(G1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(G2), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(G3), FadeIn(T[0:2]), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(T[2:]), run_time=0.5)
        self.wait(1.5)   # entre escenas

class L07_V01_E06_PorColumnas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una combinación lineal de las columnas", "A linear combination of the columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA, VX, IG, VB = ec_matricial([0, 1.7, 0], escala=0.68)
        cols, ks, mas, ig, vb = combinacion(-0.75)
        GENC = comb_general(font_size=50).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""Hay otra manera de leer la misma igualdad. Por la definición del producto de una matriz por un vector, <bookmark mark='c'/> el lado izquierdo es una combinación lineal de las columnas de la matriz: <bookmark mark='k'/> cada columna, multiplicada por una incógnita.""",
                                    """There is another way of reading the same equality. By the definition of the product of a matrix by a vector, <bookmark mark='c'/> the left-hand side is a linear combination of the columns of the matrix: <bookmark mark='k'/> each column, multiplied by one unknown.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(VB), run_time=1.0)
            self.wait_until_bookmark("c")
            fc = franja_columna(MA, 0)
            for j in range(3):
                self.play(FadeIn(fc) if j == 0 else fc.animate.become(franja_columna(MA, j)), FadeIn(cols[j].get_brackets()),
                          *[TransformFromCopy(MA.get_columns()[j][i], cols[j].get_entries()[i]) for i in range(3)], run_time=0.8)
            self.play(FadeOut(fc), run_time=0.3)
            self.wait_until_bookmark("k")
            self.play(*[TransformFromCopy(VX.get_entries()[j], ks[j]) for j in range(3)], *[FadeIn(m) for m in mas], run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El sistema pide que esa combinación <bookmark mark='b'/> sea igual al vector del lado derecho.""",
                                    """The system asks for that combination <bookmark mark='b'/> to be equal to the right-hand side vector.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(ig), TransformFromCopy(VB, vb), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Lo mismo ocurre con cualquier sistema: <bookmark mark='g'/> cada columna de la matriz de coeficientes va multiplicada por <bookmark mark='x'/> una componente del vector de incógnitas.""",
                                    """The same happens with any system: <bookmark mark='g'/> each column of the coefficient matrix is multiplied by <bookmark mark='x'/> one component of the vector of unknowns.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(GENC), run_time=0.6)
            antes = destaca(self, [GENC[0][0:3], GENC[0][10:13]], factor=1.2)
            self.wait_until_bookmark("x")
            suelta(self, [GENC[0][0:3], GENC[0][10:13]], antes)
            equis = [GENC[0][3:5], GENC[0][13:15]]
            antes = destaca(self, equis, factor=1.2)
        suelta(self, equis, antes)
        self.wait(1.5)   # entre escenas

class L07_V01_E07_Soluciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Soluciones del sistema", "Solutions of the system"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA, VX, IG, VB = ec_matricial([0, 1.7, 0], escala=0.68)
        cols, ks, mas, ig, vb = combinacion(-0.75)
        ents = list(VX.get_entries())
        def numeros(sol):
            """Los números de una solución, en azul, en el sitio de las incógnitas: en el vector y en la combinación."""
            return ([tx(str(v), COLOR_X).scale(0.68).move_to(e) for v, e in zip(sol, ents)],
                    [tx(str(v), COLOR_X).move_to(k) for v, k in zip(sol, ks)])
        RES = rotulo_resolver().move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Una solución del sistema es un vector que, puesto en el lugar del vector de incógnitas, hace cierta la igualdad.""",
                                    """A solution of the system is a vector that, put in the place of the vector of unknowns, makes the equality true.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(VB),
                      *[FadeIn(x) for x in (*cols, *ks, *mas, ig, vb)], run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Este vector, <bookmark mark='s'/> por ejemplo, es una solución: <bookmark mark='k'/> con sus componentes, la combinación lineal de las columnas da el vector del lado derecho.""",
                                    """This vector, <bookmark mark='s'/> for example, is a solution: <bookmark mark='k'/> with its components, the linear combination of the columns gives the right-hand side vector.""")) as tracker:
            arriba, abajo = numeros(SOL1)
            self.wait_until_bookmark("s")
            self.play(*[Transform(e, n) for e, n in zip(ents, arriba)], run_time=0.8)
            self.wait_until_bookmark("k")
            self.play(*[Transform(k, n) for k, n in zip(ks, abajo)], run_time=0.8)
        self.wait(1.6)   # un respiro para comprobarlo
        
        with self.voiceover(text=tr("""Este otro vector <bookmark mark='o'/> también es una solución: <bookmark mark='p'/> la segunda columna, sola, ya es el vector del lado derecho.""",
                                    """This other vector <bookmark mark='o'/> is also a solution: <bookmark mark='p'/> the second column, on its own, already is the right-hand side vector.""")) as tracker:
            arriba, abajo = numeros(SOL2)
            self.wait_until_bookmark("o")
            self.play(*[Transform(e, n) for e, n in zip(ents, arriba)], *[Transform(k, n) for k, n in zip(ks, abajo)], run_time=0.8)
            self.wait_until_bookmark("p")
            crecen, apagados = [cols[1], vb], [cols[0], ks[0], mas[0], mas[1], cols[2], ks[2]]
            antes = destaca(self, crecen, atenua=apagados, factor=1.12)
        self.wait(0.8)
        suelta(self, [*crecen, *apagados], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Un sistema puede tener más de una solución. Resolver un sistema <bookmark mark='r'/> es encontrar el conjunto de todas sus soluciones.""",
                                    """A system can have more than one solution. Solving a system <bookmark mark='r'/> means finding the set of all its solutions.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(RES), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L07_V01_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        SEL = sel_ab(font_size=80).move_to([0, 2.15, 0])
        def pieza(letra, color, nombre_):
            t = Tex(letra, nombre_, tex_template=myTemplate, font_size=38)
            t[0].set_color(color)
            return t
        N = VGroup(pieza(r"$\Mat{A}$", COLOR_MA, tr(": matriz de coeficientes", ": coefficient matrix")),
                   pieza(r"$\Vect{x}$", COLOR_X, tr(": vector de incógnitas", ": vector of unknowns")),
                   pieza(r"$\Vect{b}$", COLOR_LD, tr(": vector del lado derecho", ": right-hand side vector")))
        N.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, 0.55, 0])
        GENC = comb_general(font_size=50).move_to([0, -1.3, 0])
        RES = rotulo_resolver().move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Resumamos. Un sistema de ecuaciones lineales <bookmark mark='e'/> se escribe con una matriz y dos vectores: <bookmark mark='A'/> la matriz de coeficientes, <bookmark mark='x'/> el vector de incógnitas, <bookmark mark='b'/> y el vector del lado derecho.""",
                                    """Let us sum up. A system of linear equations <bookmark mark='e'/> is written with a matrix and two vectors: <bookmark mark='A'/> the coefficient matrix, <bookmark mark='x'/> the vector of unknowns, <bookmark mark='b'/> and the right-hand side vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(SEL), run_time=0.6)
            for marca, n in zip("Axb", N):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(n), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su lado izquierdo <bookmark mark='c'/> es una combinación lineal de las columnas de la matriz. <bookmark mark='r'/> Y resolver el sistema es encontrar el conjunto de todas sus soluciones.""",
                                    """Its left-hand side <bookmark mark='c'/> is a linear combination of the columns of the matrix. <bookmark mark='r'/> And solving the system means finding the set of all its solutions.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(GENC), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(RES), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Para resolver los sistemas usaremos el método de eliminación de la lección cuatro. Si usted ya conoce otro método, déjelo a un lado por el momento.""",
                                    """To solve systems we will use the elimination method of lecture four. If you already know another method, set it aside for the moment.""")) as tracker:
            pass
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos los sistemas homogéneos: aquellos en los que el vector del lado derecho es un vector nulo.""",
                                    """In the next video we will look at homogeneous systems: those in which the right-hand side vector is a zero vector.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
