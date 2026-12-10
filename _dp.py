def swar_cap_dp(W, ws, vs, ub):
    b1 = ub.bit_length()
    if b1 == 0:
        return 0
    b = b1 + 1
    ones = ((1 << ((W + 1) * b)) - 1) // ((1 << b) - 1)
    guard = ones << b1
    dp = vs[0] * (ones >> (ws[0] * b))
    n = len(ws)
    for i in range(1, n - 1):
        cand = (dp + vs[i] * ones) >> (ws[i] * b)
        d = (dp | guard) - cand
        g = d & guard
        dp = cand + (d & (g - (g >> b1)))
    if n > 1:
        mask = (1 << b1) - 1
        a = dp & mask
        c = ((dp >> (ws[-1] * b)) & mask) + vs[-1]
        return c if c > a else a
    return dp & ((1 << b1) - 1)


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
