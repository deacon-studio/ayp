# nombre = "Junior Jordan Lima"
# edad = 24
# pais = "Bolivia"
# print("Mi nombre es", nombre)
# print("Tengo", edad, "anhos de edad")
# print("Vivo actualmente en " + pais)
# x=5
# y=5
# z=x+y
# print('5+5 es:\n', z)
# print('10-6 es:\n', 10-6)
# print('2*6 es:\n', 2*6)
# print('15/3 es:\n', 15/3)
# print(nombre + " tiene " + str(edad) + " anhos de edad")

# #Calcular el area de un rectangulo con base 8 y altura 5
# base=8
# altura=5
# area=base*altura
# print("El area de un rectangulo con base " + str(base) + " y altura " + str(altura) + " es " + str(area))

# #Calcular el promedio
# nota1=75
# nota2=98
# nota3=60
# sumadenotas=nota1+nota2+nota3
# promedio=sumadenotas/3
# print("El promedio es:", promedio)

# #Operacion combinada
# operacioncombinada=(54-34)*4/12+9
# print(operacioncombinada)

# #Calcula el tiempo
# hora=3
# minutosenhora=60
# calculodetiempo=minutosenhora*hora
# print("En 3 horas hay " + str(calculodetiempo) + " minutos")

# #Calcular cuadrado y el cubo de un numero
# num=7
# cuadrado=num**2
# cubo=num**3
# print("El cuadrado de 7 es " + str(cuadrado) + " y su respectivo cubo es " + str(cubo))

# #Muestra el resultado de 10>5
# mostrar0=10>5
# print("El resultado es " + str(mostrar0))

# #Muestra el resultado de 7==8
# mostrar1=7==8
# print("El resultado es " + str(mostrar1))

# #Muestra el resultado de (4<6) and (6<10)
# mostrar2=4<6 and 6<10
# print("El resultado es " + str(mostrar2))

# #Muestra el resultado de (5>2) or (8<3)
# mostrar3=(5>2) or (8<3)
# print("El resultado es " + str(mostrar3))

# #Muestra el resultado de not(7>3)
# mostrar4=not(7>3)
# print("El resultado es " + str(mostrar4))

#Negativo o positivo
#numero=int(input("Ingrese un numero para verificar si es negativo o positivo: "))
#if numero>=0:
#    print("El numero " + str(numero) + " es positivo")
#else:
#    print("El numero " + str(numero) + " es negativo")
#input("Presiona Enter para cerrar la consola")

#Par o impar
#numero1=int(input("Ingrese un numero para verificar si es par o impar: "))
#if numero1%2==0:
#    print("El numero " + str(numero1) + " es par")
#else:
#    print("El numero " + str(numero1) + " es impar")
#input("Presiona Enter para cerrar la consola")

#Cual de los dos es mayor
#numero2=int(input("Ingrese el primer numero: "))
#numero3=int(input("Ingrese el segundo numero: "))
#if numero2>numero3:
#    print("El numero " + str(numero2) + " es mayor que " + str(numero3))
#else:
#    print("El numero " + str(numero3) + " es mayor que " + str(numero2))

#Es mayor o menor de edad
#numero4=int(input("Ingrese su edad actual aqui: "))
#if numero4<18:
#    print("Usted es menor de edad")
#else:
#    print("Usted es mayor de edad")
#input("Presiona Enter para cerrar la consola")

#Verificar contrasenha
#password=(input("Ingrese su contrasenha: "))
#if password=="python123":
#    print("Sesion iniciada exitosamente")
#else:
#    print("Contrasenha incorrecta, vuelva a intentarlo")
#input("Presiona Enter para cerrar la consola")

#Clasificar nota de estudiante
#notaestudiante=int(input("Ingrese la nota del estudiante: "))
#if notaestudiante>=90:
#    print("El estudiante ha aprobado con excelencia")
#elif 70 <= notaestudiante <= 89:
#    print("El estudiante ha aprobado el anho")
#else:
#    print("El estudiante ha reprobado el anho")
#input("Presiona Enter para cerrar la consola")

