import posix


def _load(mod, attr):
    import sys
    sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
    return getattr(__import__(mod), attr)


def _solve(raw):
    if len(raw) >= 120_000:
        return _load("_big", "solve_big")(raw)

    nums = list(map(int, raw.split()))
    t = nums[0]
    if t > 24:
        return _load("_small", "solve_small")(nums)

    pos = 1
    out = []
    for i in range(t):
        n, W = nums[pos], nums[pos + 1]
        if n > 16:
            out.extend(_load("_core", "solve_rest")(nums, pos, t - i))
            break
        end = pos + 2 + (n << 1)
        items = [(w, v) for w, v in zip(nums[pos + 2:end:2], nums[pos + 3:end:2]) if w <= W and v]
        if not items:
            out.append("0")
        elif sum(w for w, _ in items) <= W:
            out.append(str(sum(v for _, v in items)))
        elif len(items) <= 10:
            dp = {0: 0}
            for w, v in items:
                ndp = dp.copy()
                for cw, cv in dp.items():
                    nw = cw + w
                    if nw <= W and cv + v > ndp.get(nw, -1):
                        ndp[nw] = cv + v
                dp = ndp
            out.append(str(max(dp.values())))
        else:
            out.extend(_load("_core", "solve_rest")(nums, pos, t - i))
            break
        pos = end
    return out


def _run():
    fname = posix.listdir("/input")[0]
    fd = posix.open("/input/" + fname, posix.O_RDONLY)
    raw = posix.read(fd, 1 << 22)
    while buf := posix.read(fd, 1 << 20):
        raw += buf
    posix.close(fd)

    data = ("\n".join(_solve(raw)) + "\n").encode()
    out_name = fname[:-3] + ".out" if fname.endswith(".in") else fname + ".out"
    ofd = posix.open("/output/" + out_name, posix.O_WRONLY | posix.O_CREAT | posix.O_TRUNC, 0o644)
    off = 0
    while off < len(data):
        off += posix.write(ofd, data[off:])
    posix.close(ofd)
    posix._exit(0)


_run()
