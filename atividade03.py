import random
import time

nivel = 50
bomba = 0

for i in range(5):
    nivel = nivel + random.randint(-15, 15)

    if nivel <= 10:
        bomba = 1
        print("Nivel:", nivel, "Bomba:", bomba, "Acao: Encher")
    elif nivel >= 90:
        bomba = 0
        print("Nivel:", nivel, "Bomba:", bomba, "Acao: Parar")
    else:
        print("Nivel:", nivel, "Bomba:", bomba, "Acao: Monitorar")
        
    time.sleep(1)