#!/home/master/pyvenv/bin/python3

from statemachine import State
from statemachine import StateMachine
import board
import busio
i2c = busio.I2C(board.SCL, board.SDA)
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn
import time


class DriveControl(StateMachine):
#Define States
	idle = State(initial=True)
	forward = State()
	forward_right = State()
	forward_left = State()
	right = State()
	left = State()
	backward  = State()
	backward_right = State()
	backward_left = State()
#Define events/transitions
	input_idle = idle.to.itself(internal=True) | forward.to(idle) | forward_right.to(idle) | forward_left.to(idle) | right.to(idle) | left.to(idle) | backward.to(idle) | backward_right.to(idle) | backward_left.to(idle)
	input_forward = idle.to(forward) | forward.to.itself(internal=True) | forward_right.to(forward) | forward_left.to(forward)
	input_forward_right = idle.to(forward_right) | forward_right.to.itself(internal=True) | right.to(forward_right) | forward.to(forward_right)
	input_forward_left = idle.to(forward_left) | forward_left.to.itself(internal=True) | left.to(forward_left) | forward.to(forward_left)
	input_right = idle.to(right) | right.to.itself(internal=True) | forward_right.to(right) | backward_right.to(right)
	input_left = idle.to(left) | left.to.itself(internal=True) | forward_left.to(left) |  backward_left.to(left)
	input_backward = idle.to(backward) | backward.to.itself(internal=True) | backward_right.to(backward) | backward_left.to(backward)
	input_backward_right = idle.to(backward_right) | backward_right.to.itself(internal=True) | right.to(backward_right) |  backward.to(backward_right)
	input_backward_left = idle.to(backward_left) | backward_left.to.itself(internal=True) | left.to(backward_left) | backward.to(backward_left)
#Define Actions
	def on_enter_idle(self):
		print(self.current_state)
	def on_enter_forward(self):
		print(self.current_state)
	def on_enter_forward_left(self):
                print(self.current_state)
	def on_enter_forward_right(self):
                print(self.current_state)
	def on_enter_right(self):
                print(self.current_state)
	def on_enter_left(self):
                print(self.current_state)
	def on_enter_backward(self):
                print(self.current_state)
	def on_enter_backward_right(self):
                print(self.current_state)
	def on_enter_backward_left(self):
                print(self.current_state)

# Create an ADS1115 instance
ads = ADS.ADS1115(i2c)
ads.gain = 1
x_value = AnalogIn(ads, ADS.P0)
y_value = AnalogIn(ads, ADS.P1)

# Create DriveControl instance
dc = DriveControl()

try:
	while True:
		dc_x = round(float(x_value.value)/25.824)
		dc_y = round(float(y_value.value)/25.824)

	# Idle
		if(dc_x < 800 and dc_x > 200) and (dc_y < 800 and dc_y > 200):
			dc.input_idle()
	#Forward
		if dc_y < 200 and (dc_x < 800 and dc_x > 200):
			dc.input_forward()
	#Backward
		if dc_y > 800 and (dc_x < 800 and dc_x > 200):
			dc.input_backward()
	#Right
		if(dc_y < 800 and dc_y > 200) and dc_x > 800:
			dc.input_right()
	#Left
		if(dc_y < 800 and dc_y > 200) and dc_x < 200:
			dc.input_left()
	#Forward_Right
		if dc_y < 200 and dc_x > 800:
			dc.input_forward_right()
	#Forward_Left
		if dc_y < 200 and dc_x < 200:
			dc.input_forward_left()
	#Backward_Right
		if dc_y > 800 and dc_x > 800:
			dc.input_backward_right()
	#Backward_Left
		if dc_y > 800 and dc_x < 200:
			dc.input_backward_left()

		time.sleep(0.1)

except KeyboardInterrupt:
	pass
