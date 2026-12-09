import _bisect


def solve_mitm(W, ws, vs, best, gap_w):
    n = len(ws)
    idx = sorted(range(n), key=ws.__getitem__, reverse=True)
    sws = [ws[i] for i in idx]
    svs = [vs[i] for i in idx]
    mid = n >> 1

    vshift = (sum(svs) + 1).bit_length()
    vmask = (1 << vshift) - 1
    rtag = 1 << vshift
    shift = vshift + 1
    limit_base = (W + 1) << shift
    bis_left = _bisect.bisect_left

    # Build L (lighter half) ascending by weight
    lws = sws[mid:]
    lvs = svs[mid:]
    L = [0]
    mL = len(lws)
    k0 = 6 if mL > 6 else mL
    for i in range(k0):
        d = (lws[i] << shift) + lvs[i]
        L += list(map(d.__add__, L))
    L.sort()
    lo = bis_left(L, limit_base)
    if lo < len(L):
        del L[lo:]
    for i in range(k0, mL):
        d = (lws[i] << shift) + lvs[i]
        cut = bis_left(L, limit_base - d)
        if cut:
            L += list(map(d.__add__, L[:cut]))
            L.sort()

    # Build R (heavier half) ascending by (W - rw), tagged with rtag
    rws = sws[:mid]
    rvs = svs[:mid]
    R = [(W << shift) | rtag]
    mR = len(rws)
    k1 = 6 if mR > 6 else mR
    for i in range(k1):
        d = (-rws[i] << shift) + rvs[i]
        R += list(map(d.__add__, R))
    R.sort()
    hi = bis_left(R, 0)
    if hi:
        del R[:hi]
    for i in range(k1, mR):
        d = (-rws[i] << shift) + rvs[i]
        lo = bis_left(R, -d)
        if lo < len(R):
            R += list(map(d.__add__, R[lo:]))
            R.sort()

    if not R:
        return best

    # Trim R subsets too light to reach W - gap_w even with all of L
    max_wL = L[-1] >> shift
    rcut = bis_left(R, (gap_w + max_wL + 1) << shift)
    if rcut < len(R):
        del R[rcut:]
    if not R:
        return best

    L.append(1 << 200)
    next_l = iter(L).__next__
    pl = next_l()
    best_lv = 0
    for pr in R:
        while pl < pr:
            lv = pl & vmask
            if lv > best_lv:
                best_lv = lv
            pl = next_l()
        tot = (pr & vmask) + best_lv
        if tot > best:
            best = tot
    return best
