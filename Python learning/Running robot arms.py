from time import sleep
import serial

bus = serial.Serial(
    port = '/dev/ttyS0',  #The "/dev/ttyACM0" is reserved for Bluetooth on RPi3, Zero2W and later
    baudrate = 115200,
    parity = serial.PARITY_NONE,
    stopbits =serial.STOPBITS_ONE,
    bytesize = serial.EIGHTBITS,
    timeout = 1
)

# **********************************
servoID_A='03' # IMPORTANT: CHANGE HERE to the number of your servo A
servoID_B='49' # IMPORTANT: CHANGE HERE to the number of your servo B

# Also important: set gyre direction to counterclockwise (CCW) for servo A
bus.write(f'#{servoID_A}G-1\r'.encode()) # CCW: -1
bus.write(f'#{servoID_B}G1\r'.encode())  # CW: +1

# Optional: LED colors (0: off; colors 1 to 7)
bus.write(f'#{servoID_A}LED6\r'.encode())
bus.write(f'#{servoID_B}LED5\r'.encode())

# Define angle limits. DON'T CHANGE
MIN_ANGLE1 = 0
MAX_ANGLE1 = 180
MIN_ANGLE2 = -120
MAX_ANGLE2 = 120

try:
    while True: 
        angle1 = int(input(f'Enter angle for 1st servo ({MIN_ANGLE1}–{MAX_ANGLE1}): '))
        if not (MIN_ANGLE1 <= angle1 <= MAX_ANGLE1):
            raise ValueError(f'Angle1 must be between {MIN_ANGLE1} and {MAX_ANGLE1} degrees.')

        angle2 = int(input(f'Enter angle for 2nd servo ({MIN_ANGLE2}–{MAX_ANGLE2}): '))
        if not (MIN_ANGLE2 <= angle2 <= MAX_ANGLE2):
            raise ValueError(f'Angle2 must be between {MIN_ANGLE2} and {MAX_ANGLE2} degrees.')

        
        print(f'Moving to {angle1}, {angle2} degrees')
        bus.write(f'#{servoID_A}D{angle1*10}T1500\r'.encode()) # D indicates degrees
        bus.write(f'#{servoID_B}D{angle2*10}T1500\r'.encode())
        sleep(3)
except KeyboardInterrupt:
    print("Finished with the servo. Closing serial port.")
    bus.close()
    del bus