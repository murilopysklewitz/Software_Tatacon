import serial
import serial.tools.list_ports
import time
import sys
import os

BAUD_RATE = 115200

def find_arduino():
    ports = serial.tools.list_ports.comports()
    arduino_ports = [
        p.device for p in ports 
        if "Arduino" in p.description or "Serial" in p.description or "CH340" in p.description
    ]
    
    if not arduino_ports:
        print(" Nenhum Arduino detectado automaticamente.")
        print("Portas disponíveis:")
        for p in ports: print(f" - {p.device}: {p.description}")
        return input("Digite a porta manualmente (ex: COM3 ou /dev/ttyUSB0): ")
    
    return arduino_ports[0]

def draw_bar(val, max_val=1023, width=30):
    val = max(0, min(val, max_val))
    fill = int((val / max_val) * width)
    bar = "█" * fill + "-" * (width - fill)
    return f"[{bar}] {val:04d}"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    port = find_arduino()
    print(f"🔌 Conectando em {port}...")
    
    try:
        ser = serial.Serial(port, BAUD_RATE, timeout=0.1)
        time.sleep(2) 
    except Exception as e:
        print(f"Erro ao conectar: {e}")
        return

    print("Conectado! Entrando no menu...")
    
    while True:
        print("\n" + "="*40)
        print("🥁 TATACON CLI CONTROLLER")
        print("="*40)
        print("1. Monitorar Sensores (Visualizar Gráfico)")
        print("2. Configurar Threshold (Sensibilidade)")
        print("3. Configurar Delta (Anti-Ghosting)")
        print("4. Configurar Cooldown")
        print("5. Salvar e Sair (Modo Jogo)")
        print("0. Sair sem salvar")
        
        choice = input("\nEscolha: ")

        if choice == "1":
            ser.write(b"config\n")
            print("\n👀 MONITORANDO... (Pressione Ctrl+C para voltar ao menu)")
            time.sleep(0.5)
            try:
                while True:
                    if ser.in_waiting:
                        line = ser.readline().decode('utf-8', errors='ignore').strip()
                        if ":" in line and "," in line:
                            parts = line.split(',')
                            output = []
                            for p in parts:
                                idx, val = p.split(':')
                                name = ["DonE", "Ka E", "DonD", "Ka D"][int(idx)]
                                output.append(f"{name}: {draw_bar(int(val))}")

                            print("\r" + " | ".join(output), end="")
            except KeyboardInterrupt:
                print("\nMonitoramento parado.")
                ser.write(b"play\n") 

        elif choice == "2":
            idx = input("Qual sensor (0=DonE, 1=KaE, 2=DonD, 3=KaD)? ")
            val = input("Novo valor Threshold (0-1023): ")
            ser.write(f"t{idx} {val}\n".encode())
            print(ser.readline().decode().strip())

        elif choice == "3":
            idx = input("Qual sensor (0-3)? ")
            val = input("Novo valor Delta (10-100 recomendado): ")
            ser.write(f"d{idx} {val}\n".encode())
            print(ser.readline().decode().strip())
        
        elif choice == "4":
            val = input("Novo Cooldown em ms (ex: 40): ")
            ser.write(f"c {val}\n".encode())
            print(ser.readline().decode().strip())

        elif choice == "5":
            ser.write(b"play\n")
            print("Modo Jogo Ativado! O script será encerrado.")
            ser.close()
            break
            
        elif choice == "0":
            ser.close()
            break

if __name__ == "__main__":
    main()