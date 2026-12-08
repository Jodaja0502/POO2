import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
from PyQt6.uic import loadUi

CARPETA = Path(__file__).parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "registro_personas.ui"), self)
        self.pushButton.clicked.connect(self.guardar)

    def guardar(self):
        nombre = self.lineEdit.text()
        apellido = self.lineEdit_2.text()
        cedula = self.lineEdit_3.text()
        celular = self.lineEdit_4.text()
        direccion = self.plainTextEdit.toPlainText()
        estado_civil = self.comboBox.currentText()

        if self.radioButton.isChecked():
            genero = "Masculino"
        elif self.radioButton_2.isChecked():
            genero = "Femenino"
        else:
            genero = ""

        fila = self.tableWidget.rowCount()
        self.tableWidget.insertRow(fila)
        self.tableWidget.setItem(fila, 0, QTableWidgetItem(nombre))
        self.tableWidget.setItem(fila, 1, QTableWidgetItem(apellido))
        self.tableWidget.setItem(fila, 2, QTableWidgetItem(cedula))
        self.tableWidget.setItem(fila, 3, QTableWidgetItem(celular))
        self.tableWidget.setItem(fila, 4, QTableWidgetItem(direccion))
        self.tableWidget.setItem(fila, 5, QTableWidgetItem(estado_civil))
        self.tableWidget.setItem(fila, 6, QTableWidgetItem(genero))

    def limpiar(self):
        self.lineEdit.clear()
        self.lineEdit_2.clear()
        self.lineEdit_3.clear()
        self.lineEdit_4.clear()
        self.plainTextEdit.setCurrentIndex(0)
        rb_masculino.setChecked(False)
        rb_femenino.setChecked(False)
        chk_terminos.setChecked(False)
        QMessageBox.warning(ventana, "Informacion", "El usuario a borrado Datos")

app = QApplication(sys.argv)
ventana_principal = VentanaPrincipal()
ventana_principal.show()
sys.exit(app.exec())    