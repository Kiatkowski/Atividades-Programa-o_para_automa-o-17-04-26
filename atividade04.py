import random
import time

tempo_total_op = 0

for h in range(1, 6):
    estado = random.randint(0, 2)
    
    if estado == 1:
        tempo_total_op = tempo_total_op + 1
        print("Hora:", h, "Estado: 1 (Operando)")
    elif estado == 0:
        print("Hora:", h, "Estado: 0 (Falha) - ALERTA!")
    else:
        print("Hora:", h, "Estado: 2 (Manutencao)")
    
    time.sleep(1)

print("Tempo total de operacao:", tempo_total_op)