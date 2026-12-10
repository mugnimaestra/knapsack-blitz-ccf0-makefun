def swar_cap_dp(W, ws, vs, ub):
    b1 = ub.bit_length()
    if b1 == 0:
        return 0
    n = len(ws)
    if n == 0:
        return 0
    if n == 1:
        return vs[0] if ws[0] <= W else 0
    b = b1 + 1
    if n >= 8 and W >= 128:
        idx = sorted(range(n), key=ws.__getitem__, reverse=True)
        ws = [ws[i] for i in idx]
        vs = [vs[i] for i in idx]
        suf = [0] * n
        s_acc = 0
        for i in range(n - 1, 0, -1):
            s_acc += ws[i]
            suf[i - 1] = s_acc
        ones = ((1 << ((W + 1) * b)) - 1) // ((1 << b) - 1)
        guard = ones << b1
        dp = vs[0] * (ones >> (ws[0] * b))
        cur_lim = W
        for i in range(1, n - 1):
            wi = ws[i]
            vi = vs[i]
            need = suf[i]
            cand = (dp + vi * ones) >> (wi * b)
            if need < cur_lim:
                shift_drop = (cur_lim - need) * b
                ones >>= shift_drop
                guard >>= shift_drop
                mask_need = (1 << ((need + 1) * b)) - 1
                dp &= mask_need
                if cur_lim == W:
                    cand &= mask_need
                cur_lim = need
            d = (dp | guard) - cand
            g = d & guard
            dp = cand + (d & (g - (g >> b1)))
        mask = (1 << b1) - 1
        a = dp & mask
        c = ((dp >> (ws[-1] * b)) & mask) + vs[-1]
        return c if c > a else a

    ones = ((1 << ((W + 1) * b)) - 1) // ((1 << b) - 1)
    guard = ones << b1
    dp = vs[0] * (ones >> (ws[0] * b))
    for i in range(1, n - 1):
        cand = (dp + vs[i] * ones) >> (ws[i] * b)
        d = (dp | guard) - cand
        g = d & guard
        dp = cand + (d & (g - (g >> b1)))
    mask = (1 << b1) - 1
    a = dp & mask
    c = ((dp >> (ws[-1] * b)) & mask) + vs[-1]
    return c if c > a else a


def val_dp(W, ws, vs, sum_v):
    inf = W + 1
    dp = [inf] * (sum_v + 1)
    dp[0] = 0
    cur_v = 0
    for w, v in zip(ws, vs):
        for val in range(cur_v, -1, -1):
            nw = dp[val] + w
            if nw < dp[val + v]:
                dp[val + v] = nw
        cur_v += v
    for val in range(sum_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0
