from statemachine import State
from statemachine import StateMachine

class CamControl(StateMachine):
    def __init__(self, client_socket):
        self.client_socket = client_socket
        StateMachine.__init__(self)
        self.header_size = 6

#Define States
    cam_idle = State(initial=True)
    cam_down = State()
    cam_down_right = State()
    cam_down_left = State()
    cam_right = State()
    cam_left = State()
    cam_up  = State()
    cam_up_right = State()
    cam_up_left = State()

#Define events/transitions
    input_cam_idle = cam_idle.to.itself(internal=True) | cam_down.to(cam_idle) | cam_down_right.to(cam_idle) | cam_down_left.to(cam_idle) | cam_right.to(cam_idle) | cam_left.to(cam_idle) | cam_up.to(cam_idle) | cam_up_right.to(cam_idle) | cam_up_left.to(cam_idle)
    input_cam_down = cam_idle.to(cam_down) | cam_down.to.itself(internal=True) | cam_down_right.to(cam_down) | cam_down_left.to(cam_down)
    input_cam_down_right = cam_idle.to(cam_down_right) | cam_down_right.to.itself(internal=True) | cam_right.to(cam_down_right) | cam_down.to(cam_down_right)
    input_cam_down_left = cam_idle.to(cam_down_left) | cam_down_left.to.itself(internal=True) | cam_left.to(cam_down_left) | cam_down.to(cam_down_left)
    input_cam_right = cam_idle.to(cam_right) | cam_right.to.itself(internal=True) | cam_down_right.to(cam_right) | cam_up_right.to(cam_right)
    input_cam_left = cam_idle.to(cam_left) | cam_left.to.itself(internal=True) | cam_down_left.to(cam_left) |  cam_up_left.to(cam_left)
    input_cam_up = cam_idle.to(cam_up) | cam_up.to.itself(internal=True) | cam_up_right.to(cam_up) | cam_up_left.to(cam_up)
    input_cam_up_right = cam_idle.to(cam_up_right) | cam_up_right.to.itself(internal=True) | cam_right.to(cam_up_right) |  cam_up.to(cam_up_right)
    input_cam_up_left = cam_idle.to(cam_up_left) | cam_up_left.to.itself(internal=True) | cam_left.to(cam_up_left) | cam_up.to(cam_up_left)

#Define Actions
    def on_enter_cam_idle(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))


    def on_enter_cam_down(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))


    def on_enter_cam_down_left(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))


    def on_enter_cam_down_right(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))


    def on_enter_cam_right(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))


    def on_enter_cam_left(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))


    def on_enter_cam_up(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))


    def on_enter_cam_up_right(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))


    def on_enter_cam_up_left(self):
        print(self.current_state)
        message = self.current_state.name.lower().replace(" ", "_")
        message = f"{len(message):<6}" + message
        self.client_socket.send(bytes(message, "utf-8"))

# State machine for the car momvement control
class DriveControl(StateMachine):
    def __init__(self, motors, master_speed):
        self.motors = motors
        self.master_speed = master_speed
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
        self.motors.setSpeed("LEFT", 0)


    def on_enter_forward_right(self):
        self.motors.setDirection("forward_right")
        self.motors.setSpeed("RIGHT", 0)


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
        self.motors.setSpeed("RIGHT", 0)

    def on_enter_backward_left(self):
        self.motors.setDirection("forward_left")
        self.motors.setSpeed("LEFT", 0)
