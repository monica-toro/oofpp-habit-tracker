#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 10:00:52 2026

@author: monica
"""

from datetime import datetime
class Habit:
    """class that holds the data of one habit and records completions.
    
    Attributes:
        name: name of the habit.
        periodicity: "daily" or "weekly".
        habit_id: unique code for the identification of the habit. It is assigned just after the saving, before is None.
        creation: date and time when the habit was created.
        completions: list with all the check-offs date and time. It is empty at the creation of a new habit.
        """
    def __init__(self,name,periodicity,habit_id=None,creation=None):
        """method that sets up the object, giving its starting attributes.
        
        Args: 
            name: inserted by the user.
            periodicity: inserted by the user.
            habit_id: None when the habit is not saved yet, or the specific id when the habit already has one.
            creation: if the habit already has a creation date and time, the program keeps it. Otherwise it enters the current date and time.
        
        Note:
        "completions" is an empty list because the habit has no completions yet.
        """
        self.name=name
        self.periodicity=periodicity
        self.habit_id=habit_id
        if creation is None:
            creation=datetime.now()
        self.creation=creation
        self.completions=[]
    def record_completion(self,check_off=None):
        """method to record a new completion of a habit.
        
        Args:
            check_off: a datetime for past check-off; the current datetime when it's not given.
            
        Returns: the moment in which the completions is recorded.
        """
        if check_off is None:
            check_off=datetime.now()
        self.completions.append(check_off)
        return check_off
    
