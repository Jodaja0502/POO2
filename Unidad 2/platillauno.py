# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                            QLineEdit, QTextEdit, QComboBox, QCheckBox,
                            QRadioButton, QPushButton, QTableWidget,
                            QTableWidgetItem, QMessageBox,
                            QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(800, 800)
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

columna.addWidget(QLabel("Hola"))

fila = QHBoxLayout()
fila.addWidget(QLabel("POO II"))
fila.addWidget(QLabel("Base de Datos II"))
fila.addWidget(QLabel("Estadistica"))

formulario = QFormLayout()
formulario.addRow(QLabel("Nombre"), QLineEdit())
formulario.addRow(QLabel("Apellido"), QLineEdit())

columna.addLayout(fila)
columna.addLayout(formulario)

lbl_titulo = QLabel("Sistema de Registro de Personas")
columna.addWidget(lbl_titulo)
formulario = QFormLayout()
txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_cedula = QLineEdit()
txt_celular = QLineEdit()
txt_direccion = QTextEdit()

rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
chk_terminos = QCheckBox("Acepto los terrminos y condiciones")
l_genero = QHBoxLayout()
l_genero.addWidget(rb_masculino)
l_genero.addWidget(rb_femenino)

btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")

cbx_estado_civil = QComboBox()
cbx_estado_civil.addItems(["Seleccionar Opcion", "Casado", "Solter", "Viudo", "Divorciado", "Union Libre"])

txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)

def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_celular.clear()
    txt_direccion.clear()
    cbx_estado_civil.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chk_terminos.setChecked(False)
    QMessageBox.warning(ventana, "Informacion", "El usuario a borrado Datos")

tabla = QTableWidget(0, 7)
tabla.setHorizontalHeaderLabels(["Nombres", "Apellidos", "Cedula", "Celular", "Direccion", "Estado Civil", "Genero"])

def guardar():
    nombre = txt_nombre.text()
    apellido = txt_apellido.text()
    cedula = txt_cedula.text()
    celular = txt_celular.text()
    direccion = txt_direccion.toPlainText()
    estado_civil = cbx_estado_civil.currentText()

    genero = ""
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(apellido))
    tabla.setItem(fila, 2, QTableWidgetItem(cedula))
    tabla.setItem(fila, 3, QTableWidgetItem(celular))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(estado_civil))
    tabla.setItem(fila, 6, QTableWidgetItem(genero))
    QMessageBox.information(ventana, "Informacion", "Datos Guardados Correctamente")

btn_guardar.clicked.connect(guardar)
btn_limpiar.clicked.connect(limpiar)

formulario.addRow(QLabel("Nombre"), txt_nombre)
formulario.addRow(QLabel("Apellido"), txt_apellido)
formulario.addRow(QLabel("Cedula"), txt_cedula)
formulario.addRow(QLabel("Celular"), txt_celular)
formulario.addRow(QLabel("Direccion"), txt_direccion)
formulario.addRow(QLabel("Genero"), l_genero)
formulario.addRow(QLabel("Estado Civil"), cbx_estado_civil)
formulario.addRow(chk_terminos)

l_horizontal = QHBoxLayout()
l_horizontal.addWidget(btn_guardar)
l_horizontal.addWidget(btn_limpiar)

columna.addLayout(formulario)
columna.addLayout(l_horizontal)
columna.addWidget(tabla)

# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())