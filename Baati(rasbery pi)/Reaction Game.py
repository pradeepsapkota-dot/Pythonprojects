from machine import Pin
import time
import random
led=Pin(18,Pin.OUT)
button=Pin(19,Pin.IN,Pin.PULL_UP)
best_time=None
while True:
    print("\n Get Ready:::::")
    led.off()
    while button.value()==0:
        pass
    delay=random.uniform(1,5)
    time.sleep(delay)
    start=time.ticks_ms()
    false_start=False
    while time.ticks_diff(time.ticks_ms(), start) < delay * 1000:
        if button.value() == 0:
            print("❌ False start! Wait for the LED next time.")
            false_start = True
            time.sleep(1)
            break
        time.sleep_ms(10)

    if false_start:
        continue      
    led.on()
    print("GO!")
    start_time = time.ticks_ms() 
    while button.value() == 1: 
        pass
    reaction_time = time.ticks_diff(time.ticks_ms(), start_time)
    print("Your reaction time:", reaction_time, "ms")
    if best_time is None or reaction_time< best_time:
        best_time = reaction_time
        print("New best time")
    while button.value() == 0:
        pass
    time.sleep(1) 