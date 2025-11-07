def handle(t):
    e = parse_expr(t)
    print(reformat(e))

def reformat(e):
    if type(e) == tuple:
        if e[0] == "tileND":
            return tileND(e)
        else:
            return e[0] + "(" + ",".join([reformat(x) for x in e[1]]) + ")"
    return e

def deconcat(e):
    if type(e) == tuple and e[0] == "concat":
        if e[1][1] == "nil":
            return [e[1][0]]
        return deconcat(e[1][0]) + deconcat(e[1][1])
    return [e]

def tileNDparams(e):
    cs = deconcat(e[1][0])
    f = e[1][1]
    return cs, f

def tileND(e):
    cs, f = tileNDparams(e)

    l = []
    n = len(cs)

    # split everything
    for i in range(n):
        ss = "s(n32)"
        for c2 in cs[:i][::-1]:
            ss = map(c2, map("n32", ss))
        l.append(ss)

    # reorder
    reorder = []

    # i=n-2 to i=0
    for i in range(n-2, -1, -1):
        # i is the index of the n32 to move over.
        # highest i means rightmost n32.
        for j in range(n-i-1):
            # j is how far we already moved it
            ss = "t"
            for c2 in cs[i:i+j+1][::-1]:
                ss = map(c2, ss)
            for c2 in cs[:i][::-1]:
                ss = map("p_" + c2, map("n32", ss))
            reorder.append(ss)
    l = l + reorder

    # call f
    ss = f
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
        for c2 in cs[:i][::-1]:
            ss = map(c2, map("n32", ss))
        l.append(ss)

    # fmt
    s = "\n" + l.pop()
    for c in l[::-1]:
        s = "o(" + s + ",\n" + c + ")"
    return s

def map(x, y):
    return "map(" + x + ", " + y + ")"

def parse_expr(s):
    s = s.strip()
    pos = 0

    def skip_ws():
        nonlocal pos
        while pos < len(s) and s[pos].isspace():
            pos += 1

    def parse_ident():
        nonlocal pos
        start = pos
        while pos < len(s) and s[pos] not in '(), \t\n\r':
            pos += 1
        if start == pos:
            raise ValueError(f"Expected identifier at {pos}")
        return s[start:pos]

    def parse_expr_inner():
        nonlocal pos
        skip_ws()
        name = parse_ident()
        skip_ws()
        if pos < len(s) and s[pos] == '(':
            pos += 1
            args = []
            skip_ws()
            if pos < len(s) and s[pos] != ')':
                while True:
                    args.append(parse_expr_inner())
                    skip_ws()
                    if pos < len(s) and s[pos] == ',':
                        pos += 1
                        skip_ws()
                        continue
                    break
            if pos >= len(s) or s[pos] != ')':
                raise ValueError(f"Expected ')' at {pos}")
            pos += 1
            return (name, args)
        return name

    result = parse_expr_inner()
    skip_ws()
    if pos != len(s):
        raise ValueError(f"Extra data at end: {s[pos:]}")
    return result
