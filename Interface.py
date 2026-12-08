import json
import os
import customtkinter as ctk
import cv2
from PIL import Image
from Webcam import CameraGesture

from tkinter import filedialog

CONFIG_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "config.json"
)


def carregar_configuracoes():
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


config = carregar_configuracoes()



ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("GestureMeme")
app.geometry("1280x800")
app.minsize(1000, 650)
app.configure(fg_color="#313338")

camera = CameraGesture()
camera_ativa = False
imagem_tk = None

after_id = None


FUNDO = "#313338"
SIDEBAR = "#1E1F22"
PAINEL = "#2B2D31"
PAINEL_CLARO = "#383A40"
ROXO = "#5865F2"
TEXTO = "#F2F3F5"
CINZA = "#B5BAC1"
VERDE = "#23A55A"
VERMELHO = "#DA373C"



app.grid_columnconfigure(0, weight=0)
app.grid_columnconfigure(1, weight=1)
app.grid_columnconfigure(2, weight=0)

app.grid_rowconfigure(0, weight=0)
app.grid_rowconfigure(1, weight=1)
app.grid_rowconfigure(2, weight=0)



topo = ctk.CTkFrame(
    app,
    fg_color=PAINEL,
    corner_radius=0,
    height=65
)
topo.grid(row=0, column=0, columnspan=3, sticky="ew")
topo.grid_propagate(False)

ctk.CTkLabel(
    topo,
    text="🎭  GestureMeme",
    font=("Arial", 24, "bold"),
    text_color=TEXTO
).pack(side="left", padx=25, pady=15)

ctk.CTkLabel(
    topo,
    text="Transforme seus gestos em memes!",
    font=("Arial", 13),
    text_color=CINZA
).pack(side="right", padx=25)



menu = ctk.CTkFrame(
    app,
    fg_color=SIDEBAR,
    corner_radius=0,
    width=200
)
menu.grid(row=1, column=0, sticky="nsew")
menu.grid_propagate(False)

ctk.CTkLabel(
    menu,
    text="MENU",
    font=("Arial", 12, "bold"),
    text_color=CINZA
).pack(anchor="w", padx=20, pady=(30, 15))


def item_menu(texto, pagina, selecionado=False):
    cor = "#404249" if selecionado else SIDEBAR

    botao = ctk.CTkButton(
        menu,
        text=texto,
        font=("Arial", 15),
        text_color=TEXTO,
        fg_color=cor,
        hover_color="#404249",
        anchor="w",
        height=42,
        corner_radius=8,
        command=lambda: mostrar_pagina(pagina)
    )
    botao.pack(fill="x", padx=12, pady=4)

item_menu("⌂   Início", "inicio", True)
item_menu("📷   Webcam", "webcam")
item_menu("🎭   Gestos", "gestos")
item_menu("⚙   Configurações", "configuracoes")

ctk.CTkLabel(
    menu,
    text="GESTUREMEME",
    font=("Arial", 11, "bold"),
    text_color=CINZA
).pack(anchor="w", padx=20, pady=(35, 10))

ctk.CTkLabel(
    menu,
    text="Versão 1.0",
    font=("Arial", 12),
    text_color="#72767D"
).pack(anchor="w", padx=20)



centro = ctk.CTkFrame(
    app,
    fg_color=FUNDO,
    corner_radius=0
)
centro.grid(row=1, column=1, sticky="nsew", padx=15, pady=15)

centro.grid_rowconfigure(1, weight=1)
centro.grid_columnconfigure(0, weight=1)

ctk.CTkLabel(
    centro,
    text="Painel de visualização",
    font=("Arial", 21, "bold"),
    text_color=TEXTO
).grid(row=0, column=0, sticky="w", pady=(5, 15))

painel_webcam = ctk.CTkFrame(
    centro,
    fg_color=PAINEL,
    corner_radius=12
)
painel_webcam.grid(row=1, column=0, sticky="nsew")

