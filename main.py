n = int(input("Бүтін сан енгізіңіз: "))
d = 2
жай = True
while d * d <= n:
    if n % d == 0:
        жай = False
        break
    d += 1

print("Жай сан" if жай and n > 1 else "Жай сан емес")
