#Programacion 1  Unidad 2
#17/06/2024
#Sebastian Caleb Martinez Ramos
#LIACD T/V   Codigo: 222427288

print("Actividad 1: Vectores")

#Ejercicio 1
print("___________________________________________________________")
print("Función que pide los números y retorna el vector")
def pedir_numeros(n):
    vector = []                     
    for i in range(n):
        num = int(input(f"Dame el número {i+1}: "))
        vector.append(num)          
    return vector
def escribir_vector(v):
    print("El vector es:")
    for elemento in v:
        print(elemento, end=" ")   
    print()                         
cantidad = int(input("¿Cuántos números vas a ingresar? "))
mis_numeros = pedir_numeros(cantidad)
escribir_vector(mis_numeros)
print("__________________________________________________________")

#Ejercicio 2
print("Función que inicializa un vector con los números del 1 al n")
def inicializar_1_a_n(n):
    vector = []
    for i in range(1, n+1):   
        vector.append(i)
    return vector
n = int(input("Valor de n: "))
resultado = inicializar_1_a_n(n)
print(resultado)
print("__________________________________________________________")

#Ejercicio 3
print("Función que devuelve los primeros n números pares en orden descendente")
def primeros_pares_descendente(n):
    vector = []
    for i in range(n, 0, -1):      
        vector.append(2 * i)       
    return vector
n = int(input("¿Cuántos pares quieres? "))
print(primeros_pares_descendente(n))
print("__________________________________________________________")

#Ejercicio 4
print("Función que devuelve las primeras n potencias de 2")
def potencias_de_2(n):
    vector = []
    for i in range(n):          
        vector.append(2 ** i)   
    return vector
n = int(input("¿Cuántas potencias de 2? "))
print(potencias_de_2(n))
print("__________________________________________________________")

print("Actividad 2: Arreglos Vectores")

print("__________________________________________________________")

#Ejercicio 1
print("Función para procesar un vector y calcular estadísticas")

# Función para saber si un número es primo
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):  
        if n % i == 0:
            return False
    return True

# Función para saber si un número es potencia de 2
def es_potencia_de_dos(n):
    if n < 1:
        return False
    while n > 1:
        if n % 2 != 0:
            return False
        n //= 2
    return True

def procesar_vector(vector):
    suma_primos = 0
    cont_potencias = 0
    for num in vector:
        if es_primo(num):
            suma_primos += num
        if es_potencia_de_dos(num):
            cont_potencias += 1
    return suma_primos, cont_potencias

mi_vector = [2, 3, 4, 5, 7, 8, 10, 16, 17]
suma, conteo = procesar_vector(mi_vector)
print("Vector:", mi_vector)
print("Suma de primos:", suma)
print("Cantidad de potencias de 2:", conteo)
print("__________________________________________________________")

#Ejercicio 2
print("Función para llenar un vector con n números y sumar sus elementos")
def llenar_vector(n):
    """Pide n números al usuario y los guarda en una lista"""
    vector = []
    for i in range(n):
        num = int(input(f"Dame el número {i+1}: "))
        vector.append(num)
    return vector

def sumar_vector(v):
    """Suma todos los elementos de un vector"""
    suma = 0
    for elemento in v:
        suma += elemento
    return suma

tamano = int(input("¿Cuántos números vas a ingresar? (máximo 30): "))
if tamano > 30:
    print("Error: el tamaño máximo es 30. Se usará 30.")
    tamano = 30
elif tamano < 1:
    print("Error: tamaño inválido. Se usará 1.")
    tamano = 1

mis_numeros = llenar_vector(tamano)
total = sumar_vector(mis_numeros)
print("El vector ingresado es:", mis_numeros)
print("La suma de sus elementos es:", total)
print("__________________________________________________________")