painel_webcam.grid_rowconfigure(0, weight=1)
painel_webcam.grid_columnconfigure(0, weight=1)

tela_webcam = ctk.CTkLabel(
    painel_webcam,
    text="📷\n\nSua webcam aparecerá aqui\n\nClique em INICIAR para começar",
    font=("Arial", 20),
    text_color=CINZA,
    fg_color=PAINEL_CLARO,
    corner_radius=10
)
tela_webcam.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=12,
    pady=12
)



lateral = ctk.CTkFrame(
    app,
    fg_color=SIDEBAR,
    corner_radius=0,
    width=255
)
lateral.grid(row=1, column=2, sticky="nsew")
lateral.grid_propagate(False)

ctk.CTkLabel(
    lateral,
    text="GESTOS DISPONÍVEIS",
    font=("Arial", 14, "bold"),
    text_color=TEXTO
).pack(anchor="w", padx=18, pady=(30, 20))


def cartao_gesto(emoji, nome, descricao):
    cartao = ctk.CTkFrame(
        lateral,
        fg_color=PAINEL,
        corner_radius=9
    )
    cartao.pack(fill="x", padx=12, pady=5)

    ctk.CTkLabel(
        cartao,
        text=f"{emoji}  {nome}",
        font=("Arial", 15, "bold"),
        text_color=TEXTO
    ).pack(anchor="w", padx=12, pady=(10, 2))

    ctk.CTkLabel(
        cartao,
        text=descricao,
        font=("Arial", 11),
        text_color=CINZA
    ).pack(anchor="w", padx=12, pady=(0, 10))


cartao_gesto("👍", "Joinha", "Reproduz o meme do joinha")
cartao_gesto("👃", "Mão no nariz", "Reproduz o meme do nariz")
cartao_gesto("🤔", "Mão na bochecha", "Reproduz o meme da bochecha")


ctk.CTkLabel(
    lateral,
    text="MONITORAMENTO",
    font=("Arial", 14, "bold"),
    text_color=TEXTO
).pack(anchor="w", padx=18, pady=(25, 12))

status = ctk.CTkLabel(
    lateral,
    text="● Sistema parado",
    font=("Arial", 13, "bold"),
    text_color="#F0C674"
)
status.pack(anchor="w", padx=18, pady=8)

info_maos = ctk.CTkLabel(
    lateral,
    text="Mãos detectadas: 0",
    font=("Arial", 12),
    text_color=CINZA
)
info_maos.pack(anchor="w", padx=18, pady=5)

info_rostos = ctk.CTkLabel(
    lateral,
    text="Rostos detectados: 0",
    font=("Arial", 12),
    text_color=CINZA
)
info_rostos.pack(anchor="w", padx=18, pady=5)

info_gesto = ctk.CTkLabel(
    lateral,
    text="Gesto: Nenhum",
    font=("Arial", 12),
    text_color=CINZA,
    wraplength=210
)
info_gesto.pack(anchor="w", padx=18, pady=8)




pagina_config = ctk.CTkScrollableFrame(
    app,
    fg_color=FUNDO,
    corner_radius=0
)

pagina_config.grid(
    row=1,
    column=1,
    columnspan=2,
    sticky="nsew",
    padx=20,
    pady=15
)

pagina_config.grid_remove()

ctk.CTkLabel(
    pagina_config,
    text="⚙ Configurações",
    font=("Arial", 25, "bold"),
    text_color=TEXTO
).pack(anchor="w", padx=15, pady=(10, 5))

ctk.CTkLabel(
    pagina_config,
    text="Personalize o funcionamento do GestureMeme",
    font=("Arial", 13),
    text_color=CINZA
).pack(anchor="w", padx=15, pady=(0, 20))


def titulo_config(texto):
    ctk.CTkLabel(
        pagina_config,
        text=texto,
        font=("Arial", 17, "bold"),
        text_color=TEXTO
    ).pack(anchor="w", padx=15, pady=(15, 8))


