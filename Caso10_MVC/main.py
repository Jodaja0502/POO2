from modelo import SistemaViajes
from vista import VistaViajes
from controlador import ControladorViajes

if __name__ == "__main__":
    modelo = SistemaViajes()
    vista = VistaViajes()
    controlador = ControladorViajes(modelo, vista)
    controlador.iniciar()