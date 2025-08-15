# Drive Controler for the PiCar Server 
from statemachine import State
from statemachine import StateMachine

class DriveControl(StateMachine):
    def __init__(self, motors, master_speed):
        self.motors = motors
        self.master_speed = 50
        print(master_speed)
        StateMachine.__init__(self)

    def set_master_speed(self, master_speed):
        self.master_speed = master_speed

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
        self.motors.setDirection("idle")
        self.motors.setSpeed("BOTH", self.master_speed)


    def on_enter_forward(self):
        self.motors.setDirection("forward")
        self.motors.setSpeed("BOTH", self.master_speed)


    def on_enter_forward_left(self):
        self.motors.setDirection("forward_left")
        self.motors.setSpeed("LEFT", self.master_speed-10)


    def on_enter_forward_right(self):
        self.motors.setDirection("forward_right")
        self.motors.setSpeed("RIGHT", self.master_speed-10)


    def on_enter_right(self):
        self.motors.setDirection("right")
        self.motors.setSpeed("BOTH", self.master_speed)


    def on_enter_left(self):
        self.motors.setDirection("left")
        self.motors.setSpeed("BOTH", self.master_speed)


    def on_enter_backward(self):
        self.motors.setDirection("backward")
        self.motors.setSpeed("BOTH", self.master_speed)


    def on_enter_backward_right(self):
        self.motors.setDirection("backward_right")
        self.motors.setSpeed("RIGHT", self.master_speed-10)

    def on_enter_backward_left(self):
        self.motors.setDirection("forward_left")
        self.motors.setSpeed("LEFT", self.master_speed-10)
