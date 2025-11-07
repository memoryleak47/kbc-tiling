#!/usr/bin/python3 -B

n118 = "n118"
n117 = "n117"
n110 = "n110"
n192 = "n192"
n220 = "n220"
n17 = "n17"
nil = "nil"
f = "f"

def concat(x, y): return (x, y)

def map(x, y):
    return "map(" + x + ", " + y + ")"

def flat(cs):
    l = []
    while cs != "nil":
        l.append(cs[0])
        cs = cs[1]
    return l

def tileND(cs, f):
    cs = flat(cs)

    l = []
    n = len(cs)

    # split everything
    for i in range(n):
        ss = "s(n32)"
        for c2 in cs[:i]:
            ss = map(c2, map("n32", ss))
        l.append(ss)

    # reorder
    reorder = []
    for i in range(1, n):
        ss = "t"
        for c2 in cs[:i-1]:
            ss = map(c2, map("n32", ss))
        ss = map(cs[i-1], ss)
        reorder.append(ss)
    l = l + reorder

    # call f
    ss = "f"
    for c2 in cs:
        ss = map("n32", ss)
    for c2 in cs[::-1]:
        ss = map(c2, ss)
    l.append(ss)

    # reorder back
    l = l + reorder[::-1]

    # join everything
    for i, _ in list(enumerate(cs))[::-1]:
        ss = "j"
        for c2 in cs[:i]:
            ss = map(c2, map("n32", ss))
        l.append(ss)

    # fmt
    s = "\n" + l.pop()
    for c in l[::-1]:
        s = "o(" + s + ",\n" + c + ")"
    print(s)


"""
M(Mul(NV1, N32), J)
J
M(NV1, T)
M(NV1, M(NV2, M(N32, M(N32, F))))
M(NV1, T)
M(NV1, M(N32, S(N32)))
S(N32)
"""
