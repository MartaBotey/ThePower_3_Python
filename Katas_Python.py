# %%
# 1 .Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.
def frecuencia_letras(texto):
    """Esta función recibe una cadena de texto y devuelve un diccionario con la frecuencia de cada letra. Los espacios no cuentan

    Args:
        texto (strg): Texto que queremos analizar

    Returns:
        dic: Diccionario con cada letra y el número de veces que aparece.
    """
    frecuencias = {}
    for letra in texto:
        #ignoramos espacios
        if letra != ' ':
            if letra in frecuencias:
                frecuencias[letra] += 1
            else:
                frecuencias[letra] = 1
    return frecuencias

#verificación resultado
frase = 'Hola Mundo'
print(frecuencia_letras(frase))
                

# %%
# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map()
lista = [1, 2, 3, 4, 5]
dobles = list(map(lambda x:x*2, lista))
print (f'El resutlado de la lista con los valors duplicados es: {dobles}')

# %%
# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.
def buscar_palabras(lista_palabras, palabra_objetivo):
    """Función que busca una palabra dentro de una lista y devuelve todas las palabras que la contienen.

    Args:
        lista_palabras (list): Lista de palabras donde realizar la búsqueda.
        palabra_objetivo (str): Palabra que queremos buscar.

    Returns:
        list: Lista con las palabras que contienen la palabra objetivo.
    """
    resultado = []
    
    for palabra in lista_palabras:
        if palabra_objetivo in palabra:
            resultado.append(palabra)

    return resultado

#verificación resultado
palabras = ['casa', 'apartamento', 'caseta', 'mansion','casamiento']
print(buscar_palabras(palabras,'casa'))  #el programa tendra en cuenta si son mayúsculas o minúsculas


# %%
# 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map()
def restar (x,y):
    """Función que recibe dos números y devuelve la diferencia entre ellos.

    Args:
        x (int): primer numero 
        y (int): segundo numero_

    Returns:
       int: Resultado de la resta
    """
    return x-y
def diferencia_listas (lista1, lista2):
    """Función que calcula la diferencia entre los elementos de dos listas utilizando map().

    Args:
        lista1 (list): primera lista de numeros
        lista2 (list): segunda lista de numeros

    Returns:
        list: Lista con la diferencia obtenida
    """
    return list(map(restar, lista1, lista2))

#verificación resultado
lista1 = [10,20,30,40]
lista2= [1,2,3,4]
print(diferencia_listas(lista1,lista2))


    #tambien se puede hacer con lambda
def dif_lista (lista1,lista2):
    return list(map(lambda x,y: x-y, lista1, lista2))

#verificación resultado
print(dif_lista(lista1,lista2))

# %%
# 5.  Ecribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado, que por defecto es 5. La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual
# que nota aprobado. Si es así, el estado será "aprobado", de lo contrario, será "suspenso". La función debe devolver una tupla que contenga la media y el estado.
def caluclar_nota(lista_notas, aprobado=5):
    """función calcula la media de una lista de notas y determina si el alumno está aprobado o suspenso.

    Args:
        lista_notas (list): Lista con las notas del alumno.
        aprobado (int, optional):Nota mínima para aprobar. Defaults to 5.

    Returns:
        tuple: Contiene la media y el estado final ('Aprobado' o 'Suspenso').
    """
    media = sum(lista_notas) / len(lista_notas)
    if media >= aprobado:
        salida = 'Aprobado'
    else:
        salida = 'Suspenso'
    return (media, salida)

#verificación resultado
notas = [4, 5, 7, 3]
print(caluclar_nota(notas))

# %%
# 6. Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(numero):
    """
    Esta función calcula el factorial de un número utilizando recursividad.

    Args:
        numero (int): El número a partir del cual calcularemso el factorial

    Returns:
        int: un factorial del numero introducido
    """
    if numero < 0 :
        return 'ERROR: el factorial no está definido por números negativos'
    elif numero in (0, 1): # tupla con valores 0 y 1 que los dos dan factorial  = 1
        return 1
    else:
        return numero* factorial(numero-1)

#verificación resultado
factorial(5)

# %%
# 7.Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map()
def convert_string(lista_tupla):
    return list(map(str, lista_tupla))

#verificación resultado
lista_tupla = [(1,2), (3,4), (5,6)]
print(convert_string(lista_tupla))

