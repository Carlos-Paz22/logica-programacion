"""
/*
 * EJERCICIO:
 * - Crea ejemplos de funciones básicas que representen las diferentes
 *   posibilidades del lenguaje:
 *   Sin parámetros ni retorno, con uno o varios parámetros, con retorno...
 * - Comprueba si puedes crear funciones dentro de funciones.
 * - Utiliza algún ejemplo de funciones ya creadas en el lenguaje.
 * - Pon a prueba el concepto de variable LOCAL y GLOBAL.
 * - Debes hacer print por consola del resultado de todos los ejemplos.
 *   (y tener en cuenta que cada lenguaje puede poseer más o menos posibilidades)
 *
 * DIFICULTAD EXTRA (opcional):
 * Crea una función que reciba dos parámetros de tipo cadena de texto y retorne un número.
 * - La función imprime todos los números del 1 al 100. Teniendo en cuenta que:
 *   - Si el número es múltiplo de 3, muestra la cadena de texto del primer parámetro.
 *   - Si el número es múltiplo de 5, muestra la cadena de texto del segundo parámetro.
 *   - Si el número es múltiplo de 3 y de 5, muestra las dos cadenas de texto concatenadas.
 *   - La función retorna el número de veces que se ha impreso el número en lugar de los textos.
 *
 * Presta especial atención a la sintaxis que debes utilizar en cada uno de los casos.
 * Cada lenguaje sigue una convenciones que debes de respetar para que el código se entienda.
 */

"""

#Funciones definidas por el usuario

#Simple

def greet():
    print("Hola Python")

greet()

#Funciones con Retorno

def return_greet():
    return "Hola Python"

greet=return_greet()
print(greet)

#Con Argumento

def arg_greet(name):
    print(f"Hola, {name}")

arg_greet("Carlos")

#Con Argumentos

def args_greet(greet,name):
    print(f"{greet}, {name}")

args_greet("Hi","Carlos")
args_greet(name="Carlos",greet= "Hi")#Si quiero indicarle el orden de la impresion de lo contrario lo hace en el oreden asignado en la funcion


#Con Argumento predeterminado

def default_arg_greet(name="Python"):
    print(f"Hola, {name}")

default_arg_greet("Carlos")
default_arg_greet()

#Con argumento y return

def return_args_greet(greet, name):
    return f"{greet}, {name}"

print(return_args_greet("Hi", "Carlos"))

#Con retorno de varios valores
def multiple_return_greet():
    return "Hola", "Python"

greet, name=multiple_return_greet()
print(greet)
print(name)

#Con un numero variable de argumentos

def variable_arg_greet(*names):
    for name in names:
        print(f"Hola, {name}")

variable_arg_greet("Python", "Carlos", "Programacion")

#Con un numero variable de argumentos con palabra clave
def variable_key_arg_greet(**names):
    for key,value in names.items():
        print(f"Hola, {value} ({key})")

variable_key_arg_greet(
    languaje="Python", 
    name="Carlos", 
    greet="Programacion",
    age= 36
    )
"""
Funciones dentro de funciones
"""
def outer_function():
    def inner_function():
        print("Funcion interna: Hola, Python")
    inner_function()

outer_function()

"""
Funciones del lenguaje (built-in)
"""

print(len("Hola"))
print(type("Hola"))
print("Carlos".upper())

"""
Variables locales y globales
"""
global_variable="Python"
#print(global_variable)

def hello_python():
    local_var="Hola"
    print(f"{local_var}, {global_variable}")

hello_python()
#print(local_var) No se puede acceder dentro de la funcion

"""
Extra
"""

def print_numbers(text_1, text_2)->int:
    count=0
    for number in range (1, 101):
        if  number %3==0 and number %5==0:
            print(text_1 + text_2)
        elif number %3==0:
            print(text_1)
        elif number %5==0:
            print(text_2)
       
        else:
            print(number)
            count+=1
    return count

print(print_numbers("Texto 1","Texto 2"))