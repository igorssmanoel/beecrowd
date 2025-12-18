qtdLinhas = int(input())

while qtdLinhas != 0:
    linhas = {}
    offset = 0
    largest = -1
    for i in range(qtdLinhas):
        linhax = input().strip().split()
        linha = " ".join(linhax)
        tamanho_linha = len(linha)
        linhas[i] = linha
        if tamanho_linha > largest:
            largest = tamanho_linha
    for linha in linhas.values():
        print(f"{(linha):>{largest}}")
    print()
    qtdLinhas = int(input())
    