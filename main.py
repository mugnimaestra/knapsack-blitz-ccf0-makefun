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
        ones64 = 0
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
            ws = nums[pos:end:2]
            vs = nums[pos + 1:end:2]
            pos = end
            if sum(ws) <= W:
                append(str(sum(vs)))
                continue
            if W <= 64 and n <= 16 and sum(vs) < 2048:
                if not ones64:
                    ones64 = ((1 << (65 * 12)) - 1) // 4095
                ones = ones64 >> ((64 - W) * 12)
                guard = ones << 11
                dp = 0
                for w, v in zip(ws, vs):
                    if w <= W and v:
                        cand = (dp + v * ones) >> (w * 12)
                        d = (dp | guard) - cand
                        g = d & guard
                        dp = cand + (d & (g - (g >> 11)))
                append(str(dp & 2047))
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
