# la.py - shared helpers for all topic modules
# number formatting, vectors, matrices, inverse, eigen, solver
from math import exp, log, sqrt

INF = float("inf")


def f(x, d=5):
    # format a number (or a list) with d significant digits
    if isinstance(x, (list, tuple)):
        return "[" + ", ".join([f(v, d) for v in x]) + "]"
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



# diag.py - bias/variance diagnosis, classification metrics, CV


def bv(target, train, dev):
    # bias = train - target, variance = dev - train (same units, e.g. %)
    b = train - target
    v = dev - train
    print("avoidable bias = train - target")
    print("  = " + f(train) + " - " + f(target) + " = " + f(b))
    print("variance = dev - train")
    print("  = " + f(dev) + " - " + f(train) + " = " + f(v))
    hb = b > v / 2 and b > 1
    hv = v > b / 2 and v > 1
    if hb and hv:
        print("-> HIGH BIAS and HIGH VARIANCE")
        print("more data: helps variance only;")
        print("fix bias first (bigger model)")
    elif hb:
        print("-> HIGH BIAS (underfit)")
        print("more data: NO (curves flat)")
        print("fix: more features, poly,")
        print("  smaller lam, bigger NN")
    elif hv:
        print("-> HIGH VARIANCE (overfit)")
        print("more data: YES likely")
        print("fix: more data, fewer feat,")
        print("  larger lam, smaller model")
    else:
        print("-> both small: model is fine")
    return [b, v]


def conf(tp, fp, fn, tn=0):
    # accuracy, precision, recall, F1, specificity from the counts
    n = tp + fp + fn + tn
    acc = (tp + tn) / n
    P = tp / (tp + fp) if tp + fp else 0
    R = tp / (tp + fn) if tp + fn else 0
    F = 2 * P * R / (P + R) if P + R else 0
    print("accuracy = (TP+TN)/N = " + f(tp + tn) + "/" + f(n) + " = " + f(acc))
    print("precision = TP/(TP+FP) = " + f(tp) + "/" + f(tp + fp) + " = " + f(P))
    print("recall = TP/(TP+FN) = " + f(tp) + "/" + f(tp + fn) + " = " + f(R))
    print("F1 = 2PR/(P+R) = " + f(F))
    if tn + fp:
        print("specificity = TN/(TN+FP) = " + f(tn / (tn + fp)))
        print("FPR = FP/(FP+TN) = " + f(fp / (tn + fp)))
    return [acc, P, R, F]


def conf2(y, yh, pos=1):
    # build the confusion counts from true labels y and predictions yh
    tp = fp = fn = tn = 0
    for i in range(len(y)):
        if yh[i] == pos and y[i] == pos:
            tp = tp + 1
        elif yh[i] == pos:
            fp = fp + 1
        elif y[i] == pos:
            fn = fn + 1
        else:
            tn = tn + 1
    print("TP=" + str(tp) + " FP=" + str(fp) + " FN=" + str(fn) + " TN=" + str(tn))
    return conf(tp, fp, fn, tn)


def f1(P=None, R=None, F=None, b=1):
    # F-beta = (1+b^2)PR/(b^2 P + R); give two of P, R, F
    b2 = b * b
    if F is None:
        F = (1 + b2) * P * R / (b2 * P + R)
        print("F = (1+b^2)PR/(b^2 P+R) = " + f(F))
        return F
    if R is None:
        R = F * b2 * P / ((1 + b2) * P - F)
        print("R = F b^2 P/((1+b^2)P - F) = " + f(R))
        return R
    P = F * R / ((1 + b2) * R - F * b2)
    print("P = F R/((1+b^2)R - F b^2) = " + f(P))
    return P


def kfold(m, k):
    # k-fold CV sizes
    v = m / k
    print("each fold: " + f(v) + " validation, " + f(m - v) + " training")
    print("models trained: " + str(k) + "; LOOCV: k = m = " + str(m))
    return v


def split(m, tr=0.6, va=0.2, te=0.2):
    # sizes of a train/validation/test split
    a = m * tr
    b = m * va
    c = m * te
    print("train " + f(a) + ", val " + f(b) + ", test " + f(c))
    print("fit on train, choose on val,")
    print("report once on test")
    return [a, b, c]


def ayuda():
    print("diag: bias/variance, metrics")
    print("bv(target,train,dev)")
    print("conf(tp,fp,fn,tn)  P R F1 acc")
    print("conf2(y,yh,pos=1)")
    print("f1(P=,R=,F=,b=1) solve missing")
    print("kfold(m,k)  split(m,.6,.2,.2)")


ayuda()
