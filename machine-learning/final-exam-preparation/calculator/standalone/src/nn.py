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



# nn.py - neural networks: forward, gates, backprop, parameters, attention


def act(z, a):
    # activation: s sigmoid, r relu, t tanh, l linear
    if a == "r":
        return max(0, z)
    if a == "t":
        e1 = exp(z)
        e2 = exp(-z)
        return (e1 - e2) / (e1 + e2)
    if a == "l":
        return z
    return sig(z)


def dg(z, a="s"):
    # derivative of the activation at z
    if a == "r":
        d = 1 if z > 0 else 0
    elif a == "t":
        t = act(z, "t")
        d = 1 - t * t
    elif a == "l":
        d = 1
    else:
        s = sig(z)
        d = s * (1 - s)
        print("g'(z) = g(1-g) = " + f(s) + "*" + f(1 - s))
    print("g'(" + f(z) + ") = " + f(d))
    return d


def fwd(x, Ws, a="s"):
    # forward pass. Ws = [Theta1, Theta2, ...]; each row = one unit of the
    # next layer, FIRST column = bias weight (course: s_{l+1} x (s_l+1))
    # a = activation per layer, e.g. "s", "rs", "rrl"; "m" = softmax
    acts = vec(x)
    for L in range(len(Ws)):
        W = mat(Ws[L])
        al = a[L] if len(a) > L else a[-1]
        xb = [1] + acts
        z = []
        print("--- layer " + str(L + 2) + " (a0 = 1)")
        for j in range(len(W)):
            zj = dot(W[j], xb)
            z.append(zj)
            print("z" + str(j + 1) + " = " + dotstr(W[j], xb) + " = " + f(zj))
        if al == "m":
            e = [exp(v) for v in z]
            s = sum(e)
            acts = [v / s for v in e]
            print("softmax: a = " + f(acts))
        else:
            acts = [act(v, al) for v in z]
            print("a = g(z) = " + f(acts))
    print("h(x) = " + f(acts))
    return acts


def gate(w):
    # truth table of one sigmoid neuron w = [b, w1, w2] (or [b, w1])
    names = {"0001": "AND", "0111": "OR", "1110": "NAND", "1000": "NOR",
             "0110": "XOR (impossible: 1 neuron)", "1001": "XNOR (impossible)",
             "0011": "x1", "0101": "x2", "1100": "NOT x1", "1010": "NOT x2",
             "0010": "x1 AND NOT x2", "0100": "NOT x1 AND x2",
             "1101": "NOT x1 OR x2", "1011": "x1 OR NOT x2",
             "0000": "always 0", "1111": "always 1"}
    if len(w) == 2:
        out = ""
        for x1 in [0, 1]:
            z = w[0] + w[1] * x1
            h = sig(z)
            out = out + ("1" if h >= 0.5 else "0")
            print("x1=" + str(x1) + ": g(" + f(z) + ") = " + f(h, 3))
        print("-> " + {"10": "NOT x1", "01": "x1 (identity)", "00": "always 0", "11": "always 1"}[out])
        return out
    out = ""
    for x1 in [0, 1]:
        for x2 in [0, 1]:
            z = w[0] + w[1] * x1 + w[2] * x2
            h = sig(z)
            out = out + ("1" if h >= 0.5 else "0")
            print(str(x1) + " " + str(x2) + ": g(" + f(z) + ") = " + f(h, 3))
    print("-> " + names[out])
    return out


def gatew():
    # standard weights [b, w1, w2]
    print("AND  [-30, 20, 20]")
    print("OR   [-10, 20, 20]")
    print("NAND [ 30,-20,-20]")
    print("NOR  [ 10,-20,-20]")
    print("NOT  [ 10,-20]")
    print("XNOR = OR(AND, NOR): hidden layer")
    print("XOR  = AND(OR, NAND): hidden layer")


def xnor(x1, x2):
    # XNOR with one hidden layer: a1 = AND, a2 = NOR, out = OR(a1, a2)
    a1 = sig(-30 + 20 * x1 + 20 * x2)
    a2 = sig(10 - 20 * x1 - 20 * x2)
    h = sig(-10 + 20 * a1 + 20 * a2)
    print("a1=AND=" + f(a1, 3) + " a2=NOR=" + f(a2, 3) + " h=OR=" + f(h, 3))
    return h


def xor(x1, x2):
    # XOR with one hidden layer: a1 = OR, a2 = NAND, out = AND(a1, a2)
    a1 = sig(-10 + 20 * x1 + 20 * x2)
    a2 = sig(30 - 20 * x1 - 20 * x2)
    h = sig(-30 + 20 * a1 + 20 * a2)
    print("a1=OR=" + f(a1, 3) + " a2=NAND=" + f(a2, 3) + " h=AND=" + f(h, 3))
    return h


def _bv(b, n):
    # bias as a list (a single number is shared by the layer)
    if isnum(b):
        return [b] * n
    return list(b)


