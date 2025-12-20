
from PyQt6.QtWidgets import(
    QApplication
)
from MainGui import MainGui
import sys



app = QApplication(sys.argv)
mainGui = MainGui()
mainGui.setWindowTitle("Tatacon Supremo")

mainGui.show()

sys.exit(app.exec())