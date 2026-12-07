
import cv2
import mediapipe as mp
import time

# ==========================================
# CONFIGURACAO DO MEDIAPIPE
# ==========================================

BaseOptions = mp.tasks.BaseOptions
VisionRunningMode = mp.tasks.vision.RunningMode

# ==========================================
# DETECTOR DE MAOS
# ==========================================

HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions

hand_options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=2
)

# ==========================================
# DETECTOR DE ROSTO
# ==========================================

FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions

face_options = FaceLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="face_landmarker.task"
    ),
    running_mode=VisionRunningMode.VIDEO,
    num_faces=1
)

# ==========================================
# ABRIR WEBCAM
# ==========================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Erro ao abrir a webcam!")
    exit()

start_time = time.monotonic()
last_timestamp = -1

# ==========================================
# INICIAR OS DOIS DETECTORES
# ==========================================

with HandLandmarker.create_from_options(hand_options) as hand_detector, \
     FaceLandmarker.create_from_options(face_options) as face_detector:

    while cap.isOpened():

        success, frame = cap.read()

        if not success:
            print("Erro ao capturar imagem!")
            break

        # Espelhar imagem
        frame = cv2.flip(frame, 1)

        h, w, _ = frame.shape

        # Converter BGR para RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        # Timestamp crescente
        timestamp = max(
            last_timestamp + 1,
            int((time.monotonic() - start_time) * 1000)
        )
        last_timestamp = timestamp

        # ==================================
        # DETECTAR MAOS
        # ==================================

        hand_result = hand_detector.detect_for_video(
            mp_image,
            timestamp
        )

        hand_count = 0

        if hand_result.hand_landmarks:

            hand_count = len(hand_result.hand_landmarks)

            for hand in hand_result.hand_landmarks:

                for point in hand:

                    x = int(point.x * w)
                    y = int(point.y * h)

                    cv2.circle(
                        frame,
                        (x, y),
                        5,
                        (0, 255, 0),
                        cv2.FILLED
                    )

        # ==================================
        # DETECTAR ROSTO
        # ==================================

        face_result = face_detector.detect_for_video(
            mp_image,
            timestamp
        )

        face_count = 0

        if face_result.face_landmarks:

            face_count = len(face_result.face_landmarks)

            for face in face_result.face_landmarks:

                # Coordenadas dos pontos faciais
                xs = [int(p.x * w) for p in face]
                ys = [int(p.y * h) for p in face]

                # Limites do rosto
                x_min = max(0, min(xs))
                x_max = min(w - 1, max(xs))
                y_min = max(0, min(ys))
                y_max = min(h - 1, max(ys))

                # Desenhar retangulo facial
                cv2.rectangle(
                    frame,
                    (x_min, y_min),
                    (x_max, y_max),
                    (255, 0, 0),
                    2
                )

                # Pontos principais do rosto
                important_points = [1, 10, 33, 61, 152, 263, 291]

                for index in important_points:

                    point = face[index]

                    x = int(point.x * w)
                    y = int(point.y * h)

                    cv2.circle(
                        frame,
                        (x, y),
                        5,
                        (255, 0, 255),
                        cv2.FILLED
                    )

        # ==================================
        # INFORMACOES NA TELA
        # ==================================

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

        # Mostrar resultado
        cv2.imshow(
            "GestureMeme - Hand + Face Tracking",
            frame
        )

        # ESC para sair
        if cv2.waitKey(1) & 0xFF == 27:
            break

# ==========================================
# FINALIZAR
# ==========================================

cap.release()
cv2.destroyAllWindows()

print("GestureMeme finalizado!")
