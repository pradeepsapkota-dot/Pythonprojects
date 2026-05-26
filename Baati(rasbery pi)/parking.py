from machine import Pin, time_pulse_us as t,PWM
import time
button = Pin(19,Pin.IN,Pin.PULL_UP)
led=Pin(18,Pin.OUT)
BUZZER_PIN=16
buzzer=PWM(Pin(BUZZER_PIN))
buzzer.duty_u16(0)
SIG_PIN=20
TIMEOUT_US=30000
RATE_HZ=1
sig=Pin(SIG_PIN,Pin.OUT)
def measure_cm():
    sig.init(Pin.OUT)
    sig.value(0); time.sleep_us(2)
    sig.value(1); time.sleep_us(10)
    sig.value(0)
    
    sig.init(Pin.IN)
    try:
        dur=t(sig,1,TIMEOUT_US)
    except OSError:
        return None
    
    return dur*0.01715
def beep(freq=700, duration=0.25,duty=1500):
    buzzer.freq(freq)
    buzzer.duty_u16(duty)
    time.sleep(duration)
    buzzer.duty_u16(0)



period = 1 / RATE_HZ
while True:
    d=measure_cm()
    if d is None:
        print("Distance: Out of range")
    else:
        print("Distance:", round(d,1), "cm")
    time.sleep(period)
    if d>30:
        led.value(0)
        time.sleep(0)
    elif d<30 and d>=15:
        led.value(1)
        time.sleep(0.25)
        led.value(0)
        time.sleep(0.25)
    elif d<15:
        led.value(1)
        time.sleep(0.25)
        led.value(0)
        time.sleep(0)
        beep(1500,0.05,15000)
    else:
        led.value(1)
        time.sleep(0.002)
        led.value(0)
        time.sleep(0.002)
        beep(2000,0.002,15000)