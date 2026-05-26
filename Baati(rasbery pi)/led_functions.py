def setup_led(pin_numbers):
    led=Pin(pin_number, Pin.OUT)
    return led
def led_on (led):
    led.value(1)
def led_off(led):
    led.value(0)
def led_blink(led,time=5,delay=0.3):
    for _ in range(times):
        led.value(1)
        time.sleep(delay)
        led.value(0)
        time.sleep(delay)