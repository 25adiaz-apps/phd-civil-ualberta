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



# logi.py - logistic regression, one-vs-all, softmax


def logit(p):
    # inverse sigmoid: z such that g(z) = p
    z = log(p / (1 - p))
    print("z = ln(p/(1-p)) = ln(" + f(p) + "/" + f(1 - p) + ") = " + f(z))
    return z


def odds(p):
    # odds and log-odds of a probability
    o = p / (1 - p)
    print("odds = p/(1-p) = " + f(o))
    print("log-odds = ln(odds) = " + f(log(o)) + "  (= th'x)")
    return o


def lpred(th, x, t=0.5):
    # z = th'x, h = g(z), class with threshold t
    xb = withbias(th, x)
    z = dot(th, xb)
    h = sig(z)
    print("z = " + dotstr(th, xb) + " = " + f(z))
    print("h = g(z) = 1/(1+e^-z) = " + f(h))
    y = 1 if h >= t else 0
    print("h >= " + f(t) + " ?  ->  y = " + str(y))
    return h


def bound(th):
    # decision boundary th'x = 0 for 1 or 2 features, and the y=1 side
    if len(th) == 2:
        t0, t1 = th
        x1 = -t0 / t1
        print(f(t0) + " + " + f(t1) + " x1 = 0  ->  x1 = " + f(x1))
        side = "x1 >= " + f(x1) if t1 > 0 else "x1 <= " + f(x1)
        print("y=1 where th'x>=0: " + side)
        return x1
    t0, t1, t2 = th[0], th[1], th[2]
    print("boundary: " + f(t0) + " + " + f(t1) + " x1 + " + f(t2) + " x2 = 0")
    if t2 == 0:
        x1 = -t0 / t1
        print("vertical line x1 = " + f(x1))
        side = "x1 >= " + f(x1) + " (right)" if t1 > 0 else "x1 <= " + f(x1) + " (left)"
        print("y=1 side: " + side)
        return x1
    if t1 == 0:
        x2 = -t0 / t2
        print("horizontal line x2 = " + f(x2))
        side = "x2 >= " + f(x2) + " (above)" if t2 > 0 else "x2 <= " + f(x2) + " (below)"
        print("y=1 side: " + side)
        return x2
    m = -t1 / t2
    b = -t0 / t2
    print("x2 = " + f(m) + " x1 + " + f(b))
    print("cuts: x1 = " + f(-t0 / t1) + " (x2=0), x2 = " + f(b) + " (x1=0)")
    side = "above the line" if t2 > 0 else "below the line"
    print("y=1 side: " + side + " (th'x >= 0)")
    print("check origin: th'x = " + f(t0) + (" -> y=1" if t0 >= 0 else " -> y=0"))
    return [m, b]


def bcirc(t0, a, b):
    # boundary t0 + a x1^2 + b x2^2 = 0 (circle/ellipse)
    if a == b:
        r2 = -t0 / a
        print("x1^2 + x2^2 = " + f(r2) + "  -> circle radius " + f(sqrt(abs(r2))))
    else:
        print("x1^2/" + f(-t0 / a) + " + x2^2/" + f(-t0 / b) + " = 1 (ellipse)")
    ins = t0 >= 0
    print("at origin th'x = " + f(t0) + " -> inside is y=" + ("1" if ins else "0") + ", outside y=" + ("0" if ins else "1"))


def lcost(h, y):
    # cost of one example: -y ln h - (1-y) ln(1-h)
    if y == 1:
        c = INF if h <= 0 else -log(h)
        print("y=1: cost = -ln(h) = -ln(" + f(h) + ") = " + f(c))
    else:
        c = INF if h >= 1 else -log(1 - h)
        print("y=0: cost = -ln(1-h) = -ln(" + f(1 - h) + ") = " + f(c))
    return c


def lcostJ(th, X, y, lam=0):
    # J = -(1/m) sum [y ln h + (1-y) ln(1-h)] + lam/(2m) sum th_j^2
    m = len(X)
    s = 0
    for i in range(m):
        xb = withbias(th, X[i])
        h = sig(dot(th, xb))
        c = -log(h) if y[i] == 1 else -log(1 - h)
        s = s + c
        print("i=" + str(i + 1) + ": h=" + f(h) + " y=" + str(y[i]) + " cost=" + f(c))
    J = s / m
    print("J = sum/m = " + f(J))
    if lam:
        r = sum([t * t for t in th[1:]])
        J = J + lam * r / (2 * m)
        print("+ lam/(2m)*" + f(r) + " -> J = " + f(J))
    return J


