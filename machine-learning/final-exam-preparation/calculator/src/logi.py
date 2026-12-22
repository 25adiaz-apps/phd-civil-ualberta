# logi.py - logistic regression, one-vs-all, softmax
from la import *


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


ayuda()
