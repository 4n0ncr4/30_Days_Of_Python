# Día 2: 30 días de programación en python

nombre = "Javier"
apellido = "Cruz"
nombre_completo = "Javier Alejandro Ramírez Cruz"
pais = "México"
ciudad = "Celaya"
edad = 23
anio = 2026
is_married = False
is_true = True
is_light_on = True
a, b, c = 0, 1.1, 2.22

print(type(nombre))
print(type(apellido))
print(type(nombre_completo))
print(type(pais))
print(type(ciudad))
print(type(edad))
print(type(anio))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(a))
print(type(b))
print(type(c))
print(len(nombre))

num_one = 5
num_two = 4

total = num_two + num_one
diff = num_two - num_one
product = num_two * num_one
division = num_two / num_one
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two

radius = 30
area_of_circle = 3.14 * radius ** 2
circum_of_circle = 2 * 3.14 * radius

radius_input = int(input("Enter radius: "))
area_of_circle = 3.14 * radius_input ** 2
print(area_of_circle)

name = input("Enter your name: ")
last_name = input("Enter your last name: ")
country = input("Enter your country: ")
age = int(input("Enter your age: "))

print("Your name is", name, last_name, "you live in", country, "and you are", age, "years old.")