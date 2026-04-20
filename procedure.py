
matriz= None 
matriz_orig= None 

def guardar_matriz(matriz_dato):
    global matriz
    matriz = matriz_dato


def Determinante(SubMatriz):    
    n = len(SubMatriz)

    if n == 1: 
        return SubMatriz[0][0]
    elif n == 2: 
        return (SubMatriz[0][0] * SubMatriz[1][1]) - (SubMatriz[0][1] * SubMatriz[1][0])

    else: 
        A = [Fila[:] for Fila in SubMatriz] 
        det = 1 
        signo = 1 

        for i in range(n): 

            if A[i][i] == 0 : 
                for k in range(i+1, n): 
                    if A[k][i] != 0 : 
                        A[i], A[k] = A[k], A[i] 
                        signo *= -1 
                        break 

            pivote = A[i][i] 

            for f in range(i+1, n): 
                m = A[f][i] / pivote
                for c in range(i,n): 
                    A[f][c] = A[f][c] - m * A[i][c]
                    
        for i in range(n): 
            det *= A[i][i]

    return det * signo 



def Matriz_Adjunta(matriz):
    n = len(matriz)

    if n == 1: 
        return [[1]]
    elif n == 2: 
        return [[matriz[1][1], -matriz[0][1]], [-matriz[1][0], matriz[0][0]]]

    else:  #La matriz es mayor a 2
        adjunta = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n): 
            for j in range(n): 
                SubMatriz = [fila[:j] + fila[j+1:] for fila in (matriz[:i]+ matriz[i+1:])]
                cofactor = ((-1)**(i+j)) * Determinante(SubMatriz)
                adjunta[j][i] = cofactor

        return adjunta 



def Inversar(matriz):
    n = len(matriz) 
    det = Determinante(matriz) 
    M_Adjunta = Matriz_Adjunta(matriz) 

    inversa = [[M_Adjunta[i][j] / det for j in range(n)] for i in range(n)]
    return inversa 


  




    
 






        






