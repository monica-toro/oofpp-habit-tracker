#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 10:01:04 2026

@author: monica
"""

import sqlite3
from datetime import datetime 
from classes.habit import Habit

class HabitStore:
    """class that holds the location of the database.
    
    Attributes:
        db_path: location of the database.
    """
    def __init__(self, db_path="habits.db"):
        """method that sets up the location of the database.
        
        Args:
            db_path: location of the database, "habits.db" if not given.
            
        Note:
            self.create_tables() is necessary so the tables are created automatically at the first start and at every start.
        """
        self.db_path=db_path
        self.create_tables()
        
    def create_tables(self):
        """method to create the tables of the database.
        
        If the tables already exist, they are not created.
        """
        connection=sqlite3.connect(self.db_path)
        cursor=connection.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS habits(id INTEGER PRIMARY KEY, name TEXT, periodicity TEXT, creation_date TEXT, creation_time TEXT)")
        cursor.execute("CREATE TABLE IF NOT EXISTS completions(completion_date TEXT, completion_time TEXT, habit_id INTEGER, FOREIGN KEY(habit_id) REFERENCES habits(id))")
        connection.commit()
        connection.close()
    
    def save_habit(self,habit):
        """method to save a new habit.
        
        Args: 
            habit: the habit to save.
            
        Note:
            lastrowid reads the ID assigned by the database, which was None before this method.
        """
        connection=sqlite3.connect(self.db_path)
        cursor=connection.cursor()
        creation_date=habit.creation.strftime("%Y-%m-%d")
        creation_time=habit.creation.strftime("%H:%M:%S")
        cursor.execute("INSERT INTO habits (name, periodicity, creation_date, creation_time) VALUES (?, ?, ?, ?)",(habit.name, habit.periodicity, creation_date, creation_time))
        habit.habit_id=cursor.lastrowid
        connection.commit()
        connection.close()
    
    def save_completion(self, habit, completion):
        """method to save a check-off.
        
        Args:
            habit: links to the corresponding habit through the ID.
            completion: datetime of the completion.
        """
        connection=sqlite3.connect(self.db_path)
        cursor=connection.cursor()
        completion_date=completion.strftime("%Y-%m-%d")
        completion_time=completion.strftime("%H:%M:%S")
        cursor.execute("INSERT INTO completions (completion_date, completion_time, habit_id) VALUES (?,?,?)",(completion_date, completion_time, habit.habit_id))
        connection.commit()
        connection.close()
    
    def delete_habit(self, habit_id):
        """method to delete a habit from both the habits table and the completions table.
        
        Args: 
            habit_id: the habit to delete is recognized in both tables by the ID.
        """
        connection=sqlite3.connect(self.db_path)
        cursor=connection.cursor()
        cursor.execute("DELETE FROM completions WHERE habit_id=?",(habit_id,))
        cursor.execute("DELETE FROM habits WHERE id=?",(habit_id,))
        connection.commit()
        connection.close()
    
    def load_habits(self):
        """method to load the data saved in the database.
        
        Returns: a list of Habit objects, each habit already contains its completions.
        """
        connection=sqlite3.connect(self.db_path)
        cursor=connection.cursor()
        
        habits=[]
        cursor.execute("SELECT id, name, periodicity, creation_date, creation_time FROM habits")
        habit_rows=cursor.fetchall()
        for row in habit_rows:
            habit_id, name, periodicity, creation_date, creation_time = row
            creation=datetime.strptime(creation_date+ " "+ creation_time, "%Y-%m-%d %H:%M:%S")
            habit=Habit(name, periodicity, habit_id, creation)
            cursor.execute("SELECT completion_date, completion_time FROM completions WHERE habit_id = ?",(habit_id,))
            completion_rows=cursor.fetchall()
            for completion_row in completion_rows:
                completion_date, completion_time=completion_row
                completion=datetime.strptime(completion_date+ " "+ completion_time, "%Y-%m-%d %H:%M:%S")
                habit.completions.append(completion)
            habits.append(habit)
        connection.close()
        return habits
    
        
        
        
        
        
    
    