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
def on():
    led.value(1)
    time.sleep(1)
def off():
    led.value(0)
    time.sleep(1)
for i in range(1, 25):
    if i == 1:
        on()
        beep(523)  
        off()
    elif i == 2:
        on()
        beep(587)  
        off()
    elif i == 3:
        on()
        beep(659)  
        off()
    elif i == 4:
        on()
        beep(698)  
        off()
    elif i == 5:
        on()
        beep(784) 
        off()
    elif i == 6:
        on()
        beep(880)   
        off()
    elif i == 7:
        on()
        beep(988)  
        off()
    elif i == 8:
        on()
        beep(1047) 
        off()
    elif i == 9:
        on()
        beep(1175) 
        off()
    elif i == 10:
        on()
        beep(1319) 
        off()
    elif i == 11:
        on()
        beep(1397)
        off()
    elif i == 12:
        on()
        beep(1568) 
        off()
    elif i == 13:
        on()
        beep(1760)
        off()
    elif i == 14:
        on()
        beep(1976) 
        off()
    elif i == 15:
        on()
        beep(2093) 
        off()
    elif i == 16:
        on()
        beep(2349) 
        off()
    elif i == 17:
        on()
        beep(2637) 
        off()
    elif i == 18:
        on()
        beep(2794) 
        off()
    elif i == 19:
        on()
        beep(2534) 
        off()
    elif i == 20:
        on()
        beep(2467) 
        off()
    elif i == 21:
        on()
        beep(2816)
        off()
    elif i == 22:
        on()
        beep(2999) 
        off()
    elif i == 23:
        on()
        beep(3243)
        off()
    else: 
        on()
        beep(2346) 
        off()

  