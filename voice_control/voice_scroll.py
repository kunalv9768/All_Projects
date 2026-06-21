"""
Voice-Controlled Scroll
========================
Say "Up", "Down", "Left", or "Right" into your microphone to scroll the screen.
Say "exit" or "stop listening" to quit.

Requirements (install once, on Windows pyaudio installs via plain pip):
    pip install SpeechRecognition pyaudio pyautogui

Run:
    python voice_scroll.py

Speak clearly into your mic. Say "exit" or "stop listening" to quit,
or press Ctrl+C in the terminal.
"""

import speech_recognition as sr
import pyautogui
import time

# ---------------- CONFIG ----------------
SCROLL_AMOUNT = 400        # how much to scroll per command (vertical)
HORIZONTAL_SCROLL_AMOUNT = 400  # for left/right (uses hscroll)
ENERGY_THRESHOLD = 300     # mic sensitivity; raise if it's picking up background noise
PAUSE_THRESHOLD = 0.5      # seconds of silence that marks end of a phrase
LISTEN_TIMEOUT = 5         # max seconds to wait for speech to start
PHRASE_TIME_LIMIT = 3      # max seconds for a single phrase
# -----------------------------------------

pyautogui.FAILSAFE = False

recognizer = sr.Recognizer()
recognizer.energy_threshold = ENERGY_THRESHOLD
recognizer.pause_threshold = PAUSE_THRESHOLD
recognizer.dynamic_energy_threshold = True

mic = sr.Microphone()

print("Calibrating microphone for ambient noise... please stay quiet for a moment.")
with mic as source:
    recognizer.adjust_for_ambient_noise(source, duration=1.5)
print(f"Calibration done. Energy threshold: {recognizer.energy_threshold:.0f}")
print("Listening for commands: 'Up', 'Down', 'Left', 'Right', 'Exit'")
print("Press Ctrl+C to stop.\n")

def handle_command(text):
    text = text.lower().strip()
    print(f"Heard: \"{text}\"")
    words = text.split()

    if "exit" in words or "quit" in words or "stop" in words:
        print("Exit command received. Stopping.")
        return False

    if "up" in words:
        pyautogui.scroll(SCROLL_AMOUNT)
        print(" -> Scrolled UP")

    elif "down" in words:
        pyautogui.scroll(-SCROLL_AMOUNT)
        print(" -> Scrolled DOWN")

    elif "left" in words:
        pyautogui.hscroll(-HORIZONTAL_SCROLL_AMOUNT)
        print(" -> Scrolled LEFT")

    elif "right" in words:
        pyautogui.hscroll(HORIZONTAL_SCROLL_AMOUNT)
        print(" -> Scrolled RIGHT")

    else:
        print(" -> No matching command")

    return True

running = True
while running:
    try:
        with mic as source:
            audio = recognizer.listen(
                source,
                timeout=LISTEN_TIMEOUT,
                phrase_time_limit=PHRASE_TIME_LIMIT,
            )

        try:
            # Uses Google's free web speech API (requires internet connection)
            text = recognizer.recognize_google(audio)
            running = handle_command(text)

        except sr.UnknownValueError:
            # Speech was unintelligible; just keep listening
            pass
        except sr.RequestError as e:
            print(f"Could not reach speech recognition service: {e}")
            time.sleep(2)

    except sr.WaitTimeoutError:
        # No speech detected within timeout; loop again
        pass
    except KeyboardInterrupt:
        print("\nStopped by user (Ctrl+C).")
        break

print("Voice control ended.")