# %%
# 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada. Asegúrate de mostrar un mensaje
# indicando si la división fue exitosa o no.
def dividir():
    try:
        dividendo = float(input('Introduce el primer numero, dividendo: '))
        divisor = float(input('Introduce el segundo numero, divisor: '))
        resultado = dividendo / divisor
    except ValueError:
        print('Error: los numeros introducidos no son validos')
        print('No se ha podido realizar la division')
    except ZeroDivisionError:
        print('Error: El divisor no puede ser 0, no podemos dividir por 0 ')
        print('No se ha podido realizar la division')
    else:
        print(f'La division de {dividendo} / {divisor} ha funcionado! El resultado es: {round(resultado,2)}')

#verificación resultado
dividir()        


# %%
# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", 
# "Serpiente Pitón", "Cocodrilo", "Oso"].Usa la función filter()
def filtrar_mascotas_permitidas(mascotas):
    """Filtra una lista de nombres de mascotas excluyendo las especies prohibidas en España, sin distinguir entre mayúsculas y minúsculas.

    Args:
        mascotas (list): Lista con nombre de mascotas

    Returns:
        lista: Nueva lista eliminando las mascotas prohibidas.
    """
    mascotas_prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    prohibidas_minusculas = [mascota.lower() for mascota in mascotas_prohibidas] #añado esta linea para que todo esté en minúsculas
    mascotas_permitidas = list(filter(lambda mascota : mascota.lower() not in prohibidas_minusculas, mascotas))  #añado lower para no tener problemas con mayusculas

    return mascotas_permitidas

#verificación resultado
mascotas_ejemplo = ["Perro", "Mapache", "Gato", "Tigre", "Conejo", "serpiente pitón", "Oso"]
print(filtrar_mascotas_permitidas(mascotas_ejemplo))

# %%
# 10.  Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.
class ListaVaciaError(Exception):  #Excepcion personalizada lanzada cuando una lista està vacia
    pass

def calcular_promedio(numeros):
    """Calcula el promedio de una lista de números. Si la lista está vacía, lanza una excepción personalizada y la maneja.

    Args:
        numeros (lsit): Lista de valores numericos

    Raises:
        ListaVaciaError: Si la lista recibido está vacia

    Returns:
        float/ None: Promedio de la lista o None si la lista está vacia.
    """
    try:
        if len(numeros) == 0:
            raise ListaVaciaError ('Error: no se puede calcular el promedio de una lista vacia')
        return sum(numeros) /  len(numeros)
    except ListaVaciaError as error:
        return (error)

# Verificación resultado
print(calcular_promedio([10, 20, 30, 40]))
print(calcular_promedio([]))

# %%
# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
def pedir_edad():
    try:
        edad = int(input('Introduce tu edad: '))
        if edad < 0 or edad > 120:
            raise ValueError ('La edad debe estar entre 0 y 120')
    except ValueError as error:
        return (f'Error: entrada no validad {error}')
    else:
        return (f'Edad registrada correctamente: {edad} años')

# Verificación resultado
pedir_edad()

# %%
# 12. Genera una función que al recibir una frase devuelva una lista con la longitud de cada palabra. Usa la función map()
def longitud_palabras(frase):
    palabras = frase.split()
    return list(map(len, palabras))

# Verificación resultado
print(longitud_palabras('Estoy aprendiendo a utilizar python'))

# %%
# 13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas .Usa la función map().
def mayus_minus(caracteres):
    letras_unicas = []
    for char in caracteres:
        if char.isalpha():
            letra_min = char.lower()
            if letra_min not in letras_unicas:
                letras_unicas.append(letra_min)
    return list(map(lambda letra: (letra.upper(), letra.lower()), letras_unicas))

# Verificación resultado
print(mayus_minus('Programacion'))

# %%
# 14. Crea una función que retorne las palabras de una lista de palabras que comience con una letra en especifico. Usa la función filter().
def palabras_letra(palabras, letra):
    letra_objetivo = letra.lower()
    return list(filter(lambda palabra: palabra.lower().startswith(letra_objetivo), palabras))

# Verificación resultado
print(palabras_letra(['Perro', 'Gato', 'Pato', 'Tortuga', 'pez'], 'p'))

# %%
# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
def sumar_tres(numeros):
    return list(map(lambda numero : numero +3, numeros))

