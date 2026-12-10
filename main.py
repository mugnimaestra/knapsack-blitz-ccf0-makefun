import posix


def _run():
    fname = posix.listdir("/input")[0]
    fd = posix.open("/input/" + fname, posix.O_RDONLY)
    chunks = []
    while True:
        buf = posix.read(fd, 1 << 20)
        if not buf:
            break
        chunks.append(buf)
    posix.close(fd)
    raw = chunks[0] if len(chunks) == 1 else b"".join(chunks)

    if len(raw) >= 120_000:
        import sys
        sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
        from _big import solve_big
        out = solve_big(raw)
    else:
        nums = list(map(int, raw.split()))
        t = nums[0]
        pos = 1
        out = []
        append = out.append
        ones_tbl = None
        guard_tbl = None
        solve_hard = None
        for _ in range(t):
            n = nums[pos]
            W = nums[pos + 1]
            pos += 2
            end = pos + (n << 1)
            if n == 0 or W == 0:
                pos = end
                append("0")
                continue
            if n <= 16:
                uws = []
                uvs = []
                sw = 0
                sv = 0
                for i in range(pos, end, 2):
                    w = nums[i]
                    if w <= W:
                        v = nums[i + 1]
                        if v:
                            uws.append(w)
                            uvs.append(v)
                            sw += w
                            sv += v
                pos = end
                m = len(uws)
                if m == 0:
                    append("0")
                elif sw <= W:
                    append(str(sv))
                elif m == 1:
                    append(str(uvs[0]))
                elif m == 2:
                    v0, v1 = uvs[0], uvs[1]
                    append(str(v0 if v0 > v1 else v1))
                elif m == 3:
                    w0, w1, w2 = uws[0], uws[1], uws[2]
                    v0, v1, v2 = uvs[0], uvs[1], uvs[2]
                    b = v0 if v0 > v1 else v1
                    if v2 > b:
                        b = v2
                    if w0 + w1 <= W and v0 + v1 > b:
                        b = v0 + v1
                    if w0 + w2 <= W and v0 + v2 > b:
                        b = v0 + v2
                    if w1 + w2 <= W and v1 + v2 > b:
                        b = v1 + v2
                    append(str(b))
                elif W <= 64 and sv < 2048:
                    if ones_tbl is None:
                        ones64 = ((1 << (65 * 12)) - 1) // 4095
                        ones_tbl = [ones64 >> ((64 - cw) * 12) for cw in range(65)]
                        guard_tbl = [o << 11 for o in ones_tbl]
                    ones = ones_tbl[W]
                    guard = guard_tbl[W]
                    dp = uvs[0] * ones_tbl[W - uws[0]]
                    for j in range(1, m - 1):
                        cand = (dp + uvs[j] * ones) >> (uws[j] * 12)
                        d = (dp | guard) - cand
                        g = d & guard
                        dp = cand + (d & (g - (g >> 11)))
                    a = dp & 2047
                    c = ((dp >> (uws[-1] * 12)) & 2047) + uvs[-1]
                    append(str(c if c > a else a))
                elif m <= 10:
                    dp = {0: 0}
                    for w, v in zip(uws, uvs):
                        ndp = dp.copy()
                        for cw, cv in dp.items():
                            nw = cw + w
                            if nw <= W:
                                nv = cv + v
                                if nv > ndp.get(nw, -1):
                                    ndp[nw] = nv
                        dp = ndp
                    append(str(max(dp.values())))
                else:
                    if solve_hard is None:
                        import sys
                        d = __file__.rsplit("/", 1)[0] if "/" in __file__ else "."
                        if d not in sys.path:
                            sys.path.insert(0, d)
                        from _core import solve_hard
                    append(str(solve_hard(W, uws, uvs)))
                continue

            ws = nums[pos:end:2]
            vs = nums[pos + 1:end:2]
            pos = end
            if sum(ws) <= W:
                append(str(sum(vs)))
                continue
            uws = []
            uvs = []
            sw = 0
            sv = 0
            wa = uws.append
            va = uvs.append
            for w, v in zip(ws, vs):
                if w <= W and v:
                    wa(w)
                    va(v)
                    sw += w
                    sv += v
            if not uws:
                append("0")
            elif sw <= W:
                append(str(sv))
            elif len(uws) == 1:
                append(str(uvs[0]))
            else:
                if solve_hard is None:
                    import sys
                    d = __file__.rsplit("/", 1)[0] if "/" in __file__ else "."
                    if d not in sys.path:
                        sys.path.insert(0, d)
                    from _core import solve_hard
                append(str(solve_hard(W, uws, uvs)))

    out_name = fname[:-3] + ".out" if fname.endswith(".in") else fname + ".out"
    payload = ("\n".join(out) + "\n").encode()
    ofd = posix.open("/output/" + out_name, posix.O_WRONLY | posix.O_CREAT | posix.O_TRUNC, 0o644)
    view = memoryview(payload)
    written = 0
    total = len(payload)
    while written < total:
        written += posix.write(ofd, view[written:])
    posix.close(ofd)
    posix._exit(0)


_run()
