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



# reg.py - linear regression, gradient descent, regularization


def _X(X):
    # rows of features (without the 1); a plain list = 1 feature
    rows = []
    for r in X:
        rows.append([1] + vec(r))
    return rows


def pred(th, x):
    # h(x) = th'x  (x without the 1)
    xb = withbias(th, x)
    h = dot(th, xb)
    print("h = " + dotstr(th, xb) + " = " + f(h))
    return h


def neq1(x, y):
    # normal equation with 1 feature, by hand (centred sums)
    m = len(x)
    xm = sum(x) / m
    ym = sum(y) / m
    sxx = 0
    sxy = 0
    syy = 0
    for i in range(m):
        sxx = sxx + (x[i] - xm) ** 2
        sxy = sxy + (x[i] - xm) * (y[i] - ym)
        syy = syy + (y[i] - ym) ** 2
    t1 = sxy / sxx
    t0 = ym - t1 * xm
    print("m = " + str(m))
    print("xbar = " + f(xm) + "  ybar = " + f(ym))
    print("Sxx = sum(x-xbar)^2 = " + f(sxx))
    print("Sxy = sum(x-xbar)(y-ybar) = " + f(sxy))
    print("t1 = Sxy/Sxx = " + f(t1))
    print("t0 = ybar - t1*xbar = " + f(t0))
    r2 = sxy * sxy / (sxx * syy) if syy > 0 else 1
    print("R^2 = " + f(r2))
    print("h(x) = " + f(t0) + " + " + f(t1) + " x")
    return [t0, t1]


def neq(X, y, lam=0):
    # normal equation th = (X'X + lam*L)^-1 X'y, column of ones added
    A = _X(X)
    At = T(A)
    XtX = mm(At, A)
    Xty = mv(At, y)
    print("X with ones column:")
    pm(A)
    pm(XtX, "X'X")
    print("X'y = " + f(Xty))
    if lam:
        n = len(XtX)
        for j in range(1, n):
            XtX[j][j] = XtX[j][j] + lam
        print("add lam to diagonal, not to t0:")
        pm(XtX, "X'X + lam*L")
    Mi = inv(XtX, 1)
    if Mi is None:
        print("X'X singular: use GD, drop features")
        return None
    pm(Mi, "inverse")
    th = mv(Mi, Xty)
    print("th = inv * X'y = " + f(th))
    return th


def cost(th, X, y, lam=0):
    # J = 1/(2m) sum (h - y)^2 + lam/(2m) sum_{j>=1} th_j^2
    A = _X(X)
    m = len(A)
    s = 0
    for i in range(m):
        h = dot(th, A[i])
        e = h - y[i]
        s = s + e * e
        print("i=" + str(i + 1) + ": h=" + f(h) + " h-y=" + f(e) + " sq=" + f(e * e))
    J = s / (2 * m)
    print("sum sq = " + f(s) + "  J = sum/(2m) = " + f(J))
    if lam:
        r = 0
        for j in range(1, len(th)):
            r = r + th[j] ** 2
        print("penalty = lam/(2m)*" + f(r) + " = " + f(lam * r / (2 * m)))
        J = J + lam * r / (2 * m)
        print("J total = " + f(J))
    return J


def gd(th, X, y, a, lam=0, it=1):
    # batch gradient descent, simultaneous update
    # th_j := th_j - a/m sum (h-y) x_j   (lam: th_j*(1-a*lam/m) for j>=1)
    A = _X(X)
    m = len(A)
    th = list(th)
    for k in range(it):
        print("--- iteration " + str(k + 1))
        err = []
        for i in range(m):
            h = dot(th, A[i])
            err.append(h - y[i])
        print("h - y = " + f(err))
        new = []
        for j in range(len(th)):
            g = 0
            for i in range(m):
                g = g + err[i] * A[i][j]
            g = g / m
            if lam and j > 0:
                nj = th[j] * (1 - a * lam / m) - a * g
                print("t" + str(j) + ": grad=" + f(g) + "  " + f(th[j]) + "*(1-" + f(a * lam / m) + ") - " + f(a) + "*" + f(g) + " = " + f(nj))
            else:
                nj = th[j] - a * g
                print("t" + str(j) + ": grad=" + f(g) + "  " + f(th[j]) + " - " + f(a) + "*" + f(g) + " = " + f(nj))
            new.append(nj)
        th = new
        print("th = " + f(th))
    return th


def step(t, g, a):
    # one update t := t - a*g (g = dJ/dt); sign tells the direction
    n = t - a * g
    print(f(t) + " - " + f(a) + "*" + f(g) + " = " + f(n))
    if g > 0:
        print("dJ/dt > 0 -> t decreases")
    elif g < 0:
        print("dJ/dt < 0 -> t increases")
    else:
        print("dJ/dt = 0 -> minimum, t stays")
    return n


def metr(y, yh):
    # MSE, RMSE, MAE, R^2 of predictions yh
    m = len(y)
    ym = sum(y) / m
    se = 0
    ae = 0
    st = 0
    for i in range(m):
        se = se + (y[i] - yh[i]) ** 2
        ae = ae + abs(y[i] - yh[i])
        st = st + (y[i] - ym) ** 2
    mse = se / m
    print("SSE = " + f(se) + "  MSE = SSE/m = " + f(mse))
    print("RMSE = sqrt(MSE) = " + f(sqrt(mse)))
    print("MAE = sum|y-yh|/m = " + f(ae / m))
    r2 = 1 - se / st if st > 0 else 1
    print("SST = " + f(st) + "  R^2 = 1-SSE/SST = " + f(r2))
    return [mse, sqrt(mse), ae / m, r2]


def scale(x):
    # feature scaling of one feature: (x - mean)/range and (x - mean)/std
    m = len(x)
    mu = sum(x) / m
    rg = max(x) - min(x)
    sd = sqrt(sum([(v - mu) ** 2 for v in x]) / m)
    print("mean = " + f(mu) + "  range = " + f(rg) + "  std(1/m) = " + f(sd))
    a = [(v - mu) / rg for v in x]
    b = [(v - mu) / sd for v in x]
    print("(x-mean)/range = " + f(a))
    print("(x-mean)/std = " + f(b))
    return b


def ayuda():
    print("reg: linear regression")
    print("pred(th,x)   h = th'x")
    print("neq1(x,y)    normal eq 1 feature")
    print("neq(X,y,lam=0) normal eq (any n)")
    print("cost(th,X,y,lam=0)  J")
    print("gd(th,X,y,a,lam=0,it=1)")
    print("step(t,dJdt,a)  one update")
    print("metr(y,yh)  MSE RMSE MAE R2")
    print("scale(x)  feature scaling")
    print("X: [[x1,x2],[..]] or [x,..]")


ayuda()