# Verificación resultado
print(sumar_tres([1, 5, 10, -5]))

# %%
# 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter()
def palabras_largas(texto, n):
    palabras = texto.split()
    return list(filter(lambda palabra : len(palabra) > n, palabras))

# Verificación resultado
print(palabras_largas('Aprender a escribir Phyton paso a paso es divertido', 4))

# %%
# 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos setenta y dos (572). Usa la función reduce()
from functools import reduce         # Primero importamos la función reduce

def digito_a_numero(digitos):
    return reduce(lambda acumulado, digito: acumulado*10 + digito, digitos) #Reduce coge el valor acumulado (primer valor de la lista) 5*10 +7 , el segundo valor serà 57*10+2, y así con todos los valores de la lista

# Verificación resultado
print(digito_a_numero([5, 7, 2]))

# %%
# 18. Escribe un programa en Python que cree una lista de diccionarios que contenga información de estudiantes (nombre, edad, calificación) y use la función filter para extraer a los estudiantes con una calificación mayor o igual a 90. Usa la función filter().
def estudiantes_90(lista_estudiantes):
    return list(filter(lambda est: est['calificacion'] >= 90, lista_estudiantes))

# Verificación resultado
estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 84},
    {"nombre": "Marta", "edad": 19, "calificacion": 90},
    {"nombre": "Carlos", "edad": 21, "calificacion": 78},
]
print(estudiantes_90(estudiantes))

# %%
# 19. Crea una función lambda que filtre los números impares de una lista dada.
def filtrar_impares(numeros):
    return list(filter(lambda n: n % 2 !=0, numeros))

# Verificación resultado
print(filtrar_impares([1, 2, 3, 4, 5, 6, 7, 8, 9]))


# %%
# 20. Para una lista con elementos tipo integer y string obtén una nueva lista sólo con los valores int. Usa la función filter().
def solo_int (elementos):
    return list(filter(lambda elem: type(elem) == int, elementos))

# Verificación resultado
print(solo_int(['Hola', 10, 'Python', 25, '30', -4, 0, 'casa']))

# %%
# 21. Crea una función que calcule el cubo de un número dado mediante una función lambda.
def cubo_numero(numero):
    calcular_cubo = lambda x: x**3
    return calcular_cubo(numero)

# Verificación resultado
print(cubo_numero(4))

# %%
# 22. Dada una lista numérica, obtén el producto total de los valores de dicha lista.Usa la función reduce() .
from functools import reduce

def producto_total(numeros):
    return reduce(lambda acumulado, num : acumulado*num, numeros)

# Verificación resultado
print(producto_total([2, 3, 4, 5]))

# %%
# 23. Concatena una lista de palabras.Usa la función reduce() .
from functools import reduce

def concat_palabras(palabras):
    return reduce(lambda acc, palabra: acc + palabra, palabras)

# Verificación resultado
print(concat_palabras(['Hola', ' ', 'profesores', ' ', 'del', ' ', 'curso.']))

# %%
# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce() .
from functools import reduce

def dif_total(numeros):
    return reduce(lambda acc, num: acc - num, numeros)

# Verificación resultado
print(dif_total([100, 20, 15, 5]))

# %%
# 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.
def count_caracteres(texto):
    return len(texto)

# Verificación resultado
print(count_caracteres('Hola, Alumnos!'))

# %%
# 26. Crea una función lambda que calcule el resto de la división entre dos números dados.
resto_division = lambda dividendo, divisor: dividendo % divisor

# Verificación resultado
print(resto_division(17,5))

# %%
# 27. Crea una función que calcule el promedio de una lista de números.
def calcular_promedio(numeros):
    if not numeros: 
        return 'ERROR: la lista está vacia, no se puede calcular el promedio'
    suma_total =0  # para declarar la variable y empezar a 0
    for numero in numeros: #recorre cada elemento y acumula su valor para calcular suma_total
        suma_total += numero 
    return suma_total / len(numeros)

# Verificación resultado
print(calcular_promedio([10, 20, 30, 40]))
print(calcular_promedio([]))

# %%
# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada. 
def primer_duplicado(elementos):
    """Busca y develve el primer elemento duplicado de una lista

    Args:
        elementos: lista de elementos a revisar
    Returns:
       El primer elemento repetido encontrado, o None si no hay duplicados
    """
    vistos = set() #conjuto vacio para ir guardando llos elementos
    for elemento in elementos:
        if elemento in vistos:
            return elemento
        else:
            vistos.add(elemento)
    return None


