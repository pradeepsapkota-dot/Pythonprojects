from machine import Pin
import time
led=Pin(18,Pin.OUT)
button=Pin(19, Pin.IN, Pin.PULL_UP)
while True:
    if  not button.value():
        led.value(1)
        time.sleep(0.1)
        led.value(0)
        time.sleep(0.1)
    else:
        led.value(0)