def opcao_config(texto):
    ctk.CTkLabel(
        pagina_config,
        text=texto,
        font=("Arial", 13),
        text_color=CINZA
    ).pack(anchor="w", padx=18, pady=(8, 3))




titulo_config("📷 Câmera")

camera_cfg = config.get("camera", {})

opcao_config("Índice da webcam")

camera_var = ctk.StringVar(
    value=str(camera_cfg.get("indice", 0))
)

ctk.CTkOptionMenu(
    pagina_config,
    values=["0", "1", "2", "3"],
    variable=camera_var,
    width=180
).pack(anchor="w", padx=18)

opcao_config("Resolução")

resolucao_var = ctk.StringVar(
    value=f'{camera_cfg.get("largura", 640)}x{camera_cfg.get("altura", 480)}'
)

ctk.CTkOptionMenu(
    pagina_config,
    values=["640x480", "1280x720", "1920x1080"],
    variable=resolucao_var,
    width=180
).pack(anchor="w", padx=18)

espelhada_var = ctk.BooleanVar(
    value=camera_cfg.get("espelhada", True)
)

ctk.CTkSwitch(
    pagina_config,
    text="Espelhar imagem da webcam",
    variable=espelhada_var
).pack(anchor="w", padx=18, pady=12)



titulo_config("🎭 Reconhecimento de gestos")

gestos_cfg = config.get("gestos", {})

joinha_var = ctk.BooleanVar(
    value=gestos_cfg.get("joinha", True)
)

nariz_var = ctk.BooleanVar(
    value=gestos_cfg.get("nariz", True)
)

bochecha_var = ctk.BooleanVar(
    value=gestos_cfg.get("bochecha", True)
)

ctk.CTkSwitch(
    pagina_config,
    text="Ativar gesto de joinha",
    variable=joinha_var
).pack(anchor="w", padx=18, pady=7)

ctk.CTkSwitch(
    pagina_config,
    text="Ativar gesto de mão no nariz",
    variable=nariz_var
).pack(anchor="w", padx=18, pady=7)

ctk.CTkSwitch(
    pagina_config,
    text="Ativar gesto de mão na bochecha",
    variable=bochecha_var
).pack(anchor="w", padx=18, pady=7)

opcao_config("Sensibilidade")

sensibilidade_var = ctk.DoubleVar(
    value=gestos_cfg.get("sensibilidade", 0.20)
)

ctk.CTkSlider(
    pagina_config,
    from_=0.05,
    to=0.50,
    variable=sensibilidade_var,
    width=300
).pack(anchor="w", padx=18, pady=8)




titulo_config("🎬 Memes e mídias")

memes_cfg = config.get("memes", {})

video_nariz_var = ctk.StringVar(
    value=os.path.join("videos", "gato_dancando.mp4")
)

video_bochecha_var = ctk.StringVar(
    value=os.path.join("videos", "Risa.mp4")
)

video_joinha_var = ctk.StringVar(
    value=os.path.join("videos", "patixa.mp4")
)


def escolher_arquivo(variavel, tipos):
    caminho = filedialog.askopenfilename(filetypes=tipos)

    if caminho:
        variavel.set(caminho)


tipos_video = [
    ("Vídeos", "*.mp4 *.avi *.mov"),
    ("Todos os arquivos", "*.*")
]

tipos_imagem = [
    ("Imagens", "*.jpg *.jpeg *.png"),
    ("Todos os arquivos", "*.*")
]


def campo_midia(nome, variavel, tipos):
    opcao_config(nome)

    linha = ctk.CTkFrame(
        pagina_config,
        fg_color="transparent"
    )
    linha.pack(fill="x", padx=18, pady=4)

    ctk.CTkEntry(
        linha,
        textvariable=variavel
    ).pack(side="left", fill="x", expand=True, padx=(0, 8))

    ctk.CTkButton(
        linha,
        text="Procurar",
        width=100,
        command=lambda: escolher_arquivo(variavel, tipos)
    ).pack(side="right")


