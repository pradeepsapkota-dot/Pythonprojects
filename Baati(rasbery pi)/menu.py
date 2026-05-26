from machine import Pin, time_pulse_us as t, PWM
import time

# --- Pin setup ---
led = Pin(18, Pin.OUT, value=0)
button = Pin(19, Pin.IN, Pin.PULL_UP)
BUZZER_PIN = 16
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty_u16(0)

SIG_PIN = 20        # Ultrasonic pin
TIMEOUT_US = 30000  # 30 ms (~5 m max)
RATE_HZ = 10        # Readings per second
sig = Pin(SIG_PIN, Pin.OUT)

# --- Beep function ---
def beep(freq=2700, duration=0.25, duty=15000):
    """Make a beep sound."""
    buzzer.freq(freq)
    buzzer.duty_u16(duty)
    time.sleep(duration)
    buzzer.duty_u16(0)

# --- Buzzer mode (menu option 2) ---
def buzzer_mode():
    """Make LED and buzzer react to button presses."""
    print("Buzzer mode started. Press the button to beep.")
    while True:
        if button.value() == 0:  # Button pressed (active LOW)
            led.value(1)
            beep()
            led.value(0)
            time.sleep(0.25)
        else:
            led.value(1)
            time.sleep(0.25)
            led.value(0)
            time.sleep(0.25)

# --- Measure distance ---
def measure_cm():
    """Return distance in cm or None if out of range."""
    sig.init(Pin.OUT)
    sig.value(0)
    time.sleep_us(2)
    sig.value(1)
    time.sleep_us(10)
    sig.value(0)

    sig.init(Pin.IN)
    dur = t(sig, 1, TIMEOUT_US)
    if dur < 0:
        return None

    return dur * 0.01715  # Convert µs to cm

# --- Distance mode ---
def distance_mode():
    """Continuously measure and display distance."""
    period = 1 / RATE_HZ
    print("Distance measurement started.")
    while True:
        d = measure_cm()
        if d is None:
            print("Distance: Out of range")
        else:
            print("Distance:", round(d, 1), "cm")

            # LED and buzzer reactions
            if d > 30:
                led.value(0)
            elif 15 <= d <= 30:
                led.value(1)
                time.sleep(0.25)
                led.value(0)
                time.sleep(0.25)
            elif d < 15:
                led.value(1)
                beep(1500, 0.05, 15000)
                led.value(0)
                time.sleep(0.1)
        time.sleep(period)

# --- LED controls ---
def led_toggle():
    """Toggle LED state."""
    led.value(1 - led.value())

def led_function():
    """Blink LED while button is pressed."""
    Blink = 0.3
    Debounce = 0.03
    print("LED mode started. Hold the button to blink LED.")
    while True:
        while button.value():
            time.sleep_ms(5)
        while not button.value():
            led_toggle()
            time.sleep(Blink)
            led.value(0)
            time.sleep(Debounce)

# --- Main menu ---
while True:
    print("\n=== Menu ===")
    print("1. LED Button Mode")
    print("2. Buzzer Mode")
    print("3. Distance Sensor Mode")
    print("4. Exit")

    s = input("Select your option: ")

    if s == "1":
        led_function()
    elif s == "2":
        buzzer_mode()
    elif s == "3":
        distance_mode()
    elif s == "4":
        print("Exiting program.")
        break
    else:
        print("Please choose from (1–4).")
