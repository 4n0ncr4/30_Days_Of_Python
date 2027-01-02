# Día 4

palabras_separadas = ['Thirty', 'Days', 'Of', 'Python']
resultado = ' '.join(palabras_separadas)
print(resultado)

palabras_separadas_dos = ['Coding', 'For', 'All']
resultado = ' '.join(palabras_separadas_dos)
print(resultado)

company = "Coding For All"
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())

primera_palabra = company[0:6]
print(primera_palabra)
print(company.find('Coding'))
print(company.replace('Coding', 'Python'))

python = 'Python for Everyone'
print(python)
print(python.replace('Everyone', 'All'))

print(company.split(' '))
companias = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(companias.split(' '))
print(company.index(''))
print(company[0])
print(company[-1])
print(company[10])

abreviacion = ''.join(map(lambda palabra: palabra[0], python.split()))
abreviacion_dos = ''.join(map(lambda palabra: palabra[0], company.split()))
print(abreviacion)
print(abreviacion_dos)

print('Coding For All'.index('C'))
print('Coding For All'.index('F'))

print('Coding For All People'.rfind('l'))

sentence = 'You cannot end a sentence with because because because is a conjunction'
print(sentence.find('because'))
print(sentence.rindex('because'))
print(sentence.index('because'))

result = ' '.join(sentence.replace('because because because', '').split())
print(result)

print('Coding For All'.startswith('Coding'))
print('Coding For All'.endswith('coding'))
print(' Coding For All '.strip())

print('30DaysOfPython'.isidentifier())
print('thirty_days_of_python'.isidentifier())

lenguajes = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' '.join(lenguajes))

print('I am enjoying this challenge.\nI just wonder what is next.')

print('Name\tAge\tCountry\tCity')
print('Asabeneh\t250\tFinland\tHelsinki')

radio = 10
area = 3.14 * radio ** 2
print(f'El área de un círculo con radio {radio} es {area:g} metros cuadrados.')

a, b = 8, 6
print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')