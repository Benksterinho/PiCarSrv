#!/home/master/pyvenv/bin/python3

import socket

host = "192.168.178.60"
port = 54321
header_size = 6
buffer_size = 10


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
                    print(full_message[header_size:])
                    new_message = True
                    full_message = ''
