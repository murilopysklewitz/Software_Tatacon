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

    def __init__(self, port, baud = 115200):
        super().__init__()
        self.port = port
        self.baud = baud
        self.serial = None
        self.running = False
        
    @staticmethod
    def find_arduino_port():
        ARDUINO_IDS = [
            (0x2341, None), 
            (0x1B4F, None), 
            (0x2A03, None), 
            (0x0403, None),
            (0x1A86, None), 
        ]
        ports = serial.tools.list_ports.comports()
        for port in ports:
            if port.vid is not None:
                for vid, pid in ARDUINO_IDS:
                    if port.vid == vid: 
                        if pid is None or port.pid == pid:
                            print(f"Dispositivo encontrado (VID/PID): {port.device}")
                            return port.device
                        
        for port in ports:
            desc_lower = port.description.lower()
            if any(keyword in desc_lower for keyword in 
               ["arduino", "pro micro", "leonardo", "ch340", "usb serial"]):
                return port.device
        
        return None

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
        if self.serial and self.serial.is_open:
            self.serial.close()