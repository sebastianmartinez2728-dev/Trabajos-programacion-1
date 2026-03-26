#Sebastian Caleb Martinez Ramos
#Programacion 1
#Trabajos de programacion
print("__________________________________________________________")


#Trabajo 1
print("                 Promedio de 3 numeros                    ")
print("Ingresa 3 numeros para calcular su promedio:")
#Datos
num1 = float(input("Ingrese el primer numero: "))
num2 = float(input("Ingrese el segundo numero: "))
num3 = float(input("Ingrese el tercer numero: "))
#Proceso
promedio = (num1 + num2 + num3) / 3
print(f"El promedio de los 3 numeros es: {promedio}")
print("__________________________________________________________")


#Trabajo 2
print("                 Circunferencia de un circulo                     ")
#Datos
radio = float(input("Ingrese el radio del circulo: "))
#Proceso
circunferencia = 2 * 3.1416 * radio
print(f"La circunferencia del circulo es: {circunferencia}")
print("__________________________________________________________")


#Trabajo 3
print("                 Area de trapecio                     ")
#Datos
base_mayor = float(input("Ingrese la base mayor del trapecio: "))
base_menor = float(input("Ingrese la base menor del trapecio: "))
altura = float(input("Ingrese la altura del trapecio: "))
#Proceso
area = ((base_mayor + base_menor) * altura) / 2
print(f"El area del trapecio es: {area}")
print("__________________________________________________________")


#Trabajo 4
print("                 Area de cuadrado y cubo                     ")
#Datos
lado = float(input("Ingrese el lado del cuadrado: "))
#Proceso
area_cuadrado = lado ** 2
print(f"El area del cuadrado es: {area_cuadrado}")
volumen_cubo = lado ** 3
print(f"El volumen del cubo es: {volumen_cubo}")
print("__________________________________________________________")


#Trabajo 5
print("                 Hipotenusa de un triangulo rectangulo                     ")
#Datos
cateto1 = float(input("Ingrese el primer cateto del triangulo rectangulo: "))
cateto2 = float(input("Ingrese el segundo cateto del triangulo rectangulo: "))
#Proceso
hipotenusa = (cateto1 ** 2 + cateto2 ** 2) ** 0.5
print(f"La hipotenusa del triangulo rectangulo es: {hipotenusa}")
print("__________________________________________________________")


#Trabajo 6
print("                 Millas a Kilometros                     ")
#Datos
millas = float(input("Ingrese la distancia en millas: "))
#Proceso
kilometros = millas * 1.60934
print(f"La distancia en kilometros es: {kilometros}")
print("__________________________________________________________")


#Trabajo 7
print("                 Perimetro y area de rectangulo                     ")
#Datos
largo = float(input("Ingrese el largo del rectangulo: "))
ancho = float(input("Ingrese el ancho del rectangulo: "))
#Proceso
perimetro = 2 * (largo + ancho)
area = largo * ancho
print(f"El perimetro del rectangulo es: {perimetro}")
print(f"El area del rectangulo es: {area}")
print("__________________________________________________________")


#Trabajo 8
print ("              Sueldo Semanal Trabajador                  ")
#Datos Asalariado
S = 31.25 #Salario por hora
print ("Salario por hora")
print(S)
T = 36    #Horas trabajadas
print ("Horas trabajadas")
print(T)
#Calculo Salario Semanal
SS = S * T
print ("Salario Semanal")
print(SS)
print("__________________________________________________________")


#Trabajo 9
print ("              Calcular velocidad                  ")
#Datos
distancia = float(input("Ingrese la distancia recorrida en metros: "))
tiempo = float(input("Ingrese el tiempo empleado en segundos: "))
#Proceso
velocidad = distancia / tiempo
print(f"La velocidad es: {velocidad} m/s")
print("__________________________________________________________")


#Trabajo 10
print("                     Area promedio de 3 circulos               ")
#Datos
radio1 = float(input("Ingrese el radio del primer circulo: "))
radio2 = float(input("Ingrese el radio del segundo circulo: "))
radio3 = float(input("Ingrese el radio del tercer circulo: "))
#Proceso
area1 = 3.1416 * radio1 ** 2
area2 = 3.1416 * radio2 ** 2
area3 = 3.1416 * radio3 ** 2
area_promedio = (area1 + area2 + area3) / 3
print("Area promedio: ", area_promedio)
print("_______________________________________________________________")


#Trabajo 11
print("                     Perimetro promedio de cinco triangulos equilateros               ")
#Datos
lado1 = float(input("Ingrese el lado del primer triangulo: "))
lado2 = float(input("Ingrese el lado del segundo triangulo: "))
lado3 = float(input("Ingrese el lado del tercer triangulo: "))
lado4 = float(input("Ingrese el lado del cuarto triangulo: "))
lado5 = float(input("Ingrese el lado del quinto triangulo: "))
#Proceso
perimetro1 = 3 * lado1
perimetro2 = 3 * lado2
perimetro3 = 3 * lado3
perimetro4 = 3 * lado4
perimetro5 = 3 * lado5
perimetro_promedio = (perimetro1 + perimetro2 + perimetro3 + perimetro4 + perimetro5) / 5
print("Perimetro promedio: ", perimetro_promedio)
print("_______________________________________________________________")