campo_midia("Vídeo do joinha", video_joinha_var, tipos_video)
campo_midia("Vídeo do nariz", video_nariz_var, tipos_video)
campo_midia("Vídeo da bochecha", video_bochecha_var, tipos_video)




titulo_config("🎨 Aparência")

aparencia_cfg = config.get("aparencia", {})

tema_var = ctk.StringVar(
    value=aparencia_cfg.get("tema", "dark")
)

ctk.CTkOptionMenu(
    pagina_config,
    values=["dark", "light", "system"],
    variable=tema_var,
    width=180
).pack(anchor="w", padx=18)

cor_var = ctk.StringVar(
    value=aparencia_cfg.get("cor", "roxo")
)

ctk.CTkOptionMenu(
    pagina_config,
    values=["roxo", "azul", "verde"],
    variable=cor_var,
    width=180
).pack(anchor="w", padx=18, pady=8)




titulo_config("🔊 Áudio")

audio_cfg = config.get("audio", {})

audio_var = ctk.BooleanVar(
    value=audio_cfg.get("ativado", True)
)

ctk.CTkSwitch(
    pagina_config,
    text="Ativar áudio dos vídeos (configuração salva)",
    variable=audio_var
).pack(anchor="w", padx=18, pady=8)

volume_var = ctk.IntVar(
    value=audio_cfg.get("volume", 80)
)

opcao_config("Volume")

ctk.CTkSlider(
    pagina_config,
    from_=0,
    to=100,
    variable=volume_var,
    width=300
).pack(anchor="w", padx=18, pady=8)




def salvar_configuracoes():
    resolucao = resolucao_var.get().split("x")

    novas_configuracoes = {
        "camera": {
            "indice": int(camera_var.get()),
            "largura": int(resolucao[0]),
            "altura": int(resolucao[1]),
            "espelhada": espelhada_var.get()
        },
        "gestos": {
            "joinha": joinha_var.get(),
            "nariz": nariz_var.get(),
            "bochecha": bochecha_var.get(),
            "sensibilidade": round(sensibilidade_var.get(), 2)
        },
        "memes": {
            "tempo_imagem": memes_cfg.get("tempo_imagem", 3),
            "video_joinha": video_joinha_var.get(),
            "video_nariz": video_nariz_var.get(),
            "video_bochecha": video_bochecha_var.get()
        },
        "audio": {
            "ativado": audio_var.get(),
            "volume": volume_var.get()
        },
        "aparencia": {
            "tema": tema_var.get(),
            "cor": cor_var.get()
        }
    }

    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as arquivo:
            json.dump(
                novas_configuracoes,
                arquivo,
                indent=4,
                ensure_ascii=False
            )

        mensagem_salvar.configure(
            text="Configurações salvas com sucesso!",
            text_color=VERDE
        )

      
        ctk.set_appearance_mode(tema_var.get())

    except Exception as erro:
        mensagem_salvar.configure(
            text=f"Erro ao salvar: {erro}",
            text_color=VERMELHO
        )


ctk.CTkButton(
    pagina_config,
    text="SALVAR ALTERAÇÕES",
    width=220,
    height=45,
    fg_color=ROXO,
    hover_color="#4752C4",
    font=("Arial", 14, "bold"),
    command=salvar_configuracoes
).pack(anchor="w", padx=18, pady=25)

mensagem_salvar = ctk.CTkLabel(
    pagina_config,
    text="",
    font=("Arial", 12)
)
mensagem_salvar.pack(anchor="w", padx=18, pady=(0, 20))




def mostrar_pagina(pagina):
    if pagina == "configuracoes":
        centro.grid_remove()
        lateral.grid_remove()
        pagina_config.grid()
    else:
        pagina_config.grid_remove()
        centro.grid()
        lateral.grid()

        if pagina == "webcam":
            status.configure(text="● Página da webcam")
        elif pagina == "gestos":
            status.configure(text="● Página de gestos")
        else:
            status.configure(text="● Sistema pronto")



