# pca.py - principal component analysis
from la import *


def center(X):
    # subtract the mean of each feature
    X = [vec(r) for r in X]
    m = len(X)
    n = len(X[0])
    mu = [sum([r[j] for r in X]) / m for j in range(n)]
    print("mean = " + f(mu))
    return [[r[j] - mu[j] for j in range(n)] for r in X], mu


def cov(X, m1=0):
    # covariance S = (1/m) X'X of CENTRED data; m1=1 uses 1/(m-1)
    m = len(X)
    d = m - 1 if m1 else m
    S = mm(T(X), X)
    S = [[v / d for v in r] for r in S]
    pm(S, "S = X'X/" + str(d))
    return S


def pca(X, k=1, m1=0, sc=0):
    # full PCA: centre (and scale), covariance, eigen, U_reduce, Z, X_approx
    Xc, mu = center(X)
    n = len(Xc[0])
    if sc:
        sd = [sqrt(sum([r[j] ** 2 for r in Xc]) / len(Xc)) for j in range(n)]
        Xc = [[r[j] / sd[j] for j in range(n)] for r in Xc]
        print("scaled by std = " + f(sd))
    S = cov(Xc, m1)
    vals, vecs = eig(S, 1)
    U = [vecs[i] for i in range(k)]
    print("U_reduce (columns) = " + f(U))
    Z = []
    for r in Xc:
        Z.append([dot(u, r) for u in U])
    print("Z = X U_reduce:")
    for i in range(len(Z)):
        print("  z" + str(i + 1) + " = " + f(Z[i]))
    print("X_approx = Z U_reduce' (+ mean):")
    for i in range(len(Z)):
        xa = [sum([Z[i][c] * U[c][j] for c in range(k)]) + (0 if sc else mu[j]) for j in range(n)]
        print("  x" + str(i + 1) + " ~ " + f(xa))
    ret(vals, k)
    return [vals, U, Z]


def proj(x, U):
    # z = U_reduce' x  (U = list of eigenvectors)
    x = vec(x)
    U = mat(U)
    z = [dot(u, x) for u in U]
    for i in range(len(U)):
        print("z" + str(i + 1) + " = " + dotstr(U[i], x) + " = " + f(z[i]))
    return z


def rec(z, U):
    # x_approx = U_reduce z
    z = vec(z)
    U = mat(U)
    n = len(U[0])
    xa = [sum([z[c] * U[c][j] for c in range(len(U))]) for j in range(n)]
    print("x_approx = " + f(xa))
    return xa


def ret(S, k=None, tgt=0.99):
    # variance retained sum_{i<=k} S_ii / sum S_ii (S = eigenvalues)
    S = sorted(vec(S), key=lambda v: -v)
    tot = sum(S)
    acc = 0
    best = None
    for i in range(len(S)):
        acc = acc + S[i]
        r = acc / tot
        print("k=" + str(i + 1) + ": " + f(acc) + "/" + f(tot) + " = " + f(r))
        if best is None and r >= tgt:
            best = i + 1
    print("smallest k with >= " + f(tgt) + ": " + str(best))
    if k:
        r = sum(S[:k]) / tot
        print("k=" + str(k) + " retains " + f(100 * r) + "%")
        return r
    return best


def ayuda():
    print("pca: PCA")
    print("center(X)  cov(Xc,m1=0)")
    print("eig2(S)  eig(S)  (by hand)")
    print("pca(X,k=1,m1=0,sc=0)  full")
    print("proj(x,U)  rec(z,U)")
    print("ret([S11,S22,..],k,tgt=.99)")
    print("m1=1 uses 1/(m-1) like slide")


ayuda()
