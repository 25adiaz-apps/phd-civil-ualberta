# diag.py - bias/variance diagnosis, classification metrics, CV
from la import *


def bv(target, train, dev):
    # bias = train - target, variance = dev - train (same units, e.g. %)
    b = train - target
    v = dev - train
    print("avoidable bias = train - target")
    print("  = " + f(train) + " - " + f(target) + " = " + f(b))
    print("variance = dev - train")
    print("  = " + f(dev) + " - " + f(train) + " = " + f(v))
    hb = b > v / 2 and b > 1
    hv = v > b / 2 and v > 1
    if hb and hv:
        print("-> HIGH BIAS and HIGH VARIANCE")
        print("more data: helps variance only;")
        print("fix bias first (bigger model)")
    elif hb:
        print("-> HIGH BIAS (underfit)")
        print("more data: NO (curves flat)")
        print("fix: more features, poly,")
        print("  smaller lam, bigger NN")
    elif hv:
        print("-> HIGH VARIANCE (overfit)")
        print("more data: YES likely")
        print("fix: more data, fewer feat,")
        print("  larger lam, smaller model")
    else:
        print("-> both small: model is fine")
    return [b, v]


def conf(tp, fp, fn, tn=0):
    # accuracy, precision, recall, F1, specificity from the counts
    n = tp + fp + fn + tn
    acc = (tp + tn) / n
    P = tp / (tp + fp) if tp + fp else 0
    R = tp / (tp + fn) if tp + fn else 0
    F = 2 * P * R / (P + R) if P + R else 0
    print("accuracy = (TP+TN)/N = " + f(tp + tn) + "/" + f(n) + " = " + f(acc))
    print("precision = TP/(TP+FP) = " + f(tp) + "/" + f(tp + fp) + " = " + f(P))
    print("recall = TP/(TP+FN) = " + f(tp) + "/" + f(tp + fn) + " = " + f(R))
    print("F1 = 2PR/(P+R) = " + f(F))
    if tn + fp:
        print("specificity = TN/(TN+FP) = " + f(tn / (tn + fp)))
        print("FPR = FP/(FP+TN) = " + f(fp / (tn + fp)))
    return [acc, P, R, F]


def conf2(y, yh, pos=1):
    # build the confusion counts from true labels y and predictions yh
    tp = fp = fn = tn = 0
    for i in range(len(y)):
        if yh[i] == pos and y[i] == pos:
            tp = tp + 1
        elif yh[i] == pos:
            fp = fp + 1
        elif y[i] == pos:
            fn = fn + 1
        else:
            tn = tn + 1
    print("TP=" + str(tp) + " FP=" + str(fp) + " FN=" + str(fn) + " TN=" + str(tn))
    return conf(tp, fp, fn, tn)


def f1(P=None, R=None, F=None, b=1):
    # F-beta = (1+b^2)PR/(b^2 P + R); give two of P, R, F
    b2 = b * b
    if F is None:
        F = (1 + b2) * P * R / (b2 * P + R)
        print("F = (1+b^2)PR/(b^2 P+R) = " + f(F))
        return F
    if R is None:
        R = F * b2 * P / ((1 + b2) * P - F)
        print("R = F b^2 P/((1+b^2)P - F) = " + f(R))
        return R
    P = F * R / ((1 + b2) * R - F * b2)
    print("P = F R/((1+b^2)R - F b^2) = " + f(P))
    return P


def kfold(m, k):
    # k-fold CV sizes
    v = m / k
    print("each fold: " + f(v) + " validation, " + f(m - v) + " training")
    print("models trained: " + str(k) + "; LOOCV: k = m = " + str(m))
    return v


def split(m, tr=0.6, va=0.2, te=0.2):
    # sizes of a train/validation/test split
    a = m * tr
    b = m * va
    c = m * te
    print("train " + f(a) + ", val " + f(b) + ", test " + f(c))
    print("fit on train, choose on val,")
    print("report once on test")
    return [a, b, c]


def ayuda():
    print("diag: bias/variance, metrics")
    print("bv(target,train,dev)")
    print("conf(tp,fp,fn,tn)  P R F1 acc")
    print("conf2(y,yh,pos=1)")
    print("f1(P=,R=,F=,b=1) solve missing")
    print("kfold(m,k)  split(m,.6,.2,.2)")


ayuda()
