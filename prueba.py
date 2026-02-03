def my_agenda():

    agenda = {}

    def insert_contact(name):
        try:
            phone = input("Introduce el telefono del contacto: ").strip()

            if not phone.isdigit():
                raise ValueError("El telefono solo debe contener numeros")

            if not 1 <= len(phone) <= 15:
                raise ValueError("El telefono debe tener entre 1 y 15 digitos")

            agenda[name] = phone
            print("Contacto guardado correctamente.")

        except ValueError as error:
            print(f"Error: {error}")

    while True:
        try:
            print("\n1. Buscar contacto")
            print("2. Insertar contacto")
            print("3. Actualizar contacto")
            print("4. Eliminar contacto")
            print("5. Salir")

            option = input("\nSelecciona una opcion: ").strip()

            match option:
                case "1":
                    name = input("Introduce el nombre del contacto a buscar: ").strip().title()
                    if name in agenda:
                        print(f"El numero de telefono de {name} es {agenda[name]}")
                    else:
                        print("El contacto no existe.")

                case "2":
                    name = input("Introduce el nombre del contacto: ").strip().title()
                    if name in agenda:
                        print("El contacto ya existe.")
                    else:
                        insert_contact(name)

                case "3":
                    name = input("Introduce el nombre del contacto a actualizar: ").strip().title()
                    if name in agenda:
                        insert_contact(name)
                    else:
                        print("El contacto no existe.")

                case "4":
                    name = input("Introduce el nombre del contacto a eliminar: ").strip().title()
                    if name in agenda:
                        del agenda[name]
                        print("Contacto eliminado correctamente.")
                    else:
                        print("El contacto no existe.")

                case "5":
                    print("Saliendo de la agenda.")
                    break

                case _:
                    print("Opcion no valida. Elige una opcion del 1 al 5.")

        except KeyboardInterrupt:
            print("\nPrograma interrumpido por el usuario.")
            break

        except Exception as error:
            print(f"Ocurrio un error inesperado: {error}")


my_agenda()