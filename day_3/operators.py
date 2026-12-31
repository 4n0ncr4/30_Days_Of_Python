# Día 3

edad = 23
altura = 1.74
numero_complejo = 4 - 4j
pi = 3.14

print("Área de un triángulo")
base = int(input("Ingresa la base: "))
altura = int(input("Ingresa la altura: "))
area = 0.5 * (base * altura)
print("El área del triánglo es:", area)

print("Perímetro de un triángulo")
lado_a = int(input("Ingresa el lado a: "))
lado_b = int(input("Ingresa el lado b: "))
lado_c = int(input("Ingresa el lado c: "))
perimetro = lado_a + lado_b + lado_c
print("El perímetro del triángulo es:", perimetro)

print("Área y Perímetro de un rectángulo")
longitud = int(input("Ingresa la longitud: "))
ancho = int(input("Ingresa el ancho: "))
area = longitud * ancho
perimetro = 2 * (longitud * ancho)
print("El área del rectangulo es:", area)
print("El perímetro del rectangulo es:", perimetro)

print("Área y Circunferencia de un círculo")
radio = int(input("Ingresa el valor del radio: "))
area = pi * radio ** 2
print("El área del círculo es:", area)
circunferencia = 2 * pi * radio
print("La circunferencia del círculo es:", circunferencia)

print("Pendiente e intersecciones")
pendiente = 2
interseccion_y = (0, -2)
interseccion_x = (1, 0)
print("Pendiente:", pendiente)
print("Intersección x:", interseccion_x)
print("Intersección y:", interseccion_y)

print("Distancia euclidiana")
x1, y1 = 2, 2
x2, y2 = 6, 10
pendiente = (y2 - y1) / (x2 - x1)
distancia = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print("Pendiente:", pendiente)
print("Distancia euclidiana:", distancia)
print("Comparación de pendientes")
print("Las pendientes son iguales:", pendiente == pendiente)

print("Calcular: y = x ** 2 + 6x + 9")
x = float(input("Ingresa un valor para x: "))
y = x ** 2 + 6 * x + 9
print("Para x:", x,",","y:", y)

print("Longitud de la palabra python:", len("python"))
print("Longitud de la palabra dragon:", len("dragon"))
print(not(len("python") == len("dragon")))

print("on" in ("python" and "dragon"))
print("jerga" in "Espero que este curso no esté lleno de jerga")
print("on" in ("dragón" or "pitón"))

longitud_python = len("python")
longitud_float = float(longitud_python)
longitud_texto = str(longitud_float)
print("Longitud:", longitud_python)
print("Longitud float:", longitud_float)
print("Longitud cadena:", longitud_texto)

numero = 10
print(numero, "es par:", numero % 2 == 0)
print(7 // 3 == int(2.7))
print(type(10) == type(10))
print(int(9.8) == 10)

horas = float(input("Ingresa las horas: "))
tarifa_por_hora = float(input("Ingresa el salario por hora: "))
salario = horas * tarifa_por_hora
print("Tu salario semanal es:", salario)

anios_vividos = int(input("Ingresa el número de años que has vivido (100): "))
segundos_vividos = anios_vividos * 365 * 24 * 60 * 60
print("Has vivido por", segundos_vividos, "segundos")

print(1, 1, 1, 1, 1)
print(2, 1, 2, 4, 8)
print(3, 1, 3, 9, 27)
print(4, 1, 4, 16, 64)
print(5, 1, 5, 25, 125)