barra_inferior = ctk.CTkFrame(
    app,
    fg_color=PAINEL,
    corner_radius=0,
    height=85
)
barra_inferior.grid(
    row=2,
    column=0,
    columnspan=3,
    sticky="ew"
)
barra_inferior.grid_propagate(False)

area_botoes = ctk.CTkFrame(
    barra_inferior,
    fg_color="transparent"
)
area_botoes.pack(expand=True)



def atualizar_camera():
    global imagem_tk, camera_ativa, after_id

    if not camera_ativa:
        return

    try:
        frame, maos, rostos, gesto = camera.atualizar()

        if frame is None:
            after_id = app.after(15, atualizar_camera)
            return

        largura = tela_webcam.winfo_width() - 24
        altura = tela_webcam.winfo_height() - 24

        if largura > 50 and altura > 50:
            proporcao = min(
                largura / frame.shape[1],
                altura / frame.shape[0]
            )
            novo_tamanho = (
                max(1, int(frame.shape[1] * proporcao)),
                max(1, int(frame.shape[0] * proporcao))
            )
        else:
            novo_tamanho = (640, 480)

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        imagem = Image.fromarray(frame_rgb).resize(novo_tamanho)

        imagem_tk = ctk.CTkImage(
            light_image=imagem,
            dark_image=imagem,
            size=novo_tamanho
        )

        tela_webcam.configure(
            image=imagem_tk,
            text=""
        )

        info_maos.configure(text=f"Mãos detectadas: {maos}")
        info_rostos.configure(text=f"Rostos detectados: {rostos}")
        info_gesto.configure(text=f"Gesto: {gesto}")

        after_id = app.after(15, atualizar_camera)

    except Exception as erro:
        parar()
        status.configure(
            text="● Erro na câmera",
            text_color="#FF7777"
        )
        print("Erro na câmera:", erro)

def iniciar():
    global camera_ativa

    if camera_ativa:
        return

    try:
        camera.iniciar()
        camera_ativa = True

        status.configure(
            text="● Câmera ativa",
            text_color=VERDE
        )

        atualizar_camera()

    except Exception as erro:
        status.configure(
            text="● Erro ao iniciar",
            text_color="#FF7777"
        )

        print("Erro ao iniciar:", erro)


def parar():
    global camera_ativa, imagem_tk, after_id

    camera_ativa = False

    if after_id is not None:
        app.after_cancel(after_id)
        after_id = None

    camera.parar()

    tela_webcam.configure(
        image=None,
        text="📷\n\nCâmera desligada"
    )

    imagem_tk = None

    info_maos.configure(text="Mãos detectadas: 0")
    info_rostos.configure(text="Rostos detectados: 0")
    info_gesto.configure(text="Gesto: Nenhum")

    status.configure(
        text="● Sistema parado",
        text_color="#F0C674"
    )


def sair():
    parar()
    app.quit()
    app.destroy()


ctk.CTkButton(
    area_botoes,
    text="▶  INICIAR",
    width=160,
    height=45,
    fg_color=ROXO,
    hover_color="#4752C4",
    font=("Arial", 14, "bold"),
    command=iniciar
).pack(side="left", padx=10)

ctk.CTkButton(
    area_botoes,
    text="■  PARAR",
    width=160,
    height=45,
    fg_color="#4E5058",
    hover_color="#3C3E44",
    font=("Arial", 14, "bold"),
    command=parar
).pack(side="left", padx=10)

ctk.CTkButton(
    area_botoes,
    text="✕  SAIR",
    width=160,
    height=45,
    fg_color=VERMELHO,
    hover_color="#A12D31",
    font=("Arial", 14, "bold"),
    command=sair
).pack(side="left", padx=10)


app.protocol("WM_DELETE_WINDOW", sair)
app.mainloop()
