from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QSlider, QGroupBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

class SensorWidget(QGroupBox):
    threshold_changed = pyqtSignal(int, int)
    delta_changed = pyqtSignal(int, int)   
    
    def __init__(self, name, index, color_emoji):
        super().__init__()
        self.index = index
        self.name = name
        
        self.setTitle(f"{color_emoji} {name}")
        
        layout = QVBoxLayout()
        
        threshold_layout = QHBoxLayout()
        threshold_layout.addWidget(QLabel("Threshold:"))
        
        self.threshold_slider = QSlider(Qt.Orientation.Horizontal)
        self.threshold_slider.setMinimum(50)
        self.threshold_slider.setMaximum(500)
        self.threshold_slider.setValue(200)
        self.threshold_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.threshold_slider.setTickInterval(50)
        
        self.threshold_label = QLabel("200")
        self.threshold_label.setMinimumWidth(40)
        self.threshold_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        threshold_layout.addWidget(self.threshold_slider)
        threshold_layout.addWidget(self.threshold_label)
        layout.addLayout(threshold_layout)
        
        delta_layout = QHBoxLayout()
        delta_layout.addWidget(QLabel("Delta Mínimo:"))
        
        self.delta_slider = QSlider(Qt.Orientation.Horizontal)
        self.delta_slider.setMinimum(5)
        self.delta_slider.setMaximum(100)
        self.delta_slider.setValue(20)
        self.delta_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.delta_slider.setTickInterval(10)
        
        self.delta_label = QLabel("20")
        self.delta_label.setMinimumWidth(40)
        self.delta_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        delta_layout.addWidget(self.delta_slider)
        delta_layout.addWidget(self.delta_label)
        layout.addLayout(delta_layout)
        
        value_layout = QHBoxLayout()
        value_layout.addWidget(QLabel("Valor atual:"))
        
        self.value_bar = QSlider(Qt.Orientation.Horizontal)
        self.value_bar.setMinimum(0)
        self.value_bar.setMaximum(1023)
        self.value_bar.setValue(0)
        self.value_bar.setEnabled(False)
        self.value_bar.setStyleSheet("""
            QSlider::groove:horizontal:disabled {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #b0b0b0, stop:1 #404040);
                height: 8px;
                border-radius: 4px;
            }
            QSlider::handle:horizontal:disabled {
                background: #2196F3;
                width: 18px;
                margin: -5px 0;
                border-radius: 9px;
            }
        """)
        
        self.value_label = QLabel("0")
        self.value_label.setMinimumWidth(40)
        self.value_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.value_label.setStyleSheet("color: #2196F3; font-weight: bold;")
        
        value_layout.addWidget(self.value_bar)
        value_layout.addWidget(self.value_label)
        layout.addLayout(value_layout)
        
        self.setLayout(layout)
        
        self.threshold_slider.valueChanged.connect(self._on_threshold_changed)
        self.delta_slider.valueChanged.connect(self._on_delta_changed)
    
    def _on_threshold_changed(self, value):
        self.threshold_label.setText(str(value))
        self.threshold_changed.emit(self.index, value)
    
    def _on_delta_changed(self, value):
        self.delta_label.setText(str(value))
        self.delta_changed.emit(self.index, value)
    
    def update_current_value(self, value):
        self.value_bar.setValue(value)
        self.value_label.setText(str(value))
    
    def get_threshold(self):
        return self.threshold_slider.value()
    
    def get_delta(self):
        return self.delta_slider.value()
    
    def set_enabled(self, enabled):
        self.threshold_slider.setEnabled(enabled)
        self.delta_slider.setEnabled(enabled)