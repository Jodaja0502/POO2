class Viaje:
    def __init__(self, codigo, destino, precio, asientos):
        if not destino.strip():
            raise ValueError("Error: el destino no puede estar vacío.")
        if precio <= 0:
            raise ValueError("Error: el precio debe ser mayor que cero.")
        if asientos <= 0:
            raise ValueError("Error: los asientos deben ser mayores que cero.")

        self.codigo = codigo
        self.destino = destino
        self.precio = precio
        self.asientos = asientos

    def vender_pasajes(self, cantidad):
        if cantidad <= 0:
            raise ValueError("Error: la cantidad debe ser mayor que cero.")
        if cantidad > self.asientos:
            raise ValueError(f"Error: solo hay {self.asientos} asientos.")
        self.asientos -= cantidad
        return True

    def __str__(self):
        return f"{self.codigo:<8}{self.destino:<24}{self.precio:<18.2f}{self.asientos:<14}"        

class SistemaViajes:
    def __init__(self):
        self.lista = [
            Viaje(1, "Guayaquil", 9.00, 40),
            Viaje(2, "Loja", 8.50, 36)
        ]

    def registrar(self, destino, precio, asientos):
        codigo = len(self.lista) + 1
        nuevo_viaje = Viaje(codigo, destino, precio, asientos)
        self.lista.append(nuevo_viaje)
        return nuevo_viaje

    def obtener_todos(self):
        return self.lista

    def buscar_por_codigo(self, codigo):
        for viaje in self.lista:
            if viaje.codigo == codigo:
                return viaje
        return None

    def vender(self, codigo, cantidad):
        viaje = self.buscar_por_codigo(codigo)
        if viaje is None:
            raise ValueError("Error: no existe ese código.")
        viaje.vender_pasajes(cantidad)
        return viaje.asientos