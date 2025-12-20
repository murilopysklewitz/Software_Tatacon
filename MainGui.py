from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QPushButton, QLabel, QComboBox, QMessageBox,
    QGridLayout, QGroupBox, QSlider, QTextEdit
)
from PyQt6.QtCore import Qt
import serial.tools.list_ports  
from TataconSerialThread import TataconSerialThread
from SensorWidget import SensorWidget

class MainGui(QMainWindow):
    def __init__(self):
        super().__init__()
        self.connected = False
        self.serial_thread = None
        
        self.central_widget = QWidget(self)
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout()
        
        self._create_log_section()
        
        self._create_connection_section()
        
        self._create_sensors_section()
        
        self._create_global_settings_section()
        
        self._create_actions_section()
        
        self.central_widget.setLayout(self.main_layout)
        
        self.auto_detect()
    
    def _create_connection_section(self):
        conn_group = QGroupBox("Conexão")
        conn_layout = QVBoxLayout()
        
        auto_layout = QHBoxLayout()
        self.auto_detect_btn = QPushButton("Detectar Arduino")
        self.auto_detect_btn.clicked.connect(self.auto_detect)
        auto_layout.addWidget(self.auto_detect_btn)
        
        self.detected_label = QLabel("Nenhum Arduino detectado")
        auto_layout.addWidget(self.detected_label)
        conn_layout.addLayout(auto_layout)
        
        port_layout = QHBoxLayout()
        port_layout.addWidget(QLabel("Porta:"))
        
        self.port_combo = QComboBox()
        self.refresh_ports()
        port_layout.addWidget(self.port_combo)
        
        refresh_btn = QPushButton("Atualizar")
        refresh_btn.clicked.connect(self.refresh_ports)
        port_layout.addWidget(refresh_btn)
        
        self.mode_button = QPushButton("Conectar")
        self.mode_button.clicked.connect(self.modeChanger)
        port_layout.addWidget(self.mode_button)
        
        self.status_label = QLabel("Desconectado")
        port_layout.addWidget(self.status_label)
        
        conn_layout.addLayout(port_layout)
        conn_group.setLayout(conn_layout)
        self.main_layout.addWidget(conn_group)
    
    def _create_sensors_section(self):
        sensors_group = QGroupBox("Sensores")
        sensors_layout = QGridLayout()
        
        self.sensors = [
            SensorWidget("Don Esquerdo (F)", 0, "🔴"),
            SensorWidget("Ka Esquerdo (D)", 1, "🔵"),
            SensorWidget("Don Direito (J)", 2, "🔴"),
            SensorWidget("Ka Direito (K)", 3, "🔵")
        ]
        
        sensors_layout.addWidget(self.sensors[0], 0, 0)
        sensors_layout.addWidget(self.sensors[1], 0, 1)
        sensors_layout.addWidget(self.sensors[2], 1, 0)
        sensors_layout.addWidget(self.sensors[3], 1, 1)
        
        for sensor in self.sensors:
            sensor.threshold_changed.connect(self.on_threshold_changed)
            sensor.delta_changed.connect(self.on_delta_changed)
            sensor.set_enabled(False) 
        
        sensors_group.setLayout(sensors_layout)
        self.main_layout.addWidget(sensors_group)
    
    def _create_global_settings_section(self):
        global_group = QGroupBox("Configurações Globais")
        global_layout = QHBoxLayout()
        
        global_layout.addWidget(QLabel("Cooldown (ms):"))
        
        self.cooldown_slider = QSlider(Qt.Orientation.Horizontal)
        self.cooldown_slider.setMinimum(20)
        self.cooldown_slider.setMaximum(200)
        self.cooldown_slider.setValue(40)
        self.cooldown_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.cooldown_slider.setTickInterval(20)
        self.cooldown_slider.setEnabled(False)
        
        self.cooldown_label = QLabel("40")
        self.cooldown_label.setMinimumWidth(40)
        
        global_layout.addWidget(self.cooldown_slider)
        global_layout.addWidget(self.cooldown_label)
        
        self.cooldown_slider.valueChanged.connect(self.on_cooldown_changed)
        
        global_group.setLayout(global_layout)
        self.main_layout.addWidget(global_group)
    
    def _create_actions_section(self):
        actions_layout = QHBoxLayout()
        
        self.save_btn = QPushButton("Salvar no Arduino")
        self.save_btn.setEnabled(False)
        self.save_btn.clicked.connect(self.save_config)
        actions_layout.addWidget(self.save_btn)
        
        self.test_btn = QPushButton("Modo Teste (5s)")
        self.test_btn.setEnabled(False)
        self.test_btn.clicked.connect(self.test_sensors)
        actions_layout.addWidget(self.test_btn)
        
        self.play_btn = QPushButton("Modo Jogo")
        self.play_btn.setEnabled(False)
        self.play_btn.clicked.connect(self.play_mode)
        actions_layout.addWidget(self.play_btn)
        
        self.main_layout.addLayout(actions_layout)
    
    def _create_log_section(self):
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumHeight(150)
        self.log.setStyleSheet("""
            QTextEdit {
                background-color: #1e1e1e;
                color: #00ff00;
                font-family: 'Courier New', monospace;
                font-size: 10pt;
                border: 2px solid #333;
                border-radius: 5px;
            }
        """)
        self.main_layout.addWidget(self.log)
    
    
    def auto_detect(self):
        port = TataconSerialThread.find_arduino_port()
        
        if port:
            self.detected_label.setText(f"Detectado: {port}")
            self.detected_label.setStyleSheet("color: green; font-weight: bold;")
            
            for i in range(self.port_combo.count()):
                if port in self.port_combo.itemText(i):
                    self.port_combo.setCurrentIndex(i)
                    break
            
            self.add_log(f"Arduino detectado em {port}")
        else:
            self.detected_label.setText("Arduino não encontrado")
            self.detected_label.setStyleSheet("color: red; font-weight: bold;")
            self.add_log("Arduino não encontrado")
    
    def refresh_ports(self):
        self.port_combo.clear()
        ports = serial.tools.list_ports.comports()
        for port in ports:
            self.port_combo.addItem(f"{port.device} - {port.description}")
        self.add_log(f"Portas atualizadas: {len(ports)} encontradas")
    
    def modeChanger(self):
        if not self.connected:
            self.connect_arduino()
        else:
            self.disconnect_arduino()
    
    def connect_arduino(self):
        """Conecta ao Arduino"""
        port_text = self.port_combo.currentText()
        
        if not port_text:
            QMessageBox.warning(self, "Erro", "Nenhuma porta selecionada!")
            return
        
        port = port_text.split(" - ")[0]
        
        try:
            self.connected = True
            self.serial_thread = TataconSerialThread(port=port, baud=115200)
            self.serial_thread.data_received.connect(self.on_data_received)
            self.serial_thread.start()
            
            self.mode_button.setText("Desconectar")
            self.status_label.setText("Conectado")
            self.status_label.setStyleSheet("color: green; font-weight: bold;")
            self.port_combo.setEnabled(False)
            self.auto_detect_btn.setEnabled(False)
            
            for sensor in self.sensors:
                sensor.set_enabled(True)
            self.cooldown_slider.setEnabled(True)
            self.save_btn.setEnabled(True)
            self.test_btn.setEnabled(True)
            self.play_btn.setEnabled(True)
            
            self.add_log(f"Conectado em {port}")
            
            self.serial_thread.send("config")
            
        except Exception as e:
            self.add_log(f"Erro ao conectar: {e}")
            QMessageBox.critical(self, "Erro", f"Erro ao conectar:\n{e}")
            self.connected = False
    
    def disconnect_arduino(self):
        self.connected = False
        
        if self.serial_thread:
            self.serial_thread.send("play") 
            self.serial_thread.stop()
            self.serial_thread.wait()
            self.serial_thread = None
        
        self.mode_button.setText("Conectar")
        self.status_label.setText("Desconectado")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")
        self.port_combo.setEnabled(True)
        self.auto_detect_btn.setEnabled(True)
        
        for sensor in self.sensors:
            sensor.set_enabled(False)
        self.cooldown_slider.setEnabled(False)
        self.save_btn.setEnabled(False)
        self.test_btn.setEnabled(False)
        self.play_btn.setEnabled(False)
        
        self.add_log("Desconectado")
    
    def on_threshold_changed(self, sensor_index, value):
        if self.serial_thread:
            cmd = f"t{sensor_index} {value}"
            self.serial_thread.send(cmd)
            self.add_log(f"Enviado: {cmd}")
    
    def on_delta_changed(self, sensor_index, value):
        if self.serial_thread:
            cmd = f"d{sensor_index} {value}"
            self.serial_thread.send(cmd)
            self.add_log(f"Enviado: {cmd}")
    
    def on_cooldown_changed(self, value):
        self.cooldown_label.setText(str(value))
        if self.serial_thread:
            cmd = f"cooldown {value}"
            self.serial_thread.send(cmd)
            self.add_log(f"Enviado: {cmd}")
    
    
    def save_config(self):
        if self.serial_thread:
            self.serial_thread.send("save")
            self.add_log("Salvando configuração...")
    
    def test_sensors(self):
        if self.serial_thread:
            self.serial_thread.send("test")
            self.add_log("Modo teste ativado (5 segundos)")
    
    def play_mode(self):
        """Volta ao modo jogo"""
        if self.serial_thread:
            self.serial_thread.send("play")
            self.add_log("Modo jogo ativado")
    
    
    def on_data_received(self, text):
        """Processa dados recebidos do Arduino"""
        self.add_log(f"{text}")
        
        if text.startswith("v"):
            parts = text.split("|")
            for part in parts:
                try:
                    if ":" in part:
                        sensor_str, value_str = part.split(":")
                        sensor = int(sensor_str[1])  
                        value = int(value_str)
                        
                        if 0 <= sensor < 4:
                            self.sensors[sensor].update_current_value(value)
                except:
                    pass
    
    def add_log(self, message):
        """Adiciona mensagem ao log com timestamp"""
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log.append(f"[{timestamp}] {message}")
        self.log.verticalScrollBar().setValue(
            self.log.verticalScrollBar().maximum()
        )
    
    def closeEvent(self, event):
        """Chamado ao fechar a janela"""
        if self.serial_thread and self.serial_thread.isRunning():
            self.serial_thread.send("play") 
            self.serial_thread.stop()
            self.serial_thread.wait()
        super().closeEvent(event)