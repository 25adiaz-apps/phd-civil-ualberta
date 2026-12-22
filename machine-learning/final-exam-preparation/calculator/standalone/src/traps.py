# la.py - shared helpers for all topic modules
# number formatting, vectors, matrices, inverse, eigen, solver
from math import exp, log, sqrt

INF = float("inf")


def f(x, d=5):
    # format a number (or a list) with d significant digits
    if isinstance(x, (list, tuple)):
        return "[" + ", ".join([f(v, d) for v in x]) + "]"
    if x is None:
        return "-"
    if isinstance(x, str):
        return x
    if isinstance(x, bool) or isinstance(x, int):
        return str(int(x))
    if x != x:
        return "nan"
    if x == INF:
        return "inf"
    if x == -INF:
        return "-inf"
    if abs(x - round(x)) < 1e-9 and abs(x) < 1e9:
        return str(int(round(x)))
    return ("%." + str(d) + "g") % x


def pm(A, name=""):
    # print a matrix row by row
    if name:
        print(name + " =")
    for row in A:
        if isinstance(row, (list, tuple)):
            print("  " + " ".join([f(v) for v in row]))
        else:
            print("  " + f(row))


def isnum(x):
    return isinstance(x, (int, float))


def vec(x):
    # make sure x is a list
    if isnum(x):
        return [x]
    return list(x)


def mat(A):
    # make sure A is a list of rows
    if isnum(A[0]):
        return [list(A)]
    return [list(r) for r in A]


def dot(a, b):
    s = 0
    for i in range(len(a)):
        s = s + a[i] * b[i]
    return s


def dotstr(a, b):
    # "a1*b1 + a2*b2 + ..." for printing the steps
    parts = []
    for i in range(len(a)):
        parts.append(f(a[i]) + "*" + f(b[i]))
    return " + ".join(parts)


def norm(a):
    return sqrt(dot(a, a))


def sub(a, b):
    return [a[i] - b[i] for i in range(len(a))]


def add(a, b):
    return [a[i] + b[i] for i in range(len(a))]


def scal(c, a):
    return [c * v for v in a]


def T(A):
    A = mat(A)
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def mm(A, B):
    # matrix product A*B
    A = mat(A)
    B = mat(B)
    n = len(A)
    p = len(B[0])
    q = len(B)
    C = []
    for i in range(n):
        row = []
        for j in range(p):
            s = 0
            for k in range(q):
                s = s + A[i][k] * B[k][j]
            row.append(s)
        C.append(row)
    return C


def mv(A, x):
    # matrix times vector
    return [dot(row, x) for row in mat(A)]


