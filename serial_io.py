import serial
import time

class TataconSerial:
    def __self__(self, port, baud=115200):
        self.ser = serial.Serial(port,baud, timeout=0.1)
        time.sleep(2)

    def send(self, cmd: str):
        self.ser.write((cmd + "\n").encode())
    
    def read(self):
        if self.ser.in_waiting:
            return self.ser.readline().decode(errors="ignore").strip()
        

    def close(self):
        self.ser.close()