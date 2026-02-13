import serial
from playsound import playsound
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

ser = serial.Serial('COM5', 9600)
print("searching for fire...")

fire_active = False

while True:
    data = ser.readline().decode().strip()

    if data == "FIRE" and not fire_active:
        print("Fire detected! Playing sound.")
        playsound("fire.wav")
        fire_active = True

    elif data == "CLEAR":
        print("Fire cleared.")
        fire_active = False

