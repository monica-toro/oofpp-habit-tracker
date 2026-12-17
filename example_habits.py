#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 11:03:00 2026

@author: monica
"""

from datetime import datetime 
from datetime import timedelta 
from classes.habit import Habit
from classes.habit_manager import HabitManager
from classes.habit_store import HabitStore
import os

def fill_example (db_path="example.db"):
    """function that creates the five habits with their creation date and the completions of the requested 4 weeks of example data.
    
    Args:
        db_path: location of the database, "example.db" if not given. The default database (habits.db) is not used because the example data must not be together with the user data.
        
    Returns: the HabitManager that holds the collection of Habit objects, and the HabitStore that holds the location of the database.
    
    Note: an existing file with this name is deleted first.
    """
    if os.path.exists(db_path):
        os.remove(db_path)
    store=HabitStore(db_path)
    manager=HabitManager()
    start=datetime(2026, 11, 16, 8, 0)
    creation=datetime(2026, 11, 15, 8, 0)
    patterns = [("brush teeth", "daily", range(0, 28)),("clean home", "weekly", [0, 14, 21]),("read a book", "daily", [*range(0,3), *range(7, 14), *range (17,26), 27]),("have sport", "weekly", [0, 7, 14, 21]),("watch or read news", "daily", [*range(0, 7),*range(8, 18), *range(19, 28)])]
    for name, periodicity, days in patterns:
        habit=Habit(name, periodicity, creation=creation)
        manager.add_habit(habit)
        store.save_habit(habit)
        for day in days:
            moment=start+timedelta(days=day)
            habit.record_completion(moment)
            store.save_completion(habit, moment)
    return manager, store

if __name__=="__main__":
    fill_example()
    