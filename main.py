# -*- coding: utf-8 -*-
"""
Created on Wed May 20 19:58:00 2026

@author: godfr
"""

from core.rover import Rover
from core.sensors import BatterySensor
import time, random

Engine_on = True

Rover1 = Rover(130,90)
batterysensor= BatterySensor(Rover1)
Rover1.add_sensor(batterysensor)
        
while True:
    
    if random.random() < 0.2:
        Rover1.turn(Rover1.direction)
    
    time.sleep(0.5)
    

    Rover1.drain_battery()
    

    if Rover1.speed < Rover1.target_speed:
        Rover1.accelerate()
    elif Rover1.speed > Rover1.target_speed:
        Rover1.brake()
        
    Rover1.update()
    battery_health=batterysensor.detect_battery_level(Rover1)        

    print(f"Speed: {Rover1.speed} km/h | Battery: {Rover1.battery}%  {battery_health}| Dir: {Rover1.direction} {round(Rover1.distance,2)}km")
    
    if Rover1.battery <= 15:
        print(f"BATTERY CRITICALLY LOW! ({Rover1.battery}%: {battery_health})")
        break
 