print(primer_duplicado([3, 7, 2, 7, 5, 2]))
print(primer_duplicado([1, 2, 3, 4]))

# %%
# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#', excepto los últimos cuatro.
def enmascarar_variable(valor):
    texto = str(valor) #convertir en cadena
    if len(texto) <=4: 
        return texto

    cantidad_ocultos = len(texto) -4 #marcar todos los valors a ocultar
    return '#' * cantidad_ocultos + texto[-4:]

# Verificación resultado
print(enmascarar_variable(123456789))
print(enmascarar_variable('enmascarar'))
print(enmascarar_variable(1234))

# %%
# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.
def anagrama(palabra1, palabra2):
    min1 = palabra1.lower()  #pasamos a minusculas para que eston no interfiera
    min2 = palabra2.lower()

    if min1 == min2: #si son iguales no quremos, las queremos anagramas
        return f'Son la misma palabra, {palabra1}, no son anagramas. '
    elif sorted(min1) == sorted(min2): #ordena alfabeticamente las palabras para verificar si coinciden
        return f'{palabra1} y {palabra2} son anagrama.'
    else:
        return f'{palabra1} y {palabra2} NO son anagramas. '

# Verificación resultado
print(anagrama('roma', 'Amor'))
print(anagrama('Roma', 'Roma'))
print(anagrama('hola', 'adios'))

# %%
# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego solicite un nombre para buscar en esa lista. Si el nombre está en la lista, se imprime un mensaje indicando que fue encontrado, de lo contrario, se lanza una excepción.
def buscar_nombre():
    indicar_nombre = input('Escribe una lista de nombres separados por comas: ')
    nombres = [nombre. strip() for nombre in indicar_nombre.split(',') if nombre.strip()]
    nombre_minusculas = [nombre.lower() for nombre in nombres] #para que no dependa de mayusculas/minusculas, si son iguales los detecte

    nombre_buscar = input('Escribe el nombre que deseas buscar (primera letra en mayusculas): ').strip()

    try: # para definir el error que sale y capturar la excepción
        if nombre_buscar.lower() not in nombre_minusculas:
            raise ValueError(f'El nombre {nombre_buscar} no está en la lista') 
        else:
            print (f"El nombre '{nombre_buscar}' se encuentra en la lista")
    except ValueError as error:
        print(f'Excepcion capturada dentro de la funcion: {error}')
            

# Verificación resultado
buscar_nombre()

# %%
# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre completo en la lista y devuelve el puesto del empleado si está en la lista, de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
def puesto_empleado(nombre_completo, empleados):

    nombre_limpio = nombre_completo.strip().lower() # limpia espacios y lo pasa todo a minusculas pera que no de error 

    for empleado in empleados:
        if empleado['nombre'].strip().lower() == nombre_limpio:
            return f"{empleado['nombre']}  -> {empleado['puesto']}"
    return f'{nombre_completo} no trabaja aquí'

# Verificación resultado
lista_empleados = [
    {'nombre': 'Ana Gracia', 'puesto': 'Desarolladora'},
    {'nombre': 'Luis Alfonso', 'puesto': 'Analista'},
    {'nombre': 'Maria Gimenez', 'puesto': 'Diseñadora'},
]
print(puesto_empleado('Ana Gracia', lista_empleados))
print(puesto_empleado('Julia Ruiz', lista_empleados))

# %%
# 33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.
sumar_listas = lambda lista1, lista2: [x + y for x, y in zip(lista1, lista2)]  #zip empareja los elementos en la misma posicon de ambas listas, y si una es mas larga se detine en la corta sin lanzar error.

# Verificación resultado
lista_a = [1, 2, 3, 4, 'aa']
lista_b = [10, 20, 30, 40, 'cc', 50]

print(sumar_listas(lista_a, lista_b))  #solo podemos sumar numero con numeros y texto con texto, si los mezlamos debemos modificar la función para que lo trate como texto y los una, pero aqui queremos que sume.

