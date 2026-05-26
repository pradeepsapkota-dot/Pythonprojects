from machine import Pin,PWM
import time

#Setup
BUZZER_PIN=16
buzzer=PWM(Pin(BUZZER_PIN))
buzzer.duty_u16(0)
button=Pin(19,Pin.IN,Pin.PULL_UP)
led=Pin(18,Pin.OUT)
def beep(freq=2700, duration=0.25,duty=1500):
    buzzer.freq(freq)
    buzzer.duty_u16(duty)
    time.sleep(duration)
    buzzer.duty_u16(0)

window = False
alarm = False
pressed= False
while True:
    if  button.value():
        led.value(1)
        window=True
        alarm=beep()
        led.value(0)
        time.sleep(0.25)
    elif pressed==False:
        led.value(1)
        time.sleep(0.25)
        led.value(0)
        time.sleep(0.25)
buzzer.duty_u16(0)
timesleep(10)
        
        
        

    