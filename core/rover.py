# -*- coding: utf-8 -*-
"""
Created on Fri May 15 00:43:18 2026

@author: godfr
"""
import random

class Rover:
    def __init__(self, speed,battery):
        self.distance = 0
        self.speed = speed
        self.target_speed = 70
        self.battery = battery
        self.directions = ["forward", "reverse", "left", "right"]
        self.direction = "forward"
        self.sensors = []
        
    def accelerate(self):
        if self.speed < 65:
            self.speed += 5
        elif self.speed < 70:
            self.speed += 1
        return self.speed
            
    def brake(self):
        if self.speed > 75:
            self.speed -= 5
        elif self.speed > 70:
            self.speed -= 1
        return self.speed
            
    def update(self):
        if self.direction == "forward":
            self.distance += self.speed *0.01
        elif self.direction == "reverse":
            self.distance -= self.speed *0.01
        return self.distance
            
    def turn(self, direction):
        random_no = random.randint(0,3)
        self.direction = self.directions[random_no]
        return self.direction
    
    def drain_battery(self):
        if self.speed >= 150:
            self.battery -= 4
        elif self.speed >= 100:
            self.battery -= 3
        elif self.battery >= 50:
            self.battery -= 2
        else:
            self.battery -= 1
            
        return self.battery
    
    def add_sensor(self, sensor):
        for sensor in self.sensors:
            if sensor not in self.sensors:
                self.sensors.append(sensor)
        return self.sensors
    
  