def lgd(th, X, y, a, lam=0, it=1):
    # GD for logistic: same form as linear, h = g(th'x)
    m = len(X)
    th = list(th)
    for k in range(it):
        print("--- iteration " + str(k + 1))
        rows = [withbias(th, X[i]) for i in range(m)]
        err = []
        for i in range(m):
            h = sig(dot(th, rows[i]))
            err.append(h - y[i])
            print("i=" + str(i + 1) + ": h=" + f(h) + "  h-y=" + f(h - y[i]))
        new = []
        for j in range(len(th)):
            g = sum([err[i] * rows[i][j] for i in range(m)]) / m
            if lam and j > 0:
                g = g + lam * th[j] / m
            new.append(th[j] - a * g)
            print("t" + str(j) + ": grad=" + f(g) + " -> " + f(th[j]) + " - " + f(a) + "*" + f(g) + " = " + f(new[j]))
        th = new
    print("th = " + f(th))
    return th


def smax(z):
    # softmax of scores z
    e = [exp(v) for v in z]
    s = sum(e)
    p = [v / s for v in e]
    print("e^z = " + f(e))
    print("sum = " + f(s))
    print("P = e^z/sum = " + f(p))
    k = p.index(max(p))
    print("class = " + str(k + 1) + "  (sum P = 1)")
    return p


def smaxp(TH, x):
    # softmax with parameter rows TH = [th1, th2, ...] (each with t0)
    z = []
    for k in range(len(TH)):
        xb = withbias(TH[k], x)
        zk = dot(TH[k], xb)
        z.append(zk)
        print("z" + str(k + 1) + " = " + dotstr(TH[k], xb) + " = " + f(zk))
    return smax(z)


def ova(TH, x):
    # one-vs-all prediction: K logistic classifiers, take the largest h
    hs = []
    for k in range(len(TH)):
        xb = withbias(TH[k], x)
        z = dot(TH[k], xb)
        h = sig(z)
        hs.append(h)
        print("class " + str(k + 1) + ": z=" + f(z) + "  h=" + f(h))
    k = hs.index(max(hs))
    print("predict class " + str(k + 1) + " (largest h)")
    print("sum h = " + f(sum(hs)) + " (need not be 1)")
    return hs


def relab(y, k):
    # one-vs-all training labels for class k: 1 if y==k else 0
    yk = [1 if v == k else 0 for v in y]
    print("class " + str(k) + " vs rest: y = " + f(yk))
    return yk


def ovatrain(TH, X, y, a, it=1):
    # train one-vs-all: for each class k relabel and run logistic GD
    # TH: one start row per class; classes are 1..K
    out = []
    for k in range(len(TH)):
        print("=== classifier " + str(k + 1) + " ===")
        yk = relab(y, k + 1)
        out.append(lgd(TH[k], X, yk, a, 0, it))
    return out


def smcost(TH, X, y):
    # softmax cross-entropy J = -(1/m) sum ln P(y_i), classes 1..K
    m = len(X)
    s = 0
    for i in range(m):
        z = [dot(TH[k], withbias(TH[k], X[i])) for k in range(len(TH))]
        e = [exp(v) for v in z]
        p = e[y[i] - 1] / sum(e)
        s = s - log(p)
        print("i=" + str(i + 1) + ": P(y=" + str(y[i]) + ")=" + f(p) + "  -lnP=" + f(-log(p)))
    print("J = " + f(s / m))
    return s / m


def smgd(TH, X, y, a, it=1):
    # softmax GD: th_k := th_k - a/m sum (P_k - 1{y=k}) x
    m = len(X)
    K = len(TH)
    TH = [list(r) for r in TH]
    for t in range(it):
        print("--- iteration " + str(t + 1))
        G = [[0] * len(TH[0]) for k in range(K)]
        for i in range(m):
            xb = withbias(TH[0], X[i])
            z = [dot(TH[k], xb) for k in range(K)]
            e = [exp(v) for v in z]
            s = sum(e)
            P = [v / s for v in e]
            d = [P[k] - (1 if y[i] == k + 1 else 0) for k in range(K)]
            print("i=" + str(i + 1) + ": P=" + f(P) + "  P-1{y=k}=" + f(d))
            for k in range(K):
                for j in range(len(xb)):
                    G[k][j] = G[k][j] + d[k] * xb[j] / m
        for k in range(K):
            TH[k] = [TH[k][j] - a * G[k][j] for j in range(len(TH[k]))]
            print("grad" + str(k + 1) + " = " + f(G[k]) + " -> th" + str(k + 1) + " = " + f(TH[k]))
    return TH


