"""
/*
 * IMPORTANTE: Sólo debes subir el fichero de código como parte del ejercicio.
 *
 * EJERCICIO:
 * Desarrolla un programa capaz de crear un archivo XML y JSON que guarde los
 * siguientes datos (haciendo uso de la sintaxis correcta en cada caso):
 * - Nombre
 * - Edad
 * - Fecha de nacimiento
 * - Listado de lenguajes de programación
 * Muestra el contenido de los archivos.
 * Borra los archivos.
 *
 * DIFICULTAD EXTRA (opcional):
 * Utilizando la lógica de creación de los archivos anteriores, crea un
 * programa capaz de leer y transformar en una misma clase custom de tu 
 * lenguaje los datos almacenados en el XML y el JSON.
 * Borra los archivos.
 */
"""
import xml.etree.ElementTree as xml

name="Carlos"
age=2
birth_date="12-08-2000"
programming_languajes=["Python", "Java Script", "Java"]


data={
    "name":"Carlos",
    "age":2,
    "birth_date":"12-08-2000",
    "programming_languajes":["Python", "Java Script", "Java"]
}

xml_file="CarlosPaz.xml"
#XML
def save_xml():
    root=xml.Element("data")
    for key, value in data.items():

        child=xml.SubElement(root, key)
        child.text=str(value)
    tree=xml.ElementTree(root) 
    tree.write(xml_file)

save_xml()