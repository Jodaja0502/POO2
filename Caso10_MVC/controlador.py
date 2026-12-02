class ControladorViajes:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        while True:
            opcion = self.vista.mostrar_menu()

            if opcion == "1":
                try:
                    destino, precio, asientos = self.vista.pedir_datos_viaje()
                    nuevo = self.modelo.registrar(destino, precio, asientos)
                    self.vista.mostrar_mensaje(f"Registrado con el código {nuevo.codigo}.")
                except ValueError as e:
                    self.vista.mostrar_mensaje(str(e))

            elif opcion == "2":
                viajes = self.modelo.obtener_todos()
                self.vista.mostrar_viajes(viajes)

            elif opcion == "3":
                try:
                    codigo, cantidad = self.vista.pedir_datos_venta()
                    restantes = self.modelo.vender(codigo, cantidad)
                    self.vista.mostrar_mensaje(f"Listo. Quedan {restantes} asientos.")
                except ValueError as e:
                    self.vista.mostrar_mensaje(str(e))

            elif opcion == "4":
                self.vista.mostrar_mensaje("Saliendo...")
                break

            else:
                self.vista.mostrar_mensaje("Opción no válida")