#Ejercicio 3
print("Programa modular que suma los contenidos de dos vectores, posición a posición, en otro vector.")
def llenar_vector(n, nombre):
    """Crea un vector de tamaño n pidiendo números al usuario"""
    vector = []
    print(f"\nLlenando vector {nombre}:")
    for i in range(n):
        num = int(input(f"Elemento {i+1}: "))
        vector.append(num)
    return vector

def sumar_vectores(v1, v2):
    """Suma posición a posición dos vectores y devuelve un nuevo vector"""
    if len(v1) != len(v2):
        print("Los vectores no tienen la misma longitud. No se puede sumar.")
        return []
    resultado = []
    for i in range(len(v1)):
        resultado.append(v1[i] + v2[i])
    return resultado

# Programa principal
tamano = int(input("¿De qué tamaño serán los vectores? "))
if tamano <= 0:
    print("Tamaño inválido. Se usará 1.")
    tamano = 1

vectorA = llenar_vector(tamano, "A")
vectorB = llenar_vector(tamano, "B")

vector_suma = sumar_vectores(vectorA, vectorB)

print("\nVector A:", vectorA)
print("Vector B:", vectorB)
print("Suma posición a posición:", vector_suma)
print("__________________________________________________________")

print("Actividad 3: Matrices")

print("__________________________________________________________")

#Ejercicio 1
print("Función que lee una matriz por filas")
matriz = [[int(input(f"Fila {f+1}, Columna {c+1}: ")) for c in range(3)] for f in range(3)]
print("\nMatriz ingresada:")
for fila in matriz:
    print(fila)

print("__________________________________________________________")

#Ejercicio 2
print("Escribir una función en código python que escriba el contenido de una matriz. Los parámetros de esta función son la matriz y el tamaño. Escribir dos versiones: una utilizando for y la otra while.")
import random

def generar_matriz(n, j):
    matriz = []
    for i in range(n):
        fila = []
        for k in range(j):
            num = random.randint(0, 10)  
            fila.append(num)
        matriz.append(fila)
    return matriz

# Función para imprimir con FOR
def imprimir_matriz_for(matriz, n, j):
    print("\nMatriz usando for:")
    for i in range(n):
        for k in range(j):
            print(matriz[i][k], end="\t")
        print()

# Función para imprimir con WHILE
def imprimir_matriz_while(matriz, n, j):
    print("\nMatriz usando while:")
    i = 0
    while i < n:
        k = 0
        while k < j:
            print(matriz[i][k], end="\t")
            k += 1
        print()
        i += 1
n = int(input("Ingresa el número de filas: "))
j = int(input("Ingresa el número de columnas: "))

matriz = generar_matriz(n, j)
imprimir_matriz_for(matriz, n, j)
imprimir_matriz_while(matriz, n, j)
print("__________________________________________________________")

#Ejercicio 3
print("Escribir una función en código python que sume los números reales que hay en una matriz.")

def generar_matriz_3x3():
    matriz = []
    for i in range(3):
        fila = []
        for j in range(3):
            num = random.uniform(0, 10)
            fila.append(num)
        matriz.append(fila)
    return matriz
def sumar_matriz(matriz):
    suma = 0.0
    for fila in matriz:
        for elemento in fila:
            suma += elemento
    return suma

def imprimir_matriz(matriz):
    print("Matriz 3x3:")
    for fila in matriz:
        for elemento in fila:
            print(f"{elemento:.2f}", end="\t") 
        print()

matriz = generar_matriz_3x3()

imprimir_matriz(matriz)

resultado = sumar_matriz(matriz)
print("\nLa suma de los elementos es:", round(resultado, 2))
print("__________________________________________________________")

print("Actividad 4: Matrices 2")

print("__________________________________________________________")

#Ejercicio 1
print("              Matriz por filas a partir de 2              ")
def matriz_pares(filas, columnas):
    matriz = []
    num = 2
    for i in range(filas):
        fila = []
        for j in range(columnas):
            fila.append(num)
            num += 2
        matriz.append(fila)
    
    return matriz
print("_________________________________________________________")

