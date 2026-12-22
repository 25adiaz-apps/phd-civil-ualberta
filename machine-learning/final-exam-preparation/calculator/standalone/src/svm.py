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



# svm.py - SVM: C and lambda, margin, hard margin by hand, kernels


def cl(lam=None, C=None):
    # C = 1/lam (give one)
    if C is None:
        C = 1 / lam
        print("C = 1/lam = 1/" + f(lam) + " = " + f(C))
    else:
        lam = 1 / C
        print("lam = 1/C = 1/" + f(C) + " = " + f(lam))
    print("large C = small lam: narrow margin,")
    print("  low bias, high variance (outliers)")
    print("small C = large lam: wide margin,")
    print("  high bias, low variance")
    return C


def kg(x, l, s2=None, sd=None):
    # gaussian kernel f = exp(-||x-l||^2/(2 s2)); s2 = sigma^2 (or sd = sigma)
    x = vec(x)
    l = vec(l)
    if s2 is None:
        s2 = sd * sd
    d2 = 0
    parts = []
    for i in range(len(x)):
        d2 = d2 + (x[i] - l[i]) ** 2
        parts.append("(" + f(x[i]) + "-" + f(l[i]) + ")^2")
    fv = exp(-d2 / (2 * s2))
    print("||x-l||^2 = " + " + ".join(parts) + " = " + f(d2))
    print("f = exp(-" + f(d2) + "/(2*" + f(s2) + ")) = " + f(fv))
    return fv


def kinv(fv, d2=None, s2=None):
    # gaussian kernel solved backwards: give f and one of d2 (=||x-l||^2), s2
    if s2 is None:
        s2 = -d2 / (2 * log(fv))
        print("s2 = -d2/(2 ln f) = " + f(s2) + "  (sigma = " + f(sqrt(s2)) + ")")
        return s2
    d2 = -2 * s2 * log(fv)
    print("d2 = -2 s2 ln f = " + f(d2) + "  (distance = " + f(sqrt(d2)) + ")")
    return d2


def land(th, x, L, s2):
    # predict with landmarks: f_i = kernel(x, l_i); y=1 if t0 + sum t_i f_i >= 0
    F = []
    for i in range(len(L)):
        print("f" + str(i + 1) + ":")
        F.append(kg(x, L[i], s2))
    return landf(th, F)


def landf(th, F):
    # decision value with the features f already known
    s = th[0]
    txt = f(th[0])
    for i in range(len(F)):
        s = s + th[i + 1] * F[i]
        txt = txt + " + " + f(th[i + 1]) + "*" + f(F[i])
    print("th'f = " + txt + " = " + f(s))
    print("-> y = " + ("1" if s >= 0 else "0"))
    return s


def lin(th, x):
    # linear SVM decision value th'x and class
    xb = withbias(th, x)
    s = dot(th, xb)
    print("th'x = " + dotstr(th, xb) + " = " + f(s))
    print("-> y = " + ("1" if s >= 0 else "0 (or -1)"))
    return s


def proj(x, w):
    # signed projection p of x onto w (w without t0) and ||w|| p
    x = vec(x)
    w = vec(w)
    nw = norm(w)
    p = dot(x, w) / nw
    print("||w|| = " + f(nw))
    print("p = x.w/||w|| = " + f(dot(x, w)) + "/" + f(nw) + " = " + f(p))
    print("||w|| p = " + f(nw * p) + "  (need >= 1 or <= -1)")
    return p


def pnorm(p):
    # ||theta|| from the projection p of the closest point: ||th|| p = 1
    t = 1 / abs(p)
    print("||th|| * p = 1 -> ||th|| = 1/" + f(abs(p)) + " = " + f(t))
    print("margin (each side) = 1/||th|| = " + f(abs(p)))
    print("total width = 2/||th|| = " + f(2 * abs(p)))
    return t


def width(w):
    # margin width from w (without t0)
    nw = norm(vec(w))
    print("||w|| = " + f(nw))
    print("half margin = 1/||w|| = " + f(1 / nw))
    print("width = 2/||w|| = " + f(2 / nw))
    return 2 / nw


