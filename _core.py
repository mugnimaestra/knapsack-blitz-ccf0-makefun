def solve_hard(W, ws, vs):
    n = len(ws)
    if W <= 128 and n > (W << 2):
        half = W >> 1
        max_hi = [0] * (W + 1)
        buckets = [[] for _ in range(half + 1)]
        for w, v in zip(ws, vs):
            if w > half:
                if v > max_hi[w]:
                    max_hi[w] = v
            else:
                buckets[w].append(v)
        nws = []
        nvs = []
        for w in range(1, half + 1):
            b = buckets[w]
            if b:
                cap = W // w
                if len(b) > cap:
                    b.sort(reverse=True)
                    del b[cap:]
                nws.extend([w] * len(b))
                nvs.extend(b)
        for w in range(half + 1, W + 1):
            v = max_hi[w]
            if v:
                nws.append(w)
                nvs.append(v)
        ws, vs = nws, nvs
        n = len(ws)
        if sum(ws) <= W:
            return sum(vs)
        if n == 1:
            return vs[0]

    items = [(-v / w, w, v) for w, v in zip(ws, vs)]
    items.sort()
    ws = [x[1] for x in items]
    vs = [x[2] for x in items]

    if W > 100_000 or max(vs) > 100_000_000:
        for i in range(1, n):
            if vs[i] * ws[i - 1] > vs[i - 1] * ws[i]:
                wi, vi = ws[i], vs[i]
                j = i - 1
                while j >= 0 and vi * ws[j] > vs[j] * wi:
                    ws[j + 1] = ws[j]
                    vs[j + 1] = vs[j]
                    j -= 1
                ws[j + 1] = wi
                vs[j + 1] = vi

    acc_w = 0
    acc_v = 0
    s = 0
    while acc_w + ws[s] <= W:
        acc_w += ws[s]
        acc_v += vs[s]
        s += 1
    rem = W - acc_w
    ws_s = ws[s]
    vs_s = vs[s]

    best = acc_v
    r = rem
    for i in range(s + 1, n):
        wi = ws[i]
        if wi <= r:
            r -= wi
            best += vs[i]
            if r == 0:
                break

    u0 = acc_v + ((rem * vs[s + 1]) // ws[s + 1] if s + 1 < n else 0)
    u1 = acc_v + vs_s + (-((ws_s - rem) * vs[s - 1]) // ws[s - 1]) if s > 0 else 0
    u2 = u0 if u0 >= u1 else u1
    if u2 <= best:
        return best

    if s > 0:
        for k in range(s - 1, max(-1, s - 6), -1):
            r2 = rem + ws[k] - ws_s
            if r2 >= 0:
                cand = acc_v - vs[k] + vs_s
                for i in range(s + 1, n):
                    wi = ws[i]
                    if wi <= r2:
                        r2 -= wi
                        cand += vs[i]
                        if r2 == 0:
                            break
                if cand > best:
                    best = cand
        if u2 <= best:
            return best
        if n > 30 and 1000 < W <= 50_000:
            for k in range(s - 1, max(-1, s - 6), -1):
                r2 = rem + ws[k]
                best_add = 0
                for i in range(s, n):
                    if ws[i] <= r2 and vs[i] > best_add:
                        best_add = vs[i]
                cand = acc_v - vs[k] + best_add
                if cand > best:
                    best = cand
            if u2 <= best:
                return best

    slack = (acc_v - best - 1) * ws_s + rem * vs_s
    if slack < 0:
        return best

    base_v = 0
    rem_w = W
    cws = []
    cvs = []
    ca = cws.append
    va = cvs.append
    for i in range(s):
        wi = ws[i]
        vi = vs[i]
        if vi * ws_s - wi * vs_s > slack:
            base_v += vi
            rem_w -= wi
        else:
            ca(wi)
            va(vi)
    for i in range(s, n):
        wi = ws[i]
        vi = vs[i]
        if wi * vs_s - vi * ws_s <= slack:
            ca(wi)
            va(vi)

    if rem_w < 0:
        return best

    fws = []
    fvs = []
    fa = fws.append
    fv = fvs.append
    sw = 0
    sv = 0
    for wi, vi in zip(cws, cvs):
        if wi <= rem_w:
            fa(wi)
            fv(vi)
            sw += wi
            sv += vi
    cws, cvs = fws, fvs
    m = len(cws)
    if m == 0:
        return base_v if base_v > best else best
    if sw <= rem_w:
        tot = base_v + sv
        return tot if tot > best else best

    if m <= 36:
        suf_v = [0] * (m + 1)
        min_w = [rem_w + 1] * (m + 1)
        for i in range(m - 1, -1, -1):
            suf_v[i] = suf_v[i + 1] + cvs[i]
            mw = cws[i]
            min_w[i] = mw if mw < min_w[i + 1] else min_w[i + 1]
        target = best - base_v
        stack = [(0, rem_w, 0)]
        nodes = 0
        solved = True
        if rem_w <= 10_000_000 and sv <= 10_000_000_000:
            ratios = [v / w for w, v in zip(cws, cvs)]
            while stack:
                idx, cap, cur_v = stack.pop()
                if cur_v + suf_v[idx] <= target or cur_v + cap * ratios[idx] + 1e-6 < target + 1:
                    continue
                nodes += 1
                if nodes > 600:
                    solved = False
                    break
                j = idx
                while j < m and cws[j] <= cap:
                    cap -= cws[j]
                    cur_v += cvs[j]
                    j += 1
                if cur_v > target:
                    target = cur_v
                jp = j + 1
                if jp < m and cap >= min_w[jp] and cur_v + suf_v[jp] > target and cur_v + cap * ratios[jp] + 1e-6 >= target + 1:
                    stack.append((jp, cap, cur_v))
                for k in range(j - 1, idx - 1, -1):
                    cap += cws[k]
                    cur_v -= cvs[k]
                    kp = k + 1
                    if kp < m and cap >= min_w[kp] and cur_v + suf_v[kp] > target and cur_v + cap * ratios[kp] + 1e-6 >= target + 1:
                        stack.append((kp, cap, cur_v))
        else:
            while stack:
                idx, cap, cur_v = stack.pop()
                if cur_v + suf_v[idx] <= target or cap * cvs[idx] < (target - cur_v + 1) * cws[idx]:
                    continue
                nodes += 1
                if nodes > 600:
                    solved = False
                    break
                j = idx
                while j < m and cws[j] <= cap:
                    cap -= cws[j]
                    cur_v += cvs[j]
                    j += 1
                if cur_v > target:
                    target = cur_v
                jp = j + 1
                if jp < m and cap >= min_w[jp] and cur_v + suf_v[jp] > target and cap * cvs[jp] >= (target - cur_v + 1) * cws[jp]:
                    stack.append((jp, cap, cur_v))
                for k in range(j - 1, idx - 1, -1):
                    cap += cws[k]
                    cur_v -= cvs[k]
                    kp = k + 1
                    if kp < m and cap >= min_w[kp] and cur_v + suf_v[kp] > target and cap * cvs[kp] >= (target - cur_v + 1) * cws[kp]:
                        stack.append((kp, cap, cur_v))
        if solved:
            ans = base_v + target
            return ans if ans > best else best
        if base_v + target > best:
            best = base_v + target

    cap_work = m * rem_w
    val_work = m * sv
    if m <= 30 and cap_work > 200_000 and val_work > 200_000:
        from _mitm import mitm_lb16, solve_mitm
        if m >= 18:
            best = mitm_lb16(W, ws, vs, s, best)
        slack2 = (acc_v - best - 1) * ws_s + rem * vs_s
        if slack2 < 0:
            return best
        gap_w = slack2 // vs_s
        ans = base_v + solve_mitm(rem_w, cws, cvs, best - base_v, gap_w)
        return ans if ans > best else best
    if cap_work <= val_work:
        from _dp import swar_cap_dp
        ub = u2 - base_v
        if ub > sv:
            ub = sv
        ans = base_v + swar_cap_dp(rem_w, cws, cvs, ub)
        return ans if ans > best else best
    from _dp import val_dp
    ans = base_v + val_dp(rem_w, cws, cvs, sv)
    return ans if ans > best else best