def bp(x, t, W1, b1, W2, b2, a=0.5, loss="se", out="s"):
    # backprop, 1 hidden layer (sigmoid). W rows = units, cols = inputs.
    # mattmazur: W1=[[w1,w2],[w3,w4]] W2=[[w5,w6],[w7,w8]] b1=.35 b2=.6
    # loss "se": J = 1/2 sum (t-a)^2 ; "ce": cross-entropy (d = a - t)
    # out "s" sigmoid output, "l" linear output
    x = vec(x)
    t = vec(t)
    W1 = mat(W1)
    W2 = mat(W2)
    nh = len(W1)
    no = len(W2)
    B1 = _bv(b1, nh)
    B2 = _bv(b2, no)
    print("=== forward")
    zh = []
    ah = []
    for j in range(nh):
        z = dot(W1[j], x) + B1[j]
        zh.append(z)
        ah.append(sig(z))
        print("zh" + str(j + 1) + " = " + dotstr(W1[j], x) + " + " + f(B1[j]) + " = " + f(z) + "  ah=" + f(ah[j]))
    zo = []
    ao = []
    for k in range(no):
        z = dot(W2[k], ah) + B2[k]
        zo.append(z)
        ao.append(sig(z) if out == "s" else z)
        print("zo" + str(k + 1) + " = " + dotstr(W2[k], ah) + " + " + f(B2[k]) + " = " + f(z) + "  ao=" + f(ao[k]))
    if loss == "se":
        J = sum([0.5 * (t[k] - ao[k]) ** 2 for k in range(no)])
        print("J = sum 1/2 (t-a)^2 = " + f(J))
    else:
        J = -sum([t[k] * log(ao[k]) + (1 - t[k]) * log(1 - ao[k]) for k in range(no)])
        print("J (cross-entropy) = " + f(J))
    print("=== output deltas")
    do = []
    for k in range(no):
        if loss == "se" and out == "s":
            d = (ao[k] - t[k]) * ao[k] * (1 - ao[k])
            print("do" + str(k + 1) + " = (a-t)a(1-a) = (" + f(ao[k]) + "-" + f(t[k]) + ")*" + f(ao[k]) + "*" + f(1 - ao[k]) + " = " + f(d))
        else:
            d = ao[k] - t[k]
            print("do" + str(k + 1) + " = a - t = " + f(d))
        do.append(d)
    print("=== dJ/dW2 = do_k * ah_j")
    G2 = []
    for k in range(no):
        row = []
        for j in range(nh):
            g = do[k] * ah[j]
            row.append(g)
            print("W2[" + str(k + 1) + "][" + str(j + 1) + "]: " + f(do[k]) + "*" + f(ah[j]) + " = " + f(g))
        G2.append(row)
    print("=== hidden deltas (old W2)")
    dh = []
    for j in range(nh):
        s = 0
        txt = []
        for k in range(no):
            s = s + do[k] * W2[k][j]
            txt.append(f(do[k]) + "*" + f(W2[k][j]))
        d = s * ah[j] * (1 - ah[j])
        dh.append(d)
        print("dh" + str(j + 1) + " = (" + " + ".join(txt) + ")*" + f(ah[j]) + "*" + f(1 - ah[j]) + " = " + f(d))
    print("=== dJ/dW1 = dh_j * x_i")
    G1 = []
    for j in range(nh):
        row = []
        for i in range(len(x)):
            g = dh[j] * x[i]
            row.append(g)
            print("W1[" + str(j + 1) + "][" + str(i + 1) + "]: " + f(dh[j]) + "*" + f(x[i]) + " = " + f(g))
        G1.append(row)
    print("bias grads: b2 = do " + f(do) + "  b1 = dh " + f(dh))
    print("(shared bias: b2 = " + f(sum(do)) + ", b1 = " + f(sum(dh)) + ")")
    print("=== update w := w - a*grad, a = " + f(a))
    N2 = [[W2[k][j] - a * G2[k][j] for j in range(nh)] for k in range(no)]
    N1 = [[W1[j][i] - a * G1[j][i] for i in range(len(x))] for j in range(nh)]
    pm(N2, "W2 new")
    pm(N1, "W1 new")
    return [N1, N2]


def npar(sizes):
    # parameters of a fully connected network, sizes = [s1, s2, ..., sL]
    tot = 0
    for l in range(len(sizes) - 1):
        r = sizes[l + 1]
        c = sizes[l] + 1
        print("Theta" + str(l + 1) + ": " + str(r) + " x " + str(c) + " = " + str(r * c))
        tot = tot + r * c
    print("total = " + str(tot) + " (weights + biases)")
    return tot


def att(q, K, V):
    # scaled dot-product attention for one query: softmax(q.k/sqrt(d)) V
    q = vec(q)
    d = len(q)
    s = []
    for i in range(len(K)):
        v = dot(q, K[i]) / sqrt(d)
        s.append(v)
        print("score" + str(i + 1) + " = q.k" + str(i + 1) + "/sqrt(" + str(d) + ") = " + f(v))
    e = [exp(v) for v in s]
    w = [v / sum(e) for v in e]
    print("weights = softmax = " + f(w))
    o = [0] * len(V[0])
    for i in range(len(V)):
        for j in range(len(V[0])):
            o[j] = o[j] + w[i] * V[i][j]
    print("output = sum w_i v_i = " + f(o))
    return o


def upd(w, g, a):
    # w := w - a*g
    n = w - a * g
    print(f(w) + " - " + f(a) + "*" + f(g) + " = " + f(n))
    return n


def ayuda():
    print("nn: neural networks")
    print("fwd(x,[Th1,Th2..],a='s')")
    print("  rows=units, col1=bias")
    print("  a: s sig r relu t tanh l m")
    print("gate([b,w1,w2])  gatew()")
    print("xnor(x1,x2)  xor(x1,x2)")
    print("bp(x,t,W1,b1,W2,b2,a=.5,")
    print("   loss='se'/'ce',out='s'/'l')")
    print("npar([s1,s2,..])  parameters")
    print("att(q,K,V)  attention")
    print("dg(z,a)  upd(w,g,a)  sig(z)")


ayuda()
