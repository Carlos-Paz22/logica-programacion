"""
#05
VALOR Y REFERENCIA
/*
 * EJERCICIO:
 * - Muestra ejemplos de asignación de variables "por valor" y "por referencia", según
 *   su tipo de dato.
 * - Muestra ejemplos de funciones con variables que se les pasan "por valor" y 
 *   "por referencia", y cómo se comportan en cada caso en el momento de ser modificadas.
 * (Entender estos conceptos es algo esencial en la gran mayoría de lenguajes)
 *
 * DIFICULTAD EXTRA (opcional):
 * Crea dos programas que reciban dos parámetros (cada uno) definidos como
 * variables anteriormente.
 * - Cada programa recibe, en un caso, dos parámetros por valor, y en otro caso, por referencia.
 *   Estos parámetros los intercambia entre ellos en su interior, los retorna, y su retorno
 *   se asigna a dos variables diferentes a las originales. A continuación, imprime
 *   el valor de las variables originales y las nuevas, comprobando que se ha invertido
 *   su valor en las segundas.
 *   Comprueba también que se ha conservado el valor original en las primeras.
 */
"""
#Tipos de dato por valor

my_int_a=10
my_int_b=my_int_a
#my_int_b=20
#my_int_a=30
print(my_int_a)
print(my_int_b)

#Tipos de dato por referencia

my_list_a=[10,20]
my_list_b=my_list_a
my_list_b.append(30)
print(my_list_a)
print(my_list_b)

#funciones con datos por valor

def my_int_func(my_int:int):
    my_int=20
    print(my_int)
    
my_int_c=10
my_int_func(my_int_c)
print(my_int_c)

#Funciones con datos por referencia

def my_list_func(my_list:list):
    my_list.append(30)
    
    my_list_d= my_list
    my_list_d.append(40)

    
    print(my_list)
    print(my_list_d)
    
my_list_c=[10,20]
my_list_func(my_list_c)
print(my_list_c)

"""
extra
"""
#Por valor


def value(value_a:int, value_b:int):
    temp=value_a
    value_a=value_b
    value_b=temp
    return value_a, value_b

my_int_d=10
my_int_e=20
my_int_f, my_int_g=value(my_int_d, my_int_e)

print(f"{my_int_d}, {my_int_e}")
print(f"{my_int_f}, {my_int_g}")


#Por referencia
def ref(value_a:list, value_b:list)->tuple:
    temp= value_a
    value_a=value_b
    value_b=temp
    
    return value_a, value_b

my_list_e=[10, 20]
my_int_f=[30, 40]
my_int_g, my_int_h=ref(my_list_e, my_int_f)

print(f"{my_list_e}, {my_int_f}")
print(f"{my_int_g}, {my_int_h}")

"""
EJERCICIO 1: INTERCAMBIAR ENTEROS (FORMA SIMPLE)
"""
a = 10
b = 20

a, b = b, a

print(a, b)

"""
EJERCICIO 2: ¿POR QUÉ UNA FUNCIÓN NO CAMBIA ENTEROS?
"""
def cambiar(numero):
    numero = 99

x = 10
cambiar(x)
print(x)

def cambiar_lista(lista):
    lista.append(99)

mi_lista = [1, 2]
cambiar_lista(mi_lista)
print(mi_lista)

"""
EJERCICIO 3: FUNCIÓN QUE SÍ CAMBIA UNA LISTA
"""

def cambiar_lista(lista):
    lista.append(99)

mi_lista = [1, 2]
cambiar_lista(mi_lista)
print(mi_lista)

"""
Ejercicio para reforzar
"""
print("\n")
def prueba(a, b):
    a.append(100)#---->3.) Esto modifica el contenido de la lista, como a y x apuntan a la misma lista, x cambia.
    #Internamente la memoria ahora es
    #x ──▶ [1, 2, 100]
    #a ──▶ [1, 2, 100]
    #y ──▶ [3, 4]
    #b ──▶ [3, 4]
    b = [9, 9]#--->4.) Esta linea es para intentar confundir debido a que no modifica la lista original
    #Solo hace que b apunte a una nueva lista
    #Internamente la memoria esta asi
    #b ──▶ [9, 9]   (lista nueva)
    #y ──▶ [3, 4]   (NO CAMBIA)

x = [1, 2]#-----> 1.)Este es el valor inicial de las variables
y = [3, 4]#----->1.)Este es el valor inicial de las variables

prueba(x, y)#--->2.) Dentro de la funcion sigue siendo la misma lista que x y y
print(x)
print(y)


"""
Nuevo ejercicio para retomar
"""
print("\n")
def reto(lista):
    lista = [0, 0]
    # lista ──▶ [0, 0]   (nueva lista)
    # a ──▶ [1, 2]   (NO cambia)
    #3.)Aquí lista y a ya no apuntan a lo mismo.
    lista.append(5)#--->4.)Aqui se modifica la nueva lista. no la original
    #lista ──▶ [0, 0, 5]
    #a ──▶ [1, 2]


a = [1, 2]#--->1.)Antes de llamar a la funciona a =[1,2]
reto(a)#---->2.)Ahora se llama a la funcion, lista[1,2]
print(a)