#Escribe un programa que determine si un anho es bisiesto o no
#anho=int(input("Ingrese el anho: "))
#if (anho % 4 == 0 and anho % 100 != 0) or (anho % 400 == 0):
#    print("El año " + str(anho) + " es bisiesto")
#else:
#    print("El año " + str(anho) + " no es bisiesto")
#input("Presiona Enter para cerrar la consola")

#Crea un programa que lea una letra y diga si es vocal o es constante
#letra = input("Ingresa una letra: ").lower()
#if letra=="a" or letra=="e" or letra=="i" or letra=="o" or letra=="u":
#    print("La letra " + letra + " es una vocal")
#else:
#    print("La letra " + letra + " es una consonante")
#input("Presiona Enter para cerrar la consola") 

#Disenhe un programa que pida un usuario y una contrasenha, y verifique que
#ambos coinciden con los valores correctos ("admin", "1234")
#usuario_correcto = "admin"
#contrasenha_correcta = "1234"
#usuario = input("Ingrese su usuario: ")
#contrasenha = input("Ingrese su contraseña: ")
#if usuario == usuario_correcto:
#    if contrasenha == contrasenha_correcta:
#        print("Acceso concedido. ¡Bienvenido!")
#    else:
#        print("Acceso denegado. Contraseña incorrecta.")
#else:
#    if contrasenha == contrasenha_correcta:
#        print("Acceso denegado. Usuario incorrecto.")
#    else:
#        print("Acceso denegado. Usuario y contraseña incorrectos.")
#input("Presiona Enter para cerrar la consola")

#Escribe un programa que calcule el IMC de una persona y
#muestre el diagnostico
#peso = float(input("Ingrese su peso en kg: "))
#altura = float(input("Ingrese su altura en metros: "))
#imc = peso / (altura ** 2)
#if imc < 18.5:
#    print("Diagnóstico: Peso bajo")
#elif imc < 25:
#    print("Diagnóstico: Normal")
#elif imc < 30:
#    print("Diagnóstico: Sobrepeso")
#else:
#    print("Diagnóstico: Obesidad")
#input("Presiona Enter para cerrar la consola")

#Escribe un programa que lea las longitudes de los tres lados de un
#triangulo y determine si es equilatero, isosceles o escaleno
#lado1=float(input("Ingrese la longitud del primer lado en centimetros: "))
#lado2=float(input("Ingrese la longitud del segundo lado en centimetros: "))
#lado3=float(input("Ingrese la longitud del tercer lado en centimetros: "))
#if(lado1==lado2==lado3):
#    print("El triangulo es un equilatero")
#elif(lado1==lado2!=lado3):
#    print("El triangulo es un isosceles")
#else:
#    print("El triangulo es un escaleno")
#input("Presiona Enter para cerrar la consola")

#Escribe un programa que determine si un numero tiene exactamente 3 cifras
#(en valor absoluto)
#numero=int(input("Ingrese un numero para verificar que tiene 3 cifras: "))
#valor_absoluto=abs(numero)
#if 100<=valor_absoluto<=999:
#    print("El valor absoluto " + str(valor_absoluto) + " si es un número de tres cifras")
#else:
#    print("El valor absoluto " + str(valor_absoluto) + " no es un número de tres cifras")
#input("Presiona Enter para cerrar la consola")

#Realiza un programa que convierta una temperatura en Fahrenheit a Celcius
#o viceversa, segun la opcion que elija el usuario
#opcion = input("¿Qué conversión desea?\n1 = Fahrenheit → Celsius\n2 = Celsius → Fahrenheit\nOpcion: ")
#if opcion == "1":
#    temperatura = float(input("Temperatura en Fahrenheit: "))
#    resultado = (temperatura - 32) * 5/9
#    print("Resultado: " + str(temperatura) + " °F = " + str(resultado) + " °C")
#elif opcion == "2":
#    temperatura = float(input("Temperatura en Celsius: "))
#    resultado = (temperatura * 9/5) + 32
#    print("Resultado: " + str(temperatura) + " °C = " + str(resultado) + " °F")
#else:
#    print("Opcion invalida")
#input("Presiona Enter para cerrar la consola")

