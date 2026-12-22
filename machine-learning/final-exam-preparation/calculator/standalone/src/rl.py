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



# rl.py - reinforcement learning: Q-learning, returns, epsilon-greedy


def qu(q=0, r=None, g=0.8, mx=0, a=1, qn=None):
    # Q := Q + a(R + g*max Q(s',.) - Q)   (a=1: Q := R + g*max)
    # set ONE of r, g, mx, qn to None to solve for it (qn = new Q)
    if qn is None:
        tgt = r + g * mx
        qn = q + a * (tgt - q)
        print("target = R + g*max = " + f(r) + " + " + f(g) + "*" + f(mx) + " = " + f(tgt))
        print("Q = " + f(q) + " + " + f(a) + "*(" + f(tgt) + " - " + f(q) + ") = " + f(qn))
        return qn
    tgt = q + (qn - q) / a
    print("target = Q + (Qnew-Q)/a = " + f(tgt))
    if r is None:
        r = tgt - g * mx
        print("R = target - g*max = " + f(r))
        return r
    if g is None:
        g = (tgt - r) / mx
        print("g = (target - R)/max = " + f(g))
        return g
    mx = (tgt - r) / g
    print("max Q(s',.) = (target - R)/g = " + f(mx))
    return mx


def _q0(R):
    return [[0 if v is not None and v >= 0 else None for v in row] for row in R]


def _mx(Q, s):
    vals = [v for v in Q[s] if v is not None]
    return max(vals) if vals else 0


def _idx(S, x):
    return S.index(x)


def qtab(R, S="ABCDEF", g=0.8, a=1, it=400, show=2):
    # iterate Q(s,a) = R(s,a) + g*max Q(s',.) until it stops changing
    # R: square matrix, R[s][s'] = reward of moving s -> s', -1 = no door
    # (action = go to room s')
    n = len(R)
    Q = _q0(R)
    for t in range(it):
        Qn = [row[:] for row in Q]
        ch = 0
        for s in range(n):
            for sp in range(n):
                if Q[s][sp] is None:
                    continue
                new = Q[s][sp] + a * (R[s][sp] + g * _mx(Q, sp) - Q[s][sp])
                if abs(new - Q[s][sp]) > 1e-6:
                    ch = 1
                Qn[s][sp] = new
        Q = Qn
        if t < show:
            print("--- sweep " + str(t + 1))
            qshow(Q, S)
        if not ch:
            print("converged after " + str(t + 1) + " sweeps")
            break
    print("=== final Q")
    qshow(Q, S)
    return Q


def qshow(Q, S="ABCDEF"):
    # print the non-empty entries of Q
    for s in range(len(Q)):
        parts = []
        for sp in range(len(Q)):
            if Q[s][sp] is not None:
                parts.append(S[sp] + ":" + f(Q[s][sp], 4))
        print(S[s] + "  " + " ".join(parts))


def norm100(Q, S="ABCDEF"):
    # normalise so the largest entry is 100
    mx = max([v for row in Q for v in row if v is not None])
    N = [[None if v is None else v / mx * 100 for v in row] for row in Q]
    print("divide by " + f(mx) + ", times 100")
    qshow(N, S)
    return N


def ep(R, seq, Q=None, S="ABCDEF", g=0.8, a=1):
    # one episode following the given rooms, e.g. seq="DBF"
    # updates in order (order matters!)
    if Q is None:
        Q = _q0(R)
    for t in range(len(seq) - 1):
        s = _idx(S, seq[t])
        sp = _idx(S, seq[t + 1])
        nxt = [S[j] + "=" + f(Q[sp][j]) for j in range(len(Q)) if Q[sp][j] is not None]
        mx = _mx(Q, sp)
        old = Q[s][sp]
        new = old + a * (R[s][sp] + g * mx - old)
        print("Q(" + seq[t] + "," + seq[t + 1] + ") = " + f(old) + " + " + f(a) + "*(" + f(R[s][sp]) + " + " + f(g) + "*max(" + ", ".join(nxt) + ") - " + f(old) + ")")
        print("  = " + f(new))
        Q[s][sp] = new
    return Q


def path(Q, s, goal, S="ABCDEF"):
    # greedy path: from each room take the action with the largest Q
    i = _idx(S, s)
    g = _idx(S, goal)
    out = S[i]
    for t in range(len(Q) + 2):
        if i == g:
            break
        row = Q[i]
        best = None
        for j in range(len(row)):
            if row[j] is not None and (best is None or row[j] > row[best] + 1e-9):
                best = j
        ties = [S[j] for j in range(len(row)) if row[j] is not None and abs(row[j] - row[best]) < 1e-9]
        if len(ties) > 1:
            out = out + "(tie " + "/".join(ties) + ")"
        i = best
        out = out + "->" + S[i]
    print(out)
    return out


def ret(rs, g):
    # discounted return G = r1 + g r2 + g^2 r3 + ...
    G = 0
    parts = []
    for k in range(len(rs)):
        G = G + (g ** k) * rs[k]
        parts.append(f(g) + "^" + str(k) + "*" + f(rs[k]))
    print("G = " + " + ".join(parts) + " = " + f(G))
    return G


def geo(r, g):
    # infinite constant reward r forever: r/(1-g)  (e.g. Q(F,F) = 100/0.2)
    v = r / (1 - g)
    print("r/(1-g) = " + f(r) + "/" + f(1 - g) + " = " + f(v))
    return v


def egr(eps, na):
    # epsilon-greedy probabilities with na actions
    pg = 1 - eps + eps / na
    print("explore with prob eps = " + f(eps) + ", exploit 1-eps = " + f(1 - eps))
    print("if the random pick is uniform over all " + str(na) + ":")
    print("  P(greedy) = 1-eps+eps/na = " + f(pg))
    print("  P(each other) = eps/na = " + f(eps / na))
    return pg


def ayuda():
    print("rl: Q-learning")
    print("qu(q,r,g,mx,a=1,qn=None)")
    print("  one update; None = unknown")
    print("qtab(R,'ABCDEF',g=.8,a=1)")
    print("  R[s][s'], -1 = no door")
    print("ep(R,'DBF',Q,S,g,a) episode")
    print("path(Q,'C','F',S)  qshow(Q,S)")
    print("norm100(Q,S)")
    print("ret([r1,r2,..],g)  geo(r,g)")
    print("egr(eps,na)  epsilon-greedy")


ayuda()
