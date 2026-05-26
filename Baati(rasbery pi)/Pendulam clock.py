from machine import Pin, PWM
import time

# Setup
BUZZER_PIN = 16
buzzer = PWM(Pin(BUZZER_PIN))
buzzer.duty_u16(0)

led = Pin(18, Pin.OUT)

def beep(freq=523, duration=0.25, duty=1500):
    buzzer.freq(freq)
    buzzer.duty_u16(duty)
    time.sleep(duration)
    buzzer.duty_u16(0)

def on():
    led.value(1)
    time.sleep(0.5)

def off():
    led.value(0)
    time.sleep(0.5)

last_hour = -1

while True:
    now = time.localtime()
    current_hour = now[3]  # get the hour from the tuple
    current_min = now[4]   # get the minute

    # Only trigger at the start of the hour
    if current_min == 0 and current_hour != last_hour:
        last_hour = current_hour

        ring_count = current_hour % 12
        if ring_count == 0:
            ring_count = 12

        for _ in range(ring_count):
            on()
            beep(523)
            off()

    # Sleep a bit to avoid checking too frequently
    time.sleep(10)
