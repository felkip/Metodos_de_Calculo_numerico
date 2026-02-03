import math
import time

def funcao(x):
    return 2*x*math.exp(x) - 3

def bissecçao(funcao, a, b, precisao=1e-10, iteiracoes_max=1000):
    print("Encontrando a raiz com o método da bisecção. Aguarde...")
    time.sleep(5)
    if funcao(a)* funcao(b)>=0:
         print("Não há raiz da função nesse intervalo fornecido. Tente novamente")
         return None
     
    iteiracoes = 0
    
    while iteiracoes < iteiracoes_max:
        c = (a + b) / 2
        fc = funcao(c)

        if abs(fc) < precisao or (b - a) / 2 < precisao:
            return c

        if funcao(c) * funcao(a) < 0:
            b = c
        else:
            a = c

        iteiracoes += 1

    return None


raiz_funcao = bissecçao(funcao,0,50)

if raiz_funcao is not None:
    print("Raíz encontrada nesse intervalo :",raiz_funcao)
    
else:
    print("Raiz não encontrada no número máximo de iteirações. Tente novamente")