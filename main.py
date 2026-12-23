ST = 52800
rate = 0.02
T = 70000
Y = 0

while ST < T:
    ST *= (1 + rate)
    Y += 1

print(f"{Y} 年後學費會高於或等於70000。")