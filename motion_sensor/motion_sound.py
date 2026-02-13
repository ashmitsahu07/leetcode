import serial
import pygame
import time

arduino = serial.Serial('COM5', 9600)
time.sleep(2)

pygame.mixer.init()
pygame.mixer.music.load(
    r"C:\Users\Ashmit\OneDrive\Desktop\College\vscodeprgm\motion_sensor\sound.wav"
)

print("Looking for motion...")

while True:
    data = arduino.readline().decode().strip()

    if data == "MOTION":
        print("Motion detected! Playing sound.")
        pygame.mixer.music.play()

    elif data == "STOP":
        print("Motion stopped.")

