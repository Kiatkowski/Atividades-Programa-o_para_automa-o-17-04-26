import time
import random

LIMITE_INF = 180
LIMITE_SUP = 200
aquecedor = 0

for i in range(5):
    temp = random.randint(170, 210)

    if temp < LIMITE_INF:
        aquecedor = 1
        print("Temperatura:", temp, "Status:", aquecedor, "Acao: Ligar")
        
    elif temp > LIMITE_SUP:
        aquecedor = 0
        print("Temperatura:", temp, "Status:", aquecedor, "Acao: Desligar")
        
    else:
        print("Temperatura:", temp, "Status:", aquecedor, "Acao: Manter")

    time.sleep(1)