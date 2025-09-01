#Que es un bucle?

#Es una estrcutura de control (Ejecuta codigo de forma secuencial y controlada, según el conjunto de intrucciones o condiciones que apliquemos.) de forma repetitiva.

#Secuencialidad: instrucciones que se ejecutan una tras otra.

#Condicional: Ejecuta codigo según una decision tomada, dada una condición. (if, elif, else)

#Repetitivas: Repetir un bloque de codigo minetras se cumpla una condicion o durante un rango definido, Se usa cuando: se debe repetir la misma operacion varias veces 
# o no conocemos de antemano cuantas veces vamos a repetir una accion o si lo sabemos...

#Panorama de los bucles...

#PARA (for): repite un numero conocido de veces o recorre una secuencia o rango.

#MIENTRAS (while): Repite el codigo mientras la condicion sea verdadera (riesgo de que el bucle sea infinito si no se cambia la variable que lo rige.)

# REPETIR...HASTA / do-while: ejecuta al menos una vez y luego verifica la condición.

# El bucle For.
#recorriendo un rango simple

# for i in range(inicial, fin, paso):
    #codigo que se va a ejecutar, usando i como variable iteradora.

# range(n) = contar desde 0 hasta n-1
# range(100) = 0 ... 99
# range(a,b) = a hasta b - 1
# range(350, 499) = 350 ... 498
# range(a, b, s) = a, a+s, a+2s, a+3s .... b (paso puede ser negativo)
# range(1, 1001, 10) = 1, 10, 20, 30, ... 1000
# range(1000 - 0, -10) = 1000, 990, 980, 970 ... -1

# 1 = imprimir numeros del 0 al 4
for i in range(5):
    print(i)

# 2 = imprimir los numeros pares del 1 al 5
for i in range(1, 6):
    print(i)

# 3 imprimir los numeros del 0 al 20
for i in range(0, 21, 2):
    print(i)

# 4 imprimir los numeros del 1 al 20, de forma descendente
for i in range(20, 0, -1):
    print(i)

# Contadores y acumuladores: Variable que incrementa para contar cuantas veces sucede algo o contar elementos.

# Acumulador variable que suma, multiplica o concatena valores

#  Contar numeros del 1 al 100 con multiplos de 3

conteo = 0
for i in range(1, 101):
    if i % 3 == 0:
        conteo = conteo + 1
print(f"Los multiplos de 3 son: {conteo}")

# # sumar del 1 al 100 (acumulador)

suma = 0
for i in range(1, 101):
    suma = suma + i
print(f'la suma de los primeros 100 numeros es: {suma}')

# # promedio de N numeros ingresados por el usuario 

N = 5
acum = 0

for _ in range(N):
    x = float(input("hey, dame un numero: "))
    acum = acum + x
prom = acum / N
print(f'el promedio es: {prom}')

# Buenas practicas

# inicializa antes del bucle (conteo = 0, suma = 0, etc.)
# usa nombres claros: conteo_pares, total_ventas, etc.
# evita "pisar" nombres integrados de python (evita sum como variable)