def ayuda():
    print("logi: logistic, OvA, softmax")
    print("sig(z) logit(p) odds(p)")
    print("lpred(th,x,t=.5)  h and class")
    print("bound(th)  boundary + y=1 side")
    print("bcirc(t0,a,b) t0+a x1^2+b x2^2")
    print("lcost(h,y)  one example")
    print("lcostJ(th,X,y,lam=0)")
    print("lgd(th,X,y,a,lam=0,it=1)")
    print("smax(z)  smaxp(TH,x)")
    print("ova(TH,x)  relab(y,k)")
    print("ovatrain(TH,X,y,a,it=1)")
    print("smcost(TH,X,y) smgd(TH,X,y,a)")


# ml.py - menu of the ML exam library (CIV E 779)
# ctrl+R -> pick a topic -> pick a problem -> type the data
# -> steps and answer. Enter = default value shown in [ ].
# lists: 1,2,3   matrices: typed row by row (fila 1, fila 2, ...)
# x = unknown (for the "solve for" problems), ans = last result,
# < = cancel and go back.
from math import exp, log, sqrt

R = "?"   # required value (no default)

# topic: (title, module, [(label, function, [(prompt, default), ...])])
# a prompt starting with $ is read as plain text (no quotes needed)
MENU = [
 ("Regresion", "reg", [
  ("Prediccion h", "pred", [("theta t0,t1,..", R), ("x (sin el 1)", R)]),
  ("Ec normal 1 var", "neq1", [("x lista", R), ("y lista", R)]),
  ("Ec normal n var", "neq", [("#X (fila = 1 ejemplo)", R), ("y lista", R), ("lambda", 0)]),
  ("Costo J", "cost", [("theta", R), ("X", R), ("y", R), ("lambda", 0)]),
  ("Desc gradiente", "gd", [("theta inicial", R), ("X", R), ("y", R), ("alfa", R), ("lambda", 0), ("iteraciones", 1)]),
  ("Paso t-a*dJ/dt", "step", [("t", R), ("dJ/dt", R), ("alfa", R)]),
  ("MSE RMSE MAE R2", "metr", [("y reales", R), ("y predichas", R)]),
  ("Escalado", "scale", [("x lista", R)]),
 ]),
 ("Logist/softmax", "logi", [
  ("h y clase", "lpred", [("theta t0,t1,..", R), ("x (sin el 1)", R), ("umbral", 0.5)]),
  ("Frontera recta", "bound", [("theta t0,t1,t2", R)]),
  ("Frontera circ", "bcirc", [("t0", R), ("coef x1^2", R), ("coef x2^2", R)]),
  ("Costo 1 ejemplo", "lcost", [("h", R), ("y (0 o 1)", R)]),
  ("Costo J total", "lcostJ", [("theta", R), ("X", R), ("y", R), ("lambda", 0)]),
  ("GD logistico", "lgd", [("theta", R), ("X", R), ("y", R), ("alfa", R), ("lambda", 0), ("iteraciones", 1)]),
  ("Softmax thetas", "smaxp", [("#thetas (fila = 1 clase)", R), ("x (sin el 1)", R)]),
  ("Softmax con z", "smax", [("z z1,z2,..", R)]),
  ("1vsTodos predic", "ova", [("#thetas (fila = 1 clase)", R), ("x (sin el 1)", R)]),
  ("1vsTodos etiq", "relab", [("y lista", R), ("clase k", R)]),
  ("1vsTodos entren", "ovatrain", [("#thetas iniciales (fila=clase)", R), ("X", R), ("y (1..K)", R), ("alfa", R), ("iteraciones", 1)]),
  ("Softmax costo", "smcost", [("#thetas (fila = 1 clase)", R), ("X", R), ("y (1..K)", R)]),
  ("Softmax GD", "smgd", [("#thetas iniciales (fila=clase)", R), ("X", R), ("y (1..K)", R), ("alfa", R), ("iteraciones", 1)]),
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
  ("Landmarks", "land", [("theta t0,t1,..", R), ("x", R), ("#landmarks (fila = 1 l)", R), ("sigma^2", R)]),
  ("Landmarks con f", "landf", [("theta t0,t1,..", R), ("f f1,f2,..", R)]),
  ("SVM a mano", "svm", [("#X (fila = 1 ejemplo)", R), ("y (1/0 o 1/-1)", R)]),
  ("||th|| con p", "pnorm", [("p (punto cercano)", R)]),
  ("Proyeccion p", "proj", [("x", R), ("w (sin t0)", R)]),
  ("Ancho margen", "width", [("w (sin t0)", R)]),
  ("Decision th'x", "lin", [("theta", R), ("x", R)]),
  ("cost1 y cost0", "hinge", [("z = th'x", R)]),
 ]),
 ("Redes neuron.", "nn", [
  ("Forward", "fwdm", [("x (sin el 1)", R), ("#Theta1 (fila=neurona, 1o sesgo)", R), ("#Theta2 (Enter=no hay)", None), ("#Theta3 (Enter=no hay)", None), ("$activ s/r/t/l/m", "s")]),
  ("Que compuerta", "gate", [("pesos b,w1,w2", R)]),
  ("Pesos AND/OR..", "gatew", []),
  ("XNOR (2 capas)", "xnor", [("x1", R), ("x2", R)]),
  ("XOR (2 capas)", "xor", [("x1", R), ("x2", R)]),
  ("Backprop", "bp", [("x entradas", R), ("t objetivos", R), ("#W1 (fila = neurona oculta)", R), ("b1 (num o lista)", R), ("#W2 (fila = neurona salida)", R), ("b2 (num o lista)", R), ("alfa", 0.5), ("$costo se/ce", "se"), ("$salida s/l", "s")]),
  ("Num parametros", "npar", [("capas s1,s2,..", R)]),
  ("Derivada g'(z)", "dg", [("z", R), ("$activ s/r/t/l", "s")]),
  ("Atencion", "att", [("q", R), ("#K (fila = 1 clave)", R), ("#V (fila = 1 valor)", R)]),
  ("Actualizar peso", "upd", [("w", R), ("gradiente", R), ("alfa", R)]),
 ]),
 ("CNN", "cnn", [
  ("Correlacion", "xcorr", [("#imagen", R), ("#kernel", R), ("padding", 0), ("stride", 1), ("sesgo", 0), ("solo fila,col", None)]),
  ("Convolucion", "conv", [("#imagen", R), ("#kernel", R), ("padding", 0), ("stride", 1), ("sesgo", 0), ("solo fila,col", None)]),
  ("Varios canales", "mconvm", [("#canal 1", R), ("#kernel 1", R), ("#canal 2", R), ("#kernel 2", R), ("#canal 3 (Enter=no hay)", None), ("#kernel 3 (Enter=no hay)", None), ("sesgo", 0), ("padding", 0), ("stride", 1), ("solo fila,col", None)]),
  ("Tamano salida", "osz", [("n entrada (x=?)", R), ("k kernel (x=?)", R), ("p padding (x=?)", 0), ("s stride (x=?)", 1), ("o salida (x=?)", None)]),
  ("Param conv", "cpar", [("k kernel", R), ("canales entrada", R), ("filtros", R)]),
  ("Param densa", "fcpar", [("entradas", R), ("salidas", R)]),
  ("Pooling", "pool", [("#matriz", R), ("ventana", 2), ("stride", 2), ("$max/avg", "max")]),
  ("Red completa", "net", [("alto", R), ("ancho", R), ("canales", R), ("#capas: c,k,nf,s,p / p,f,s / f,n", R)]),
 ]),
 ("k-means", "km", [
  ("Asignar c(i)", "assign", [("#puntos (fila = 1 punto)", R), ("#centroides (fila = 1)", R)]),
  ("Mover centros", "move", [("#puntos (fila = 1 punto)", R), ("c c1,c2,..", R), ("K", None)]),
  ("Costo J", "kcost", [("#puntos (fila = 1 punto)", R), ("c", R), ("#centroides (fila = 1)", R)]),
  ("k-means todo", "km", [("#puntos (fila = 1 punto)", R), ("#centroides iniciales", R), ("max iteraciones", 10)]),
  ("Codo", "elbow", [("J J1,J2,..", R)]),
 ]),
 ("PCA", "pca", [
  ("PCA completo", "pca", [("#X (fila = 1 ejemplo)", R), ("k componentes", 1), ("1/(m-1)? 1=si", 0), ("escalar? 1=si", 0)]),
  ("Eigen 2x2", "eig2", [("#matriz 2x2", R)]),
  ("Eigen nxn", "eig", [("#matriz simetrica", R)]),
  ("Covarianza", "cov", [("#X centrada", R), ("1/(m-1)? 1=si", 0)]),
  ("Proyectar z", "proj", [("x", R), ("#U (fila = 1 vector propio)", R)]),
  ("Reconstruir x", "rec", [("z", R), ("#U (fila = 1 vector propio)", R)]),
  ("Var retenida", "ret", [("S S11,S22,..", R), ("k", None), ("objetivo", 0.99)]),
 ]),
 ("Q-learning", "rl", [
  ("Actualizar Q", "qu", [("Q actual (x=?)", 0), ("R recompensa (x=?)", R), ("gamma (x=?)", 0.8), ("max Q(s',.) (x=?)", 0), ("alfa", 1), ("Q nuevo (x=?)", None)]),
  ("Tabla Q", "qtab", [("#R (fila = estado, -1=no)", R), ("$estados", "ABCDEF"), ("gamma", 0.8), ("alfa", 1)]),
  ("Episodio", "ep", [("#R (fila = estado)", R), ("$recorrido ej DBF", R), ("#Q (ans o Enter=0)", None), ("$estados", "ABCDEF"), ("gamma", 0.8), ("alfa", 1)]),
  ("Camino optimo", "path", [("#Q (Enter = ultima)", "ans"), ("$desde", R), ("$hasta", R), ("$estados", "ABCDEF")]),
  ("Normalizar 100", "norm100", [("#Q (Enter = ultima)", "ans"), ("$estados", "ABCDEF")]),
  ("Retorno G", "ret", [("r r1,r2,..", R), ("gamma", R)]),
  ("Serie r/(1-g)", "geo", [("r", R), ("gamma", R)]),
  ("epsilon-greedy", "egr", [("epsilon", R), ("num acciones", R)]),
 ]),
 ("Matrices", "la", [
  ("Inversa", "inv", [("#matriz", R), ("mostrar 2x2", 1)]),
  ("Determinante", "det", [("#matriz", R)]),
  ("Producto A*B", "mm", [("#A", R), ("#B", R)]),
  ("Resolver Ax=b", "solve", [("#A", R), ("b", R)]),
  ("Eigen", "eig", [("#matriz simetrica", R)]),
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


def _ev(s):
    env = {"ans": ans, "exp": exp, "log": log, "sqrt": sqrt, "None": None,
           "c": "c", "p": "p", "f": "f", "same": "same"}
    try:
        return _lst(eval(s, env))
    except TypeError:
        return _lst(eval(s))


def _lst(v):
    # tuples (typed without brackets) -> lists
    if isinstance(v, tuple):
        return [_lst(x) for x in v]
    if isinstance(v, list):
        return [_lst(x) for x in v]
    return v


def _parse(s):
    # "1,2,3" -> list ; "1,2;3,4" -> matrix (rows split by ;)
    # "a;b|c;d" -> list of matrices (split by |) ; brackets also work
    if "|" in s:
        return [_parse(part) for part in s.split("|")]
    if ";" in s:
        rows = []
        for r in s.split(";"):
            r = r.strip()
            if r == "":
                continue
            v = _ev(r)
            rows.append(v if isinstance(v, list) else [v])
        return rows
    return _ev(s)


def _rows(first):
    # matrix typed row by row: first row given, ask the rest
    rows = [_row(first)]
    k = 2
    while True:
        t = input("  fila " + str(k) + " (Enter=fin): ").strip()
        if t == "":
            return rows
        if t == "<":
            return None
        rows.append(_row(t))
        k = k + 1


def _row(t):
    v = _ev(t)
    return v if isinstance(v, list) else [v]


def _val(prompt, default):
    # read one input; returns (ok, value)
    text = prompt[0] == "$"
    if text:
        prompt = prompt[1:]
    matx = prompt[0] == "#"
    if matx:
        prompt = prompt[1:] + ", fila 1"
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
            if matx and ";" not in s and not s.startswith("["):
                m = _rows(s)
                if m is None:
                    return 0, None
                return 1, m
            return 1, _parse(s)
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


run([t for t in MENU if t[1] == 'logi'][0])
