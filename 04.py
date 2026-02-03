"""
/*
 * EJERCICIO:
 * Muestra ejemplos de todas las operaciones que puedes realizar con cadenas de caracteres
 * en tu lenguaje. Algunas de esas operaciones podrían ser (busca todas las que puedas):
 * - Acceso a caracteres específicos, subcadenas, longitud, concatenación, repetición,
 *   recorrido, conversión a mayúsculas y minúsculas, reemplazo, división, unión,
 *   interpolación, verificación...
 *
 * DIFICULTAD EXTRA (opcional):
 * Crea un programa que analice dos palabras diferentes y realice comprobaciones
 * para descubrir si son:
 * - Palíndromos
 * - Anagramas
 * - Isogramas
 *
"""
#Operaciones
s1="Hola"
s2="Python"
#Concatenacion

print (s1+", "+s2+ "1!")

#Repeticion
print(s1*3)

#Indexacion
print(s1[0] + s1[1]+ s1[2] + s1[3])

#longitud
print(len(s2))


#Slicing (porcion)

print(s2[2:6])
print(s2[2:])
print(s2[0:2])
print(s2[:2])

#Busqueda
print("a" in s1)
print("i" in s1)

#Remplazo

print(s1.replace("o", "a"))

#Division
print(s2.split("t"))

#Mayusculas y minusculas y primera letra en mayusculas
print(s1.upper())
print(s1.lower())
print("carlos paz".title())
print("carlos paz".capitalize())

#Eliminacion de espacios al principio y al final

print("  carlos paz". strip())

s3="Carlos Paz @carlos"
#Busqueda al principio y al final
print(s1.startswith("Ho"))
print(s1.startswith("Py"))
print(s1.endswith("la"))
print(s1.endswith("thon"))

#Busqueda de posicion
print("Carlos Paz @carlos".find("carlos"))
print("Carlos Paz @carlos".find("Carlos"))
print("Carlos Paz @carlos".lower().find("c"))

#Busqueda de ocurrencias
print("Carlos Paz @carlos".lower().count("c"))

#Formateo
print("saludo: {} , lenguaje: {}  ".format(s1,s2))

#Interpolacion
print(f"Saludo: {s1}, lenguaje: {s2}")

#Transformacion en lista de caracteres

print(list(s3))
#Transformacion de lista en cadena

l1=[s1, ", ", s2, "!"]
print("".join(l1))

#Transformacion numericas
s4="123456"
s4=int(s4)
print(s4)

s5="123456.4343"
s5=float(s5)
print(s5)

#Comprobaciones varias
s4="123456"
print(s1.isalnum())
print(s1.isalpha())
print(s4.isalpha())
print(s4.isnumeric())

"""
extra
"""
def check(word1: str, word2: str):

    # Palíndromos
    print(f"¿{word1} es un palíndromo?: {word1 == word1[::-1]}")
    print(f"¿{word2} es un palíndromo?: {word2 == word2[::-1]}")

    # Anagramas
    print(f"¿{word1} es anagrama de {word2}?: {sorted(word1) == sorted(word2)}")

    # Isogramas

    def isogram(word: str) -> bool:

        word_dict = dict()
        for character in word:
            word_dict[character] = word_dict.get(character, 0) + 1

        isogram = True
        
        values = list(word_dict.values())
        isogram_len = values[0]
        for word_count in values:
            if word_count != isogram_len:
                isogram = False
                break

        return isogram

    print(f"¿{word1} es un isograma?: {isogram(word1)}")
    print(f"¿{word2} es un isograma?: {isogram(word2)}")


check("radar", "pythonpythonpythonpython")
#check("amor", "roma")