# %%
# 34. Crea la clase Arbol , define un árbol genérico con un tronco y ramas como atributos. Los métodos disponibles son:
# crecer_tronco , nueva_rama , crecer_ramas , quitar_rama e info_arbol . El objetivo es implementar estos métodos para manipular la estructura del árbol.
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
# 6. Implementar el método
# info_arbol para devolver información sobre la longitud del tronco, el número de ramas y las longitudes de las mismas.
# Caso de uso:
# 1. Crear un árbol.
# 2. Hacer crecer el tronco del árbol una unidad.
# 3. Añadir una nueva rama al árbol.
# 4. Hacer crecer todas las ramas del árbol una unidad.
# 5. Añadir dos nuevas ramas al árbol.
# 6 . Retirar la rama situada en la posición 2.
# 7. Obtener información sobre el árbol.

class Arbol:
 
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self): 
        self.tronco +=1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama +1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            raise IndexError('La posicion de la rama esta fuera de rango')

    def info_arbol(self):
        return {
            'longitud_tronco' : self.tronco,
            'numero_ramas' : len(self.ramas),
            'longitud_ramas': self.ramas
        }

# Caso de uso:
arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
arbol.crecer_ramas()
arbol.ramas.extend([1,1])  #para carear las 2 ramas a la vez, en caso de crearlas por separado escribir 2 veces:  arbol.nueva_rama()
arbol.quitar_rama(2)
resultado = arbol.info_arbol()
print(resultado)

# %%
# 36. Crea la clase UsuarioBanco ,representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente. Proporciona métodos para realizar operaciones como retirar dinero, transferir dinero desde otro usuario y agregar dinero al saldo.
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente mediante True y False .
# 2. Implementar el método retirar_dinero para retirar dinero del saldo del usuario. Lanzará un error en caso de no poder hacerse.
# 3. Implementar el método transferir_dinero para realizar una transferencia desde otro usuario al usuario actual. Lanzará un error en caso de no poder hacerse.
# 4. Implementar el método agregar_dinero para agregar dinero al saldo del usuario.
# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
# 2. Agregar 20 unidades de saldo de "Bob".
# 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
# 4. Retirar 50 unidades de saldo a "Alicia".
class UsuarioBanco:

    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
           print(f'ERROR: {self.nombre} no tiene cuenta corriente')
           return False
        elif cantidad <=0:
           print ('ERROR: La cantidad a retirar debe ser mayor a 0')
           return False
        elif cantidad > self.saldo:
           print(f'ERROR: Saldo insuficiente en la cuenta de {self.nombre}')
           return False
        else:
            self.saldo -= cantidad
            return True

    def transferir_dinero(self, otro_usuario, cantidad):
        if not self.cuenta_corriente:
            print (f'ERROR: {self.nombre} no tiene cuenta corriente')
            return False
        elif not otro_usuario.cuenta_corriente:
            print (f'ERROR: {otro_usuario.nombre} no tiene cuenta corriente')
            return False
        elif cantidad <=0:
            print ('ERROR: La cantidad a transferir debe ser mayor a 0')
            return False
        elif cantidad > otro_usuario.saldo:
           print (f'ERROR: Saldo insuficiente en la cuenta de {otro_usuario.nombre}, no se realiza la transferencia')
           return False
        else:
            otro_usuario.saldo -= cantidad
            self.saldo += cantidad
            return True

    def agregar_dinero (self, cantidad):
        if not self.cuenta_corriente:
            print (f'ERROR: {self.nombre} no tiene cuenta corriente')
            return False
        elif cantidad <=0:
            print ('ERROR: La cantidad a agregar debe ser mayor a 0')
            return False
        else:
            self.saldo += cantidad
            return True

# Caso de uso:
Alicia = UsuarioBanco('Alicia', 100, True)
Bob = UsuarioBanco('Bob', 50, True)
Luis =  UsuarioBanco('Luis', 20, False)

Bob.agregar_dinero(20)
Alicia.transferir_dinero(Bob, 80)
Alicia.retirar_dinero(50)

print(f'{Alicia.nombre} : {Alicia.saldo}')
print(f'{Bob.nombre} : {Bob.saldo}')  # Transferencia de 80€ rechazada por falta de saldo. Bob conserva los 70  (50+20)

