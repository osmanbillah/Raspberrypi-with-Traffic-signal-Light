import time
import RPi.GPIO as GPIO
RUNNING = True
GPIO.setmode(GPIO.BOARD) # use board pin
GPIO.setup(12, GPIO.OUT)
GPIO.setup(16, GPIO.OUT)
GPIO.setup(18, GPIO.OUT)

def trafficState(red, yellow, green):
    GPIO.output(12, red)
    GPIO.output(16, yellow)
    GPIO.output(18, green)

print("Traffic Light Sumulation. Press CTRL plus to quit")

try:
    while RUNNING:
        trafficState(0,0,1)
        print("Green")
        print("---")
        time.sleep(.1)
        trafficState(0,1,0)
        print("Green Off")
        print("Yellow on")
        print("---")
        
        time.sleep(.1)
        trafficState(1,0,0)
        print("Yellow Off")
        print("Red on")
        print("---")
        time.sleep(.1)

except KeyboardInterrupt:
    RUNNING = False
    print("/Quitting")
finally:
    GPIO.cleanup()