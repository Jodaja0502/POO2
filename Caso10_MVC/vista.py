class VistaViajes:
    def mostrar_menu(self):
        print("\nMenú")
        print("1. Registrar viaje")
        print("2. Mostrar viajes")
        print("3. Vender pasajes")
        print("4. Salir")
        return input("Seleccione una opción: ").strip()

    def pedir_datos_viaje(self):
        destino = input("Ingrese el destino: ").strip()
        precio = float(input("Ingrese el precio: "))
        asientos = int(input("Ingrese los asientos: "))
        return destino, precio, asientos

    def pedir_datos_venta(self):
        codigo = int(input("Ingrese el código del viaje: "))
        cantidad = int(input("Ingrese la cantidad de pasajes: "))
        return codigo, cantidad

    def mostrar_viajes(self, lista):
        print()
        print(f"{'Código':<8}{'Destino':<24}{'Precio':<18}{'Asientos':<14}")
        print("-" * 64)
        for viaje in lista:
            print(viaje)

    def mostrar_mensaje(self, mensaje):
        print(mensaje)