#Disenhe un programa que calcule el pago total por horas trabajadas,
#considerando que las horas extras (mas de 40) se pagan con un aumento de 50%
# horas_trabajadas = float(input("Ingrese las horas trabajadas: "))
# pago_por_hora = float(input("Ingrese el pago por hora: $"))
# if horas_trabajadas <= 40:
#     pago_total = horas_trabajadas * pago_por_hora
#     horas_extras = 0
#     pago_extras = 0
# else:
#     horas_normales = 40
#     pago_normales = horas_normales * pago_por_hora
#     horas_extras = horas_trabajadas - 40
#     pago_por_hora_extra = pago_por_hora * 1.50
#     pago_extras = horas_extras * pago_por_hora_extra
#     pago_total = pago_normales + pago_extras
# print("\n" + "="*40)
# print(f"Horas trabajadas: {horas_trabajadas}")
# print(f"Pago por hora: ${pago_por_hora:.2f}")
# print(f"Horas extras: {horas_extras}")
# print(f"Pago total: ${pago_total:.2f}")
# if horas_extras > 0:
#     print(f"  - Pago normal (40h): ${pago_normales:.2f}")
#     print(f"  - Pago extras ({horas_extras}h): ${pago_extras:.2f}")
# input("\nPresiona Enter para cerrar la consola")

#Crea una lista de numeros [10, 20, 30, 40, 50] y muestra el primer
#y ultimo elemento
# numeros = [10, 20, 30, 40, 50]
# print(numeros[0], numeros [-1])

# Crea una lista de frutas ["manzana", "banana", "cereza"]. Cambia "banana"
# por "pera" y muestrala
# frutas = ["manzana", "banana", "cereza"]
# frutas[1]="pera"
# print(frutas)

# Crea una lista [5, 10, 15]. Calcula la suma del primer y ultimo
# elemento
# numeros = [5, 10, 15]
# suma = numeros[0] + numeros[-1]
# print(suma)

# # Crea una lista ["Rojo", "Verde", "Azul"] y agrega "Amarillo" al final
# colores = ["Rojo", "Verde", "Azul"]
# colores.append("Amarillo")
# print(colores)

# Crea una lista [2, 4, 6, 8, 10] y verifica si el numero 6 esta en la lista. Muestra
# un mensaje apropiado
# numeros = [2, 4, 6, 8, 10]
# if 6 in numeros:
#     print("Si esta en la lista")
# else:
#     print("No esta en la lista")

# Dada una lista [12, 7, 5, 20], verifica si el primer elemento es mayor
# que el ultimo y muestra un mensaje

# numeros = [12, 7, 5, 20]
# if numeros[0] > numeros[-1]:
#     print("El primer elemento es mayor que el ultimo")
# else:
#     print("El primer elemento no es mayor que el ultimo")

# Crea una lista de edades [15, 18, 20, 16]. Verifica si todas las edades
# son mayores o iguales a 18
# edades = [15, 18, 20, 16]
# if edades[0] >= 18:
#     print("Si es mayor de 18")
# else:
#     print("No es mayor de 18")
# if edades[1] >= 18:
#     print("Si es mayor de 18")
# else:
#     print("No es mayor de 18")
# if edades[2] >= 18:
#     print("Si es mayor de 18")
# else:
#     print("No es mayor de 18")
# if edades[3] >= 18:
#     print("Si es mayor de 18")
# else:
#     print("No es mayor de 18")

