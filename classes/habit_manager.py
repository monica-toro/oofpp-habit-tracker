#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 10:01:14 2026

@author: monica
"""
from classes.habit import Habit

class HabitManager:
    """class that holds the collection of Habit objects.
    
    Attributes:
        habit_objects: list containing Habit objects the program is using.
    """
    def __init__(self):
        """method that sets up the manager with an empty list. The class HabitStore hands over the habit objects later."""
        
        self.habit_objects=[]
    def add_habit(self,habit):
        """method to add a habit to the collection.
        
        Args:
            habit: specific Habit object which is added to the list.
        """
        self.habit_objects.append(habit)
    
    
    def create_habit(self,name,periodicity):
        """method to create a new habit and add it to the collection.
        
        Args:
            name: name chosen by the user.
            periodicity: "daily" or "weekly", chosen by the user as well.
            
        Raises: ValueError exception occurs when the chosen name is the same of an existing habit.
        
        Returns: the just created Habit object.
        """
        for habit in self.habit_objects:
            if habit.name==name:
                raise ValueError("Write a name that has not been used yet")
        new_habit=Habit(name,periodicity)
        self.add_habit(new_habit)
        return new_habit
      
    def find_habit(self,habit_id):
        """method that finds a habit based on its ID.
        
        Args:
            habit_id: unique code associated to the habit to find.
        
        Returns: it hands back the whole object.
        
        Raises: ValueError exception when an ID is linked to no habit.
        """
        for habit in self.habit_objects:
            if habit.habit_id==habit_id:
                return habit
        raise ValueError("No habit with this ID")
            
    def delete_habit(self,habit_id):
        """method to delete a habit based on its ID.
        
        Args:
            habit_id: unique code linked to the habit to delete.
            
        Raises: ValueError exception raised by the find_habit method when an ID is linked to no habit.
        """
        chosen_habit=self.find_habit(habit_id)
        self.habit_objects.remove(chosen_habit)
        
    def get_habits(self):
        """method to hand over a copy of the list of Habit objects to analytics module.
        
        Returns: the list is a copy containing Habit objects so analytics module doesn't modify the original one.
        """
        return list(self.habit_objects)
    