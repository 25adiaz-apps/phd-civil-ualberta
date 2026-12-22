# reg.py - linear regression, gradient descent, regularization
from la import *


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
