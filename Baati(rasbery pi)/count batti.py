from machine import Pin
import time
button = Pin(19,Pin.IN,Pin.PULL_UP)
led=Pin(18,Pin.OUT)
count =0
while True:
    if not button.value():
        count += 1
        print("The button has been press", count)
        led.value(1)
        time.sleep(0.3)
        led.value(0)
        time.sleep(0.3)
        if count==10:
            print("Counter reset!")
            count=0
        