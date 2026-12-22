# svm.py - SVM: C and lambda, margin, hard margin by hand, kernels
from la import *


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
