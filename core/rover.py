# -*- coding: utf-8 -*-
"""
Created on Fri May 15 00:43:18 2026

@author: godfr
"""

class Rover:
    def __init__(self, speed, battery):
        self.speed = speed
        self.battery = battery
        self.direction = "forward"
        
    def accelerate(self):
        self.speed += 5
        return self.speed
        
    def brake(self):
        self.speed -= 5
        return self.speed
    
    def turn(self, direction):
        self.direction = direction
        return self.direction
    
Rover1 = Rover(30,90)

#regulating from lower value to 90 and maintaining constant at 90
# while Rover1.speed < 90:
#     print(Rover1.accelerate())
#     if Rover1.speed >= 90: #set speed limit
#         print(Rover1.brake())

while True:
    Rover1.battery -= 1
    print(Rover1.battery)
    if Rover1.battery <= 5:
        print(f"BATTERY CRITICALLY LOW!!! ({Rover1.battery}%)")
        break
    

