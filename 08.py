"""
/*
 * EJERCICIO:
 * Explora el concepto de clase y crea un ejemplo que implemente un inicializador,
 * atributos y una función que los imprima (teniendo en cuenta las posibilidades
 * de tu lenguaje).
 * Una vez implementada, créala, establece sus parámetros, modifícalos e imprímelos
 * utilizando su función.
 *
 * DIFICULTAD EXTRA (opcional):
 * Implementa dos clases que representen las estructuras de Pila y Cola (estudiadas
 * en el ejercicio número 7 de la ruta de estudio)
 * - Deben poder inicializarse y disponer de operaciones para añadir, eliminar,
 *   retornar el número de elementos e imprimir todo su contenido.
 */

"""

class Programmer:
    surname:str =None
    def __init__(self, name: str, age:int, languaje:str):
        self.name=name
        self.age=age
        self.languaje=languaje
        
    def print(self):
        print(f"Nombre: {self.name} |Apellido: {self.surname}| Edad: {self.age} | Lenguaje: {self.languaje}")

my_programmer= Programmer("Carlos", 35, ["Python", "Kotlin", "Swift"])

my_programmer.print()
my_programmer.surname="Paz"
my_programmer.print()
my_programmer.age=37
my_programmer.print()


"""
Extra
"""
#LIFO
class Stack:
    def __init__(self):
        self.stack=[]
        
    def push(self,item):
        self.stack.append(item)
    def pop(self):
        if self.count()==0:
            return None
        return self.stack.pop()
    def count(self):
        return len(self.stack)
    def print(self):
        for item in reversed(self.stack):
            print(item)

my_stack=Stack()
my_stack.push("A")
my_stack.push("B")
my_stack.push("C")
print(my_stack.count())
my_stack.print()
my_stack.pop()
print(my_stack.count())

#FIFO

class Queue:
    def __init__(self):
        self.queue=[]
        
    def enqueue(self,item):
        self.queue.append(item)
    def deequeue(self):
        if self.count()==0:
            return None
        return self.queue.pop(0)
        
    def count(self):
        return len(self.queue)
    def print(self):
        for item in self.queue:
            print(item)
            
my_queue=Queue()
my_queue.enqueue("\nA")
my_queue.enqueue("B")
my_queue.enqueue("C")
print(my_queue.count())
my_queue.print()
my_queue.deequeue()
print(my_queue.count())
        