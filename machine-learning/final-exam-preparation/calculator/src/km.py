# km.py - k-means clustering
from la import *


def _pts(X):
    # points as lists (1-D numbers allowed)
    return [vec(x) for x in X]


def d2(x, m):
    s = 0
    for i in range(len(x)):
        s = s + (x[i] - m[i]) ** 2
    return s


def assign(X, M):
    # assignment step: c(i) = index of the closest centroid (1-based)
    X = _pts(X)
    M = _pts(M)
    c = []
    for i in range(len(X)):
        ds = [d2(X[i], M[k]) for k in range(len(M))]
        k = ds.index(min(ds))
        c.append(k + 1)
        print("x" + str(i + 1) + "=" + f(X[i]) + " d^2=" + f(ds) + " -> c=" + str(k + 1))
    print("c = " + f(c))
    return c


def move(X, c, K=None):
    # update step: mu_k = mean of the points with c(i) = k
    X = _pts(X)
    if K is None:
        K = max(c)
    M = []
    for k in range(1, K + 1):
        pts = [X[i] for i in range(len(X)) if c[i] == k]
        if not pts:
            print("cluster " + str(k) + " empty: drop or re-init")
            M.append(None)
            continue
        mu = [sum([p[j] for p in pts]) / len(pts) for j in range(len(X[0]))]
        M.append(mu)
        print("mu" + str(k) + " = mean of " + str(len(pts)) + " pts = " + f(mu))
    return M


def kcost(X, c, M):
    # distortion J = (1/m) sum ||x(i) - mu_c(i)||^2
    X = _pts(X)
    M = _pts(M)
    s = 0
    for i in range(len(X)):
        v = d2(X[i], M[c[i] - 1])
        s = s + v
        print("x" + str(i + 1) + ": ||x - mu" + str(c[i]) + "||^2 = " + f(v))
    J = s / len(X)
    print("J = " + f(s) + "/" + str(len(X)) + " = " + f(J))
    return J


def km(X, M, it=10):
    # full k-means from the initial centroids M (J never increases)
    M = _pts(M)
    c = None
    for t in range(it):
        print("=== iteration " + str(t + 1))
        cn = assign(X, M)
        if cn == c:
            print("no change: converged")
            break
        c = cn
        Mn = move(X, c, len(M))
        M = [Mn[k] if Mn[k] is not None else M[k] for k in range(len(M))]
        kcost(X, c, M)
    return [c, M]


def elbow(J):
    # J for K = 1, 2, ...: drops between consecutive K
    for k in range(1, len(J)):
        print("K=" + str(k) + "->" + str(k + 1) + ": drop " + f(J[k - 1] - J[k]))
    print("elbow: where the drop becomes small")
    print("J rising with K = bad local min:")
    print("  rerun with random inits")


def ayuda():
    print("km: k-means")
    print("assign(X,M)  c(i)")
    print("move(X,c,K)  new centroids")
    print("kcost(X,c,M)  J")
    print("km(X,M,it=10)  full run")
    print("elbow([J1,J2,..])")
    print("X: [[x1,x2],..] or [x,..]")


ayuda()
