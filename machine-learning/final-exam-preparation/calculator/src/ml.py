# ml.py - menu of the ML exam library (CIV E 779)
# ctrl+R -> pick a topic -> pick a problem -> type the data
# -> steps and answer. Enter = default value shown in [ ].
# x = unknown (for the "solve for" problems), ans = last result,
# < = cancel and go back.
from math import exp, log, sqrt
from la import f, pm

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


run()
