
import cv2
import mediapipe as mp
import time
import os
import math


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

VIDEOS_DIR = os.path.join(BASE_DIR, "videos")
IMAGENS_DIR = os.path.join(BASE_DIR, "imagens")

MIDIAS = {
    "nariz": {
        "video": os.path.join(VIDEOS_DIR, "gato_dancando.mp4"),
        "imagem": os.path.join(IMAGENS_DIR, "maria.jpg")
    },
    "bochecha": {
        "video": os.path.join(VIDEOS_DIR, "Risa.mp4"),
        "imagem": os.path.join(IMAGENS_DIR, "pensativo.jpg")
    },
    "joinha": {
        "video": os.path.join(VIDEOS_DIR, "patixa.mp4"),
        "imagem": os.path.join(IMAGENS_DIR, "tem pra todos.jpg")
    }
}


def distancia(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def reconhecer_joinha(hand):
    polegar_ponta = hand[4]
    polegar_ip = hand[3]
    polegar_mcp = hand[2]

    indicador_ponta = hand[8]
    indicador_pip = hand[6]

    medio_ponta = hand[12]
    medio_pip = hand[10]

    anelar_ponta = hand[16]
    anelar_pip = hand[14]

    mindinho_ponta = hand[20]
    mindinho_pip = hand[18]

    polegar_levantado = (
        polegar_ponta.y < polegar_ip.y < polegar_mcp.y
    )

    outros_dedos_dobrados = (
        indicador_ponta.y > indicador_pip.y and
        medio_ponta.y > medio_pip.y and
        anelar_ponta.y > anelar_pip.y and
        mindinho_ponta.y > mindinho_pip.y
    )

    return polegar_levantado and outros_dedos_dobrados


def identificar_gesto(hand_result, face_landmarks, w, h):
    if not hand_result.hand_landmarks or not face_landmarks:
        return None

    face = face_landmarks[0]

    face_left = int(face[234].x * w)
    face_right = int(face[454].x * w)
    largura_rosto = abs(face_right - face_left)

    if largura_rosto == 0:
        return None

    nariz = (
        int(face[1].x * w),
        int(face[1].y * h)
    )

    bochecha_esquerda = (
        int(face[123].x * w),
        int(face[123].y * h)
    )

    bochecha_direita = (
        int(face[352].x * w),
        int(face[352].y * h)
    )

    limite_nariz = largura_rosto * 0.20
    limite_bochecha = largura_rosto * 0.18

    for hand in hand_result.hand_landmarks:

        if reconhecer_joinha(hand):
            return "joinha"

        indicador = (
            int(hand[8].x * w),
            int(hand[8].y * h)
        )

        dist_nariz = distancia(indicador, nariz)

        if dist_nariz < limite_nariz:
            return "nariz"

        dist_esquerda = distancia(
            indicador, bochecha_esquerda
        )

        dist_direita = distancia(
            indicador, bochecha_direita
        )

        if min(dist_esquerda, dist_direita) < limite_bochecha:
            return "bochecha"

    return None


class CameraGesture:

    def __init__(self):
        self.cap = None
        self.hand_detector = None
        self.face_detector = None

        self.video_atual = None
        self.imagem_atual = None
        self.inicio_imagem = 0

        self.ultimo_gesto = None
        self.nome_gesto_atual = "Nenhum"

        self.start_time = time.monotonic()
        self.last_timestamp = -1

    def iniciar(self):
        if self.cap is not None:
            return

        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            self.cap.release()
            self.cap = None
            raise RuntimeError("Não foi possível abrir a webcam.")

        BaseOptions = mp.tasks.BaseOptions
        VisionRunningMode = mp.tasks.vision.RunningMode

        hand_options = mp.tasks.vision.HandLandmarkerOptions(
            base_options=BaseOptions(
                model_asset_path=os.path.join(
                    BASE_DIR, "hand_landmarker.task"
                )
            ),
            running_mode=VisionRunningMode.VIDEO,
            num_hands=2
        )

        face_options = mp.tasks.vision.FaceLandmarkerOptions(
            base_options=BaseOptions(
                model_asset_path=os.path.join(
                    BASE_DIR, "face_landmarker.task"
                )
            ),
            running_mode=VisionRunningMode.VIDEO,
            num_faces=1
        )

        try:
            self.hand_detector = (
                mp.tasks.vision.HandLandmarker.create_from_options(
                    hand_options
                )
            )

            self.face_detector = (
                mp.tasks.vision.FaceLandmarker.create_from_options(
                    face_options
                )
            )
        except Exception:
            self.parar()
            raise

        self.start_time = time.monotonic()
        self.last_timestamp = -1
        self.ultimo_gesto = None
        self.nome_gesto_atual = "Nenhum"

    def reproduzir_midia(self, gesto):
        if self.video_atual is not None:
            self.video_atual.release()
            self.video_atual = None

        self.imagem_atual = None
        self.nome_gesto_atual = gesto

        arquivos = MIDIAS[gesto]

        caminho_video = arquivos["video"]

        if os.path.exists(caminho_video):
            novo_video = cv2.VideoCapture(caminho_video)

            if novo_video.isOpened():
                self.video_atual = novo_video
            else:
                novo_video.release()
                print("Não foi possível abrir:", caminho_video)
        else:
            print("Vídeo não encontrado:", caminho_video)

        caminho_imagem = arquivos["imagem"]

        if os.path.exists(caminho_imagem):
            self.imagem_atual = cv2.imread(caminho_imagem)

            if self.imagem_atual is None:
                print("Não foi possível carregar:", caminho_imagem)
        else:
            print("Imagem não encontrada:", caminho_imagem)

        self.inicio_imagem = time.monotonic()

    def desenhar_midia(self, frame):
        conteudo = None
        h, w, _ = frame.shape

        if self.video_atual is not None:
            sucesso, video_frame = self.video_atual.read()

            if sucesso:
                conteudo = video_frame
            else:
                self.video_atual.release()
                self.video_atual = None
                self.inicio_imagem = time.monotonic()

        if conteudo is None and self.imagem_atual is not None:
            if time.monotonic() - self.inicio_imagem < 3:
                conteudo = self.imagem_atual
            else:
                self.imagem_atual = None

        if conteudo is not None:
            largura = min(320, w - 20)
            proporcao = largura / conteudo.shape[1]
            altura = int(conteudo.shape[0] * proporcao)

            conteudo = cv2.resize(conteudo, (largura, altura))

            x = w - largura - 10
            y = 100

            if y + altura > h:
                y = max(0, h - altura - 10)

            frame[y:y + altura, x:x + largura] = conteudo

            cv2.rectangle(
                frame,
                (x, y),
                (x + largura, y + altura),
                (0, 255, 255),
                2
            )

    def atualizar(self):
        if self.cap is None:
            return None, 0, 0, "Nenhum"

        sucesso, frame = self.cap.read()

        if not sucesso:
            raise RuntimeError("Erro ao capturar imagem da webcam.")

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp = max(
            self.last_timestamp + 1,
            int((time.monotonic() - self.start_time) * 1000)
        )
        self.last_timestamp = timestamp

        hand_result = self.hand_detector.detect_for_video(
            mp_image, timestamp
        )

        face_result = self.face_detector.detect_for_video(
            mp_image, timestamp
        )

        hand_count = 0

        if hand_result.hand_landmarks:
            hand_count = len(hand_result.hand_landmarks)

            for hand in hand_result.hand_landmarks:
                for point in hand:
                    x = int(point.x * w)
                    y = int(point.y * h)

                    cv2.circle(
                        frame, (x, y), 4,
                        (0, 255, 0), cv2.FILLED
                    )

        face_count = 0

        if face_result.face_landmarks:
            face_count = len(face_result.face_landmarks)

            for face in face_result.face_landmarks:
                xs = [int(p.x * w) for p in face]
                ys = [int(p.y * h) for p in face]

                cv2.rectangle(
                    frame,
                    (max(0, min(xs)), max(0, min(ys))),
                    (min(w - 1, max(xs)), min(h - 1, max(ys))),
                    (255, 0, 0),
                    2
                )

                for index in [1, 123, 234, 352, 454]:
                    point = face[index]

                    cv2.circle(
                        frame,
                        (int(point.x * w), int(point.y * h)),
                        5,
                        (255, 0, 255),
                        cv2.FILLED
                    )

        gesto = identificar_gesto(
            hand_result,
            face_result.face_landmarks,
            w,
            h
        )

        if gesto != self.ultimo_gesto:
            if gesto is not None:
                print("Gesto identificado:", gesto)
                self.reproduzir_midia(gesto)

            self.ultimo_gesto = gesto

        cv2.putText(
            frame,
            f"Maos detectadas: {hand_count}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Rostos detectados: {face_count}",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 0, 255),
            2
        )

        cv2.putText(
            frame,
            f"Gesto: {self.nome_gesto_atual}",
            (20, h - 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        self.desenhar_midia(frame)

        return frame, hand_count, face_count, self.nome_gesto_atual

    def parar(self):
        if self.cap is not None:
            self.cap.release()
            self.cap = None

        if self.video_atual is not None:
            self.video_atual.release()
            self.video_atual = None

        if self.hand_detector is not None:
            self.hand_detector.close()
            self.hand_detector = None

        if self.face_detector is not None:
            self.face_detector.close()
            self.face_detector = None

        self.imagem_atual = None
