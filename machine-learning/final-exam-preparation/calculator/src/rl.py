# rl.py - reinforcement learning: Q-learning, returns, epsilon-greedy
from la import *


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