#Trabajo 12
print("                     Edad promedio de 6 personas ( en el resultado hay que escribir las edades)              ")
#Datos
edad1 = int(input("Ingrese la edad de la primera persona: "))
edad2 = int(input("Ingrese la edad de la segunda persona: "))
edad3 = int(input("Ingrese la edad de la tercera persona: "))
edad4 = int(input("Ingrese la edad de la cuarta persona: "))
edad5 = int(input("Ingrese la edad de la quinta persona: "))
edad6 = int(input("Ingrese la edad de la sexta persona: "))
#Proceso
print("Edades ingresadas:")
print("Primera persona: ", edad1)
print("Segunda persona: ", edad2)
print("Tercera persona: ", edad3)
print("Cuarta persona: ", edad4)
print("Quinta persona: ", edad5)
print("Sexta persona: ", edad6)
edad_promedio = (edad1 + edad2 + edad3 + edad4 + edad5 + edad6) / 6
print("Edad promedio: ", edad_promedio)
print("_______________________________________________________________")


#Trabajo 13    
print("                     Edad promedio 6 personas               ")
#Datos
edad1 = int(input("Ingrese la edad de la primera persona: "))
edad2 = int(input("Ingrese la edad de la segunda persona: "))
edad3 = int(input("Ingrese la edad de la tercera persona: "))
edad4 = int(input("Ingrese la edad de la cuarta persona: "))
edad5 = int(input("Ingrese la edad de la quinta persona: "))
edad6 = int(input("Ingrese la edad de la sexta persona: "))
#Proceso
edad_promedio = (edad1 + edad2 + edad3 + edad4 + edad5 + edad6) / 6
print("Edad promedio: ", edad_promedio)
print("_______________________________________________________________")


#Trabajo 14
print("                     Parte entera y decimal de un número real               ")
#Datos
numero = float(input("Ingrese un número real: "))
#Proceso
parte_entera = int(numero)
parte_decimal = numero - parte_entera
print("Número ingresado: ", numero)
print("Parte entera: ", parte_entera)
print("Parte decimal: ", parte_decimal)
print("_______________________________________________________________")


#Trabajo 15
print("                     Conversion de C° a F° y K°               ")
#Datos
celsius = float(input("Ingrese la temperatura en grados Celsius: "))
#Proceso
fahrenheit = (celsius * 9/5) + 32
kelvin = celsius + 273.15
print("Temperatura en Fahrenheit: ", fahrenheit)
print("Temperatura en Kelvin: ", kelvin)
print("_______________________________________________________________")


#Trabajo 16
print("                     Numero menor de 3 numeros               ")
#Datos
num1 = float(input("Ingrese el primer numero: "))
num2 = float(input("Ingrese el segundo numero: "))
num3 = float(input("Ingrese el tercer numero: "))
#Proceso
num_menor = min(num1, num2, num3)
print("El numero menor es: ", num_menor)
print("_______________________________________________________________")


#Trabajo 17
print("                     Mayor de edad               ")
#Datos
edad = int(input("Ingrese su edad: "))
#Proceso
if edad >= 18:
    print("Eres mayor de edad.")
else:
    print("No eres mayor de edad.")
print("_______________________________________________________________")


#Trabajo 18
print("                     Par o impar               ")
#Datos
numero = int(input("Ingrese un numero: "))
#Proceso
if numero % 2 == 0:
    print("El numero es par.")
else:
    print("El numero es impar.")
print("_______________________________________________________________")


#Trabajo 19
print("                     calcular el valor absoluto de un número              ")
#Entradas
numero = float(input("Ingrese un numero: "))
#Proceso
if numero < 0:
    numero = numero * -1
print("El valor absoluto es: ", numero)
print("_______________________________________________________________")


#Trabajo 20
print("                     Promedio (aprobado/reprobado)               ")
#Datos
cal1 = float(input("Ingrese la primera calificacion: "))
cal2 = float(input("Ingrese la segunda calificacion: "))
cal3 = float(input("Ingrese la tercera calificacion: "))
#Proceso
promedio = (cal1 + cal2 + cal3) / 3
if promedio >= 6:
    print("Aprobado.")
else:
    print("Reprobado.")
print("_______________________________________________________________")


#Trabajo 21
print("                     Mayor de 3 numeros               ")
#Datos
num1 = float(input("Ingrese el primer numero: "))
num2 = float(input("Ingrese el segundo numero: "))
num3 = float(input("Ingrese el tercer numero: "))
#Proceso
num_mayor = max(num1, num2, num3)
print("El numero mayor es: ", num_mayor)
print("_______________________________________________________________")


#Trabajo 22
print("                     Numero menor que 10               ")
#Datos
numero = float(input("Ingrese un numero: "))
#Proceso
if numero < 10:
    print("El numero es menor que 10.")
else:
    print("El numero no es menor que 10.")
print("_______________________________________________________________")


