def solve_big(raw):
    toks = raw.split()
    t = int(toks[0])
    pos = 1
    out = []
    append = out.append
    solve_hard = None
    for _ in range(t):
        n = int(toks[pos])
        w_tok = toks[pos + 1]
        W = int(w_tok)
        pos += 2
        end = pos + (n << 1)
        if n == 0 or W == 0:
            pos = end
            append("0")
            continue
        if W >= n * 1_000_000_000_000:
            append(str(sum(map(int, toks[pos + 1:end:2]))))
            pos = end
            continue
        if W <= 128 and n > (W << 2):
            buckets = [[] for _ in range(W + 1)]
            b_app = {str(w).encode(): buckets[w].append for w in range(1, W + 1)}
            get_app = b_app.get
            for wt, v in zip(toks[pos:end:2], map(int, toks[pos + 1:end:2])):
                fn = get_app(wt)
                if fn is not None and v:
                    fn(v)
            pos = end
            half = W >> 1
            uws = []
            uvs = []
            for w in range(1, half + 1):
                b = buckets[w]
                if b:
                    cap = W // w
                    if len(b) > cap:
                        b.sort(reverse=True)
                        del b[cap:]
                    uws.extend([w] * len(b))
                    uvs.extend(b)
            for w in range(half + 1, W + 1):
                b = buckets[w]
                if b:
                    uws.append(w)
                    uvs.append(max(b))
            if not uws:
                append("0")
            elif sum(uws) <= W:
                append(str(sum(uvs)))
            elif len(uws) == 1:
                append(str(uvs[0]))
            else:
                if solve_hard is None:
                    from _core import solve_hard
                append(str(solve_hard(W, uws, uvs)))
            continue
        if W >= 1_000_000_000_000:
            if sum(map(int, toks[pos:end:2])) <= W:
                append(str(sum(map(int, toks[pos + 1:end:2]))))
                pos = end
                continue
        wlen = len(w_tok)
        if wlen <= 7 and n > 1000:
            uws = []
            uvs = []
            sw = 0
            sv = 0
            wa = uws.append
            va = uvs.append
            for i in range(pos, end, 2):
                wt = toks[i]
                if len(wt) <= wlen:
                    w = int(wt)
                    if w <= W:
                        v = int(toks[i + 1])
                        if v:
                            wa(w)
                            va(v)
                            sw += w
                            sv += v
            pos = end
            if not uws:
                append("0")
            elif sw <= W:
                append(str(sv))
            elif len(uws) == 1:
                append(str(uvs[0]))
            else:
                if solve_hard is None:
                    from _core import solve_hard
                append(str(solve_hard(W, uws, uvs)))
            continue
        sw = 0
        sv = 0
        for i in range(pos, end, 2):
            wt = toks[i]
            lw = len(wt)
            if lw < wlen or (lw == wlen and wt <= w_tok):
                sw += int(wt)
                sv += int(toks[i + 1])
        if sw <= W:
            pos = end
            append(str(sv))
            continue
        uws = []
        uvs = []
        wa = uws.append
        va = uvs.append
        for i in range(pos, end, 2):
            wt = toks[i]
            lw = len(wt)
            if lw < wlen or (lw == wlen and wt <= w_tok):
                v = int(toks[i + 1])
                if v:
                    wa(int(wt))
                    va(v)
        pos = end
        if not uws:
            append("0")
        elif len(uws) == 1:
            append(str(uvs[0]))
        else:
            if solve_hard is None:
                from _core import solve_hard
            append(str(solve_hard(W, uws, uvs)))
    return out
