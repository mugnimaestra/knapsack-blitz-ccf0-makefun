from _collections import deque
from itertools import compress, repeat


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
            if n:
                b0 = 0
                for i in range(pos, end, 2):
                    if toks[i] == b"0":
                        b0 += int(toks[i + 1])
                append(str(b0))
            else:
                append("0")
            pos = end
            continue
        if W >= n * 1_000_000_000_000:
            append(str(sum(map(int, toks[pos + 1:end:2]))))
            pos = end
            continue
        if W <= 128 and n > (W << 2):
            buckets = [[] for _ in range(W + 1)]
            trash = []
            b_dict = {str(w).encode(): buckets[w] for w in range(W + 1)}
            deque(
                map(
                    list.append,
                    map(b_dict.get, toks[pos:end:2], repeat(trash)),
                    map(int, toks[pos + 1:end:2]),
                ),
                maxlen=0,
            )
            pos = end
            base0 = sum(buckets[0]) if buckets[0] else 0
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
                    while b and b[-1] == 0:
                        b.pop()
                    if b:
                        uws.extend([w] * len(b))
                        uvs.extend(b)
            for w in range(half + 1, W + 1):
                b = buckets[w]
                if b:
                    mv = max(b)
                    if mv:
                        uws.append(w)
                        uvs.append(mv)
            if not uws:
                append(str(base0))
            elif sum(uws) <= W:
                append(str(base0 + sum(uvs)))
            elif len(uws) == 1:
                append(str(base0 + uvs[0]))
            else:
                if solve_hard is None:
                    from _core import solve_hard
                append(str(base0 + solve_hard(W, uws, uvs)))
            continue
        if W >= 1_000_000_000_000:
            if sum(map(int, toks[pos:end:2])) <= W:
                append(str(sum(map(int, toks[pos + 1:end:2]))))
                pos = end
                continue
        wlen = len(w_tok)
        if wlen <= 7 and n > 1000:
            ws_t = toks[pos:end:2]
            sel = list(map(wlen.__ge__, map(len, ws_t)))
            uws = []
            uvs = []
            sw = 0
            sv = 0
            wa = uws.append
            va = uvs.append
            for w, v in zip(
                map(int, compress(ws_t, sel)),
                map(int, compress(toks[pos + 1:end:2], sel)),
            ):
                if w <= W and v:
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
        sel = list(map(W.__ge__, ws))
        sw = sum(compress(ws, sel))
        if sw <= W:
            sv = sum(map(int, compress(toks[pos + 1:end:2], sel)))
            pos = end
            append(str(sv))
            continue
        uws = []
        uvs = []
        wa = uws.append
        va = uvs.append
        for w, v in zip(compress(ws, sel), map(int, compress(toks[pos + 1:end:2], sel))):
            if v:
                wa(w)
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
