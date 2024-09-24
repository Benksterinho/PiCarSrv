#!/home/master/pyvenv/bin/python3

import socket
from lib_drive_controler import DriveControl
from lib_l298nh_bridge import L298N_motor
from threading import Thread
from threading import Event
from sense_hat import SenseHat

def sense_hat_text():
    sense = SenseHat()
    sense.rotation = 270
    orange = (236, 102, 2)
    petrol = (0, 153, 153)
    while run_event.is_set():
        sense.show_message("SHS IT rocks!!!", text_colour=petrol, back_colour=orange, scroll_speed=0.07)


try:
    text_thread = Thread(target=sense_hat_text)
    run_event = Event()
    run_event.set()
    text_thread.start()

    # Parameters for the socket server
#    host = "192.168.10.1"
    host = "192.168.178.60"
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

    # Create  motors instance and intitial speed 
    motors = L298N_motor(pca_channel_left, in_left_1, in_left_2, pca_channel_right, in_right_1, in_right_2)
    master_speed = 50
    # Create DriveControl instance
    dc = DriveControl(motors, master_speed) 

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

                            case _:
                                pass

                        new_message = True
                        full_message = ''

except (KeyboardInterrupt, SystemExit):
    print("Graceful shutdown initiated")
    run_event.clear()
    text_thread.join()
    sense = SenseHat()
    sense.clear()
