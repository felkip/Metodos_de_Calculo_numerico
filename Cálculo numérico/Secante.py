import math

def funcao(x):
    return 2*x*math.exp(x) - 3

def metodo_secante_x0_x1_x2(funcao, x0, x1, tolerancia=1e-10, max_iteracoes=1000):
 
    for _ in range(max_iteracoes):
        f_x1 = funcao(x1)
        f_x0 = funcao(x0)

        # Evita divisão por zero
        if f_x0 - f_x1 == 0:
            return None

        x2 = x1 - f_x1 * (x0 - x1) / (f_x0 - f_x1)

        if abs(x2 - x1) < tolerancia:
            return x2

        x0, x1 = x1, x2

    return None


raiz_aproximada = metodo_secante_x0_x1_x2(funcao, 1, 3)

if raiz_aproximada is not None:
    print(f"Raiz aproximada: {raiz_aproximada}")
else:
    print("O método da secante não convergiu.")