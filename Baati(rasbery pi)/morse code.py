from machine import Pin
import time
button = Pin(19,Pin.IN,Pin.PULL_UP)
led=Pin(18,Pin.OUT)
morse_code = {
    'A': ".-",
    'B': "-...",
    'C': "-.-.",
    'D': "-..",
    'E': ".",
    'F': "..-.",
    'G': "--.",
    'H': "....",
    'I': "..",
    'J': ".---",
    'K': "-.-",
    'L': ".-..",
    'M': "--",
    'N': "-.",
    'O': "---",
    'P': ".--.",
    'Q': "--.-",
    'R': ".-.",
    'S': "...",
    'T': "-",
    'U': "..-",
    'V': "...-",
    'W': ".--",
    'X': "-..-",
    'Y': "-.--",
    'Z': "--..",
}

DOT_TIME = 0.5      
DASH_TIME = 1.5    
GAP_SYMBOL = 0.5   
GAP_LETTER = 1.5
LONG_PAUSE = 3.5
def dot():
    led.value(1)
    time.sleep(DOT_TIME)
    led.value(0)
    time.sleep(GAP_SYMBOL)
def dash():
    led.value(1)
    time.sleep(DASH_TIME)
    led.value(0)
    time.sleep(GAP_SYMBOL)
    
v=str(input("Enter a message: ")).upper().strip()
while True:
    for i in v:
        print(i)
        if i in morse_code:
            for j in morse_code[i]:
                if j=='.':
                    dot()
                elif j=='-':
                    dash()
    time.sleep(GAP_LETTER)
time.sleep(Long_PAUSE)



