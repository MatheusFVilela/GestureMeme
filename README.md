# GestureMeme 🤖🖐️

**Reconhecimento de gestos e expressões faciais utilizando Python, OpenCV e MediaPipe.**

O GestureMeme é um projeto desenvolvido em Python que utiliza visão computacional para detectar e rastrear movimentos das mãos e características faciais em tempo real através de uma webcam.

O objetivo é desenvolver uma aplicação capaz de interpretar gestos manuais e expressões faciais, criando possibilidades de interação entre pessoas e o computador de maneira intuitiva.

---

## 🎯 Objetivo do Projeto

Desenvolver um sistema de visão computacional que consiga identificar gestos das mãos e expressões faciais em tempo real, utilizando tecnologias de inteligência artificial e processamento de imagens.

O projeto busca explorar novas formas de interação humano-computador por meio de movimentos e expressões naturais.

## 🚀 Funcionalidades

### Implementadas

- [x] Captura de vídeo em tempo real pela webcam.
- [x] Detecção de até duas mãos simultaneamente.
- [x] Rastreamento dos 21 pontos de referência de cada mão.
- [x] Detecção facial em tempo real.
- [x] Rastreamento dos pontos faciais utilizando MediaPipe.
- [x] Exibição visual dos resultados utilizando OpenCV.
- [x] Integração entre detecção de mãos e rosto.

### Em desenvolvimento

- [ ] Reconhecimento de gestos manuais (joinha, paz, mão aberta e punho fechado).
- [ ] Reconhecimento de expressões faciais.
- [ ] Identificação de sorrisos, piscadas e movimentos da boca.
- [ ] Integração entre gestos manuais e expressões faciais.
- [ ] Desenvolvimento de interações personalizadas.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python 3.11 | Linguagem de programação |
| MediaPipe 0.10.21 | Detecção e rastreamento de mãos e rosto |
| OpenCV | Captura e processamento de imagens |
| NumPy | Manipulação de dados e imagens |

## 📂 Estrutura do Projeto

```text
GestureMeme/
│
├── .venv/
│
├── Webcam.py
│
├── hand_landmarker.task
│
├── face_landmarker.task
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

## ⚙️ Instalação e Configuração

### 1. Pré-requisitos

- Python 3.11 instalado.
- Git instalado.
- Webcam conectada ao computador.

### 2. Clonar o repositório

```bash
git clone https://github.com/MatheusFVilela/GestureMeme.git
```

Entre na pasta:

```bash
cd GestureMeme
```

### 3. Criar ambiente virtual

```bash
py -3.11 -m venv .venv
```

### 4. Ativar o ambiente virtual (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 6. Modelos do MediaPipe

O projeto utiliza dois modelos:

- `hand_landmarker.task`
- `face_landmarker.task`

Os arquivos devem estar na pasta principal do projeto, junto ao `Webcam.py`.

### 7. Executar o projeto

```bash
python Webcam.py
```

Após executar, a webcam será inicializada e o sistema começará a detectar mãos e rosto em tempo real.

Para encerrar a aplicação, pressione `ESC`.

## 🧠 Como funciona?

O GestureMeme utiliza os recursos de visão computacional do MediaPipe para identificar pontos de referência nas imagens capturadas pela webcam.

**Detecção das mãos:** o Hand Landmarker identifica até duas mãos e rastreia 21 pontos de referência em cada uma, permitindo analisar posições e movimentos.

**Detecção facial:** o Face Landmarker identifica os pontos de referência do rosto, permitindo acompanhar características e movimentos faciais.

**Processamento visual:** o OpenCV realiza a captura dos frames, conversão de cores e exibição das informações detectadas.

## 📌 Próximas etapas

O desenvolvimento do GestureMeme será dividido em etapas:

1. Implementação da detecção de mãos.
2. Implementação da detecção facial.
3. Reconhecimento de gestos manuais.
4. Reconhecimento de expressões faciais.
5. Integração dos sistemas.
6. Desenvolvimento de interações inteligentes.

## 👨‍💻 Desenvolvedor

**MatheusFVilela**

Projeto desenvolvido para fins acadêmicos e de aprendizado, com foco em Python, inteligência artificial, visão computacional e interação humano-computador.

## 🔗 Repositório

[GitHub - GestureMeme](https://github.com/MatheusFVilela/GestureMeme)

---

**GestureMeme — Transformando gestos e expressões em interação.** 🖐️🤖
