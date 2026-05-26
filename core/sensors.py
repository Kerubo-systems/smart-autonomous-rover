# -*- coding: utf-8 -*-
"""
Created on Mon May 25 17:38:40 2026

@author: godfr
"""

class Sensors():
    def __init__(self, rover):
        self.rover = rover
   
        
class BatterySensor(Sensors):
    def detect_battery_level(self, rover):
        if rover.battery >= 75:
            battery_health = "STRONG"
            
        elif rover.battery >= 50:
            battery_health = "GOOD"
            
        elif rover.battery >= 25:
            battery_health = "AVERAGE"
            
        elif rover.battery > 15:
            battery_health = "LOW"
            
        else:
            battery_health = "CRITICAL"
            
        return battery_health