# Crea una lista [2, 4, 6, 8]. Calcula la suma del segundo y tercer elemento y
# verifica si es mayor que 10
# numeros = [2, 4, 6, 8]
# suma_de_elementos = numeros[1] + numeros[2]
# if suma_de_elementos > 10:
#     print("La suma del segundo y tercer elemento es mayor a 10")
# else:
#     print("La suma del segundo y tercer elemento no es mayor a 10")

# # Lista de frutas ["manzana", "banana", "pera"]. Verifica si "naranja" esta en la lista
# frutas = ["manzana", "banana", "pera"]
# if "naranja" in frutas:
#     print("Naranja si esta en la lista")
# else:
#     print("Naranja NO esta en la lista")

# Lista de numeros [5, 10, 15, 20]. Multiplica el primer y ultimo elemento y
# verifica si el resultado es mayor que 50
# numeros = [5, 10, 15, 20]
# multiplicacion = numeros[0] * numeros[-1]
# if multiplicacion > 50:
#     print("El resultado de la multiplicacion es mayor a 50")
# else:
#     print("El resultado de la multiplicacion NO es mayor a 50")

# # Lista de numeros [3, 7, 2, 9]. Verifica si el numero es mayor que 8
# numeros = [3, 7, 2, 9]
# for i in range(4):
#     if (numeros[i]>8):
#         print("Si es mayor a 8")
#     else:
#         print("No es mayor a 8")

# # Lista de notas [12, 18, 20, 15]. Verifica si la nota minima es menor que 14
# notas = [12, 18, 20, 15]
# for i in range(4):
#     if (notas[i]<14):
#         print("La nota es menor que 14")
#     else:
#         print("La nota no es menor que 14")

# #Lista de palabras ["sol", "luna", "estrella"]. Verifica si la palabra "sol" esta
# #presente y "mar" no esta
# palabras = ["sol", "luna", "estrella"]
# if "sol" in palabras and "mar" not in palabras:
#     print("Sol está presente y mar no esta")
# else:
#     print("No se cumplen las condiciones")

# #Lista de numeros [2, 4, 6, 8]. Calcula la suma del primer y ultimo elemento
# #y verifica si es par
# listanumeros = [2, 4, 6, 8]
# sumadenumeros = listanumeros[0] + listanumeros[-1]
# if sumadenumeros %2==0:
#     print("La suma es par")
# else:
#     print("La suma no es par")

# #Lista de precios [50, 20, 30, 40]. Verifica si algun precio es mayor que 45
# precios = [50, 20, 30, 40]
# for i in range(4):
#     if(precios[i]>45):
#         print("El precio es mayor que 45")
#     else:
#         print("El precio no es mayor que 45")

# #Lista [5, 10, 15, 20]. Verifica si el segundo numero es menor que 12 y el ultimo
# #numero es mayor que 15
# numeros = [5, 10, 15, 20]
# if numeros[1] < 12 and numeros[-1] > 15:
#     print("El segundo numero es menor que 12 y el último es mayor que 15")
# else:
#     print("No se cumplen ambas condiciones")

# #Lista de edades [12, 18, 25, 16, 30]. Verifica si la primera y la ultima edad son
# #mayores de 15
# listaedades = [12, 18, 25, 16, 20]
# if listaedades[0] > 15 and listaedades[-1] > 15:
#     print("La primera y la ultima edad son mayores de 15")
# else:
#     print("No se cumplen las condiciones")

# #Lista [3, 6, 9, 12]. Verifica si la suma del primer y ultimo elemento es
# #multiple de 3
# lalistadenumeros = [3, 6, 9, 12]
# sumadelalista = lalistadenumeros[0] + lalistadenumeros[-1]
# if sumadelalista % 3 == 0:
#     print("La suma del primer y ultimo elemento es multiple de 3")
# else:
#     print("La suma del primer y ultimo elemento NO es multiple de 3")

