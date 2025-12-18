
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QPushButton
from TataconSerialThread import TataconSerialThread

class MainGui(QMainWindow):
    def __init__(self):

        super().__init__()

        
        self.central_widget = QWidget(self)
        self.setCentralWidget(self.central_widget)

        self.main_layout = QVBoxLayout()
        self.mode_button = QPushButton("Botão 1", self.central_widget)
        self.main_layout.addWidget(self.mode_button)
        self.central_widget.setLayout(self.main_layout)


        self.connected = False
        self.serial_thread = TataconSerialThread()
        self.serial_thread.data_received.connect(self.on_data_received)

    

    def on_data_received(self, text):
        print(text)

    def modeChanger(self):

        if not self.connected:
            self.connected = True
            self.serial_thread.start()

        else:
            self.connected = False
            self.serial_thread.stop()

    def closeEvent(self, event):
        if self.serial_thread and self.serial_thread.isRunning(): 
            self.serial_thread.stop()
            self.serial_thread.wait()
        super().closeEvent(event)



    