def eye(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def det(A):
    A = mat(A)
    n = len(A)
    if n == 1:
        return A[0][0]
    if n == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    M = [r[:] for r in A]
    d = 1
    for c in range(n):
        piv = c
        for r in range(c + 1, n):
            if abs(M[r][c]) > abs(M[piv][c]):
                piv = r
        if abs(M[piv][c]) < 1e-14:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d = d * M[c][c]
        for r in range(c + 1, n):
            k = M[r][c] / M[c][c]
            for j in range(c, n):
                M[r][j] = M[r][j] - k * M[c][j]
    return d


def inv(A, v=0):
    # inverse with Gauss-Jordan; v=1 prints the 2x2 formula
    A = mat(A)
    n = len(A)
    if n == 2:
        d = det(A)
        if v:
            print("det = " + f(A[0][0]) + "*" + f(A[1][1]) + " - " + f(A[0][1]) + "*" + f(A[1][0]) + " = " + f(d))
            print("inv = (1/det)*[[d,-b],[-c,a]]")
        if d == 0:
            print("singular: no inverse")
            return None
        return [[A[1][1] / d, -A[0][1] / d], [-A[1][0] / d, A[0][0] / d]]
    M = [A[i][:] + eye(n)[i] for i in range(n)]
    for c in range(n):
        piv = c
        for r in range(c + 1, n):
            if abs(M[r][c]) > abs(M[piv][c]):
                piv = r
        if abs(M[piv][c]) < 1e-14:
            print("singular: no inverse")
            return None
        M[c], M[piv] = M[piv], M[c]
        p = M[c][c]
        M[c] = [x / p for x in M[c]]
        for r in range(n):
            if r != c:
                k = M[r][c]
                M[r] = [M[r][j] - k * M[c][j] for j in range(2 * n)]
    return [row[n:] for row in M]


def solve(A, b):
    # solve A x = b
    Ai = inv(A)
    if Ai is None:
        return None
    return mv(Ai, b)


def eig2(A, v=1):
    # eigenvalues/vectors of a symmetric 2x2 by hand (characteristic polynomial)
    a, b = A[0][0], A[0][1]
    c, d = A[1][0], A[1][1]
    tr = a + d
    de = a * d - b * c
    disc = tr * tr - 4 * de
    if v:
        print("det(A - L I) = 0")
        print("L^2 - (" + f(tr) + ")L + (" + f(de) + ") = 0")
        print("disc = " + f(tr) + "^2 - 4*" + f(de) + " = " + f(disc))
    if disc < 0:
        print("complex eigenvalues")
        return None
    l1 = (tr + sqrt(disc)) / 2
    l2 = (tr - sqrt(disc)) / 2
    if v:
        print("L1 = " + f(l1) + "   L2 = " + f(l2))
    vecs = []
    for L in [l1, l2]:
        if abs(b) > 1e-12:
            u = [b, L - a]
        elif abs(c) > 1e-12:
            u = [L - d, c]
        else:
            u = [1, 0] if abs(L - a) < 1e-12 else [0, 1]
        nu = norm(u)
        u = [u[0] / nu, u[1] / nu]
        if u[0] < 0 or (abs(u[0]) < 1e-12 and u[1] < 0):
            u = [-u[0], -u[1]]
        vecs.append(u)
        if v:
            print("L=" + f(L) + ": (" + f(a) + "-L)u1 + " + f(b) + "u2 = 0")
            print("  u = " + f(u))
    return [l1, l2], vecs


def eig(A, v=1):
    # eigen of a symmetric n x n matrix (Jacobi), sorted from largest
    A = [list(r) for r in mat(A)]
    n = len(A)
    if n == 2:
        return eig2(A, v)
    V = eye(n)
    for sweep in range(60):
        off = 0
        for i in range(n):
            for j in range(n):
                if i != j:
                    off = off + A[i][j] ** 2
        if off < 1e-20:
            break
        for p in range(n):
            for q in range(p + 1, n):
                if abs(A[p][q]) < 1e-15:
                    continue
                th = (A[q][q] - A[p][p]) / (2 * A[p][q])
                t = (1 if th >= 0 else -1) / (abs(th) + sqrt(th * th + 1))
                c = 1 / sqrt(t * t + 1)
                s = t * c
                for k in range(n):
                    akp = A[k][p]
                    akq = A[k][q]
                    A[k][p] = c * akp - s * akq
                    A[k][q] = s * akp + c * akq
                for k in range(n):
                    apk = A[p][k]
                    aqk = A[q][k]
                    A[p][k] = c * apk - s * aqk
                    A[q][k] = s * apk + c * aqk
                for k in range(n):
                    vkp = V[k][p]
                    vkq = V[k][q]
                    V[k][p] = c * vkp - s * vkq
                    V[k][q] = s * vkp + c * vkq
    pairs = []
    for i in range(n):
        u = [V[k][i] for k in range(n)]
        if u[0] < 0:
            u = [-x for x in u]
        pairs.append((A[i][i], u))
    pairs = sorted(pairs, key=lambda t: -t[0])
    vals = [p[0] for p in pairs]
    vecs = [p[1] for p in pairs]
    if v:
        print("eigenvalues: " + f(vals))
        for i in range(n):
            print("u" + str(i + 1) + " = " + f(vecs[i]))
    return vals, vecs


def bis(fun, a, b, tol=1e-10):
    # root of fun between a and b (bisection). example:
    # bis(lambda t: sig(t)-0.7, -10, 10)
    fa = fun(a)
    fb = fun(b)
    if fa * fb > 0:
        print("same sign at a and b: change the interval")
        return None
    for i in range(200):
        m = (a + b) / 2
        fm = fun(m)
        if fa * fm <= 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
        if b - a < tol:
            break
    return (a + b) / 2


def addone(x):
    # put x0 = 1 in front
    return [1] + vec(x)


def withbias(th, x):
    # course convention: theta = [t0, t1, ..., tn]; x without the 1
    x = vec(x)
    if len(th) == len(x) + 1:
        return [1] + x
    return x


def sig(z):
    if z < -700:
        return 0.0
    return 1 / (1 + exp(-z))



# traps.py - traps by topic (generated by build_docs.py)

TT = [
 ('Conceptos generales', [
  ('Todas las preguntas tienen una sola respuesta correcta; "NOT" se lee de pasada.',
   'Leer si dice "check all that apply" (varias) o es de una sola respuesta: lo indicaran. Subrayar NOT / FALSE antes de mirar las opciones.'),
  ('En los calculos basta con escribir el resultado final.',
   'Escribir la formula y cada paso intermedio: las cadenas (forward -> backward -> actualizacion; Q(B,F) -> Q(D,B)) dan credito parcial y un error temprano se arrastra.'),
 ]),
 ('Regresion lineal y descenso de gradiente', [
  ('La regresion lineal con costo cuadratico puede tener varios minimos locales, segun donde empiece el descenso de gradiente.',
   'El costo J(th) de la regresion lineal es convexo (un tazon): todo minimo local es el global. GD con un alfa adecuado siempre llega al mismo J minimo.'),
  ('Se puede actualizar th_0 y usar ese valor nuevo para calcular la derivada respecto de th_1.',
   'La actualizacion es simultanea: todas las derivadas se calculan con el th viejo y despues se asignan a la vez (variables temporales).'),
  ('Un alfa mas grande siempre converge mas rapido; si J sube, el problema es un minimo local.',
   'alfa grande -> oscila o diverge (J sube); alfa pequeno -> baja en cada iteracion pero lento. Si J sube con las iteraciones en batch GD, hay que bajar alfa.'),
  ('La ecuacion normal siempre funciona y basta con poner las variables en X.',
   "No usa alfa ni iteraciones, pero invertir X'X es caro si n es grande, hay que rehacerla con datos nuevos y no existe si X'X es singular (m < n + 1 o variables redundantes). Nunca olvidar la columna de unos (x_0 = 1)."),
  ('El escalado de variables cambia el minimo y es obligatorio para la ecuacion normal.',
   'El escalado acelera GD (contornos redondos en vez de alargados). No cambia el ajuste de la regresion lineal y la ecuacion normal no lo necesita.'),
  ('La metrica con que se evalua el modelo debe ser la misma funcion que el costo con que se entrena.',
   'El costo no es la metrica. Se entrena minimizando J y se evalua con la metrica elegida (R^2, MAE, F_1...).'),
 ]),
 ('Regresion logistica y multiclase', [
  ('Para la logistica se puede usar el error cuadratico; y el log puede ser en base 10.',
   'MSE con la sigmoide da un costo no convexo (minimos locales); por eso se usa entropia cruzada, que es convexa. Log = logaritmo natural.'),
  ('La clase y = 1 siempre queda a la derecha (o arriba) de la frontera.',
   "h_th(x) >= 0.5 <=> th'x >= 0. La frontera es th'x = 0 y hay que evaluar un punto para ver de que lado queda y = 1; un coeficiente negativo invierte el lado."),
  ('En uno contra todos, las salidas son probabilidades que suman 1, igual que en softmax.',
   'Uno contra todos entrena K clasificadores independientes: sus salidas no suman 1 y no son excluyentes. Softmax es un solo modelo y sus probabilidades si suman 1. En ambos se predice la mayor.'),
 ]),
 ('Sobreajuste y regularizacion', [
  ('Un lam muy grande no puede hacer dano: solo elimina mas sobreajuste.',
   'lam enorme -> th_1, ..., th_n -> 0 y h ~ th_0: subajusta incluso el entrenamiento (alto sesgo). Respuesta C del deck 6.'),
  ('th_0 se regulariza como los demas, o bien no se actualiza.',
   'th_0 no se regulariza (la suma empieza en j = 1; la matriz es diag(0, 1, ..., 1)), pero si se actualiza con el paso normal de GD, sin el factor (1 - alfalam/m).'),
  ('Para corregir el sobreajuste, lo primero es aplicar PCA.',
   'El remedio contra el sobreajuste es la regularizacion (y mas datos). PCA sirve para comprimir, acelerar y visualizar; como remedio "might work OK, but isn\'t a good way".'),
 ]),
 ('Seleccion de modelos, sesgo/varianza y metricas', [
  ('Los hiperparametros se eligen con el error de test (o con el de entrenamiento).',
   'Se eligen con el conjunto de validacion (dev/CV). El test se usa una sola vez al final; si se usa para elegir, su error es una estimacion optimista.'),
  ('Mas datos siempre mejoran un modelo que funciona mal.',
   'Con alto sesgo mas datos no ayudan (las curvas ya convergieron a un error alto). Con alta varianza si suelen ayudar (la brecha se cierra al crecer m).'),
  ('Un error de entrenamiento del 7% siempre es "alto sesgo"; un error de train parecido al de dev significa que el modelo esta bien.',
   'Se juzga contra el error objetivo: sesgo evitable ~ train - objetivo; varianza ~ dev - train.'),
  ('Mas lam o mas datos sirven para el alto sesgo.',
   'Sesgo -> mas variables, terminos polinomicos, menos lam, modelo mas grande. Varianza -> mas datos, menos variables, mas lam, parada temprana, modelo mas pequeno.'),
 ]),
 ('SVM y kernels', [
  ('C y lam no estan relacionados; un C grande da un margen mas ancho.',
   'C = 1/lam. C grande ~ lam pequeno -> margen estrecho, sensible a atipicos (alta varianza). C pequeno -> margen ancho, mas sesgo.'),
  ('Un sigma^2 pequeno da una frontera mas suave.',
   'sigma^2 grande -> rasgos que varian suavemente, mas sesgo. sigma^2 pequeno -> caen rapido con la distancia, frontera compleja, mas varianza.'),
  ('th es paralelo a la frontera y ||th|| se obtiene con el punto mas lejano.',
   'th es perpendicular a la frontera. En el optimo, p(i)||th|| = 1 con el vector de soporte (el mas cercano): ||th|| = 1/p, margen total 2/||th||.'),
  ('El SVM no necesita escalar las variables.',
   'Con kernel gaussiano las distancias ||x - l||^2 las domina la variable de mayor escala: hay que escalar. "SVM doesn\'t require feature scaling" es la respuesta NOT de A3 Q6.'),
  ('Quitar cualquier punto de entrenamiento cambia la frontera del SVM.',
   'Solo los vectores de soporte definen la frontera. Quitar otro punto no la mueve; quitar un vector de soporte puede moverla (y el margen puede crecer).'),
 ]),
 ('Redes neuronales', [
  ('Varias capas sin activacion (o con activacion lineal) ya dan un modelo no lineal.',
   'Sin activacion no lineal en cada capa, la red entera equivale a un solo modelo lineal (o a una logistica si solo la salida es sigmoide).'),
  ('Inicializar todos los pesos en cero (o en una misma constante) solo hace mas lento el entrenamiento.',
   'Con pesos identicos todas las unidades ocultas calculan lo mismo y reciben la misma actualizacion: la simetria nunca se rompe. Hay que inicializar al azar en [-eps, eps].'),
  ('Gradient checking calcula los gradientes con que se entrena la red.',
   'Gradient checking solo verifica backprop (comparando con [J(th+eps) - J(th-eps)]/2eps) y luego se apaga: es muy lento.'),
  ('Una sola neurona (perceptron) puede aprender XOR si se entrena lo suficiente.',
   'XOR/XNOR no son linealmente separables: una neurona es un clasificador lineal. Hace falta al menos una capa oculta.'),
 ]),
 ('CNN', [
  ('Una CNN hace convolucion en sentido estricto (voltea el kernel), asi que correlacion y convolucion dan lo mismo.',
   '"A CNN actually does cross-correlation": la correlacion no voltea la mascara; la convolucion la gira 180 deg. Con pesos aprendidos da igual, pero con una mascara dada y no simetrica los resultados difieren.'),
  ("Tamano de salida = (n - k)/s + 1, sin piso y con el relleno de un solo lado; 'same' conserva el tamano siempre.",
   "floor((n + p_arriba + p_abajo - k)/s) + 1. El relleno se cuenta en ambos lados y hay piso. 'Same' conserva el tamano solo con stride 1; 'valid' no agrega relleno."),
  ('Con varios canales de entrada cada canal da su propia salida, con su propio sesgo.',
   'Un filtro abarca todos los canales: se suman los productos de los canales y se agrega un sesgo por filtro. Un filtro = un canal de salida.'),
  ('Max pooling reduce el numero de canales y tiene pesos que se entrenan.',
   'Pooling reduce alto y ancho, actua canal por canal (no cambia los canales) y no tiene parametros entrenables.'),
 ]),
 ('k-means', [
  ('Si el costo de k-means sube en alguna iteracion, la tasa de aprendizaje es muy grande.',
   'k-means no tiene tasa de aprendizaje. Cada paso minimiza J en un bloque de variables, asi que J nunca sube; si sube, hay un error de codigo.'),
  ('Si J con K = 5 es mayor que con K = 3, hay un error, o el K correcto es 3.',
   'El J optimo global no sube con K, pero cada corrida llega solo a un minimo local. Se repite con varias inicializaciones al azar y se toma el menor J.'),
  ('k-means sirve para cualquier forma de grupo y el codo siempre da el K correcto.',
   'k-means asume grupos mas o menos esfericos (usa solo la distancia a la media); para grupos alargados, GMM. No hay un K "correcto": depende del uso final.'),
 ]),
 ('PCA', [
  ('PCA es lo mismo que ajustar una recta por regresion lineal.',
   'PCA minimiza el error de proyeccion ortogonal y trata todas las variables por igual, sin etiquetas. La regresion minimiza el error vertical en y.'),
  ('PCA se puede ajustar con todos los datos y sin centrarlos.',
   'Antes de PCA: centrar (restar la media) y escalar si las unidades difieren. Ajustar el mapeo solo con train y aplicar el mismo a validacion y test.'),
  ('PCA reduce el numero de ejemplos a k; con k = n los nuevos z son iguales a x.',
   'Se obtienen z(1), ..., z(m)  in  R^k: siguen siendo m ejemplos, con k <= n. Con k = n la reconstruccion es exacta y se retiene el 100%, pero Z = XU es una rotacion de X.'),
  ('Da igual el orden de los valores propios; se puede conservar el vector de menor error.',
   'Ordenar los valores propios de mayor a menor y conservar los k mayores: el de mayor valor propio es la direccion de mayor varianza (menor error de proyeccion).'),
 ]),
 ('Aprendizaje por refuerzo y Q-learning', [
  ('La recompensa es un error que el agente minimiza.',
   'El agente maximiza la recompensa acumulada (el retorno con descuento, o su valor esperado). Una recompensa negativa es un castigo, no un "error".'),
  ('Al bajar eps el agente explora mas.',
   'Con probabilidad eps explora (accion al azar) y con 1 - eps explota (la de mayor Q). Al bajar eps durante el entrenamiento, el agente explota mas.'),
  ('Q-learning necesita el modelo del entorno y usa la accion que realmente toma despues.',
   "Q-learning es sin modelo (model-free) y off-policy: actua con eps-greedy, pero el objetivo usa max_a Q(s', a), el mejor valor del estado siguiente."),
  ('gamma solo cambia un poco los numeros; con gamma = 1 todo sigue finito.',
   'gamma cerca de 0 -> agente miope (solo ve la recompensa inmediata). gamma -> 1 sin estado terminal (o con un lazo con recompensa) -> valores que crecen sin limite.'),
 ]),
]


def _show(i):
    # show the traps of topic i one by one
    name, items = TT[i]
    print("== Trampas: " + name)
    for k in range(len(items)):
        w, r = items[k]
        print(str(k + 1) + "/" + str(len(items)) + " TRAMPA (falso):")
        print(w)
        print("CORRECTO:")
        print(r)
        s = input("Enter=sigue  0=fin: ").strip()
        if s == "0":
            return
    print("fin del tema")


def t0():
    _show(0)


def t1():
    _show(1)


def t2():
    _show(2)


def t3():
    _show(3)


def t4():
    _show(4)


def t5():
    _show(5)


def t6():
    _show(6)


def t7():
    _show(7)


def t8():
    _show(8)


def t9():
    _show(9)


def t10():
    _show(10)


# ml.py - menu of the ML exam library (CIV E 779)
# ctrl+R -> pick a topic -> pick a problem -> type the data
# -> steps and answer. Enter = default value shown in [ ].
# x = unknown (for the "solve for" problems), ans = last result,
# < = cancel and go back.
from math import exp, log, sqrt

R = "?"   # required value (no default)

# topic: (title, module, [(label, function, [(prompt, default), ...])])
# a prompt starting with $ is read as plain text (no quotes needed)
MENU = [
 ("Regresion", "reg", [
  ("Prediccion h", "pred", [("theta [t0,t1,..]", R), ("x (sin el 1)", R)]),
  ("Ec normal 1 var", "neq1", [("x lista", R), ("y lista", R)]),
  ("Ec normal n var", "neq", [("X [[x1,x2],..]", R), ("y lista", R), ("lambda", 0)]),
  ("Costo J", "cost", [("theta", R), ("X", R), ("y", R), ("lambda", 0)]),
  ("Desc gradiente", "gd", [("theta inicial", R), ("X", R), ("y", R), ("alfa", R), ("lambda", 0), ("iteraciones", 1)]),
  ("Paso t-a*dJ/dt", "step", [("t", R), ("dJ/dt", R), ("alfa", R)]),
  ("MSE RMSE MAE R2", "metr", [("y reales", R), ("y predichas", R)]),
  ("Escalado", "scale", [("x lista", R)]),
 ]),
 ("Logist/softmax", "logi", [
  ("h y clase", "lpred", [("theta [t0,t1,..]", R), ("x (sin el 1)", R), ("umbral", 0.5)]),
  ("Frontera recta", "bound", [("theta [t0,t1,t2]", R)]),
  ("Frontera circ", "bcirc", [("t0", R), ("coef x1^2", R), ("coef x2^2", R)]),
  ("Costo 1 ejemplo", "lcost", [("h", R), ("y (0 o 1)", R)]),
  ("Costo J total", "lcostJ", [("theta", R), ("X", R), ("y", R), ("lambda", 0)]),
  ("GD logistico", "lgd", [("theta", R), ("X", R), ("y", R), ("alfa", R), ("lambda", 0), ("iteraciones", 1)]),
  ("Softmax thetas", "smaxp", [("thetas [[th1],[th2],..]", R), ("x (sin el 1)", R)]),
  ("Softmax con z", "smax", [("z [z1,z2,..]", R)]),
  ("1vsTodos predic", "ova", [("thetas [[th1],..]", R), ("x (sin el 1)", R)]),
  ("1vsTodos etiq", "relab", [("y lista", R), ("clase k", R)]),
  ("1vsTodos entren", "ovatrain", [("thetas iniciales", R), ("X", R), ("y (1..K)", R), ("alfa", R), ("iteraciones", 1)]),
  ("Softmax costo", "smcost", [("thetas", R), ("X", R), ("y (1..K)", R)]),
  ("Softmax GD", "smgd", [("thetas iniciales", R), ("X", R), ("y (1..K)", R), ("alfa", R), ("iteraciones", 1)]),
  ("z con g(z)=p", "logit", [("p", R)]),
  ("Odds y log-odds", "odds", [("p", R)]),
 ]),
 ("Sesgo/metricas", "diag", [
  ("Sesgo/varianza", "bv", [("error objetivo", R), ("error train", R), ("error dev", R)]),
  ("P R F1 conteos", "conf", [("TP", R), ("FP", R), ("FN", R), ("TN", 0)]),
  ("P R F1 listas", "conf2", [("y reales", R), ("y predichas", R), ("clase positiva", 1)]),
  ("Despejar P,R,F", "f1", [("P (x=incognita)", None), ("R (x=incognita)", None), ("F (x=incognita)", None), ("beta", 1)]),
  ("k-fold", "kfold", [("m ejemplos", R), ("k pliegues", R)]),
  ("Train/val/test", "split", [("m ejemplos", R), ("frac train", 0.6), ("frac val", 0.2), ("frac test", 0.2)]),
 ]),
 ("SVM/kernels", "svm", [
  ("C = 1/lambda", "cl", [("lambda (x=no dado)", None), ("C (x=no dado)", None)]),
  ("Kernel gauss", "kg", [("x", R), ("landmark l", R), ("sigma^2", R)]),
  ("Kernel al reves", "kinv", [("f", R), ("dist^2 (x=incognita)", None), ("sigma^2 (x=incognita)", None)]),
  ("Landmarks", "land", [("theta [t0,t1,..]", R), ("x", R), ("landmarks [[l1],..]", R), ("sigma^2", R)]),
  ("Landmarks con f", "landf", [("theta [t0,t1,..]", R), ("f [f1,f2,..]", R)]),
  ("SVM a mano", "svm", [("X [[x1,x2],..]", R), ("y (1/0 o 1/-1)", R)]),
  ("||th|| con p", "pnorm", [("p (punto cercano)", R)]),
  ("Proyeccion p", "proj", [("x", R), ("w (sin t0)", R)]),
  ("Ancho margen", "width", [("w (sin t0)", R)]),
  ("Decision th'x", "lin", [("theta", R), ("x", R)]),
  ("cost1 y cost0", "hinge", [("z = th'x", R)]),
 ]),
 ("Redes neuron.", "nn", [
  ("Forward", "fwdm", [("x (sin el 1)", R), ("Theta1 (col1=sesgo)", R), ("Theta2 (Enter=no)", None), ("Theta3 (Enter=no)", None), ("$activ s/r/t/l/m", "s")]),
  ("Que compuerta", "gate", [("pesos [b,w1,w2]", R)]),
  ("Pesos AND/OR..", "gatew", []),
  ("XNOR (2 capas)", "xnor", [("x1", R), ("x2", R)]),
  ("XOR (2 capas)", "xor", [("x1", R), ("x2", R)]),
  ("Backprop", "bp", [("x entradas", R), ("t objetivos", R), ("W1 [[w1,w2],[w3,w4]]", R), ("b1 (num o lista)", R), ("W2 [[w5,w6],[w7,w8]]", R), ("b2 (num o lista)", R), ("alfa", 0.5), ("$costo se/ce", "se"), ("$salida s/l", "s")]),
  ("Num parametros", "npar", [("capas [s1,s2,..]", R)]),
  ("Derivada g'(z)", "dg", [("z", R), ("$activ s/r/t/l", "s")]),
  ("Atencion", "att", [("q", R), ("K [[k1],[k2]]", R), ("V [[v1],[v2]]", R)]),
  ("Actualizar peso", "upd", [("w", R), ("gradiente", R), ("alfa", R)]),
 ]),
 ("CNN", "cnn", [
  ("Correlacion", "xcorr", [("imagen [[..],..]", R), ("kernel", R), ("padding", 0), ("stride", 1), ("sesgo", 0), ("solo (fila,col)", None)]),
  ("Convolucion", "conv", [("imagen", R), ("kernel", R), ("padding", 0), ("stride", 1), ("sesgo", 0), ("solo (fila,col)", None)]),
  ("Varios canales", "mconvm", [("canal 1", R), ("kernel 1", R), ("canal 2", R), ("kernel 2", R), ("canal 3 (Enter=no)", None), ("kernel 3 (Enter=no)", None), ("sesgo", 0), ("padding", 0), ("stride", 1), ("solo (fila,col)", None)]),
  ("Tamano salida", "osz", [("n entrada (x=?)", R), ("k kernel (x=?)", R), ("p padding (x=?)", 0), ("s stride (x=?)", 1), ("o salida (x=?)", None)]),
  ("Param conv", "cpar", [("k kernel", R), ("canales entrada", R), ("filtros", R)]),
  ("Param densa", "fcpar", [("entradas", R), ("salidas", R)]),
  ("Pooling", "pool", [("matriz", R), ("ventana", 2), ("stride", 2), ("$max/avg", "max")]),
  ("Red completa", "net", [("alto", R), ("ancho", R), ("canales", R), ("capas [['c',k,nf,s,p],['p',f,s],['f',n]]", R)]),
 ]),
 ("k-means", "km", [
  ("Asignar c(i)", "assign", [("puntos X", R), ("centroides M", R)]),
  ("Mover centros", "move", [("puntos X", R), ("c [c1,c2,..]", R), ("K", None)]),
  ("Costo J", "kcost", [("puntos X", R), ("c", R), ("centroides M", R)]),
  ("k-means todo", "km", [("puntos X", R), ("centroides iniciales", R), ("max iteraciones", 10)]),
  ("Codo", "elbow", [("J [J1,J2,..]", R)]),
 ]),
 ("PCA", "pca", [
  ("PCA completo", "pca", [("X [[x1,x2],..]", R), ("k componentes", 1), ("1/(m-1)? 1=si", 0), ("escalar? 1=si", 0)]),
  ("Eigen 2x2", "eig2", [("matriz 2x2", R)]),
  ("Eigen nxn", "eig", [("matriz simetrica", R)]),
  ("Covarianza", "cov", [("X centrada", R), ("1/(m-1)? 1=si", 0)]),
  ("Proyectar z", "proj", [("x", R), ("U [[u1],[u2]..]", R)]),
  ("Reconstruir x", "rec", [("z", R), ("U [[u1],..]", R)]),
  ("Var retenida", "ret", [("S [S11,S22,..]", R), ("k", None), ("objetivo", 0.99)]),
 ]),
 ("Q-learning", "rl", [
  ("Actualizar Q", "qu", [("Q actual (x=?)", 0), ("R recompensa (x=?)", R), ("gamma (x=?)", 0.8), ("max Q(s',.) (x=?)", 0), ("alfa", 1), ("Q nuevo (x=?)", None)]),
  ("Tabla Q", "qtab", [("R [[..]] (-1=no hay)", R), ("$estados", "ABCDEF"), ("gamma", 0.8), ("alfa", 1)]),
  ("Episodio", "ep", [("R [[..]]", R), ("$recorrido ej DBF", R), ("Q (ans o Enter=0)", None), ("$estados", "ABCDEF"), ("gamma", 0.8), ("alfa", 1)]),
  ("Camino optimo", "path", [("Q (ans = ultima)", "ans"), ("$desde", R), ("$hasta", R), ("$estados", "ABCDEF")]),
  ("Normalizar 100", "norm100", [("Q (ans = ultima)", "ans"), ("$estados", "ABCDEF")]),
  ("Retorno G", "ret", [("r [r1,r2,..]", R), ("gamma", R)]),
  ("Serie r/(1-g)", "geo", [("r", R), ("gamma", R)]),
  ("epsilon-greedy", "egr", [("epsilon", R), ("num acciones", R)]),
 ]),
 ("Matrices", "la", [
  ("Inversa", "inv", [("matriz", R), ("mostrar 2x2", 1)]),
  ("Determinante", "det", [("matriz", R)]),
  ("Producto A*B", "mm", [("A", R), ("B", R)]),
  ("Resolver Ax=b", "solve", [("A", R), ("b", R)]),
  ("Eigen", "eig", [("matriz simetrica", R)]),
 ]),
 ("Trampas", "traps", [
  ("General", "t0", []),
  ("Regresion", "t1", []),
  ("Logistica", "t2", []),
  ("Regularizacion", "t3", []),
  ("Sesgo/varianza", "t4", []),
  ("SVM", "t5", []),
  ("Redes neuron.", "t6", []),
  ("CNN", "t7", []),
  ("k-means", "t8", []),
  ("PCA", "t9", []),
  ("Q-learning", "t10", []),
 ]),
]

ans = None
_mods = {}


def _fn(mod, name):
    # load the module only when it is needed
    if mod not in _mods:
        _mods[mod] = __import__(mod)
    return getattr(_mods[mod], name)


def _cols(items):
    # print a numbered list in two columns
    n = len(items)
    half = (n + 1) // 2
    for i in range(half):
        a = str(i + 1) + " " + items[i]
        line = (a + " " * 18)[:18]
        j = i + half
        if j < n:
            line = line + str(j + 1) + " " + items[j]
        print(line)


def _num(prompt, top):
    # read a number between 0 and top
    while True:
        s = input(prompt).strip()
        if s == "" or s == "<":
            return 0
        try:
            k = int(s)
            if 0 <= k <= top:
                return k
        except Exception:
            pass
        print("type 0.." + str(top))


def _val(prompt, default):
    # read one input; returns (ok, value)
    text = prompt[0] == "$"
    if text:
        prompt = prompt[1:]
    if default == R:
        show = ""
    elif default is None:
        show = " [-]"
    else:
        show = " [" + str(default) + "]"
    while True:
        s = input(prompt + show + ": ").strip()
        if s == "<":
            return 0, None
        if s == "":
            if default == R:
                print("required")
                continue
            if default == "ans":
                return 1, ans
            return 1, default
        if s == "x" or s == "?":
            return 1, None
        if s == "ans":
            return 1, ans
        if text:
            return 1, s
        try:
            env = {"ans": ans, "exp": exp, "log": log, "sqrt": sqrt, "None": None}
            try:
                return 1, eval(s, env)
            except TypeError:
                return 1, eval(s)
        except Exception as e:
            print("error: " + str(e) + ". retype")


def run(topic=None):
    # main menu loop
    global ans
    while True:
        if topic is None:
            print("== ML exam: topic (0 = exit)")
            _cols([t[0] for t in MENU])
            k = _num("topic #: ", len(MENU))
            if k == 0:
                print("bye. ctrl+R to start again")
                return
            t = MENU[k - 1]
        else:
            t = topic
        while True:
            print("== " + t[0] + " (0 = back)")
            _cols([e[0] for e in t[2]])
            k = _num("problem #: ", len(t[2]))
            if k == 0:
                break
            label, name, params = t[2][k - 1]
            print("-- " + label + "  (< = cancel)")
            args = []
            ok = 1
            for p in params:
                ok, v = _val(p[0], p[1])
                if not ok:
                    break
                args.append(v)
            if not ok:
                continue
            print("=" * 26)
            try:
                res = _fn(t[1], name)(*args)
                if res is not None:
                    ans = res
                    if isinstance(res, list) and res and isinstance(res[0], list):
                        pm(res, "ans")
                    else:
                        print("ans = " + f(res))
            except Exception as e:
                print("error: " + str(e))
                print("check the data format")
            s = input("Enter=menu  0=stop: ").strip()
            if s == "0":
                print("scroll up to read. ctrl+R again")
                return
        if topic is not None:
            return


def _fn(mod, name):
    return globals()[name]


run([t for t in MENU if t[1] == 'traps'][0])
