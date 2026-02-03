# Lista de Exercícios - Cálculo numérico

import time as t

def gauss_seidel(A, b, x0=None, tol=1e-10, max_iter=100):
    n = len(b)
    x = x0 if x0 else [0.0 for _ in range(n)]

    for it in range(max_iter):
        x_old = x.copy()
        for i in range(n):
            if abs(A[i][i]) < 1e-12:
                raise ZeroDivisionError(f"Divisão por zero na linha {i}")
            sum_ = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x[i] = (b[i] - sum_) / A[i][i]
            
        if max(abs(x[i] - x_old[i]) for i in range(n)) < tol:
            print(f"Convergência em {it + 1} iterações.")
            return x

    print("Número máximo de iterações atingido.")
    return x

# Questão 1, Sistema 1

A = [
    [1, 1, 2],
    [-1, -2, 3],
    [3, -7, 4]
]
b = [8, 1, 10]

x0 = [0.0, 0.0, 0.0]

solucao_s1 = gauss_seidel(A, b, x0)
print("Soluções do Sistema 1 :", solucao_s1)

print()
t.sleep(5)

# Questão 1, Sistema 3

C = [
    [3,6,-3],
    [6,6,3],
    [0,-2,3]
]

d = [-2,5,1]

solucao_s3 = gauss_seidel(C,d,x0)
print("Soluções do Sistema 3 :", solucao_s3)

print()
t.sleep(5)

# Questão 2

A = [
    [18, 3, 2, 2],
    [3, 14, 2, 5],
    [2, 3, 6, 24],
    [2, 4, 16, 6]
]

b = [650, 720, 990, 750]
x0 = [0.0, 0.0, 0.0, 0.0]

resultado = gauss_seidel(A, b, x0)
print("Unidades de cada produto:", resultado)