import random
import time

botao = random.randint(0,1)

if botao == 1:
    print('Esteira: LIGADA')
    time.sleep(1)
    caixas = random.randint(10, 40)
    print('Quantidade de caixas passadas no período:',caixas)

else:
    print('Máquina: DESLIGADA')