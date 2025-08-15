#!/home/master/pyvenv/bin/python3

import socket
from lib_state_machines import DriveControl
from lib_l298nh_bridge import L298N_motor
from lib_servo_control import CamControl
from threading import Thread
from threading import Event
from sense_hat import SenseHat
import time
import queue
from adafruit_servokit import ServoKit

def sense_hat_text():
    sense = SenseHat()
    sense.rotation = 270
    orange = (236, 102, 2)
    petrol = (0, 153, 153)
    while run_event.is_set():
        sense.show_message("SHS IT rocks!!!", text_colour=petrol, back_colour=orange, scroll_speed=0.07)


def cam_worker(cam_cmd_queue):
    yaw_angle = 86
    pitch_angle = 170
    while run_event.is_set():
        if cam_new_cmd_event.is_set():
            cam_cmd = cam_cmd_queue.get()
            cam_new_cmd_event.clear()

        match cam_cmd:
            case "cam_right":
                yaw_angle = yaw_angle+2
                if yaw_angle < 170:
                    kit.servo[yaw_channel].angle = yaw_angle

            case "cam_left":
                yaw_angle = yaw_angle-2
                if yaw_angle > 10:
                    kit.servo[yaw_channel].angle = yaw_angle

            case "cam_up":
                pitch_angle = pitch_angle-2
                if pitch_angle > 90:
                    kit.servo[pitch_channel].angle = pitch_angle

            case "cam_down":
                pitch_angle = pitch_angle+2
                if pitch_angle < 170:
                    kit.servo[pitch_channel].angle = pitch_angle

            case _:
                pass

        time.sleep(0.1)

try:
    # Prepare Threading Events
    run_event = Event()
    run_event.set()
    cam_new_cmd_event = Event()
    cam_new_cmd_event.set()
    #Prepare Thread Queues
    cam_cmd_queue = queue.Queue()
    cam_cmd_queue.put("cam_idle")
    # Prepare Threads
    text_thread = Thread(target=sense_hat_text)
    cam_worker_thread = Thread(target=cam_worker, args=(cam_cmd_queue,))
    # Start the threads
    text_thread.start()
    cam_worker_thread.start()

    # Parameters for the socket server
    host = "192.168.10.1"
#    host = "192.168.178.60"
    port = 54321
    header_size = 6
    buffer_size = 10

    # Channels on the PCA9685 connected to the L298N
    pca_channel_left = 1
    pca_channel_right = 0 

    #GPIO Pins connected to the L298N
    in_left_1 = 6
    in_left_2 = 13
    in_right_1 = 19
    in_right_2 = 26

    #Servo Channels on the PCA9685
    yaw_channel = 2
    pitch_channel = 3
    kit = ServoKit(channels=16)
    
    # Create  motors instance and intitial speed 
    motors = L298N_motor(pca_channel_left, in_left_1, in_left_2, pca_channel_right, in_right_1, in_right_2)
    master_speed = 50

    # Create DriveControl instance
    dc = DriveControl(motors, master_speed) 

    # Create CamControl instance
    cc = CamControl(yaw_channel, pitch_channel)
    cc.default_cam()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()

        while True:
            print("Listen for connection")
            conn, addr = s.accept()

            with conn:
                print(f"Connection established from {addr}")
                full_message = ''
                new_message = True
                while True:
                    message = conn.recv(buffer_size)
                    if not message:
                         break

                    if new_message:
                        message_length = int(message[:header_size])
                        new_message = False

                    full_message += message.decode("utf-8")

                    if len(full_message)-header_size == message_length:
                        command = full_message[header_size:]
                        print(f"Received command: {command}")
                        match command.upper():
                            case "IDLE":
                                dc.input_idle()

                            case "FORWARD":
                                dc.input_forward()

                            case "FORWARD_RIGHT":
                                dc.input_forward_right()

                            case "FORWARD_LEFT":
                                dc.input_forward_left()

                            case "BACKWARD":
                                dc.input_backward()

                            case "BACKWARD_LEFT":
                                dc.input_backward_left()

                            case "BACKWARD_RIGHT":
                                dc.input_backward_right()

                            case "RIGHT":
                                dc.input_right()

                            case "LEFT":
                                dc.input_left()

                            case "CAM_IDLE":
                                cam_cmd_queue.put("cam_idle")
                                cam_new_cmd_event.set()

                            case "CAM_RIGHT":
                                cam_cmd_queue.put("cam_right")
                                cam_new_cmd_event.set()

                            case "CAM_LEFT":
                                cam_cmd_queue.put("cam_left")
                                cam_new_cmd_event.set()

                            case "CAM_UP":
                                cam_cmd_queue.put("cam_up")
                                cam_new_cmd_event.set()

                            case "CAM_DOWN":
                                cam_cmd_queue.put("cam_down")
                                cam_new_cmd_event.set()

                            case _:
                                pass

                        new_message = True
                        full_message = ''

except (KeyboardInterrupt, SystemExit):
    print("Graceful shutdown initiated")
    run_event.clear()
    text_thread.join()
    cam_worker_thread.join()
    sense = SenseHat()
    sense.clear()
