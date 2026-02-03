import time as t

def gauss_jacobi(A, b, x0=None, tol=1e-10, max_iter=100):
    n = len(b)
    x = x0 if x0 else [0.0 for _ in range(n)]

    
    for iteration in range(max_iter):
        x_new = x.copy()

        for i in range(n):
            sum_ = 0.0
            for j in range(n):
                if j != i:
                    sum_ += A[i][j] * x[j]
                    
            x_new[i] = (b[i] - sum_) / A[i][i]

        
        diff = max(abs(x_new[i] - x[i]) for i in range(n))
        if diff < tol:
            print(f"Convergência alcançada em {iteration + 1} iterações.")
            return x_new

        x = x_new
    

    print("Número máximo de iterações atingido.")
    return x

# Questão 1, Sistema 2
A = [
    [2, 2, 2],
    [-2, 5, 2],
    [8, 1, 4]
]

b = [0, 1, -1]
x0 = [0.0, 0.0, 0.0]

solucaos2= gauss_jacobi(A, b, x0)
print()
print("Solução do Sistema 2:", solucaos2)

print()
t.sleep(5)

# Questão 1, Sistema 4

C = [
    [1,-1,2,-1],
    [2,1,-2,-2],
    [-1,2,-4,1],
    [3,0,0,-3]
]

d = [-1,-2,1,-3]
x1= [0.0,0.0,0.0,0.0]

solucaos4 = gauss_jacobi(C,d,x1)
print()
print("Solução do Sistema 4", solucaos4)