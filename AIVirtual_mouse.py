import cv2
import mediapipe
import pyautogui
capture_hands = mediapipe.solutions.hands.Hands()
drawing_option = mediapipe.solutions.drawing.drawing_utils
screen_width, screen_height = pyautogui.size()
camera = cv2.VideoCapture(0)
x1 = y1 = x2 = y2 = 0
while True:
    _,image = camera.read()
    image_height, image_width, _ = image.shape
    image = cv2.flip(image,1)
    rgb_image = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
    output_hands = output_hands.process(rgb_image)
    all_hands = output_hands.multi_hand_landmarks
    if all_hands:
        for hand in all_hands:
            drawing_option.draw_landmarks(image,hand)
            one_hand_landmarks = hand.landmark 
            for id, lm in enumerate(one_hand_landmarks):
                x = int(lm.x * image_width) 
                y = int(lm.y * image_height)
                #print(x,y) 
                if id == 8:
                    mouse_x = int(screen_width / image_width * x)
                    mouse_y = int(screen_height / image_height * y)
                    cv2.circle(image,(x,y),10,(0,255,255))
                    pyautogui.moveTo(mouse_x,mouse_y)
                    x1 = x
                    y1 = y
                if id == 4:
                    x2 = x
                    y2 = y
                    cv2.circle(image,(x,y),10,(0,255,255))
                    dist = y2 - y1
                    print(dist)    
                    if(dist<20):
                        pyautogui.click()
            cv2.imshow("Hand movement video capture",image)
            key = cv2.waitKey(100)
            if key == 27:
                break
            camera.release()
            cv2.destroyAllWindows()            





            import cv2
import mediapipe as mp
import pyautogui

# Initialize MediaPipe Hands and Drawing Utils
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands_detector = mp_hands.Hands()  # Only ONE Hands() instance needed
screen_width, screen_height = pyautogui.size()
camera = cv2.VideoCapture(0)

x1 = y1 = x2 = y2 = 0

while True:
    success, image = camera.read()
    if not success:
        continue

    image = cv2.flip(image, 1)
    image_height, image_width, _ = image.shape
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Process the frame
    results = hands_detector.process(rgb_image)
    all_hands = results.multi_hand_landmarks

    if all_hands:
        for hand in all_hands:
            mp_drawing.draw_landmarks(image, hand)
            one_hand_landmarks = hand.landmark

            for id, lm in enumerate(one_hand_landmarks):
                x = int(lm.x * image_width)
                y = int(lm.y * image_height)

                if id == 8:  # Index finger tip
                    mouse_x = int(screen_width / image_width * x)
                    mouse_y = int(screen_height / image_height * y)
                    cv2.circle(image, (x, y), 10, (0, 255, 255), cv2.FILLED)
                    pyautogui.moveTo(mouse_x, mouse_y)
                    x1, y1 = x, y

                if id == 4:  # Thumb tip
                    x2, y2 = x, y
                    cv2.circle(image, (x, y), 10, (0, 255, 255), cv2.FILLED)

        # Check distance for click
        dist = abs(y2 - y1)
        if dist < 20:
            pyautogui.click()

    cv2.imshow("Hand movement video capture", image)
    key = cv2.waitKey(1)
    if key == 27:  # ESC to exit
        break

# Release camera and destroy windows AFTER loop
camera.release()
cv2.destroyAllWindows()