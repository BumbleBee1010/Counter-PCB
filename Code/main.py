from machine import Pin, I2C
import sh1106
import time                                                     # importing the file and library bits

i2c = I2C(0, scl=Pin(23), sda=Pin(22), freq=400000)
display = sh1106.SH1106_I2C(128, 64, i2c, addr=0x3C)            # calling and defining the display

led = Pin(16, Pin.OUT)
keys = [Pin(p, Pin.IN, Pin.PULL_UP) for p in (0, 1, 2, 21)]     # Specifying pinout

count = 0
steps = (1, 2, 5, 10)
step_idx = 0
prev_pressed = [False, False, False, False]                     # variables for buttons pressing

def draw():
    display.fill(0)
    display.text(f"STEP: x{steps[step_idx]}", 0, 0, 1)
    display.text(f"COUNT: {count}", 0, 24, 1)
    display.text("1:R 2:- 3:+ 4:x", 0, 54, 1)
    display.show()                                              # text to display on screen

display.fill(0)
display.text("Counter PCB", 12, 20, 1)
display.show()
time.sleep(1.5)
draw()                                                          # starter screen text

while True:
    pressed = [k.value() == 0 for k in keys]
    led.value(not any(pressed))

    if pressed != prev_pressed:
        if pressed[0] and not prev_pressed[0]:
            count = 0
        if pressed[1] and not prev_pressed[1]:
            count -= steps[step_idx]
        if pressed[2] and not prev_pressed[2]:
            count += steps[step_idx]
        if pressed[3] and not prev_pressed[3]:
            step_idx = (step_idx + 1) % len(steps)
        draw()
        prev_pressed = pressed                                  # tells and updates screen when switch is pressed

    time.sleep(0.01)                                            # short delay to make clicks be registered quick