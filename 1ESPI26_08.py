import matplotlib.pyplot as plt
'''matriz = [[1,2,3],[5,6,7],[9,10,11],[13,14,15]]
plt.imshow(matriz, "BuPu")
plt.colorbar()
plt.show()'''

'''matriz = [[1,2,3],[5,6,7],[9,10,11],[13,14,15]]'''
'''print(matriz[0])
print(type(matriz[0]))
print(matriz[0][1])
print(matriz[1][0])
print(matriz[3][1])'''

'''matriz = [[1,2,3],[5,6,7],[9,10,11],[13,14,15]]
for i in range(len(matriz)):
    for j in range(len(matriz[0])):
        print(f"Matriz [{i}][{j}] = {matriz[i][j]}")'''

'''linhas = 10
colunas = 15'''
'''matriz = []
for i in range(linhas):
    lista = []
    for i in range(colunas):
        lista.append(0)
    matriz.append(lista)
    print(matriz)'''


linhas = 10
colunas = 15
def cria_matriz(linhas, colunas):
    matriz = []
    for i in range(linhas):
        lista = []
        for j in range(colunas):
            lista.append(0)
        matriz.append(lista)
    return matriz

def mostra_matriz(matriz):
    for linha in matriz:
        print(linha)
    return

def plot_matriz(matriz):
    plt.imshow(matriz, "hot")
    plt.colorbar()
    plt.title("Teste")
    plt.show()

'''diagonal = cria_matriz(25, 25)'''
'''
for i in range(len(diagonal)):
    for j in range(len(diagonal[0])):   #aumenta muito a latencia, nao indicado
        if i == j:
            diagonal[i][i] = 1
'''
'''for i in range(len(diagonal)):
    diagonal[i][i] = 1            #MELHOR OPÇÂO, MAIS EFICIENTE
plot_matriz(diagonal)'''

# i + j = len(matriz) - 1

'contra_diagonal = cria_matriz(10,10)'
'''for i in range(len(contra_diagonal)):
    for j in range(len(contra_diagonal[0])):
        if i+j == len(contra_diagonal) - 1:        #nao indicado
            contra_diagonal[i][j] = 1
plot_matriz(contra_diagonal)
'''
'''for i in range(len(contra_diagonal)):
    contra_diagonal[i][len(contra_diagonal) - 1 - i] = 1       #opcao mais eficiente para a contra diagonal
plot_matriz(contra_diagonal)'''


'''xadrez = cria_matriz(8,8)'''
'''for i in range(len(xadrez)):
    for j in range(len(xadrez)):
        if i % 2 == 0:
            if j % 2 == 0:
                xadrez[i][j] = 1
        else:
            if j % 2 != 0:
                xadrez[i][j] = 1'''


'''xadrez = cria_matriz(8,8)
for i in range(len(xadrez)):
    for j in range(len(xadrez[0])):
        if i%2 == j%2:
            xadrez[i][j] = 0            #codigo bom
        else:
            xadrez[i][j] = 1
plot_matriz(xadrez)'''


circulo = cria_matriz(1000, 1000)
raio = len(circulo)/2
for i in range(len(circulo)):
    for j in range(len(circulo[0])):
        if (i-raio)**2 + (j-raio)**2 <= raio**2:
            circulo[i][j] = -1
plot_matriz(circulo)