# %%
# 37. Crea una función llamada procesar_texto que procesa un texto según la opción especificada: contar_palabras , reemplazar_palabras , eliminar_palabra . Estas opciones son otras funciones que tenemos que definir primero y llamar dentrode la función procesar_texto .
# Código a seguir:
# 1. Crear una función contar_palabras para contar el número de veces que aparece cada palabra en el texto. Tiene que devolver un diccionario.
# 2. Crear una función reemplazar_palabras para remplazar una palabra_original del texto por una palabra_nueva . Tiene que devolver el texto con el remplazo de palabras.
# 3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene que devolver el texto con la palabra eliminada.
# 4. Crear la función procesar_texto que tome un texto, una opción(entre "contar", "reemplazar", "eliminar") y un número de argumentos variable según la opción indicada.
# Caso de uso:
# Comprueba el funcionamiento completo de la función procesar_texto

def contar_palabras(texto):
    palabras = texto.split()
    conteo= {}
    for palabra in palabras:
        if palabra in conteo:
             conteo[palabra] += 1
        else:
             conteo[palabra] = 1
    return conteo
    
def reemplazar_palabras(texto, palabra_original, palabra_nueva):
     return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra( texto, palabra):
     palabras = texto.split() # corta el texto en los espacios y lo convierte en una lista de palabras
     filtradas = [p for p in palabras if p != palabra]  #list comprehesion (recores las palabras y solo las guarda si son distintas a la palabra) 
     return ' '.join(filtradas)
    
#codigo sin list comprehesion seria:
# def eliminar_palabra( texto, palabra):
    # palabra = texto.split() 
    # filtradas = []
    # for p in palabras:
        # if p != palabra:
        #filtradas.append(p)
    # return ' '.join(filtradas)

def procesar_texto(texto, opcion, *args):
     if opcion == 'contar':
          return contar_palabras(texto)
     elif opcion ==  'reemplazar':
          if len(args) != 2:
               raise ValueError('La opcion reemplazar requiere dos argumentos: palabra_original y palabra_nueva')
          return reemplazar_palabras(texto, args[0], args [1])
     elif opcion == 'eliminar':
          if len(args) != 1:
               raise ValueError('La opcion elimniar requiere de 1 argumento: palabra')
          return eliminar_palabra(texto, args[0])
     else:
          raise ValueError ("Opcion no valida. Debes usar 'contar', 'reemplazar' o 'eliminar'.")

# Caso de uso:
print(procesar_texto("El perro corre rapido", "contar"))
print(procesar_texto("El perro corre rapido", "reemplazar", "rapido", "lento"))
print(procesar_texto("El perro corre rapido", "eliminar", "rapido"))


# %%
# 38. Genera un programa que nos diga si es de noche, de día o tarde según la hora proporcionada por el usuario.
def momento_dia():
    try: # gestion por valores no validos
        hora = int(input('Introduce una hora del dia: '))
    except ValueError:
        print('ERROR: la hora elegida no es valida, debe ir de 0 a 24.')
        return None
    if hora <0 or hora >24:
        resultado = 'ERROR: esto no es una hora valida, debe ir entre 0 y 24'
    elif 6 <= hora < 12:
        resultado = 'Es de dia'
    elif 12 <= hora < 20:
        resultado = 'Es la tarde'
    else:
        resultado = 'Es de noche'
    return resultado

# Verificación resultado
print(momento_dia())

# %%
# 39. Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica. Las reglas de calificación son:
# 0 - 69 : insuficiente
# 70 - 79 :  bien
# 80 - 89 : muy bien
# 90 - 100 : excelent'

def calificacion():
    try: # gestion por valores no validos
        nota = int(input('Introduce la calificacion numerica (0-100): '))
    except ValueError:
        print('ERROR: la nota elegida no es valida, debe ir de 0 a 100.')
        return None
    if nota <0 or nota >100:
        resultado = 'ERROR: esto no es una nota valida, debe ir entre 0 y 100'
    elif 0 <= nota < 70:
        resultado = 'Insuficiente'
    elif 70 <= nota < 80:
        resultado = 'Bien'
    elif 80 <= nota <90:
        resultado = 'Muy bien'
    else:
        resultado = 'Excelente'
    return resultado

# Verificación resultado
print(calificacion())