# #Lista de palabras ["casa", "auto", "sol", "luna"]. Verifica si alguna palabra tiene mas
# #de 3 letras y "sol" esta incluida
# laspalabras = ["casa", "auto", "sol", "luna"]
# largas = any(len(palabra) > 3 for palabra in laspalabras)
# estasolincluido = "sol" in laspalabras
# if largas and estasolincluido:
#     print("Hay palabras con más de 3 letras y sol está incluida")
# else:
#     print("No se cumplen ambas condiciones")

# #Lista de precios [15, 25, 35, 45, 55]. Verifica si todos los precios son mayores
# #a 10 y al menos uno es mayor que 50
# precios = [15, 25, 35, 45, 55]
# todos_mayores_10 = True
# for precio in precios:
#     if precio <= 10:
#         todos_mayores_10 = False
#         break
# alguno_mayor_50 = False
# for precio in precios:
#     if precio > 50:
#         alguno_mayor_50 = True
#         break
# print(f"Lista de precios: {precios}")
# print(f"¿Todos los precios son mayores a 10? {todos_mayores_10}")
# print(f"¿Al menos un precio es mayor a 50? {alguno_mayor_50}")
# print(f"¿Se cumplen ambas condiciones? {todos_mayores_10 and alguno_mayor_50}")

# #Dada una tupla con nombres de ciudades, muestra la primera, la ultima y la cantidad
# #total de elementos
# ciudades = ("Santa Cruz", "El Alto", "Buenos Aires", "Madrid", "Boston")
# print("La primera ciudad es " + ciudades[0] + " y la ultima " + ciudades[-1])
# print("Hay " + str(len(ciudades)) + " ciudades en la lista")

# #Dada una tupla con 3 coordenadas (x, y, z), desempaquetalas y calcula la suma de todas
# coordenadas = (864.7, -97.78, 877.976)
# sumadecoordenadas = coordenadas[0] + coordenadas[1] + coordenadas[2]
# print("La primera coordenada es " + str(coordenadas[0]) + ", la segunda es " + str(coordenadas[1]) + ", y la tercera es " + str(coordenadas[2]))
# print("La suma de las coordenadas es " + str(sumadecoordenadas))

# #Une dos tuplas de frutas y muestra la cantidad total de elementos unicos
# frutas1 = ("banana", "manzana", "naranja", "uva", "sandia", "papaya")
# frutas2 = ("frutilla", "banana", "guayaba", "sandia", "cereza")
# uniondetuplas = frutas1 + frutas2
# print("Tuplas unidas:", uniondetuplas)
# frutas_unicas = set(uniondetuplas)
# print("Frutas únicas:", frutas_unicas)

# #Dada una tupla con nombres de empleados, verifica si un nombre dado esta dentro

# #Crea una tupla con datos de una persona (nombre, edad, pais) y muestra un mensaje personalizado
# datosdeempleado = ("Junior Jordan Lima", 24, "Bolivia")
# nombre, edad, pais = datosdeempleado
# print("Hola " + nombre + ". Tienes " + str(edad) + " anhos y vives en " + pais)

# #Dadas dos tuplas con tres numeros cada una, muestra cual tiene mayor suma total
# tupla1 = [2, 5, 9]
# tupla2 = [1, 7, 2]
# sumatupla1 = tupla1[0] + tupla1[1] + tupla1[2]
# sumatupla2 = tupla2[0] + tupla2[1] + tupla2[2]
# if sumatupla1 > sumatupla2:
#     print("La primera tupla tiene una mayor suma de numeros")
# else:
#     print("La segunda tupla tiene una mayor suma de numeros")
# inicio = (2025, 4, 13)
# final = (2028, 9, 27)
# anho = int(input("Anho: "))
# mes = int(input("Mes: "))
# dia = int(input("Dia: "))
# fechaaverificar = (anho, mes, dia)
# if inicio <= fechaaverificar <= final:
#     print("La fecha esta dentro del rango predefinido")
# else:
#     print("La fecha no esta dentro del rango predefinido")

#Dada una tupla con productos y precios, muestra el producto mas caro

