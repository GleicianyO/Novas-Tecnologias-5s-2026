def transformar_matriz(matriz):

    linhas = len(matriz)
    colunas = len(matriz[0])

    matriz_trans = []

    for j in range(colunas):
        nova_linha = []
        for i in range(linhas):
            nova_linha.append(matriz[i][j])
        matriz_trans.append(nova_linha)

    return matriz_trans

def mult_matriz(matrizA, matrizB):
    linhasA = len(matrizA)
    colunasA = len(matrizA[0])

    linhasB = len(matrizB)
    colunasB = len(matrizB[0])

    resultado = []
    for i in range(linhasA):
        linha = []
        for j in range(colunasB):
            linha.append(0)
        resultado.append(linha)

    for i in range(linhasA):
        for j in range(colunasB):
            for k in range(colunasA):
                resultado[i][j] += matrizA[i][k] * matrizB[k][j]
    return resultado