#Ejercicio 2
print("   Funcion que encuentra el valor mayor y su posicion    ")
def mayor_valor(matriz):
    mayor = matriz[0][0]
    pos = (0, 0)
    
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] > mayor:
                mayor = matriz[i][j]
                pos = (i, j)
    
    return mayor, pos
filas = int(input("Filas: "))
columnas = int(input("Columnas: "))
matriz = []
print("Ingresa los valores:")
for i in range(filas):
    fila = []
    for j in range(columnas):
        val = int(input(f"Elemento [{i}][{j}]: "))
        fila.append(val)
    matriz.append(fila)
mayor, posicion = mayor_valor(matriz)
print(f"Mayor valor: {mayor}")
print(f"Posición: {posicion}")

print("_________________________________________________________")

#Ejercicio 3
print("Funcion que convierte una matriz a un vector por filas")
def matriz_a_vector():
    F = int(input("Filas: "))
    C = int(input("Columnas: "))
    matriz = []
    for i in range(F):
        fila = []
        for j in range(C):
            num = float(input(f"Elemento [{i}][{j}]: "))
            fila.append(num)
        matriz.append(fila)
    vector = []
    for i in range(F):
        for j in range(C):
            vector.append(matriz[i][j])
    return vector
vec = matriz_a_vector()
print("Vector resultante:")
print(vec)
print("_________________________________________________________")

print("Actividad 5: Listas")

print("_________________________________________________________")

#Ejercicio 1
print("Crea una lista vacía y agrega los números del 1 al 5 usando .append()")
numeros = []
numeros.append(1)
numeros.append(2)
numeros.append(3)
numeros.append(4)
numeros.append(5)
print(numeros)
print("_________________________________________________________")  

#Ejercicio 2
print("Dada una lista vacía, agrega 3 frutas y muéstralas.")
frutas = []
frutas.append("Manzana")
frutas.append("Pera")
frutas.append("Uva")
print(frutas)
print("_________________________________________________________")  

#Ejercicio 3
print("Dada una lista, crea otra con solo los números pares usando .append()")
original = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Lista original:", original)
pares = []
for numero in original:
    if numero % 2 == 0:   
        pares.append(numero)
print("Lista de números pares:", pares)
print("_________________________________________________________")

#Ejercicio 4
print("Genera una lista con los cuadrados del 1 al 10.")
cuadrados = []
for i in range(1, 11):
    cuadrados.append(i ** 2)
print("Lista de cuadrados:", cuadrados)
print("_________________________________________________________")

#Ejercicio 5
print("Pide 5 números al usuario y guárdalos en una lista.")
lista_numeros = []
for i in range(5):
    num = int(input(f"Dame el número {i+1}: "))
    lista_numeros.append(num)
print("Los números ingresados son:", lista_numeros)

print("_________________________________________________________")

print("Actividad 6: Listas 2")

print("_________________________________________________________")

#Ejercicio 1
print("Calcular la suma de todos los números en una lista.")
numeros = [1, 2, 3, 4, 5]
print("Lista de números:", numeros)
suma = sum(numeros)
print("La suma de los números es:", suma)
print("_________________________________________________________")

#Ejercicio 2
print("Encontrar el valor máximo y mínimo de una lista.")
numeros = [1, 2, 3, 4, 5]
maximo = max(numeros)
minimo = min(numeros)
print("El valor máximo es:", maximo)
print("El valor mínimo es:", minimo)
print("_________________________________________________________")

#Ejercicio 3
print("Imprimir todos los elementos usando un ciclo for.")
frutas = ["manzana", "pera", "uva", "sandía"]
print("Lista de frutas:", frutas)
for fruta in frutas:
    print(fruta)
print("_________________________________________________________")

#Ejercicio 4
print("Contar cuántas veces aparece un número en una lista.")
numeros = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
print("Lista de números:", numeros)
contador = numeros.count(3)
print("El número 3 aparece", contador, "veces en la lista.")
print("_________________________________________________________")

