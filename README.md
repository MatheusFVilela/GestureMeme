

https://github.com/user-attachments/assets/731aa8b7-6579-40c7-b65f-781e9e646b46

# 🎭 GestureMeme

**Aplicação desktop de visão computacional em tempo real que reconhece gestos manuais e expressões faciais para disparar memes em vídeo e imagem.**

Desenvolvido em Python com **MediaPipe, OpenCV e CustomTkinter**, o GestureMeme combina rastreamento espacial de mãos e rosto com uma interface gráfica moderna e personalizável, transformando movimentos naturais em interações divertidas.

---

## 🎥 Demonstração

<img width="300" height="564" alt="hand_tracking_3d_android_gpu gif" src="https://github.com/user-attachments/assets/b233a36d-c404-4a06-a8ab-aca08fc2ffdc" />

---

## 🚀 Funcionalidades

### Implementadas

- [x] **Interface gráfica moderna (Dark/Light):** painel interativo desenvolvido com CustomTkinter, monitoramento em tempo real e controles de câmera.
- [x] **Detecção simultânea de mãos e rosto:** rastreamento de até duas mãos, com 21 landmarks cada, e pontos de referência faciais utilizando a MediaPipe Tasks API.
- [x] **Reconhecimento de gestos em tempo real:**
  - 👍 **Joinha:** análise geométrica das articulações dos dedos.
  - 👃 **Mão no nariz:** cálculo da distância euclidiana proporcional à largura do rosto.
  - 🤔 **Mão na bochecha:** detecção de proximidade nas regiões laterais do rosto.
- [x] **Sobreposição dinâmica de mídias:** exibição automática de vídeos (`.mp4`) e imagens (`.jpg` e `.png`) sobre o feed da webcam de acordo com os gestos reconhecidos.
- [x] **Persistência de configurações (`config.json`):** gerenciamento das preferências do usuário, incluindo índice da webcam, resolução, espelhamento, sensibilidade dos gestos e seleção personalizada de mídias.

### Próximos passos

- [ ] Reprodução sincronizada do áudio dos vídeos de memes.
- [ ] Criação de novos gestos configuráveis diretamente pela interface.
- [ ] Integração com câmeras virtuais para utilização no OBS, Discord e Zoom.
- [ ] Ampliação das possibilidades de personalização das interações.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação no projeto |
|---|---|
| **Python 3.11+** | Linguagem principal e lógica da aplicação |
| **MediaPipe** | Detecção e rastreamento de mãos e rosto |
| **OpenCV** | Captura de vídeo, processamento de imagens e sobreposição de mídias |
| **CustomTkinter** | Desenvolvimento da interface gráfica desktop |
| **Pillow (PIL)** | Conversão e renderização de imagens na interface |
| **NumPy** | Manipulação de dados e operações matemáticas |

---

## 📂 Arquitetura do projeto

```text
GestureMeme/
│
├── Interface.py            # Interface gráfica, navegação e gerenciamento de estado
├── Webcam.py               # Captura de vídeo, MediaPipe e reconhecimento de gestos
├── config.json              # Persistência das configurações do usuário
│
├── hand_landmarker.task     # Modelo de detecção de mãos
├── face_landmarker.task     # Modelo de detecção facial
│
├── videos/                  # Vídeos de memes acionados pelos gestos
├── imagens/                 # Imagens utilizadas como memes e apoio visual
│
├── requirements.txt         # Dependências do projeto
├── .gitignore               # Arquivos ignorados pelo Git
└── README.md
```

---

## ⚙️ Instalação e execução

### 1. Pré-requisitos

- Python 3.11 ou superior.
- Git instalado.
- Webcam conectada ao computador.

### 2. Clonar o repositório

```bash
git clone https://github.com/MatheusFVilela/GestureMeme.git
```

Entre na pasta do projeto:

```bash
cd GestureMeme
```

### 3. Criar o ambiente virtual

```bash
py -3.11 -m venv .venv
```

### 4. Ativar o ambiente virtual (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 6. Verificar os modelos do MediaPipe

Certifique-se de que os seguintes arquivos estejam presentes na pasta principal do projeto:

- `hand_landmarker.task`
- `face_landmarker.task`

### 7. Executar a aplicação

```bash
python Interface.py
```

Após a execução, a interface gráfica será inicializada e permitirá configurar a webcam e acompanhar o reconhecimento de gestos em tempo real.

---

## 🧠 Como funciona?

O GestureMeme utiliza técnicas de visão computacional para interpretar informações capturadas pela webcam e transformá-las em interações multimídia.

**Detecção das mãos:** o MediaPipe Hand Landmarker identifica até duas mãos e rastreia 21 pontos de referência em cada uma, permitindo analisar posições e articulações.

**Detecção facial:** o MediaPipe Face Landmarker identifica pontos de referência do rosto, permitindo acompanhar regiões faciais e calcular distâncias entre a mão e o rosto.

**Reconhecimento de gestos:** a aplicação utiliza cálculos geométricos e distâncias proporcionais para identificar gestos específicos, como joinha e aproximação da mão ao nariz ou à bochecha.

**Processamento multimídia:** o OpenCV realiza a captura e o processamento dos frames, enquanto as mídias correspondentes aos gestos reconhecidos são exibidas na aplicação.

**Interface gráfica:** o CustomTkinter gerencia a interação com o usuário, permitindo controlar a câmera, personalizar configurações e acompanhar o funcionamento do sistema.

---

## 🔮 Próximas etapas de desenvolvimento

O desenvolvimento do GestureMeme busca ampliar as possibilidades de interação entre pessoas e computadores, explorando novas funcionalidades:

1. Implementação de novos gestos manuais.
2. Reconhecimento de expressões faciais.
3. Reprodução de áudio sincronizada com os vídeos.
4. Personalização de gestos e mídias pela interface.
5. Integração com plataformas de comunicação e streaming.
6. Desenvolvimento de uma câmera virtual.

---

## 👨‍💻 Desenvolvedor

**Matheus F. Vilela**

GitHub: [@MatheusFVilela](https://github.com/MatheusFVilela)

Projeto desenvolvido para fins acadêmicos e de aprendizado, com foco em Python, inteligência artificial, visão computacional e interação humano-computador.

---

## 🔗 Repositório

[GitHub - GestureMeme](https://github.com/MatheusFVilela/GestureMeme)

---

**GestureMeme — Transformando gestos em memes e interações em diversão.** 🎭🤖
