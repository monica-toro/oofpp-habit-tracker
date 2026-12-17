#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 08:58:58 2026

@author: monica
"""
from functools import reduce
from datetime import timedelta

def habits_per_periodicity(habits, periodicity):
    """function that returns a list of habits with the same periodicity.
    
    Args:
        habits: list of all the Habit objects.
        periodicity: "daily" or "weekly".
        
    Returns: a new list of the habits with the periodicity chosen by the user.
    """
    periodicity_habits=list(filter(lambda habit: habit.periodicity==periodicity, habits))
    return periodicity_habits

def all_habits(habits):
    """function that returns a list with all the habits.
    
    Args:
        habits: list of all the Habit objects.
    
    Returns: new list with the same habits as the one received.
    """
    return list(habits)

def update(memory, day, step):
    """function that updates the streak with the new completion's date.
    
    Args:
        memory: tuple with previous (last date of completion), current ( current streak), best (best streak).
        day: date of the completion.
        step: number of days between two consecutive completions. 
              For daily habits it is 1. For weekly habits it is 7 (each weekly completion is treated as if it were completed on Monday so the difference must be always 7).
    
    Returns: tuple with the date of the completion, the updated streak, the updated best streak.
    """
    previous,current,best=memory
    if previous is not None and (day-previous).days==step:
        current+=1
    else:
        current=1
    best=max(best,current)
    return (day, current, best)

def longest_streak(habit):
    """function that returns the longest streak for a specific habit with defined periodicity.
    
    Args:
        habit: the specific habit.
    
    Returns: biggest number of consecutive completions (best streak). If the habit has no completions yet, the return is 0.
    """
    if habit.periodicity=="daily":
        streak_period=lambda completion: completion.date()
        step=1
    else: 
        streak_period=lambda completion: completion.date()-timedelta(days=completion.date().weekday())
        step=7
    periods=sorted(set(map(streak_period, habit.completions)))
    result=reduce(lambda memory, period: update(memory, period, step), periods,(None,0,0))
    return result[2]

def longest_streak_overall(habits):
    """function that returns the longest streak of all the habits.
    
    Args: 
        habits: list of all the Habit objects.
        
    Returns: Habit object and streak of the habit with the biggest streak. If the habits list is empty, it returns (None,0).
    """
    streak_per_habit=list(map(lambda habit:(habit, longest_streak(habit)), habits))
    best_streak=reduce(lambda a, b: a if a[1] >= b[1] else b, streak_per_habit, (None,0))
    return best_streak

    
    