def _lab(y):
    # labels to +1/-1
    out = []
    for v in y:
        out.append(1 if v == 1 else -1)
    return out


def _ok(w, b, X, Y):
    for i in range(len(X)):
        if Y[i] * (dot(w, X[i]) + b) < 1 - 1e-9:
            return 0
    return 1


def svm(X, y):
    # hard-margin SVM by hand (small data, 2 features)
    # X = [[x1,x2],...], y in {1,0} or {1,-1}
    Y = _lab(y)
    n = len(X)
    best = None
    for i in range(n):
        for j in range(n):
            if Y[i] == 1 and Y[j] == -1:
                d = sub(X[i], X[j])
                dd = dot(d, d)
                w = scal(2 / dd, d)
                mid = scal(0.5, add(X[i], X[j]))
                b = -dot(w, mid)
                if _ok(w, b, X, Y):
                    if best is None or norm(w) < norm(best[0]) - 1e-12:
                        best = (w, b, [i, j])
    if len(X[0]) == 2:
        for i in range(n):
            for k in range(i + 1, n):
                if Y[i] != Y[k]:
                    continue
                c = sub(X[k], X[i])
                r = [-c[1], c[0]]
                for j in range(n):
                    if Y[j] == Y[i]:
                        continue
                    den = dot(r, sub(X[i], X[j]))
                    if abs(den) < 1e-12:
                        continue
                    t = 2 * Y[i] / den
                    w = scal(t, r)
                    b = Y[i] - dot(w, X[i])
                    if _ok(w, b, X, Y):
                        if best is None or norm(w) < norm(best[0]) - 1e-12:
                            best = (w, b, [i, k, j])
    if best is None:
        print("not separable: no hard margin")
        return None
    w, b, sv = best
    print("support vectors: " + ", ".join(["P" + str(s + 1) for s in sv]))
    for s in sv:
        print("th'x(P" + str(s + 1) + ") = " + str(Y[s]))
    if len(sv) == 2:
        print("w parallel to P" + str(sv[0] + 1) + " - P" + str(sv[1] + 1) + " = " + f(sub(X[sv[0]], X[sv[1]])))
    else:
        print("w perpendicular to P" + str(sv[0] + 1) + "P" + str(sv[1] + 1))
    th = [b] + w
    print("th = " + f(th))
    print("boundary: " + f(b) + " + " + f(w[0]) + " x1 + " + f(w[1] if len(w) > 1 else 0) + " x2 = 0")
    print("||w|| = " + f(norm(w)) + "  width 2/||w|| = " + f(2 / norm(w)))
    print("check y*th'x >= 1 for all:")
    for i in range(n):
        v = dot(w, X[i]) + b
        print("P" + str(i + 1) + ": th'x = " + f(v) + "  y=" + str(Y[i]))
    return th


def hinge(z):
    # SVM costs: cost1 (y=1) = max(0, 1-z), cost0 (y=0) = max(0, 1+z)
    c1 = max(0, 1 - z)
    c0 = max(0, 1 + z)
    print("z = th'x = " + f(z))
    print("cost1 (y=1) = max(0,1-z) = " + f(c1))
    print("cost0 (y=0) = max(0,1+z) = " + f(c0))
    print("zero cost: y=1 needs z>=1, y=0 needs z<=-1")
    return [c1, c0]


def ayuda():
    print("svm: SVM and kernels")
    print("cl(lam=) or cl(C=)  C = 1/lam")
    print("kg(x,l,s2)  gaussian kernel")
    print("kinv(f,d2=) / kinv(f,s2=)")
    print("land(th,x,[l1,l2..],s2)")
    print("landf(th,[f1,f2..])")
    print("lin(th,x)  proj(x,w)")
    print("pnorm(p)  ||th|| = 1/p")
    print("width(w)  2/||w||")
    print("svm(X,y)  hard margin by hand")
    print("hinge(z)  cost1, cost0")


ayuda()
