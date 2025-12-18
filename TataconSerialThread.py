import sys                         
import serial                     
import serial.tools.list_ports     
import time
from PyQt6.QtCore import (
    Qt,          
    QThread,       
    pyqtSignal      
)
class TataconSerialThread(QThread):

    data_received = pyqtSignal(str)

    def __self__(self, port, baud=115200):
        super().__init__()
        self.port = port
        self.baud = baud
        self.serial = None
        self.running = False

    def run(self):
        try:
            self.serial = serial.Serial(
                self.port,
                self.baud,
                timeout=1
            )
            self.running = True

            while self.running:
                if self.serial.in_waiting:
                    linha = self.serial.readline()

                    linha = linha.decode('utf-8', errors='ignore')

                    linha = linha.strip()

                    if linha:
                        self.data_received.emit(linha)

        except Exception as e:
            self.data_received.emit(f"ERROR: {e}")


    def send(self, cmd: str):

        if self.serial and self.serial.is_open:

            self.serial.write(f"{cmd}\n".encode())

    def stop(self):
        self.running = False
        if self.serial and self.serial.is_open():
            self.serial.close()