from machine import Pin, PWM
import time

# --- Setup ---
BUZZER_PIN = 16
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty_u16(0)

BUTTON_PIN = 19
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)  # pressed=0 (closed), released=1 (open)

LED_PIN = 18
led = Pin(LED_PIN, Pin.OUT)

# --- Notes (Hz) ---
notes = {
    "C4": 262, "D4": 294, "E4": 330, "F4": 349, "G4": 392,
    "A4": 440, "Bb4": 466, "B4": 494, "C5": 523, "D5": 587,
    "E5": 659, "F5": 698, "G5": 784, "A5": 880
}

# --- Happy Birthday melody (note, duration multiplier) ---
melody_hb = [
    ("C4", 0.25), ("C4", 0.25), ("D4", 0.5), ("C4", 0.5), ("F4", 0.5), ("E4", 1.0),
    ("C4", 0.25), ("C4", 0.25), ("D4", 0.5), ("C4", 0.5), ("G4", 0.5), ("F4", 1.0),
    ("C4", 0.25), ("C4", 0.25), ("C5", 0.5), ("A4", 0.5), ("F4", 0.5), ("E4", 0.5), ("D4", 1.0),
    ("Bb4", 0.25), ("Bb4", 0.25), ("A4", 0.5), ("F4", 0.5), ("G4", 0.5), ("F4", 1.0)
]

def play_note(note, dur, duty=500):
    """Play a single note with buzzer, interruptible."""
    if note in notes:
        buzzer.freq(notes[note])
        buzzer.duty_u16(duty)
        time.sleep(1 * dur)
        buzzer.duty_u16(0)
    else:
        # rest (silence)
        time.sleep(1 * dur)

# --- Main loop ---
led_timer = 0

while True:
    window_open = button.value() == 1   # released = open

    if window_open:
        led.value(1)
        for note, dur in melody_hb:
            if button.value() == 0:  # window closed → stop song immediately
                break
            play_note(note, dur)
            time.sleep(0.05)
        led.value(0)

    else:
        buzzer.duty_u16(0)

        if led_timer == 0:  # start LED timer when door just closed
            led_timer = time.time()

        if time.time() - led_timer < 10:
            led.value(1)
        else:
            led.value(0)
            led_timer = 0  # reset timer

    time.sleep(0.05)  # debounce
