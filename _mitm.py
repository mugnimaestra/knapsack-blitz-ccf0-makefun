import _bisect


def solve_mitm_pen(W, ws, vs, s, acc_w, acc_v, best):
    bis_left = _bisect.bisect_left
    n = len(ws)
    rem = W - acc_w
    ws_s = ws[s]
    vs_s = vs[s]

    pens = []
    pa = pens.append
    for i in range(s):
        wi = ws[i]
        vi = vs[i]
        pa((vi * ws_s - wi * vs_s, -wi, -vi))
    for i in range(s, n):
        wi = ws[i]
        vi = vs[i]
        pa((wi * vs_s - vi * ws_s, wi, vi))
    pens.sort()

    if n >= 18:
        k = 9
        sub = pens[:18]
        extra = pens[18:]
        w_off0 = rem
        v_off0 = 0
        for _, dw, dv in pens:
            w_off0 += dw if dw >= 0 else -dw
            v_off0 += dv if dv >= 0 else -dv
        vbits0 = (2 * v_off0 + 1).bit_length()
        vmask0 = (1 << vbits0) - 1
        rtag0 = 1 << vbits0
        shift0 = vbits0 + 1
        A = [(w_off0 << shift0) + v_off0]
        for _, dw, dv in sub[:k]:
            d = (dw << shift0) + dv
            A += list(map(d.__add__, A))
        A.sort()
        B = [((rem + w_off0) << shift0) | rtag0 | v_off0]
        for _, dw, dv in sub[k:]:
            d = (-dw << shift0) + dv
            B += list(map(d.__add__, B))
        B.sort()
        A.append(1 << 200)
        base0 = acc_v - (v_off0 << 1)
        need0 = best - base0

        nl = iter(A).__next__
        pl = nl()
        blv = 0
        for pr in B:
            while pl < pr:
                lv = pl & vmask0
                if lv > blv:
                    blv = lv
                pl = nl()
            tot = (pr & vmask0) + blv
            if tot > need0:
                need0 = tot

        for p_e, dw_e, dv_e in extra:
            slack_cur = (acc_v - (base0 + need0) - 1) * ws_s + rem * vs_s
            if p_e > slack_cur:
                break
            gap_shift0 = (((slack_cur - p_e) // vs_s + 1) << shift0) if vs_s > 0 else (W << shift0)
            d_shift = (-dw_e << shift0) + dv_e
            nl = iter(A).__next__
            pl = nl()
            blv = 0
            for pr in B:
                pr2 = pr + d_shift
                lo_p = pr2 - gap_shift0
                while pl < lo_p:
                    pl = nl()
                while pl < pr2:
                    lv = pl & vmask0
                    if lv > blv:
                        blv = lv
                    pl = nl()
                tot = (pr2 & vmask0) + blv
                if tot > need0:
                    need0 = tot
        best = base0 + need0

    slack = (acc_v - best - 1) * ws_s + rem * vs_s
    if slack < 0:
        return best
    gap_w = slack // vs_s if vs_s > 0 else W

    surv = [x for x in pens if x[0] <= slack]
    m = len(surv)
    if m == 0:
        return best
    surv.reverse()

    w_off = rem
    v_off = 0
    for _, dw, dv in surv:
        w_off += dw if dw >= 0 else -dw
        v_off += dv if dv >= 0 else -dv
    vbits = (2 * v_off + 1).bit_length()
    vmask = (1 << vbits) - 1
    rtag = 1 << vbits
    shift = vbits + 1
    wv_bits = (2 * w_off + 1).bit_length() + shift
    wv_mask = (1 << wv_bits) - 1

    R = [((rem + w_off) << shift) | rtag | v_off]
    lim = (slack + 1) << wv_bits
    r_sorted = True
    split_i = 0
    for i in range(m):
        rem_left = m - i
        if (len(R) << 1) >= (1 << (rem_left - 1)):
            break
        p, dw, dv = surv[i]
        d = (p << wv_bits) - (dw << shift) + dv
        if len(R) >= 128:
            if not r_sorted:
                R.sort()
                cut = bis_left(R, lim)
                if cut < len(R):
                    del R[cut:]
                r_sorted = True
            cut = bis_left(R, lim - d)
            if cut:
                R += list(map(d.__add__, R[:cut]))
                R.sort()
        else:
            R += list(map(d.__add__, R))
            r_sorted = False
        split_i = i + 1
    if not r_sorted:
        R.sort()
        cut = bis_left(R, lim)
        if cut < len(R):
            del R[cut:]
    if not R:
        return best
    R = list(map(wv_mask.__and__, R))
    R.sort()

    min_t = R[0] >> shift
    max_t = R[-1] >> shift
    l_items = surv[split_i:]
    mL = len(l_items)
    suf_pos = [0] * (mL + 1)
    suf_neg = [0] * (mL + 1)
    for i in range(mL - 1, -1, -1):
        dw = l_items[i][1]
        if dw > 0:
            suf_pos[i] = suf_pos[i + 1] + dw
            suf_neg[i] = suf_neg[i + 1]
        else:
            suf_pos[i] = suf_pos[i + 1]
            suf_neg[i] = suf_neg[i + 1] + dw

    L = [(w_off << shift) + v_off]
    k0 = 5 if mL > 5 else mL
    for i in range(k0):
        _, dw, dv = l_items[i]
        d = (dw << shift) + dv
        L += list(map(d.__add__, L))
    L.sort()
    hi_l = (max_t - suf_neg[k0] + 1) << shift
    c = bis_left(L, hi_l)
    if c < len(L):
        del L[c:]
    lo_l = (min_t - gap_w - suf_pos[k0]) << shift
    if lo_l > 0:
        c = bis_left(L, lo_l)
        if c:
            del L[:c]
    for i in range(k0, mL):
        _, dw, dv = l_items[i]
        d = (dw << shift) + dv
        L += list(map(d.__add__, L))
        L.sort()
        hi_l = (max_t - suf_neg[i + 1] + 1) << shift
        c = bis_left(L, hi_l)
        if c < len(L):
            del L[c:]
        lo_l = (min_t - gap_w - suf_pos[i + 1]) << shift
        if lo_l > 0:
            c = bis_left(L, lo_l)
            if c:
                del L[:c]
    if not L:
        return best

    L.append(1 << 200)
    nl = iter(L).__next__
    pl = nl()
    base = acc_v - (v_off << 1)
    need = best - base
    blv = 0
    if gap_w < ((max_t - min_t) >> 2):
        gap_shift = (gap_w + 1) << shift
        for pr in R:
            lo_p = pr - gap_shift
            while pl < lo_p:
                pl = nl()
            while pl < pr:
                lv = pl & vmask
                if lv > blv:
                    blv = lv
                pl = nl()
            tot = (pr & vmask) + blv
            if tot > need:
                need = tot
    else:
        for pr in R:
            while pl < pr:
                lv = pl & vmask
                if lv > blv:
                    blv = lv
                pl = nl()
            tot = (pr & vmask) + blv
            if tot > need:
                need = tot
    return base + need
