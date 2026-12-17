#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 10:04:31 2026

@author: monica
"""

from classes.habit_manager import HabitManager
from classes.habit_store import HabitStore
from datetime import datetime 
import analytics
import sys


PREDEFINED=[("brush teeth","daily"),("clean home","weekly"),("read a book","daily"),("have sport","weekly"),("watch or read news","daily")]

class BackToMenu(Exception):
    """exception reiased when the user types "menu" on any page to lead back to the main menu."""
    
def ask(prompt):
    """function that asks the user a question and allows to type "menu" to go back to the main menu.
    
    Args:
        prompt: message shown in each question.
        
    Returns: the answer given.
    
    Raises: BackToMenu if the user types "menu".
    """
    answer=input(prompt + "(type menu to go back to the main menu):")
    if answer.strip().lower()=="menu":
        raise BackToMenu
    return answer

def start(db_path="habits.db"):
    """function that starts the app. it creates the manager and the store. On the first start, it creates and saves the predefined habits, otherwise it loads the already created habits.
    
    Args:
        db_path: location of the database, "habits.db" if not given.
        
    Returns: the HabitManager that holds the collection of Habit objects, and the HabitStore that holds the location of the database.
    """
    store=HabitStore(db_path)
    manager=HabitManager()
    loaded=store.load_habits()
    if not loaded:
        for name, periodicity in PREDEFINED:
            habit=manager.create_habit(name,periodicity)
            store.save_habit(habit)
    else:
        for habit in loaded:
            manager.add_habit(habit)
    return manager, store
def choose_habit(habits):
    """function that allows the user to choose a habit in the list based on the number of the line.
    
    Args:
        habits: list of all Habit objects.
        
    Returns: the habit chosen by the user.
    
    Raises: BackToMenu if the user types "menu".
    """
    for number, habit in enumerate(habits, start=1):
        print(number, "-", habit.name)
    while True:
        answer=ask("Number")
        try:
            position=int(answer)-1
            if position <0:
                raise IndexError
            chosen_habit=habits[position]
            break
        except ValueError:
            print("Write in the correct format")
        except IndexError:
            print("Choose an existing number")
    return chosen_habit 
    
def main(db_path="habits.db"):
    """function that shows the menu and all the options that can be chosen by the user with the corresponding number. It runs until the user leaves (exit option) and calls the start first, to get the manager and the store.
    
    Args:
        db_path: name of the database file to use.
    """
    manager, store=start(db_path)
    running=True
    while running: 
        print("1- check-off")
        print("2- create a new habit")
        print("3- delete an old habit")
        print("4- analysis")
        print("5 - exit")
        choice=input("Choose a number:")
        try:
            if choice=="1":
                print("Which habit have you completed? Insert the number")
                habits=manager.get_habits()
                chosen_habit=choose_habit(habits) 
                while True:
                    completion_answer=ask("Is this a past completion? Answer no if it's not, otherwise insert the date and the time (dd/mm/yyyy hh:mm)")
                    if completion_answer=="no":
                        moment=chosen_habit.record_completion()
                        break
                    try:
                        past_completion=datetime.strptime(completion_answer, "%d/%m/%Y %H:%M")
                        if past_completion > datetime.now():
                            print("The date cannot be in the future")
                            continue
                        moment=chosen_habit.record_completion(past_completion)
                        break
                    except ValueError:
                        print("Write in the correct format")
                store.save_completion(chosen_habit, moment)
                print("Completion recorded for", chosen_habit.name) 
                
            elif choice=="2":
                print("Create a new habit")
                while True:
                    while True:
                        habit_name=ask("Name").strip()
                        if habit_name=="":
                            print("Write a name")
                            continue
                        break
                    periodicities=["daily","weekly"]
                    for number, text in enumerate(periodicities, start=1):
                        print(number, "-", text)
                    while True:
                        periodicity_answer=ask("Periodicity")
                        try:
                            position=int(periodicity_answer)-1
                            if position <0:
                                raise IndexError
                            chosen_periodicity=periodicities[position]
                            break
                        except ValueError:
                            print("Write in the correct format")
                        except IndexError:
                            print("Choose an existing number")
                    try:
                        new_habit=manager.create_habit(habit_name,chosen_periodicity)
                        store.save_habit(new_habit)
                        print("Habit created:",new_habit.name)
                        break
                    except ValueError:
                        print("Write a name that has not been used yet")
    
            elif choice=="3":
                print("Which habit do you want to delete?")
                chosen_habit=choose_habit(manager.get_habits())
                while True:
                    delete_answer=ask("Are you sure? All the data associated with this habit will be deleted. Yes/no").lower()
                    if delete_answer=="yes":
                        manager.delete_habit(chosen_habit.habit_id)
                        store.delete_habit(chosen_habit.habit_id)
                        print("Habit deleted:", chosen_habit.name)
                        break
                    elif delete_answer=="no":
                        break
                    else:
                        print("Enter only yes or no")
                
            elif choice=="4":
                sub_menu=["all habits","habits per periodicity","longest streak overall","longest streak for a specific habit"]
                for number, text in enumerate(sub_menu, start=1):
                    print(number,"-",text)
                while True:
                    option_answer=ask("Number")
                    try:
                        option_position=int(option_answer)-1
                        if option_position <0:
                            raise IndexError
                        chosen_option=sub_menu[option_position]
                        break
                    except ValueError:
                        print("Write in the correct format")
                    except IndexError:
                        print("Choose an existing number")
                if option_position==0:
                    habits=analytics.all_habits(manager.get_habits())
                    if not habits:
                        print("no habits here")
                    else:
                        for habit in habits:
                            print(habit.name, "-", habit.periodicity)
                            
                elif option_position==1:
                    periodicities=["daily","weekly"]
                    for number, text in enumerate(periodicities, start=1):
                        print(number,"-",text)
                    while True:
                        periodicity_answer=ask("Periodicity")
                        try:
                            periodicity_position=int(periodicity_answer)-1
                            if periodicity_position <0:
                                raise IndexError
                            chosen_periodicity=periodicities[periodicity_position]
                            break
                        except ValueError:
                           print("Write in the correct format")
                        except IndexError:
                            print("Choose an existing number") 
                    periodicity_habits=analytics.habits_per_periodicity(manager.get_habits(), chosen_periodicity)
                    if not periodicity_habits:
                        print("no "+ chosen_periodicity +" habits")
                    else:
                        for habit in periodicity_habits:
                            print(habit.name) 
                    
                elif option_position==2:
                    best_habit, best_streak=analytics.longest_streak_overall(manager.get_habits())
                    if best_habit is None:
                        print("no habits here")
                    elif best_streak==0:
                        print("no completions yet")
                    else:
                        print(best_habit.name, best_habit.periodicity, best_streak)
                        
                elif option_position==3:
                    habits=manager.get_habits()
                    if not habits:
                        print("no habits here")
                    else:
                        habit=choose_habit(habits)
                        streak=analytics.longest_streak(habit)
                        if streak==0:
                            print("no completions yet")
                        else:
                            print(habit.name, habit.periodicity, streak)
                
                    
            elif choice=="5":
                running=False
            else:
                print("Choose an existing number")
        except BackToMenu:
            continue
            

if __name__=="__main__":
    if len(sys.argv)>1:
        main(sys.argv[1])
    else:
        main()
        
    