# Crea dos conjuntos con nombres de estudiantes de dos grupos distintos y muestra los nombres que pertenecen
# a ambos grupos
# estudiantes1 = {"Juan", "David", "Daniel", "Hernando", "Max", "Ana"}
# estudiantes2 = {"Juan", "Kevin", "Daniel", "Adolfo", "Max", "Bernardo"}
# comunes = estudiantes1 & estudiantes2
# print("Los estudiantes comunes son: ", comunes)

# #Dado un conjunto de numeros, verifica si un numero dado pertenece al conjunto
# numeros = {1, 4, 7, 3, 8, 10, 2, 5}
# numero = 20
# if numero in numeros:
#     print("El numero " + str(numero) + " si se encuentra en el conjunto")
# else:
#     print("El numero " + str(numero) + " NO se encuentra en el conjunto")

# Crea un conjunto con letras de una palabra y muestra cuantas letras unicas tiene
# palabra = {"s", "i", "n", "o", "n", "i", "m", "o"}
# letrasunicas = set(palabra)
# print("Las letras unicas son: ", letrasunicas)
# print("Cantidad: ", len(letrasunicas))

# # Convierte una lista con elementos repetidos en un conjunto para eliminar duplicados
# elementos = [1, "Luz", "Tren", 9, "Kill", "Kill", "Llave", 1]
# elementosunicos = set(elementos)
# print("Elementos unicos: ", elementosunicos)

# # Dado dos conjuntos de cursos aprobados por un estudiante y los cursos disponibles, muestra los que aun
# # no aprobo
# cursosaprobados = {"Ingles", "Matematicas", "Educacion fisica", "Ciencias sociales"}
# cursosdisponibles = {"Matematicas", "Biologia", "Natacion", "Geografia", "Ingles"}
# cursospendientes = cursosdisponibles - cursosaprobados
# lista=str(cursospendientes)
# print("Cursos pendientes: ", lista)

# # Crea dos conjuntos con empleados de dos areas distintas y muestra el conjunto total de
# # empleados sin duplicados
# primerconjunto = {"Juana", "Mariana", "Beltran", "Luis", "Miguel", "Nancy", "Fernando"}
# segundoconjunto = {"Lizbet", "Rafaela", "Pedro", "Beltran", "Buck", "Miguel", "Juana"}
# totalempleados = primerconjunto | segundoconjunto
# print("El total de empleados es: ", totalempleados)

# # Dados dos conjuntos de productos en oferta y en stock, muestra los productos que
# # estan en oferta y disponibles
# oferta = {"Zapatos", "Guantes", "Sombreros", "Gorras", "Palas", "Botas"}
# stock = {"Guantes", "Rodilleras", "Palas", "Llaveros", "Celulares", "Zapatos"}
# ofertadosdisponibles = oferta & stock
# print("Los productos en oferta y disponibles son: ", ofertadosdisponibles)

# # Crea un conjunto con numeros del 1 al 10 y otro con numeros pares; muestra los que
# # no son pares
# delunoaldiez = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
# lospares = {2, 4,  6, 8, 10}
# nosonpares = delunoaldiez - lospares
# print("Estos no son pares: ", nosonpares)

# # Crea un conjunto con nombres de usuarios registrados y usa un metodo de conjunto
# # para agregar uno nuevo solo si no existe
# usuarios_registrados = {"Ana", "Carlos", "Maria", "Luis", "Sofia"}
# usuarios_registrados.add("Pedro")
# print("Usuarios actualizados:", usuarios_registrados)

# # Dado un conjunto con elementos, elimina un elemento de forma seguro sin generar
# # error si no existe
# conjelem = {"Bitch", "Nigger", "Libtard", "Retarded", "Idiotic", "Mongoloid"}
# conjelem.discard("Black")
# print(conjelem)

