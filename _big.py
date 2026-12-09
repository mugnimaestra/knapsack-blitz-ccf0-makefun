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
        wlen = len(w_tok)
        if 2 < wlen <= 7 and n > 1000:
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

        ws = list(map(int, toks[pos:end:2]))
        vs = list(map(int, toks[pos + 1:end:2]))
        pos = end
        if sum(ws) <= W:
            append(str(sum(vs)))
            continue
        if W <= 128 and n > (W << 2):
            half = W >> 1
            max_hi = [0] * (W + 1)
            buckets = [[] for _ in range(half + 1)]
            for w, v in zip(ws, vs):
                if w <= W and v:
                    if w > half:
                        if v > max_hi[w]:
                            max_hi[w] = v
                    else:
                        buckets[w].append(v)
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
                v = max_hi[w]
                if v:
                    uws.append(w)
                    uvs.append(v)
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

        sw = 0
        sv = 0
        for w, v in zip(ws, vs):
            if w <= W:
                sw += w
                sv += v
        if sw <= W:
            append(str(sv))
            continue
        uws = []
        uvs = []
        wa = uws.append
        va = uvs.append
        for w, v in zip(ws, vs):
            if w <= W and v:
                wa(w)
                va(v)
        if not uws:
            append("0")
        elif len(uws) == 1:
            append(str(uvs[0]))
        else:
            if solve_hard is None:
                from _core import solve_hard
            append(str(solve_hard(W, uws, uvs)))
    return out
