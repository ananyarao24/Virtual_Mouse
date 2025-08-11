import cv2
import mediapipe as mp
import pyautogui
import math

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# Screen size
screen_width, screen_height = pyautogui.size()

# Open the webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, image = cap.read()
    if not success:
        continue

    image = cv2.flip(image, 1)
    image_height, image_width, _ = image.shape

    # Convert image to RGB
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_image)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            landmarks = hand_landmarks.landmark

            # Index finger tip (id 8)
            index_x = int(landmarks[8].x * image_width)
            index_y = int(landmarks[8].y * image_height)
            cv2.circle(image, (index_x, index_y), 8, (0, 255, 255), cv2.FILLED)

            # Thumb tip (id 4)
            thumb_x = int(landmarks[4].x * image_width)
            thumb_y = int(landmarks[4].y * image_height)
            cv2.circle(image, (thumb_x, thumb_y), 8, (255, 0, 255), cv2.FILLED)

            # Move mouse
            screen_x = screen_width / image_width * index_x
            screen_y = screen_height / image_height * index_y
            pyautogui.moveTo(screen_x, screen_y)

            # Calculate distance between index and thumb
            distance = math.hypot(thumb_x - index_x, thumb_y - index_y)
            if distance < 30:
                pyautogui.click()
                pyautogui.sleep(0.2)  # avoid multiple clicks

    cv2.imshow('Virtual Mouse', image)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()
