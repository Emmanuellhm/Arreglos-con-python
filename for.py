#medicion de ejecucion 
import time 
import os
inicio=time.time()
for i in range(5):
    print(i)
fin=time.time()
tiempoFinal=fin-inicio
print("Tiempo de ejecucion (for): ", tiempoFinal)
time.sleep(5) # pausa el codigo
os.system('cls' if os.name == 'nt' else 'clear') # limpia la consola en windows
#ciclo mientras
inicio=time.time()

contador=0
while contador<=10:
    print(contador)
    contador+=1
    
fin=time.time()
tiempoFinal=fin-inicio
print("Tiempo de ejecución (while):", tiempoFinal)

# comentario explicativo 
""" 
    contador = contador +1
    0 = 0 + 1
    1 = 1 + 1
    2 = 2 + 1
    3 = 3 + 1
    4 = 4 + 1 . . . . .
"""