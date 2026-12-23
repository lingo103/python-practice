SR = 52800
rate = 0.02
T = 70000
Y = 0

while SR < T:
    SR *= (1 + rate)
    Y += 1

print(f"{Y} 年後學費會高於或等於70000。")