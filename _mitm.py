import _bisect


def mitm_lb16(W, ws, vs, s, best):
    bis_left = _bisect.bisect_left
    n = len(ws)
    k = 8 if n >= 16 else (n >> 1)
    lo_b = s - k
    if lo_b < 0:
        lo_b = 0
    hi_b = lo_b + (k << 1)
    if hi_b > n:
        hi_b = n
        lo_b = hi_b - (k << 1)
    fixed_w = sum(ws[:lo_b])
    fixed_v = sum(vs[:lo_b])
    rem_W = W - fixed_w
    if rem_W < 0:
        return best
    vshift = (sum(vs[lo_b:hi_b]) + 1).bit_length()
    vmask = (1 << vshift) - 1
    rtag = 1 << vshift
    shift = vshift + 1
    A = [0]
    for i in range(lo_b, lo_b + k):
        d = (ws[i] << shift) + vs[i]
        A += list(map(d.__add__, A))
    A.sort()
    cut = bis_left(A, (rem_W + 1) << shift)
    if cut < len(A):
        del A[cut:]
    B = [(rem_W << shift) | rtag]
    for i in range(lo_b + k, hi_b):
        d = (-ws[i] << shift) + vs[i]
        B += list(map(d.__add__, B))
    B.sort()
    cut = bis_left(B, 0)
    if cut:
        del B[:cut]
    if A and B:
        A.append(1 << 200)
        nl = iter(A).__next__
        pl = nl()
        blv = 0
        for pr in B:
            while pl < pr:
                lv = pl & vmask
                if lv > blv:
                    blv = lv
                pl = nl()
            tot = fixed_v + (pr & vmask) + blv
            if tot > best:
                best = tot
    return best


def solve_mitm(W, ws, vs, best, gap_w):
    bis_left = _bisect.bisect_left
    n = len(ws)
    idx = sorted(range(n), key=ws.__getitem__, reverse=True)
    wws = [ws[i] for i in idx]
    wvs = [vs[i] for i in idx]
    mid = n >> 1
    rws = wws[:mid]
    rvs = wvs[:mid]
    lws = wws[mid:]
    lvs = wvs[mid:]
    sum_L = sum(lws)

    vshift = (sum(wvs) + 1).bit_length()
    vmask = (1 << vshift) - 1
    rtag = 1 << vshift
    shift = vshift + 1

    mR = len(rws)
    suf_r = [0] * (mR + 1)
    for i in range(mR - 1, -1, -1):
        suf_r[i] = suf_r[i + 1] + rws[i]

    R = [(W << shift) | rtag]
    k1 = 5 if mR > 5 else mR
    for i in range(k1):
        d = (-rws[i] << shift) + rvs[i]
        R += list(map(d.__add__, R))
    R.sort()
    hi = bis_left(R, 0)
    if hi:
        del R[:hi]
    ub_r = (sum_L + gap_w + suf_r[k1] + 1) << shift
    rcut = bis_left(R, ub_r)
    if rcut < len(R):
        del R[rcut:]
    for i in range(k1, mR):
        d = (-rws[i] << shift) + rvs[i]
        lo = bis_left(R, -d)
        if lo < len(R):
            R += list(map(d.__add__, R[lo:]))
            R.sort()
        ub_r = (sum_L + gap_w + suf_r[i + 1] + 1) << shift
        rcut = bis_left(R, ub_r)
        if rcut < len(R):
            del R[rcut:]

    if not R:
        return best

    min_rem_R = R[0] >> shift
    max_rem_R = R[-1] >> shift

    mL = len(lws)
    suf_l = [0] * (mL + 1)
    for i in range(mL - 1, -1, -1):
        suf_l[i] = suf_l[i + 1] + lws[i]
    limit_L = (max_rem_R + 1) << shift

    L = [0]
    k0 = 5 if mL > 5 else mL
    for i in range(k0):
        d = (lws[i] << shift) + lvs[i]
        L += list(map(d.__add__, L))
    L.sort()
    lo = bis_left(L, limit_L)
    if lo < len(L):
        del L[lo:]
    lb_l = min_rem_R - gap_w - suf_l[k0]
    if lb_l > 0:
        lcut = bis_left(L, lb_l << shift)
        if lcut:
            del L[:lcut]
    for i in range(k0, mL):
        d = (lws[i] << shift) + lvs[i]
        cut = bis_left(L, limit_L - d)
        if cut:
            L += list(map(d.__add__, L[:cut]))
            L.sort()
        lb_l = min_rem_R - gap_w - suf_l[i + 1]
        if lb_l > 0:
            lcut = bis_left(L, lb_l << shift)
            if lcut:
                del L[:lcut]

    if not L:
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
