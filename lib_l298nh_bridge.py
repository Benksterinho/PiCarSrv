#/home/master/pyvenv/bin/python3

import board
from adafruit_pca9685 import PCA9685
import RPi.GPIO as gpio

# Create the I2C bus interface.
i2c = board.I2C()  # uses board.SCL and board.SDA

# Create a simple PCA9685 class instance.
pca = PCA9685(i2c)

# Set the PWM frequency to 60hz.
pca.frequency = 60

# Set some variables
max_duty_cycle = 65535
gpio.setmode(gpio.BCM)

class L298N_motor:
    def __init__(self,pca_channel_left, in_left_1, in_left_2, pca_channel_right, in_right_1, in_right_2):
        gpio.setup(in_left_1, gpio.OUT)
        gpio.setup(in_left_2, gpio.OUT)
        gpio.setup(in_right_1, gpio.OUT)
        gpio.setup(in_right_2, gpio.OUT)
        self.in_left_1 = in_left_1
        self.in_left_2 = in_left_2
        self.in_right_1 = in_right_1
        self.in_right_2 = in_right_2
        self.pca_channel_left = pca_channel_left
        self.pca_channel_right = pca_channel_right
        gpio.output(self.in_left_1, gpio.LOW)
        gpio.output(self.in_left_2, gpio.LOW)
        gpio.output(self.in_right_1, gpio.LOW)
        gpio.output(self.in_right_2, gpio.LOW)

    def setDirection(self, direction):
        match direction:
            case "idle":
                gpio.output(self.in_left_1, gpio.LOW)
                gpio.output(self.in_left_2, gpio.LOW)
                gpio.output(self.in_right_1, gpio.LOW)
                gpio.output(self.in_right_2, gpio.LOW)

            case "forward" | "forward_right" | "forward_left":
                gpio.output(self.in_left_1, gpio.LOW)
                gpio.output(self.in_left_2, gpio.HIGH)
                gpio.output(self.in_right_1, gpio.HIGH)
                gpio.output(self.in_right_2, gpio.LOW)

            case "backward" | "backward_right" | "backward_left":
                gpio.output(self.in_left_1, gpio.HIGH)
                gpio.output(self.in_left_2, gpio.LOW)
                gpio.output(self.in_right_1, gpio.LOW)
                gpio.output(self.in_right_2, gpio.HIGH)

            case "right":
                gpio.output(self.in_left_1, gpio.HIGH)
                gpio.output(self.in_left_2, gpio.LOW)
                gpio.output(self.in_right_1, gpio.HIGH)
                gpio.output(self.in_right_2, gpio.LOW)

            case "left":
                gpio.output(self.in_left_1, gpio.LOW)
                gpio.output(self.in_left_2, gpio.HIGH)
                gpio.output(self.in_right_1, gpio.LOW)
                gpio.output(self.in_right_2, gpio.HIGH)

            case _:
                gpio.output(self.in_left_1, gpio.LOW)
                gpio.output(self.in_left_2, gpio.LOW)
                gpio.output(self.in_right_1, gpio.LOW)
                gpio.output(self.in_right_2, gpio.LOW)

    def setSpeed(self,scope,speed):
        #speed = speed

        match scope.upper():
            case "BOTH":
                pca.channels[self.pca_channel_left].duty_cycle = int(speed/100*max_duty_cycle)
                pca.channels[self.pca_channel_right].duty_cycle = int(speed/100*max_duty_cycle)

            case "LEFT":
                pca.channels[self.pca_channel_left].duty_cycle = int(speed/100*max_duty_cycle)

            case "RIGHT":
                pca.channels[self.pca_channel_right].duty_cycle = int(speed/100*max_duty_cycle)

            case _:
                pca.channels[self.pca_channel_left].duty_cycle = int(speed/100*max_duty_cycle)
                pca.channels[self.pca_channel_right].duty_cycle = int(speed/100*max_duty_cycle)