# %%
# 39. arriba esta resuelto igual que el ejercicio 38, a continuación lo hago con tuplas para practicar otras opciones:
def calificacion_tabla():
    try: # gestion por valores no validos
        nota = int(input('Introduce la calificacion numerica (0-100): '))
    except ValueError:
        print('ERROR: la nota elegida no es valida, debe ir de 0 a 100.')
        return None
    if nota <0 or nota >100: #gestion valores no validos
        return 'ERROR: esto no es una nota valida, debe ir entre 0 y 100'
    tramos = [
       (70, 'insuficiente'),
       (80, 'bien'),
       (90, 'muy bien'),
       (101, 'excelente'),
     ]
    for limit, calif in tramos:
        if nota < limit:
            return calif

        # Verificación resultado
print(calificacion_tabla())

# %%
# 40. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo" , "circulo" o "triangulo" ) y datos (una tupla con los datos necesarios para calcular el área de la figura).
import math   # Importamos la librería para operaciones matemáticas para poder importar pi en lugar de escribir su valor (3.1416)

def calcular_area(figura, datos):
    if not isinstance(figura,str) or not isinstance(datos, tuple):
        return 'ERROR: figura debe ser una cadena de texto y/o datos, una tupla.'
            
    tipo = figura.strip().lower() #para eliminar espacios vacios y que todo sea minusculas

    if tipo == 'rectangulo':
        if len(datos) != 2:
            return 'ERROR: el rectangulo requiere 2 valores: (base, altura).'
        (base, altura) = datos
        if base <= 0 or altura <= 0:
            return 'ERROR: base y altura deben ser mayores que 0.'
        return f"El area del rectangulo es: {round(base * altura, 3) }"
     
    elif tipo == 'circulo':
        if len(datos) != 1:
            return 'ERROR: el circulo requiere 1 valor: (radio, ).'
        (radio, ) = datos # coma obligatoria para desempaquetar una tupla de un solo elemento
        if radio <= 0:
            return 'ERROR: El radio debe ser superior a 0.'
        return f"El area del circulo es: {round(math.pi*(radio**2), 3)}" #round para redondear el resultado a 3 decimales
    
    elif tipo =='triangulo':
        if len(datos) != 2:
            return 'ERROR: el triangulo requiere 2 valores: (base, altura).'
        (base, altura) = datos
        if base <= 0 or altura <= 0:
            return 'ERROR: base y altura deben ser mayores que 0.'
        return f"El area del triangulo es: {round((base * altura)/2, 3) }"
    
    else:  #no haria falta, funciona igual sin else
        return "Figura no reconocida, debe ser un 'rectangulo', 'circulo' o 'triangulo'."
       
# Verificación resultado 
print(calcular_area('rectangulo', (5, 3)))
print(calcular_area('circulo', (4, )))
print(calcular_area('triangulo', (6,3)))
print(calcular_area('cuadrado', (2,2) ))

# %%
# 41. En este ejercicio, se te pedirá que escribas un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe hacer lo siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el valor del cupón sea válido (es decir, mayor a cero). Por ejemplo, descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento aplicado o sin él.
# 6. Recuerda utilizar estructuras de control de flujo como if, elif y else para llevar a cabo estas acciones en tu programa de Python.

def calcular_precio_compra():
    try:
        precio = float(input('Introduce el precio original del articulo en €: '))
    except ValueError:
        print('ERROR: debes introducir un precio valido')
        return None
    if precio <= 0:
        print('ERROR: el precio original debe ser mayor que 0.')
        return None
    
    respuesta = input('Tienes un cupon de descuento? Si / No').strip().lower()
    if respuesta in ('si', 'sí', 's'):
        cupon_descuento = True
    elif respuesta in ('no', 'n'):
        cupon_descuento = False
    else:
        print("ERROR: responde 'si' o 'no'. ")
        return None

    if cupon_descuento == True:
        try: 
            cupon = float(input('Introduce el valor del cupon en €: .'))
        except ValueError:
            print('ERROR: debes introducir un precio valido')
            return None

        if cupon > 0:
            precio_final = max(0.0, precio - cupon) # 0.0 para indicar el preico minimo que se puede tener
            print(f"Cupon aplicado de (-{cupon:.2f} €). El precio final es: {precio_final:.2f} €")
        else:
            precio_final = precio
            print(f'Cupon no valido. El preico final es: {precio_final:.2f} €')
        
    else:
        precio_final = precio
        print(f"SIN cupon aplicado. El precio final es: {precio_final:.2f} €")
    
    return round(precio_final, 2)

# Verificación resultado 
calcular_precio_compra()


