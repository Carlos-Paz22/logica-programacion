"""
/*
 * EJERCICIO:
 * Implementa los mecanismos de introducción y recuperación de elementos propios de las
 * pilas (stacks - LIFO) y las colas (queue - FIFO) utilizando una estructura de array
 * o lista (dependiendo de las posibilidades de tu lenguaje).
 *
 * DIFICULTAD EXTRA (opcional):
 * - Utilizando la implementación de pila y cadenas de texto, simula el mecanismo adelante/atrás
 *   de un navegador web. Crea un programa en el que puedas navegar a una página o indicarle
 *   que te quieres desplazar adelante o atrás, mostrando en cada caso el nombre de la web.
 *   Las palabras "adelante", "atrás" desencadenan esta acción, el resto se interpreta como
 *   el nombre de una nueva web.
 * - Utilizando la implementación de cola y cadenas de texto, simula el mecanismo de una
 *   impresora compartida que recibe documentos y los imprime cuando así se le indica.
 *   La palabra "imprimir" imprime un elemento de la cola, el resto de palabras se
 *   interpretan como nombres de documentos.
 */
"""
#Ejercicio

#Pila/stack (LIFO)Last in first out

stack=[]
stack.append("1")#push
stack.append("2")#push
stack.append("3")#push
print(stack)

#pop
stacks_item=stack[len(stack)-1]
del stack[len(stack)-1]
print(stacks_item)

print(stack.pop())


print (stack)


#Cola/Queve (FIFO) first int first out
queue=[]
#enqueue
queue.append(1)
queue.append(2)
queue.append(3)

print(queue)

#dequeue
queue_item=queue[0]
del queue[0]
print(queue_item)

print(queue.pop(0))
print(queue)

"""
Extra
"""
#web

def web_navigation():
    stack=[]
    while True:
        action=input("Añade una url o interactua con palabras adelante/atras/salir: ")

        if action =="salir":
            print("saliendo del navegadir web")
            break
        elif action=="adelante":
            pass
        elif action=="atras":
            if len(stack)>0:
                stack.pop()
            
        else:
            stack.append(action)
            
        if len(stack)>0:
            print(f"Has navegado a la web: {stack[len(stack)-1]}")
        else:
            print("Estas en la pagina de inicio")
#web_navigation()


def shared_printed():
    queue=[]
    while True:
        action=input("Añade un documento o selecciona imprimir/salir: ")
        
        if action =="salir":
            break
        elif action=="imprimir":
            if len(queue)>0:
                print(f"Imprimiendo: {queue.pop(0)}")
        else:
            queue.append(action)
        
        print(f"Cola de impresion: {queue}")

shared_printed()