#Ejercicio 5
print("Invierte el orden de una lista sin usar reverse().")
original = [1, 2, 3, 4, 5]
invertida = []
for i in range(len(original) - 1, -1, -1):
    invertida.append(original[i])

print("Lista original:", original)
print("Lista invertida:", invertida)

print("_________________________________________________________")

print("Actividad 7:Algoritmos y su aplicación ")

print("_________________________________________________________")

#Ejercicio 1
print("Buscar un numero en una lista")
def buscar_numero(lista, objetivo):
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    return -1

numeros = [4, 9, 1, 5, 3]
objetivo = int(input("Ingresa el número a buscar: "))
resultado = buscar_numero(numeros, objetivo)

if resultado == -1:
    print("Número no encontrado")
else:
    print(f"Número encontrado en la posición {resultado}")
print("_________________________________________________________")

#Ejercicio 2
print("Buscar una palabra")
def buscar_palabra(lista, palabra):
    for i in range(len(lista)):
        if lista[i] == palabra:
            return i
    return -1

palabras = ["manzana", "naranja", "uva", "mango", "pera"]
objetivo = input("Ingresa la palabra a buscar: ")
resultado = buscar_palabra(palabras, objetivo)

if resultado == -1:
    print("Palabra no encontrada")
else:
    print(f"Palabra encontrada en la posición {resultado}")
print("_________________________________________________________")

#Ejercicio 3
print("Buscar números repetidos")
def buscar_repetidos(lista):
    repetidos = []
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] == lista[j] and lista[i] not in repetidos:
                repetidos.append(lista[i])
    return repetidos

numeros = [4, 9, 1, 5, 9, 3, 1, 7, 4]
resultado = buscar_repetidos(numeros)

if len(resultado) == 0:
    print("No hay números repetidos")
else:
    print(f"Números repetidos: {resultado}")
print("_________________________________________________________")

#Ejercicio 4
print("Encontrar todas las posiciones")
def todas_las_posiciones(lista, objetivo):
    posiciones = []
    for i in range(len(lista)):
        if lista[i] == objetivo:
            posiciones.append(i)
    return posiciones

numeros = [4, 9, 1, 9, 3, 9, 7]
objetivo = int(input("Ingresa el número a buscar: "))
resultado = todas_las_posiciones(numeros, objetivo)

if len(resultado) == 0:
    print("Número no encontrado")
else:
    print(f"El número {objetivo} se encuentra en las posiciones: {resultado}")
print("_________________________________________________________")

print("Actividad 8: Busqueda binaria")

print("_________________________________________________________")

