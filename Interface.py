
import customtkinter as ctk
import cv2
from PIL import Image
from Webcam import CameraGesture


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("GestureMeme")
app.geometry("1100x700")
app.minsize(900, 600)

FUNDO = "#171923"
PAINEL = "#222635"
DESTAQUE = "#6655D9"

app.configure(fg_color=FUNDO)

camera = CameraGesture()
camera_ativa = False
imagem_tk = None


titulo = ctk.CTkLabel(
    app,
    text="GestureMeme",
    font=("Arial", 32, "bold"),
    text_color="white"
)
titulo.pack(pady=(10, 3))

subtitulo = ctk.CTkLabel(
    app,
    text="Transforme seus gestos em memes!",
    font=("Arial", 15),
    text_color="#A5A9B8"
)
subtitulo.pack(pady=(0, 8))


principal = ctk.CTkFrame(app, fg_color=FUNDO)
principal.pack(fill="both", expand=True, padx=25, pady=5)

principal.grid_columnconfigure(0, weight=3)
principal.grid_columnconfigure(1, weight=1)
principal.grid_rowconfigure(0, weight=1)


painel_webcam = ctk.CTkFrame(
    principal,
    fg_color=PAINEL,
    corner_radius=15
)
painel_webcam.grid(
    row=0, column=0,
    sticky="nsew",
    padx=(0, 12),
    pady=5
)

titulo_webcam = ctk.CTkLabel(
    painel_webcam,
    text="VISUALIZAÇÃO DA WEBCAM",
    font=("Arial", 16, "bold")
)
titulo_webcam.pack(pady=20)

tela_webcam = ctk.CTkLabel(
    painel_webcam,
    text="📷\n\nA webcam aparecerá aqui",
    font=("Arial", 22),
    text_color="#A5A9B8",
    fg_color="#303647",
    corner_radius=12
)
tela_webcam.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 20)
)


painel_lateral = ctk.CTkFrame(
    principal,
    fg_color=PAINEL,
    corner_radius=15
)
painel_lateral.grid(
    row=0, column=1,
    sticky="nsew",
    padx=(12, 0),
    pady=5
)

ctk.CTkLabel(
    painel_lateral,
    text="GESTOS DISPONÍVEIS",
    font=("Arial", 16, "bold")
).pack(pady=(25, 20))

gestos = [
    ("👍", "Joinha"),
    ("👃", "Mão no nariz"),
    ("🤔", "Mão na bochecha")
]

for emoji, nome in gestos:
    ctk.CTkLabel(
        painel_lateral,
        text=f"{emoji}  {nome}",
        font=("Arial", 16),
        fg_color="#303647",
        corner_radius=10,
        height=55
    ).pack(fill="x", padx=15, pady=7)


status = ctk.CTkLabel(
    painel_lateral,
    text="Sistema parado",
    font=("Arial", 14),
    text_color="#F0C674"
)
status.pack(pady=(25, 15))

info_maos = ctk.CTkLabel(
    painel_lateral,
    text="Mãos detectadas: 0",
    font=("Arial", 13)
)
info_maos.pack(pady=5)

info_rostos = ctk.CTkLabel(
    painel_lateral,
    text="Rostos detectados: 0",
    font=("Arial", 13)
)
info_rostos.pack(pady=5)

info_gesto = ctk.CTkLabel(
    painel_lateral,
    text="Gesto: Nenhum",
    font=("Arial", 13),
    wraplength=180
)
info_gesto.pack(pady=10)


def atualizar_camera():
    global imagem_tk, camera_ativa

    if not camera_ativa:
        return

    try:
        frame, maos, rostos, gesto = camera.atualizar()

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        imagem = Image.fromarray(frame_rgb)

        imagem_tk = ctk.CTkImage(
            light_image=imagem,
            dark_image=imagem,
            size=(640, 480)
        )

        tela_webcam.configure(
            image=imagem_tk,
            text=""
        )

        info_maos.configure(
            text=f"Mãos detectadas: {maos}"
        )

        info_rostos.configure(
            text=f"Rostos detectados: {rostos}"
        )

        info_gesto.configure(
            text=f"Gesto: {gesto}"
        )

        app.after(15, atualizar_camera)

    except Exception as erro:
        parar()
        status.configure(
            text=f"Erro: {erro}",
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
            text="Câmera ativa",
            text_color="#70D6A0"
        )

        atualizar_camera()

    except Exception as erro:
        status.configure(
            text=f"Erro: {erro}",
            text_color="#FF7777"
        )
        print("Erro ao iniciar:", erro)


def parar():
    global camera_ativa, imagem_tk

    camera_ativa = False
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
        text="Sistema parado",
        text_color="#F0C674"
    )


def sair():
    parar()
    app.destroy()


botoes = ctk.CTkFrame(
    app,
    fg_color="transparent",
    height=65
)
botoes.pack(side="bottom", fill="x", pady=5)
botoes.pack_propagate(False)

ctk.CTkButton(
    botoes,
    text="▶  INICIAR",
    width=160,
    height=45,
    fg_color=DESTAQUE,
    hover_color="#5141B5",
    command=iniciar
).pack(side="left", padx=10)

ctk.CTkButton(
    botoes,
    text="■  PARAR",
    width=160,
    height=45,
    fg_color="#44495A",
    hover_color="#353A49",
    command=parar
).pack(side="left", padx=10)

ctk.CTkButton(
    botoes,
    text="✕  SAIR",
    width=160,
    height=45,
    fg_color="#B94350",
    hover_color="#963541",
    command=sair
).pack(side="left", padx=10)


app.protocol("WM_DELETE_WINDOW", sair)
app.mainloop()
