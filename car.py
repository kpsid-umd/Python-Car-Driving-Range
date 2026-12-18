""" 
A program that creates a driving range for test driving instances of the Car class. 
Driver: Siddharth Padithaya
Navigator: Rayan Shah
Assignment: Driving Range.py - Exercise 3, INST326
Date: 2/27/2026
"""
from math import cos, radians, sin
class Car:
    """
    A class that describes a car that can turn and drive. It keeps track of the x and y locations of the car and the heading face of the car.
    It uses turn and drive functions to change the location and heading of the car. 
    Attributes:
        x(float): the x location of the car. It is defaulted to 0.0
        y(float): the y location of the car. It is defaulted to 0.0
        heading(float): the direction the car is facing. It is defaulted to 0.0 and is between 0 and 360 degrees.
    
    """
    def __init__(self, x = 0.0, y = 0.0, heading = 0.0):
        """
        Takes in the starting x and y locations of the car and the heading face of the car.
        Args:
            x(float): the starting x location of the car. It is defaulted to 0.0
            y(float): the starting y location of the car. It is defaulted to 0.0
            heading(float): the starting heading face of the car. It is also defaulted to 0.0.
        Returns:
            None
        Side Effects:
            Starts the car at the given x and y locations and the heading face of the car
        """
        self.x = x
        self.y = y
        self.heading = heading
 
    def turn(self, angle):
        """
        Takes in the angle that the car should turn and changes the heading face of the car by the angle
        Args:
            angle(float): the angle that the car should turn. If it is a positive number, the car will turn clockwise
            and if it is a negative number, the car will turn counterclockwise.
        Returns:
            None
        Side Effects:
            Changes the car heading face by the angle that is given. The car heading face is between 0 and 360 degrees.
        """
        self.heading = (self.heading + angle) % 360
    
    def drive(self, distance):
        """
        Takes the distance that the car should drive and changes the x and y locations of the car by multiplying the distance by sin and cos to track the change in x and y locations
        Args:
            distance(float): the distance that the car should drive. It should be a positive number so we can track how far it goes
        Returns:
            None
        Side Effects: 
            Changes the x and y locations of the car by multiplying the distance by sin and cos to keep track of the change in x and y locations.
            The car will keep driving till it reaches the distance it was given.

        """
        self.x += distance * sin(radians(self.heading))
        self.y -= distance * cos(radians(self.heading))

def sanity_check():
        """
        This function creates a test case for the car class by calling the turn and drive functions and then printing the final location and the head face of the car. 
        This check is to make sure that the functions work properly and that the car is in the correct location
        Args:
            None
        Returns:
            car(Car): the car that is created by this sanity_check function. It is returned so we can use it to test the turn and drive functions of the car.
        Side Effects:
            Creates a car and tests the turn and drive functions of the car. It also prints the final location and head face of the car.
        
        """
        car = Car()
        car.turn(90)
        car.drive(10)
        car.turn(30)
        car.drive(20)
        print(f"Location: {car.x}, {car.y}")
        print(f"Heading: {car.heading}")
        return car


if __name__ == "__main__":
    sanity_check()

