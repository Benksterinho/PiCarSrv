from adafruit_servokit import ServoKit
from threading import Thread
from time import sleep

kit = ServoKit(channels=16)

class CamControl:
    def __init__(self, yaw_channel, pitch_channel):
        self.yaw_channel = yaw_channel
        self.yaw_default = 86
        self.pitch_channel = pitch_channel
        self.pitch_default = 170
        self.kit = ServoKit(channels=16)


    def default_cam(self):
        self.kit.servo[self.yaw_channel].angle = self.yaw_default
        self.kit.servo[self.pitch_channel].angle = self.pitch_default


    def cam_worker(self, run_event):
        while run_event.is_set():
            print("Running ....")
            time.sleep(1)


    def start_cam_worker(self, run_event):
        cam_worker = Thread(target=self.cam_worker, args=(run_event))
        cam_worker.start()
        cam_worker.join()

