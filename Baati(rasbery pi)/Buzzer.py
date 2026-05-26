from machine import Pin,PWM
import time

#Setup
BUZZER_PIN=16
buzzer=PWM(Pin(BUZZER_PIN))
buzzer.duty_u16(0)
button=Pin(19,Pin.IN,Pin.PULL_UP)

#Single BUZZ
def beep(freq=2700, duration=0.25,duty=30000):
    buzzer.freq(freq)
    buzzer.duty_u16(duty)
    time.sleep(duration)
    buzzer.duty_u16(0)

DEBOUNCE_MS=30
last_raw=button.value()
last_change=time.ticks_ms()
pressed=False

while True:
    raw=button.value()
    now=time.ticks_ms()
    
    if raw!=last_raw:
        last_raw=raw
        last_change=now
        if time.ticks_diff(now,last_change)>=DEBOUNCE_MS:
            if (raw==0)and(not pressed):
                pressed=True
                beep(1000,0.25)
            elif(raw==1)and pressed:
                pressed==False
        time.sleep(5)
    