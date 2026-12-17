#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 10:17:03 2026

@author: monica
"""

import unittest
from classes.habit import Habit
from classes.habit_manager import HabitManager
from datetime import datetime
import os
from classes.habit_store import HabitStore
import sqlite3


class TestHabitManager(unittest.TestCase):
    """unit tests for the methods of the HabitManager class."""
    def setUp(self):
        """creates an empty manager before each test."""
        self.manager=HabitManager()
        
    def test_create_habit_added(self):
        """a new habit is created with a name and a periodicity."""
        habit=self.manager.create_habit("brush teeth","daily")
        self.assertEqual(habit.name,"brush teeth")
        self.assertEqual(habit.periodicity,"daily")
        self.assertIn(habit,self.manager.get_habits())
        self.assertIsInstance(habit,Habit)
        
    def test_create_habit_duplicate(self):
        """when a new habit is created with the same name of another, a ValueError is raised."""
        self.manager.create_habit("brush teeth","daily")
        with self.assertRaises(ValueError):
            self.manager.create_habit("brush teeth","weekly")
    
    def test_find_habit_existent(self):
        """a habit is found by its ID and the same object is returned."""
        habit=self.manager.create_habit("read a book","daily")
        habit.habit_id=1
        result=self.manager.find_habit(1)
        self.assertEqual(result,habit)
    
    def test_find_habit_unknown_id(self):
        """an ID that has no habit raises a ValueError."""
        habit=self.manager.create_habit("read a book","daily")
        habit.habit_id=1
        with self.assertRaises(ValueError):
            self.manager.find_habit(80)
    
    def test_delete_habit(self):
        """habits are deleted using the ID. A deleted habit is no longer in the manager."""
        habit=self.manager.create_habit("brush teeth","daily")
        habit.habit_id=1
        self.manager.delete_habit(1)
        self.assertNotIn(habit,self.manager.get_habits())
        
    def test_get_habits_returns_copy(self):
        """changing the returned list does not chage the habits of the manager."""
        habit=self.manager.create_habit("brush teeth","daily")
        habits=self.manager.get_habits()
        habits.clear()
        self.assertIn(habit,self.manager.get_habits())
    
class TestHabit(unittest.TestCase):
    """unit tests for the methods of the Habit class."""
    def setUp(self):
        """creates a daily habit with no completions before each test."""
        self.habit=Habit("brush teeth","daily")
    
    def test_record_completion_past_date(self):
        """a completion with a given date is returned and added to the completions."""
        moment=datetime(2026,12,1,8,0)
        result=self.habit.record_completion(moment)
        self.assertEqual(result,moment)
        self.assertIn(moment,self.habit.completions)
    
    def test_new_habit_no_completions(self):
        """a new habit has no completions and no ID yet."""
        self.assertEqual(self.habit.completions,[])
        self.assertIsNone(self.habit.habit_id)
    
    def test_record_completion_current_date(self):
        """without a date, the current time is used: a datetime is returned and added to the completions."""
        result=self.habit.record_completion()
        self.assertIsInstance(result,datetime)
        self.assertIn(result,self.habit.completions)
        
class TestHabitStore(unittest.TestCase):
    """unit tests for the methods of the HabitStore class, run on a temporary database."""
    def setUp(self):
        """creates a store that works on a temporary database before each test."""
        self.db_path="test_habits.db"
        self.store=HabitStore(self.db_path)
        
    def tearDown(self):
        """clears the database after each test."""
        os.remove(self.db_path)
    
    def test_save_habit_with_id(self):
        """after a habit is saved, the ID is assigned."""
        habit=Habit("brush teeth","daily")
        self.store.save_habit(habit)
        self.assertIsNotNone(habit.habit_id)
    
    def test_save_and_load(self):
        """a saved habit is loaded back with the same name and periodicity."""
        habit=Habit("brush teeth","daily")
        self.store.save_habit(habit)
        loaded=self.store.load_habits()
        self.assertEqual(len(loaded),1)
        self.assertEqual(loaded[0].name,habit.name)
        self.assertEqual(loaded[0].periodicity,habit.periodicity)
        
    def test_save_and_load_completion(self):
        """a saved completion is loaded back with the same date and time."""
        habit=Habit("brush teeth","daily")
        self.store.save_habit(habit)
        moment=datetime(2026,12,1,8,0)
        habit.record_completion(moment)
        self.store.save_completion(habit,moment)
        loaded=self.store.load_habits()
        self.assertEqual(loaded[0].completions,[moment])
        
    def test_delete_habit_and_completions(self):
        """habit and its completions are deleted from the database."""
        habit=Habit("brush teeth","daily")
        self.store.save_habit(habit)
        moment=datetime(2026,12,1,8,0)
        habit.record_completion(moment)
        self.store.delete_habit(habit.habit_id)
        loaded=self.store.load_habits()
        self.assertEqual(loaded,[])
        connection=sqlite3.connect(self.db_path)
        rows=connection.execute("SELECT * FROM completions").fetchall()
        connection.close()
        self.assertEqual(rows,[])
        
    
if __name__=="__main__":
    unittest.main()
    