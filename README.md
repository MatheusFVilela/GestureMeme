# 🎭 GestureMeme

**Aplicação desktop de visão computacional em tempo real que reconhece gestos manuais e expressões faciais para disparar memes em vídeo e imagem.**

Desenvolvido em Python com **MediaPipe**, **OpenCV** e **CustomTkinter**, o GestureMeme combina rastreamento espacial de mãos e rosto com uma interface gráfica moderna e personalizável.

> 💡 **Demonstração:** *(Adicione aqui um GIF ou print da tela do programa rodando com um meme ativo — isso aumenta muito o interesse de recrutadores!)*

---

## 🚀 Funcionalidades

### Implementadas
- [x] **Interface Gráfica Moderna (Dark/Light):** Painel interativo construído com CustomTkinter, monitoramento em tempo real e controles de câmera.
- [x] **Detecção Simultânea de Mãos e Rosto:** Rastreamento de até 2 mãos (21 landmarks cada) e pontos de referência faciais via MediaPipe Tasks API.
- [x] **Reconhecimento de Gestos em Tempo Real:**
  - 👍 **Joinha:** Análise geométrica das articulações dos dedos.
  - 👃 **Mão no nariz:** Cálculo de distância euclidiana proporcional à largura do rosto.
  - 🤔 **Mão na bochecha:** Detecção de proximidade nas regiões faciais esquerda e direita.
- [x] **Sobreposição Dinâmica de Mídias:** Reprodução automática de vídeos (`.mp4`) e imagens (`.jpg`/`.png`) diretamente no feed da webcam ao detectar cada gesto.
- [x] **Persistência de Configurações (`config.json`):** Tela dedicada para configurar índice da webcam, resolução, espelhamento, sensibilidade dos gestos e seleção personalizada de arquivos de mídia.

### Próximos Passos (Roadmap)
- [ ] Reprodução sincronizada do áudio dos vídeos de meme.
- [ ] Novos gestos configuráveis pelo usuário diretamente pela interface.
- [ ] Integração como câmera virtual (OBS/Discord/Zoom).

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Aplicação no Projeto |
| :--- | :--- |
| **Python 3.11+** | Linguagem base e lógica de controle |
| **MediaPipe** | Modelos `HandLandmarker` e `FaceLandmarker` para visão computacional |
| **OpenCV** | Captura de vídeo, renderização de landmarks e sobreposição de frames |
| **CustomTkinter** | Interface gráfica desktop responsiva |
| **Pillow (PIL)** | Conversão de frames para exibição na UI |

---

## 📂 Arquitetura do Projeto

```text
GestureMeme/
├── Interface.py            # Interface gráfica, navegação e gerenciamento de estado
├── Webcam.py               # Motor de captura, inferência MediaPipe e lógica geométrica dos gestos
├── config.json             # Persistência das preferências do usuário
├── hand_landmarker.task    # Modelo pré-treinado de detecção de mãos
├── face_landmarker.task    # Modelo pré-treinado de detecção facial
├── videos/                 # Vídeos acionados pelos gestos
├── imagens/                # Imagens de fallback/apoio dos memes
├── requirements.txt        # Dependências do projeto
└── README.md

⚙️ Instalação e Execução
1. Clonar o repositório
Bash
git clone [https://github.com/MatheusFVilela/GestureMeme.git](https://github.com/MatheusFVilela/GestureMeme.git)
cd GestureMeme

2. Criar e ativar o ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

3. Instalar as dependências
Bash
pip install -r requirements.txt

4. Executar a aplicação
Bash
python Interface.py

👨‍💻 Autor
Matheus F. Vilela
GitHub: @MatheusFVilela
