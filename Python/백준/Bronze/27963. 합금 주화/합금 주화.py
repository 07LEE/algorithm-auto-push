d1, d2, x = map(int, input().split())
if d1 > d2:
    d_high, d_low = d1, d2
else:
    d_high, d_low = d2, d1
w_high = x / 100
w_low = 1 - w_high
rho_mix = 1 / ((w_high / d_high) + (w_low / d_low))
print(rho_mix)