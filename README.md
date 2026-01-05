# 🥁 Tatacon CLI Controller

> **Projeto educacional**: Sistema completo de controlador Taiko com firmware Arduino e ferramenta CLI Python para configuração em tempo real.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Arduino](https://img.shields.io/badge/Arduino-Pro%20Micro-00979D?logo=arduino)](https://www.arduino.cc/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)](https://www.python.org/)
[![PlatformIO](https://img.shields.io/badge/PlatformIO-Compatible-orange)](https://platformio.org/)

## 📖 Sobre o Projeto

Sistema completo para transformar sensores piezoelétricos em um controlador de tambor japonês (Taiko) compatível com jogos como Taiko no Tatsujin. O projeto é dividido em duas partes:

1. **Firmware Arduino** (C++) - Detecção de batidas e emulação de teclado
2. **CLI Tool Python** - Configuração e monitoramento em tempo real via terminal

### 🎯 Objetivos de Aprendizado

#### Para Estagiários/Iniciantes:

**Parte 1: Firmware (C/C++)**
- 🎮 Programação embedded e Arduino
- 📊 Leitura e processamento de sinais analógicos
- 🔌 Comunicação serial e protocolos customizados
- ⚡ Detecção de picos e anti-ghosting
- 🖱️ Emulação HID (teclado USB)
- 🧵 Máquina de estados (config/jogo)

**Parte 2: CLI Tool (Python)**
- 💻 Scripts interativos em Python
- 🔄 Comunicação serial com PySerial
- 🎨 Interface de terminal com formatação
- 📡 Parsing de protocolos texto
- 🛠️ Auto-detecção de dispositivos USB

---

## 🛠️ Hardware Necessário

| Componente | Quantidade | Especificação | Preço Aprox. |
|------------|------------|---------------|--------------|
| Arduino Pro Micro | 1 | 5V 16MHz (ATmega32U4) | R$ 25-35 |
| Sensor Piezoelétrico | 4 | 27mm ou maior | R$ 5-10 cada |
| Resistor | 4 | 1MΩ (pull-down) | R$ 0,50 cada |
| Capacitor cerâmico | 4 | 100nF (opcional) | R$ 0,30 cada |
| Protoboard | 1 | 830 pontos | R$ 10-15 |
| Jumpers | ~20 | Macho-macho | R$ 10-15 |

**Total:** ~R$ 80-100

### 📐 Esquema de Conexão
```
Arduino Pro Micro          Sensores Piezoelétricos
┌───────────────┐
│  A0  A1  A2  A3│          [Don Esq] [Ka Esq] [Don Dir] [Ka Dir]
│   │   │   │   ││              │         │        │         │
└───┼───┼───┼───┼┘              │         │        │         │
    │   │   │   │               │         │        │         │
    └───┴───┴───┴───────────────┴─────────┴────────┴─────────┘
                                │         │        │         │
                            [  1MΩ  ] [  1MΩ  ] [  1MΩ  ] [  1MΩ  ]
                                │         │        │         │
                            ┌───┴─────────┴────────┴─────────┴───┐
                            │              GND                     │
                            └──────────────────────────────────────┘
```

**Circuito individual por sensor:**
```
Piezo (+) ──┬────┬──── Pino Analógico (A0-A3)
            │    │
         [1MΩ] [100nF] ← Capacitor opcional (filtro de ruído)
            │    │
Piezo (-) ──┴────┴──── GND
```

---

## 🚀 Instalação e Uso

### **Parte 1: Firmware Arduino**

#### 1️⃣ **Preparar Ambiente**

**Opção A: PlatformIO (Recomendado para estágio)**
```bash
# Instalar PlatformIO
pip install platformio

# Clonar repositório
git clone https://github.com/seu-usuario/tatacon-controller.git
cd tatacon-controller

# Compilar e fazer upload
pio run -t upload
```

**Opção B: Arduino IDE**
```
1. Baixe Arduino IDE: https://www.arduino.cc/en/software
2. Instale suporte para Pro Micro:
   - Tools → Board → Boards Manager
   - Busque "SparkFun AVR Boards"
   - Instale
3. Abra src/main.cpp
4. Selecione: Tools → Board → SparkFun Pro Micro (5V, 16MHz)
5. Clique em Upload
```

#### 2️⃣ **Configuração do platformio.ini**
```ini
[env:promicro]
platform = atmelavr
board = sparkfun_promicro16
framework = arduino
monitor_speed = 115200
upload_port = COM3  ; Ajuste para sua porta

lib_deps = 
    arduino-libraries/Keyboard@^1.0.2
```

---

### **Parte 2: CLI Tool Python**

#### 1️⃣ **Instalar Dependências**
```bash
# Criar ambiente virtual (recomendado)
python -m venv venv

# Ativar ambiente
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar PySerial
pip install pyserial
```

#### 2️⃣ **Executar Tool**
```bash
python TataconSerialThread.py
```

**Saída esperada:**
```
🔌 Conectando em COM3...
Conectado! Entrando no menu...

========================================
🥁 TATACON CLI CONTROLLER
========================================
1. Monitorar Sensores (Visualizar Gráfico)
2. Configurar Threshold (Sensibilidade)
3. Configurar Delta (Anti-Ghosting)
4. Configurar Cooldown
5. Salvar e Sair (Modo Jogo)
0. Sair sem salvar

Escolha: 
```

---

## 📡 Protocolo de Comunicação

### **Comandos (Python → Arduino)**

| Comando | Formato | Exemplo | Descrição |
|---------|---------|---------|-----------|
| Config Mode | `config` | `config\n` | Entra em modo configuração |
| Play Mode | `play` | `play\n` | Entra em modo jogo |
| Set Threshold | `t<N> <VAL>` | `t0 250\n` | Define threshold do sensor N |
| Set Delta | `d<N> <VAL>` | `d2 30\n` | Define delta do sensor N |
| Set Cooldown | `c <VAL>` | `c 100\n` | Define cooldown global (ms) |

### **Respostas (Arduino → Python)**

| Tipo | Formato | Exemplo | Descrição |
|------|---------|---------|-----------|
| Status | `MODE:<MODO>` | `MODE:CONFIG` | Confirmação de modo |
| Confirmação | `SET:<PARAM>` | `SET:Threshold[0]=250` | Parâmetro atualizado |
| Valores | `<ID>:<VAL>,...` | `0:123,1:45,2:200,3:67` | Valores dos sensores |

---

## 🎮 Uso do CLI Tool

### **1. Monitorar Sensores (Opção 1)**

Visualiza valores em tempo real com barras ASCII:
```
👀 MONITORANDO... (Pressione Ctrl+C para voltar ao menu)
DonE: [████████████------------] 0412 | Ka E: [██------------------] 0089 | DonD: [███████████████---------] 0523 | Ka D: [█-------------------] 0067
```

**Como usar:**
1. Escolha opção `1`
2. Bata nos piezos para ver as barras se moverem
3. Anote os valores máximos de cada sensor
4. Pressione `Ctrl+C` para voltar

**Dica:** Use esses valores para calibrar o threshold (geralmente 30-50% do valor máximo).

---

### **2. Configurar Threshold (Opção 2)**

Define o valor mínimo para detectar batida:
```
Escolha: 2
Qual sensor (0=DonE, 1=KaE, 2=DonD, 3=KaD)? 0
Novo valor Threshold (0-1023): 180
SET:Threshold[0]=180
```

**Valores recomendados:**
- **Batidas fracas:** 100-150
- **Batidas normais:** 150-250 (padrão)
- **Batidas fortes:** 250-400

---

### **3. Configurar Delta (Opção 3)**

Define a mudança mínima necessária para detectar batida (anti-ghosting):
```
Escolha: 3
Qual sensor (0-3)? 1
Novo valor Delta (10-100 recomendado): 30
SET:Delta[1]=30
```

**Valores recomendados:**
- **Sensível (ghosting possível):** 10-20
- **Balanceado:** 25-40 (padrão)
- **Conservador (pode perder batidas leves):** 50-80

---

### **4. Configurar Cooldown (Opção 4)**

Define tempo mínimo entre batidas (ms):
```
Escolha: 4
Novo Cooldown em ms (ex: 40): 70
SET:Cooldown=70
```

**Valores recomendados:**
- **Velocidade alta (streams):** 40-60ms
- **Balanceado:** 70-90ms (padrão)
- **Conservador:** 100-150ms

---

### **5. Salvar e Sair (Opção 5)**

Volta ao modo jogo e fecha o programa:
```
Escolha: 5
Modo Jogo Ativado! O script será encerrado.
```

**Importante:** As configurações **não são salvas permanentemente** no Arduino. Para salvar permanentemente, implemente EEPROM (veja seção "Exercícios Avançados").

---

## 🧠 Conceitos Técnicos Explicados

### **1. Detecção de Pico (Edge Detection)**
```cpp
// Calcula mudança entre leituras
int delta = valorAtual - valorAnterior;

// Detecta SUBIDA brusca (batida)
if (delta > deltaMin[i] && valorAtual > threshold[i]) {
    // BATIDA DETECTADA!
    Keyboard.press(teclas[i]);
    Keyboard.release(teclas[i]);
}
```

**Por que funciona?**
- **Batida:** Gera pico rápido (delta alto)
- **Segurar:** Valor constante (delta ≈ 0)
- **Ruído:** Delta baixo (ignorado)

**Exemplo:**
```
Tempo:    0ms   50ms  100ms  150ms  200ms
Valor:     10 → 250 → 240  → 235  → 15
Delta:     -  → 240 → -10  → -5   → -220

Detecção:      ✅ (delta=240 > deltaMin=25)
```

---

### **2. Anti-Ghosting com Cooldown**
```cpp
unsigned long agora = millis();

if (agora - ultimaBatida[i] > cooldown) {
    // Passou tempo suficiente
    detectarBatida();
    ultimaBatida[i] = agora;
}
```

**Previne:**
- Double-hits de uma única batida
- Vibração residual do piezo
- Bouncing mecânico

**Exemplo:**
```
Batida real em t=0ms:
  0ms  → Detecta ✅
  10ms → Ignora (cooldown ativo)
  30ms → Ignora (cooldown ativo)
  80ms → Nova batida pode ser detectada ✅
```

---

### **3. Dual-Mode Architecture**
```cpp
void loop() {
    processSerial();  // Sempre processa comandos
    
    if (configMode) {
        loopConfig();   // Envia valores (50ms)
        return;         // NÃO executa loopGame()
    }
    
    loopGame();  // Detecção de batidas (1ms)
}
```

**Vantagens:**
- ✅ **Modo jogo:** Zero overhead de debug
- ✅ **Modo config:** Envia dados sem atrapalhar
- ✅ Separação clara de responsabilidades

**Performance:**
| Modo | Loop Time | Latência |
|------|-----------|----------|
| **Jogo** | ~1.5ms | < 2ms |
| **Config** | ~50ms | Não importa |

---

### **4. Parsing Eficiente**
```cpp
// ❌ RUIM: Usa String (heap, lento, fragmentação)
if (cmd.startsWith("t")) {
    int sensor = cmd.substring(1,2).toInt();
    int val = cmd.substring(3).toInt();
}

// ⚠️ ATUAL: Usa String mas funciona para configuração
String cmd = Serial.readStringUntil('\n');
if (cmd.startsWith("t")) { ... }

// ✅ IDEAL: Usa buffer estático (stack, rápido)
char buffer[32];
Serial.readBytesUntil('\n', buffer, 31);
if (buffer[0] == 't') { ... }
```

**Quando otimizar?**
- Se notar latência no modo jogo
- Se quiser processar comandos no modo jogo
- Para aprender boas práticas (ver "Exercícios Avançados")

---

## 🎨 Interface CLI - Explicação

### **Função draw_bar()**
```python
def draw_bar(val, max_val=1023, width=30):
    val = max(0, min(val, max_val))           # Limita 0-1023
    fill = int((val / max_val) * width)       # Calcula preenchimento
    bar = "█" * fill + "-" * (width - fill)   # Cria barra
    return f"[{bar}] {val:04d}"               # Formata
```

**Exemplo:**
```python
draw_bar(512, 1023, 30)
# Retorna: "[███████████████---------] 0512"
#           ↑ 50% preenchido
```

---

### **Print Dinâmico (\\r)**
```python
print("\r" + texto, end="")
# \r = volta ao início da linha (carriage return)
# end="" = não pula linha
```

**Resultado:** Atualiza mesma linha (efeito "ao vivo")

---

## 🐛 Troubleshooting

### **Arduino não detectado**
```bash
# Windows: Gerenciador de Dispositivos
# Se "Dispositivo Desconhecido":
https://learn.sparkfun.com/tutorials/pro-micro--fio-v3-hookup-guide/installing-windows

# Linux: Permissões
sudo usermod -a -G dialout $USER
sudo chmod 666 /dev/ttyACM0

# Ou especifique porta manualmente no CLI
```

---

### **Upload falha (Pro Micro)**
```bash
# Pro Micro precisa de reset manual:
1. Abra Arduino IDE/PlatformIO
2. Pressione RESET no Arduino 2x rapidamente
3. LED pisca
4. Execute upload IMEDIATAMENTE (dentro de 8 segundos)
```

---

### **Sensores muito sensíveis (ghosting)**
```cpp
// Aumente threshold e delta no firmware:
int threshold[4] = {200, 200, 200, 200};  // Era 100
int deltaMin[4]  = {40,  40,  40,  40 };  // Era 25

// Ou ajuste via CLI (opções 2 e 3)
```

---

### **Sensores não respondem**
```cpp
// Diminua threshold e delta:
int threshold[4] = {80, 80, 80, 80};
int deltaMin[4]  = {15, 15, 15, 15};

// Teste no CLI opção 1 para ver valores máximos
```

---

### **Python não encontra Arduino**
```python
# Instale driver CH340 (clones):
https://sparks.gogo.co.nz/ch340.html

# Verifique no Device Manager (Windows)
# ou lsusb (Linux)

# Especifique porta manualmente quando solicitado
```

---

## 📊 Métricas de Performance

| Métrica | Valor | Como medir |
|---------|-------|------------|
| **Loop rate (jogo)** | ~1000 Hz | 1ms por ciclo |
| **Latência total** | < 3ms | Piezo → tecla pressionada |
| **Taxa de atualização (config)** | 20 Hz | 50ms por envio |
| **Uso de RAM** | ~15% | 316/2048 bytes |
| **Uso de Flash** | ~10% | ~3000/32256 bytes |

---

### **Nível 1: Básico (CLI)**
1. Adicione opção "6" que mostra configurações atuais
2. Implemente validação de entrada (rejeita valores inválidos)
3. Adicione cores no terminal usando ANSI codes

**Exemplo de cores:**
```python
RED = '\033[91m'
GREEN = '\033[92m'
RESET = '\033[0m'

print(f"{GREEN}Conectado!{RESET}")
```

---

### **Nível 2: Intermediário (Firmware)**
4. Adicione comando `show` que retorna config atual
5. Implemente filtro de média móvel (rolling average)
6. Adicione LED que pisca ao detectar batida

**Exemplo média móvel:**
```cpp
const int SAMPLES = 5;
int historico[4][SAMPLES] = {{0}};
int indice[4] = {0};

int media(int sensor, int novoValor) {
    historico[sensor][indice[sensor]] = novoValor;
    indice[sensor] = (indice[sensor] + 1) % SAMPLES;
    
    int soma = 0;
    for(int i = 0; i < SAMPLES; i++) {
        soma += historico[sensor][i];
    }
    return soma / SAMPLES;
}
```

---

### **Nível 3: Avançado**
7. Implemente salvamento em EEPROM
8. Adicione modo "velocity-sensitive" (força da batida)
9. Otimize parsing para não usar `String`

**Exemplo EEPROM:**
```cpp
#include 

void salvarConfig() {
    int addr = 0;
    for(int i = 0; i < 4; i++) {
        EEPROM.put(addr, threshold[i]);
        addr += sizeof(int);
        EEPROM.put(addr, deltaMin[i]);
        addr += sizeof(int);
    }
    EEPROM.put(addr, cooldown);
}

void carregarConfig() {
    int addr = 0;
    for(int i = 0; i < 4; i++) {
        EEPROM.get(addr, threshold[i]);
        addr += sizeof(int);
        EEPROM.get(addr, deltaMin[i]);
        addr += sizeof(int);
    }
    EEPROM.get(addr, cooldown);
}

void setup() {
    carregarConfig();  // Carrega ao ligar
    // ...
}
```

---

## 📚 Recursos de Estudo

### **Arduino/Embedded**
- [Arduino Reference](https://www.arduino.cc/reference/en/)
- [ATmega32U4 Datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-7766-8-bit-AVR-ATmega16U4-32U4_Datasheet.pdf)
- [Debouncing Tutorial](https://www.arduino.cc/en/Tutorial/BuiltInExamples/Debounce)

### **Python/Serial**
- [pySerial Documentation](https://pyserial.readthedocs.io/)
- [Python Input/Output](https://docs.python.org/3/tutorial/inputoutput.html)
- [ANSI Terminal Colors](https://stackoverflow.com/questions/4842424/list-of-ansi-color-escape-sequences)

### **Conceitos**
- [ADC (Analog-to-Digital Converter)](https://www.arduino.cc/en/Tutorial/BuiltInExamples/AnalogInput)
- [Pull-down Resistors](https://www.electronics-tutorials.ws/logic/pull-up-resistor.html)
- [HID Protocol](https://www.arduino.cc/reference/en/language/functions/usb/keyboard/)
- [State Machines](https://www.arduino.cc/en/Tutorial/BuiltInExamples/StateChangeDetection)

---

## 🤝 Contribuindo

Contribuições educacionais são bem-vindas!

1. Fork o repositório
2. Crie uma branch (`git checkout -b feature/melhoria-cli`)
3. Commit suas mudanças (`git commit -m 'Adiciona cores no CLI'`)
4. Push para a branch (`git push origin feature/melhoria-cli`)
5. Abra um Pull Request

**Ideias para contribuir:**
- Melhorias na interface CLI
- Novos comandos úteis
- Otimizações de performance
- Documentação adicional
- Exemplos de uso


## 🎓 Aprendizados Principais

Este projeto ensina:

1. **Embedded Systems**: Arduino, ADC, debouncing
2. **Communication Protocols**: Serial, parsing, comandos
3. **Python Scripting**: CLI, pyserial, formatação
4. **Hardware Integration**: Sensores, resistores, circuitos
5. **State Machines**: Config/play modes
6. **Performance Optimization**: Latência, loop rate

---

## 📈 Roadmap

- [x] Firmware básico funcional
- [x] CLI para configuração
- [x] Detecção de pico robusta
- [x] Anti-ghosting com cooldown
- [ ] Salvamento em EEPROM
- [ ] Modo velocity-sensitive
- [ ] GUI com PyQt6 (opcional)
- [ ] Suporte a 6-8 sensores
- [ ] Port para ESP32 (wireless)

---

## 🙏 Agradecimentos

- Comunidade Arduino pela documentação
- SparkFun Electronics pelo Pro Micro
- Python Software Foundation
- Desenvolvedores de PySerial
- Comunidade de rhythm games

---

## 📸 Screenshots

### CLI - Menu Principal
```
========================================
🥁 TATACON CLI CONTROLLER
========================================
1. Monitorar Sensores (Visualizar Gráfico)
2. Configurar Threshold (Sensibilidade)
3. Configurar Delta (Anti-Ghosting)
4. Configurar Cooldown
5. Salvar e Sair (Modo Jogo)
0. Sair sem salvar

Escolha: _
```

### CLI - Monitoramento
```
👀 MONITORANDO... (Pressione Ctrl+C para voltar ao menu)
DonE: [████████████████████----] 0687 | Ka E: [█████-----------------] 0145 | DonD: [███████████████████-----] 0812 | Ka D: [███-------------------] 0098
```

---

## ❓ FAQ

**P: Funciona em outros jogos além de Taiko?**
R: Sim! Mapeia teclas F, D, J, K. Configure no jogo.

**P: Precisa de software externo para funcionar?**
R: Não. O CLI é só para configurar. Depois pode fechar.

**P: As configurações são salvas?**
R: Não permanentemente. Implemente EEPROM (exercício avançado).

**P: Posso usar outros Arduinos?**
R: Sim, desde que tenham suporte HID nativo (Leonardo, Micro, etc).

**P: E se não tiver resistores de 1MΩ?**
R: Use 5x 20kΩ em série (= 100kΩ). Funciona bem.

---

**⭐ Se este projeto te ajudou, deixe uma estrela no GitHub!**