#Trabajo 23
print("                     Suma de numeros del 1 al n               ")
#Datos
S = int(input("Ingrese suma de numeros:"))     
#Proceso
print(S*(S + 1)/2)
print("_______________________________________________________________")


#Trabajo 24
print("                     Pares del 1 a n               ")
#Datos
n = int(input("Ingrese un numero: "))
#Proceso
print("Los numeros pares del 1 a", n, "son:")
for i in range(2, n + 1, 2):
    print(i)
print("_______________________________________________________________")


#Trabajo 25
print("                     Generador de numeros naturales               ")
#Datos
n = int(input("Ingrese un numero: "))
#Proceso
print("Los numeros naturales del 1 a", n, "son:")
for i in range(1, n + 1):
    print(i)
print("_______________________________________________________________")


#Trabajo 26
print("           Calificaciones - Aprobadas y Reprobadas          ")
#Datos
aprobados = 0
reprobados = 0
for i in range(10):
    calificacion = float(input("Ingrese la calificacion: "))
#Proceso
    if calificacion >= 6:
        aprobados += 1
    else:
        reprobados += 1
print("Cantidad de aprobados:", aprobados)
print("Cantidad de reprobados:", reprobados)
print("_______________________________________________________________")


#Trabajo 27
print("                     Factorial de un numero n               ")
#Datos
n = int(input("Ingrese un numero: "))
#Proceso
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print("El factorial de", n, "es:", factorial)
print("_______________________________________________________________")


#Trabajo 28
print("                     Serie 1 + 1/2 + 1/3 + ... + 1/n                ")
while True:
    N = int(input("Ingrese un numero entero positivo: "))
    if N > 0:
        break
    print("Numero incorrecto. Por favor, ingrese un numero entero positivo.")
suma = 0
for i in range(2, N + 1):
    suma += 1 / i
print(f"El resultado de la serie es: {suma}")
print("_______________________________________________________________")


#Trabajo 29
print("                Cambio variable impares                    ")
variable = 1
print("Valor inicial: ", variable)
variable = 3
print("Valor después de la primera modificación: ", variable)
variable = 5
print("Valor después de la segunda modificación: ", variable)
variable = 7
print("Valor después de la tercera modificación: ", variable)
variable = 9
print("Valor después de la cuarta modificación: ", variable)
print("_______________________________________________________________")


#Trabajo 30
print("                Cambio variable pares                    ")
variable = 2
print("Valor inicial: ", variable)
variable = 4
print("Valor después de la primera modificación: ", variable)
variable = 6
print("Valor después de la segunda modificación: ", variable)
variable = 8
print("Valor después de la tercera modificación: ", variable)
variable = 10
print("Valor después de la cuarta modificación: ", variable)
print("_______________________________________________________________")


#Trabajo 31
print("                Cooredenadas de dos puntos en una recta               ")
#Datos
m = float(input("Ingrese la pendiente (m) de la recta: "))     
b = float(input("Ingrese el término independiente (b) de la recta: "))
print("La recta definida por el usuario es: y = ", m, "x + ", b)
x1 = float(input("Ingrese el valor de x para el primer punto: "))
y1 = m * x1 + b
x2 = float(input("Ingrese el valor de x para el segundo punto: "))
#Proceso
y2 = m * x2 + b
print("Coordenadas del primer punto: (", x1, ", ", y1, ")")
print("Coordenadas del segundo punto: (", x2, ", ", y2, ")")
print("_______________________________________________________________")


#Trabajo 32
print("               Puntos de corte de la recta con los ejes coordenados               ")
m = float(input("Ingrese la pendiente (m) de la recta: "))
b = float(input("Ingrese el término independiente (b) de la recta: "))
print("La recta definida por el usuario es: y = ", m, "x + ", b)
# Punto de corte con el eje y (x=0)
x_corte_y = 0
y_corte_y = b
print("Punto de corte con el eje y: (", x_corte_y, ", ", y_corte_y, ")")
# Punto de corte con el eje x (y=0)
x_corte_x = -b / m if m != 0 else 0
y_corte_x = 0
print("Punto de corte con el eje x: (", x_corte_x, ", ", y_corte_x, ")")
print("_______________________________________________________________")


#Trabajo 33
print("               Calculadora sencilla(Suma/Resta/Multiplicación/División/Potencia/Raíz cuadrada)               ")
#Datos
num1 = float(input("Ingrese el primer numero: "))
num2 = float(input("Ingrese el segundo numero: "))
operacion = input("Ingrese la operación a realizar (suma/resta/multiplicacion/division/potencia/raiz): ").lower()
#Proceso
if operacion == "suma":
    resultado = num1 + num2
elif operacion == "resta":
    resultado = num1 - num2
elif operacion == "multiplicacion":
    resultado = num1 * num2
elif operacion == "division":
    resultado = num1 / num2 if num2 != 0 else "Error: División por cero"
elif operacion == "potencia":
    resultado = num1 ** num2
elif operacion == "raiz":
    resultado = num1 ** 0.5
else:
    resultado = "Operación no válida"

print("El resultado de la operación es:", resultado)