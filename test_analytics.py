#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 09:21:17 2026

@author: monica
"""

import unittest
from datetime import datetime 
from classes.habit import Habit
import analytics

class TestAnalytics(unittest.TestCase):
    """unit tests for the functions of the analytics module."""
    def setUp(self):
        """creates the habits used in the tests: two daily with different streaks, one weekly and one with no completions."""
        self.daily_habit=Habit("brush teeth","daily")
        self.daily_habit.record_completion(datetime(2026,12,1,8,0))
        self.daily_habit.record_completion(datetime(2026,12,2,8,0))
        self.daily_habit.record_completion(datetime(2026,12,3,8,0))
        
        self.weekly_habit=Habit("clean home","weekly")
        self.weekly_habit.record_completion(datetime(2026,12,2,8,0))
        self.weekly_habit.record_completion(datetime(2026,12,9,8,0))
        
        self.gap_habit=Habit("read a book","daily")
        self.gap_habit.record_completion(datetime(2026, 12, 1, 8, 0))
        self.gap_habit.record_completion(datetime(2026, 12, 2, 8, 0))
        self.gap_habit.record_completion(datetime(2026, 12, 3, 8, 0))
        self.gap_habit.record_completion(datetime(2026, 12, 5, 8, 0))
        self.gap_habit.record_completion(datetime(2026, 12, 6, 8, 0))
        
        self.empty_habit=Habit("watch or read news","daily")
        
    
    def test_all_habits_returns_habits(self):
        """all habits are returned in a new list."""
        habits=[self.daily_habit, self.weekly_habit]
        result=analytics.all_habits(habits)
        self.assertEqual(result,habits)
        self.assertIsNot(result,habits)
        
    def test_all_habits_empty_list(self):
        """an empty list gives back an empty list."""
        habits=[]
        result=analytics.all_habits(habits)
        self.assertEqual(result,[])
        self.assertIsNot(result, habits)
        
    def test_habits_per_periodicity_daily(self):
        """a new list with all the daily habits is returned."""
        habits=[self.daily_habit,self.weekly_habit]
        result=analytics.habits_per_periodicity(habits,"daily")
        self.assertEqual(result,[self.daily_habit])
    
    def test_habits_per_periodicity_weekly(self):
        """a new list with all the weekly habits is returned."""
        habits=[self.daily_habit,self.weekly_habit]
        result=analytics.habits_per_periodicity(habits,"weekly")
        self.assertEqual(result,[self.weekly_habit])
    
    def test_habit_per_periodicity_unmatched(self):
        """no habit has the requested periodicity: an empty list is returned."""
        habits=[self.daily_habit]
        result=analytics.habits_per_periodicity(habits,"weekly")
        self.assertEqual(result,[])
    
    def test_longest_streak_daily(self):
        """the longest streak for daily habit is returned."""
        result=analytics.longest_streak(self.daily_habit)
        self.assertEqual(result,3)
        
    def test_longest_streak_weekly(self):
        """the longest streak for weekly habit is returned. Consecutive weeks count as a streak."""
        result=analytics.longest_streak(self.weekly_habit)
        self.assertEqual(result,2)
        
    def test_longest_streak_gap(self):
        """a gap between completions (break) ends the streak: the longest is returned."""
        result=analytics.longest_streak(self.gap_habit)
        self.assertEqual(result,3)
        
    def test_longest_streak_empty(self):
        """when there's no completion yet, the longest streak is 0."""
        result=analytics.longest_streak(self.empty_habit)
        self.assertEqual(result,0)
    
    def test_longest_streak_overall(self):
        """the longest streak among all the habits and the corresponding habit are returned."""
        habits=[self.weekly_habit,self.daily_habit]
        result=analytics.longest_streak_overall(habits)
        self.assertEqual(result,(self.daily_habit,3))
    
    def test_longest_streak_overall_empty(self):
        """when there's no habit yet, the longest streak is 0 and the habit is None."""
        habits=[]
        result=analytics.longest_streak_overall(habits)
        self.assertEqual(result,(None,0))
    
    def test_longest_streak_overall_tie(self):
        """on a tie, the first habit of the list is returned with its streak."""
        habits=[self.daily_habit,self.gap_habit]
        result=analytics.longest_streak_overall(habits)
        self.assertEqual(result,(self.daily_habit,3))
        


if __name__=="__main__":
    unittest.main()
    