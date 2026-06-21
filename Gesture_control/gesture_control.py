"""
Hand Gesture Screen Control
============================
Controls your screen using hand gestures detected via webcam:
- Move hand UP    -> Scroll/Press Up Arrow
- Move hand DOWN  -> Scroll/Press Down Arrow
- Move hand LEFT  -> Press Left Arrow (e.g. previous slide/tab)
- Move hand RIGHT -> Press Right Arrow (e.g. next slide/tab)

Requirements (install once):
    pip install opencv-python mediapipe pyautogui --break-system-packages

Run:
    python gesture_control.py

Press 'q' to quit.
"""

import cv2
import mediapipe as mp
import pyautogui
import time
import math

# ---------------- CONFIG ----------------
CAM_INDEX = 0                 # change to 1 or 2 if you have multiple cameras
MOVE_THRESHOLD = 0.05         # how far (normalized 0-1) hand must move to trigger a gesture
COOLDOWN = 0.6                # seconds between triggered actions (prevents spamming)
USE_SCROLL_FOR_VERTICAL = True  # True = scroll wheel for up/down, False = arrow keys
SCROLL_AMOUNT = 300            # scroll units per gesture
SHOW_CAMERA_WINDOW = True      # set False to run hidden (still works, but harder to calibrate)
# -----------------------------------------

pyautogui.FAILSAFE = False  # disable pyautogui's corner-abort safety (optional)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.6,
)

cap = cv2.VideoCapture(CAM_INDEX)
if not cap.isOpened():
    raise RuntimeError("Could not open webcam. Try changing CAM_INDEX to 1.")

prev_x, prev_y = None, None
last_action_time = 0

print("Gesture control started. Move your open palm up/down/left/right.")
print("Press 'q' in the camera window to quit.")

while True:
    success, frame = cap.read()
    if not success:
        print("Failed to read from camera.")
        break

    frame = cv2.flip(frame, 1)  # mirror for natural movement
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    action_text = ""

    if results.multi_hand_landmarks:
        hand_landmarks = results.multi_hand_landmarks[0]

        # Use the wrist landmark (index 0) as the tracking point
        wrist = hand_landmarks.landmark[0]
        x, y = wrist.x, wrist.y

        if SHOW_CAMERA_WINDOW:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        if prev_x is not None and prev_y is not None:
            dx = x - prev_x
            dy = y - prev_y
            now = time.time()

            if now - last_action_time > COOLDOWN:
                # Decide dominant direction of movement
                if abs(dx) > abs(dy):
                    if dx > MOVE_THRESHOLD:
                        pyautogui.press('right')
                        action_text = "RIGHT"
                        last_action_time = now
                    elif dx < -MOVE_THRESHOLD:
                        pyautogui.press('left')
                        action_text = "LEFT"
                        last_action_time = now
                else:
                    if dy < -MOVE_THRESHOLD:
                        if USE_SCROLL_FOR_VERTICAL:
                            pyautogui.scroll(SCROLL_AMOUNT)
                        else:
                            pyautogui.press('up')
                        action_text = "UP"
                        last_action_time = now
                    elif dy > MOVE_THRESHOLD:
                        if USE_SCROLL_FOR_VERTICAL:
                            pyautogui.scroll(-SCROLL_AMOUNT)
                        else:
                            pyautogui.press('down')
                        action_text = "DOWN"
                        last_action_time = now

        prev_x, prev_y = x, y
    else:
        prev_x, prev_y = None, None

    if SHOW_CAMERA_WINDOW:
        h, w, _ = frame.shape
        cv2.putText(frame, f"Gesture: {action_text}", (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, "Press 'q' to quit", (10, h - 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.imshow("Gesture Control", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