#Ejercicio 1
print("Buscar un numero")
def busqueda_binaria(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1

lista = [3, 7, 12, 18, 25, 31, 42]
resultado = busqueda_binaria(lista, 25)

if resultado == -1:
    print("Número no encontrado")
else:
    print(f"Número encontrado en la posición {resultado}")
print("_________________________________________________________")

#Ejercicio 2
print("Buscar una palabra")
def buscar_palabra(lista, palabra):
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == palabra:
            return medio
        elif lista[medio] < palabra:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1

palabras = ["caballo", "gato", "loro", "perro", "tortuga"]
resultado = buscar_palabra(palabras, "gato")

if resultado == -1:
    print("Palabra no encontrada")
else:
    print(f"Palabra encontrada en la posición {resultado}")
print("_________________________________________________________")

#Ejercicio 3
print("Encontrar el primer elemento")
def primer_elemento(lista):
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if medio == 0:
            return lista[0]
        else:
            derecha = medio - 1
    return lista[0]

lista = [3, 7, 12, 18, 25, 31, 42]
print(f"El primer elemento es: {primer_elemento(lista)}")
print("_________________________________________________________")

#Ejercicio 4
print("Encontrar el último elemento")
def ultimo_elemento(lista):
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if medio == len(lista) - 1:
            return lista[derecha]
        else:
            izquierda = medio + 1
    return lista[derecha]

lista = [3, 7, 12, 18, 25, 31, 42]
print(f"El último elemento es: {ultimo_elemento(lista)}")
print("_________________________________________________________")

#Ejercicio 5
print("Número no encontrado")
def numero_no_encontrado(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1

lista = [3, 7, 12, 18, 25, 31, 42]
objetivo = 99
resultado = numero_no_encontrado(lista, objetivo)

if resultado == -1:
    print(f"El número {objetivo} no existe en la lista, se retorna -1")
else:
    print(f"Número encontrado en la posición {resultado}")
print("_________________________________________________________")

#Ejercicio 6
print("Mostrar cada paso")
def busqueda_con_pasos(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    paso = 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        print(f"Paso {paso}: izquierda={izquierda}, derecha={derecha}, medio={medio}, valor={lista[medio]}")
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
        paso += 1
    return -1

lista = [3, 7, 12, 18, 25, 31, 42]
objetivo = 25
resultado = busqueda_con_pasos(lista, objetivo)

if resultado == -1:
    print("Número no encontrado")
else:
    print(f"Número encontrado en la posición {resultado}")
print("_________________________________________________________")

#Ejercicio 7
print("Raíz cuadrada con búsqueda binaria")
def raiz_cuadrada(n):
    if n < 0:
        return -1
    if n == 0 or n == 1:
        return n

    izquierda = 1
    derecha = n // 2
    resultado = 0

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if medio * medio == n:
            return medio
        elif medio * medio < n:
            resultado = medio
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return resultado

numero = int(input("Ingresa un número: "))
raiz = raiz_cuadrada(numero)

if raiz == -1:
    print("No existe raíz cuadrada de números negativos")
else:
    print(f"La raíz cuadrada entera de {numero} es: {raiz}")
print("_________________________________________________________")

print("Actividad 9: Algoritmo de ordenamiento")

print("_________________________________________________________")

#Ejercicio 1
print("Oredenar numeros")
def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
    return lista

numeros = [7, 3, 9, 1, 5]
resultado = bubble_sort(numeros)
print("Lista ordenada:", resultado)
print("_________________________________________________________")

#Ejercicio 2
print("Orden descendente")
def bubble_sort_descendente(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] < lista[j + 1]:  # Solo cambia el signo
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
    return lista

numeros = [4, 8, 2, 1]
resultado = bubble_sort_descendente(numeros)
print("Lista descendente:", resultado)
print("_________________________________________________________")

#Ejercicio 3
print("Detectar lista ya ordenada")
def bubble_sort_optimizado(lista):
    n = len(lista)
    for i in range(n):
        intercambio = False
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
                intercambio = True
        if intercambio == False:
            print("La lista ya estaba ordenada, se detuvo en el paso", i + 1)
            break
    return lista

lista1 = [1, 2, 3, 4, 5]  # Ya ordenada
lista2 = [3, 1, 4, 2, 5]  # Desordenada

print("Lista 1:", bubble_sort_optimizado(lista1))
print("Lista 2:", bubble_sort_optimizado(lista2))
print("_________________________________________________________")

#Ejercicio 4
print("Ordenar nombres con strings")
def bubble_sort_strings(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:  
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
    return lista

nombres = ["Carlos", "Ana", "Pedro", "Luis"]
resultado = bubble_sort_strings(nombres)
print("Nombres ordenados:", resultado)
print("_________________________________________________________")

#Ejercicio 5
print("Generar 10 números aleatorios y ordenarlos")
import random

def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
    return lista

numeros = [random.randint(1, 100) for _ in range(10)]
print("Lista original:  ", numeros)

resultado = bubble_sort(numeros)
print("Lista ordenada:  ", resultado)
print("_________________________________________________________")

#Ejercicio 6
print("Encontrar el mayor elemento sin usar max()")
def encontrar_mayor(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
    return lista[n - 1]

numeros = [7, 3, 9, 1, 5]
mayor = encontrar_mayor(numeros)
print("El mayor elemento es:", mayor)
print("_________________________________________________________")