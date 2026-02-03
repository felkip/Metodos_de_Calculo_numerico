import math

def funcao(x):
    return 2*x*math.exp(x) - 3

def derivada(x):
    return 2*math.exp(x)*(1+x)

def newton_raphson(funcao, derivada, x0, tolerancia=1e-10, max_iteracoes=1000):

    for _ in range(max_iteracoes):
        fx = funcao(x0)
        dfx = derivada(x0)

        # Evita divisão por zero
        if dfx == 0:
            return None

        x1 = x0 - fx / dfx

        if abs(x1 - x0) < tolerancia:
            return x1

        x0 = x1

    return None

chute = 5

raiz_funcao = newton_raphson(funcao,derivada,3)

if raiz_funcao is not None:
    print(f"Raiz aproximada: {raiz_funcao}")
else:
    print("O método de Newton-Raphson não convergiu.")