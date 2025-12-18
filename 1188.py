operacao = input()
soma = 0
for i in range(12):
    for j in range(12):
        value = float(input())
        if (i+j > 11 and j <= 5) or (j>5 and i > j):
            soma+=value

if (operacao == "S"):
    print(f"{soma:.1f}")
elif operacao == "M":
    print(f"{soma/144:.1f}")
            
