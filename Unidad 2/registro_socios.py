import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Sistema de Registro de Socios")
ventana.resize(750, 650)
contenedor = QWidget()
columna = QVBoxLayout()

lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cedula")
txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")

txt_telefono = QLineEdit()
txt_telefono.setPlaceholderText("Ingrese el telefono")

txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la direccion")
txt_direccion.setMaximumHeight(60)
cbx_tipo_cuenta = QComboBox()
cbx_tipo_cuenta.addItems(["Ahorros", "Corriente"])
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
l_genero = QHBoxLayout()
l_genero.addWidget(rb_masculino)
l_genero.addWidget(rb_femenino)

chk_terminos = QCheckBox("Acepto los terminos y condiciones")

btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
btn_eliminar = QPushButton("Eliminar socio")

tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(["Cedula", "Nombre", "Telefono", "Tipo de cuenta", "Genero", "Direccion"])

lbl_total = QLabel("Total de socios: 0")

def guardar():
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    telefono = txt_telefono.text()
    tipo_cuenta = cbx_tipo_cuenta.currentText()
    direccion = txt_direccion.toPlainText()
    
    if len(cedula) != 10 or not cedula.isdigit():
        QMessageBox.warning(ventana, "Error", "La cedula debe tener 10 digitos.")
        return

    genero = ""
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(telefono))
    tabla.setItem(fila, 3, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 4, QTableWidgetItem(genero))
    tabla.setItem(fila, 5, QTableWidgetItem(direccion))

    lbl_total.setText(f"Total de socios: {tabla.rowCount()}")

def limpiar():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_telefono.clear()
    txt_direccion.clear()
    cbx_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chk_terminos.setChecked(False)

def eliminar():
    tabla.removeRow(tabla.currentRow())
    lbl_total.setText(f"Total de socios: {tabla.rowCount()}")

btn_guardar.clicked.connect(guardar)
btn_limpiar.clicked.connect(limpiar)
btn_eliminar.clicked.connect(eliminar)

formulario = QFormLayout()
formulario.addRow(QLabel("Cedula:"), txt_cedula)
formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Telefono:"), txt_telefono)
formulario.addRow(QLabel("Direccion:"), txt_direccion)
formulario.addRow(QLabel("Tipo de cuenta:"), cbx_tipo_cuenta)
formulario.addRow(QLabel("Genero:"), l_genero)
formulario.addRow(chk_terminos)

l_botones = QHBoxLayout()
l_botones.addWidget(btn_guardar)
l_botones.addWidget(btn_limpiar)
l_botones.addWidget(btn_eliminar)

columna.addLayout(formulario)
columna.addLayout(l_botones)
columna.addWidget(tabla)
columna.addWidget(lbl_total)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())