# # Comprueba si un conjunto A es subconjunto de un conjunto B y muestra el resultado
# conja = {5, 6, 7, 8}
# conjb = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
# print("Es conjunto 'a' un subconjunto del conjunto 'b'?:", conja.issubset(conjb))

# # Dado dos conjuntos de permisos de usuario, muestra si son exactamente iguales
# # o diferentes
# permisos_admin = {"lectura", "escritura", "eliminacion", "administracion"}
# permisos_usuario = {"lectura", "escritura"}
# if permisos_admin == permisos_usuario:
#     print("Los conjuntos de permisos son EXACTAMENTE IGUALES")
# else:
#     print("Los conjuntos de permisos son DIFERENTES")

# # Dado un conjunto de clientes activos y otro de clientes morosos, muestra los clientes
# # que estan activos pero no morosos
# clientesactivos = {"Fernanda", "Bodoque", "Lariza", "Mariana", "Rodrigo", "Linz", "Ana"}
# clientesmorosos = {"Luis", "Fernanda", "Bodoque", "Carlos", "Ivan", "Ana"}
# activosperonomorosos = clientesactivos - clientesmorosos
# print(activosperonomorosos)

# # Crea conjuntos con sintomas de dos enfermedades y muestra los sintomas comunes
# # entre ambas
# sintomas1 = {"Tos", "Picazon", "Dolor de cabeza", "Estornudo", "Dolor de garganta"}
# sintomas2 = {"Conjuntivitis", "Tos", "Moreton", "Dolor de garganta", "Enrojecimiento"}
# comambas = sintomas1 & sintomas2
# print(comambas)

# # Dado un conjunto de correos enviados y otro de correos entregados, muestra los
# # correos que no fueron entregados
# correosenviados = {"Cisco", "Microsoft", "Adobe", "Google", "Bernardo", "Clarisa", "Luis"}
# correosentregados = {"Microsoft", "Google", "Bernardo", "Luis"}
# correosnoentregados = correosenviados - correosentregados
# print(correosnoentregados)



# persona = {"Nombre":"Junior Jordan Lima",
#            "Edad":24,
#            "Correo": "tevaleverga@gmail.com"}
# persona["Ciudad"] = "Santa Cruz de la Sierra"
# persona["Profesion"] = "Estudiante"
# persona["Edad"] = 23
# del persona["Nombre"]
# persona["Promedio"] = 85
# print(persona.get("Edad"))
# print(persona)



# curso = {"Materia":"Matematicas", "Profesor":"Adrian", "Horario":"10:00"}
# Profesor = curso.pop("Profesor")
# print(curso)
# print("Profesor eliminado: ", Profesor)



# inventario = {"Manzanas":10, "Naranjas":5, "Bananas": 8}
# for fruta in inventario.keys():
#  print(fruta)
# for cantidad in inventario.values():
#    print(cantidad)
# for par in inventario.items():
#  print(par)



# alumno = {"Nombre":"Rodrigo",
#           "Edad":19,
#           "Notas":{"Matematicas":85,"Fisica":90,"Quimica":78}
# }
# print(alumno["Notas"]["Fisica"])
# for materia, nota in alumno["Notas"].items():
#    print(f"{materia}: {nota}")



empleado = {"Nombre":"Lucia",
            "Puesto":"Analista",
            "Salario":1500}
empleado["Salario"] = 1700
empleado["Departamento"] = "TI"
for actualizado, actualizacion in empleado.items():
   print(f"{actualizado}:{actualizacion}")



inventario1 = {"Lapices":10,
               "Cuadernos":5,
               "Borradores":8
               }
if "Libros" not in inventario1:
   inventario1["Libros"]=15
print(inventario1)



votos = {"Alice":5,
         "Bob":3,
         "Charlie":4}
sumadevotos = sum(votos.values())
print(f"Total de votos: {sumadevotos}")



dic1 = {"a":1,
        "b":2}
dic2 = {"b":3,
        "c":4}
dic1.update(dic2)
print(f"El diccionario combinado es: {dic1}")