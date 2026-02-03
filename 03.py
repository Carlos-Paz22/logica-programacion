"""
/*
 * EJERCICIO:
 * - Muestra ejemplos de creación de todas las estructuras soportadas por defecto
 *   en tu lenguaje.
 * - Utiliza operaciones de inserción, borrado, actualización y ordenación.
 *
 * DIFICULTAD EXTRA (opcional):
 * Crea una agenda de contactos por terminal.
 * - Debes implementar funcionalidades de búsqueda, inserción, actualización
 *   y eliminación de contactos.
 * - Cada contacto debe tener un nombre y un número de teléfono.
 * - El programa solicita en primer lugar cuál es la operación que se quiere realizar,
 *   y a continuación los datos necesarios para llevarla a cabo.
 * - El programa no puede dejar introducir números de teléfono no numéricos y con más
 *   de 11 dígitos (o el número de dígitos que quieras).
 * - También se debe proponer una operación de finalización del programa.
 */
"""

#Listas

my_list=["Carlos", "Sebastian", "Lina"]
print(my_list)

my_list.append("Maria")#Insercion
print(my_list)

my_list.remove("Carlos")#Eliminacion
print(my_list)

print(my_list[1])#Acceso
my_list[1]="Emily" #Actualizacion
print(my_list)

my_list.sort()#Ordenacion
print(my_list)


#Tuplas

my_tuple=("Carlos", "Paz", "@cpgames", "25")
print(type(my_tuple))
print(my_tuple[1])#Acceso
print(my_tuple[2])#Acceso
my_tuple=tuple(sorted(my_tuple))#para que sea una tupla se debe poner entre parentesis #Esto es la ordenacion e tuplas modificando para que funcione
print(my_tuple)
print(type(my_tuple))

#Sets almacena estructuras desordenadas, no se repiten datos
my_set:set={"Carlos", "Paz", "@cpgames", "25"}
print(my_set)
my_set.add("Carlos@gmail.com")#Insercion
my_set.add("Carlos@gmail.com")#Insercion no se muestra porque el dato ya esta en el set, con esto se evita duplicados
print(my_set)
my_set.remove("Paz")#Eliminar
print(my_set)
print(type(my_set))#El set no es puede ordenar

#Diccionario

my_dict:dict={
    "name":"Carlos",
    "surname":"Paz",
    "alias": "@cpgames", 
    "age":"25"
    }
my_dict["email"]="carlospaz@gmail.com"#Insercion
print(my_dict)
del my_dict["surname"]#Eliminacion
print(my_dict["name"])#Acceso
my_dict["age"]="33"#Actualizacion
print(my_dict)
my_dict=dict(sorted(my_dict.items()))#Ordenacion
#En un principio es una lista, luego el sorted se lo coloca en un dict y pasa a ser diccionario nuevamente
print(my_dict)
print(type(my_dict))


"""
Extra
"""
def my_agenda():
    def insert_contact():
        phone=option=input("Introduce el telefono del contacto: ")
        if phone.isdigit() and len(phone)>0 and len(phone)<15:
            agenda[name]=phone
        else: 
            print("Debes introducir un numero de telefono con menos de 15 digitos")
    agenda={ 
        
    }
    while True:
        print("")
        print("1. Buscar contacto")
        print("2. Insertar contacto")
        print("3. Actualizar contacto")
        print("4. Eliminar contacto")
        print("5. Salir")
        option=input("\nSelecciona una opcion: ")
        match option:
            case "1":
                name=option=input("Introduce el nombre del contacto a buscar: ")
                if name in agenda:
                    print(f"El numero de telefono de {name} es {agenda[name]}")
                else:
                    print(f"El contacto {name} no existe")
            case "2":
                name=option=input("Introduce el nombre del contacto: ")
                insert_contact()
            case "3":
                name=option=input("Introduce el nombre del contacto a actualizar: ")
                if name in agenda:
                    insert_contact()
                else:
                    print(f"El contacto {name} no existe")                
            case "4":
                name=option=input("Introduce el nombre del contacto a eliminar: ")
                
                if name in agenda:
                    del agenda[name]
                else:
                    print(f"El contacto {name} no existe")
                
            case "5":
                print("Saliendo de la agenda.")
                break
            case _:
                print("Opcion no valida. Elige una opcion del 1 al 5")

my_agenda()