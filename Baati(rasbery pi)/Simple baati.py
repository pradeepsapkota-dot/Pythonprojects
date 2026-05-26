from machine import Pin
import time
"""led=Pin(18, Pin.OUT)
while True:
    led.value(1)
    time.sleep(0.2)
    led.value(0)
    time.sleep(0.2)
for i in range(3):
    led.value(1)
    time.sleep(0.2)
    led.value(0)
    time.sleep(0.2)"""
button = Pin(19,Pin.IN, Pin.PULL_UP)
#Release=1   Pressed=0
while True:
    if not button.value():
        print("Button Pressed!")
        time.sleep(0.5)
    else:
        print("Released!")
        time.sleep(1)
    
