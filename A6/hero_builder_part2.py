# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Kailash Karthikeyan
# Date: 10/12/26
# File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero.
# Uses: regex (re), file I/O (open), functions from A5
# =========================================================
import re
import random

def create_hero(name, role="Warrior"):
    return f"{name} the {role} has entered the realm!"


def roll_damage(weapon, bonus=0):
    base = random.randint(1,10)
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} = {total} damage!"

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level


def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))

def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}\d{3}", code))

def is_valid_email(email):
    return bool(re.fullmatch(r"[\w.-]+@[\w.-]+\.[A-Za-z]{2,}", email))

loaded = False
try:
    #this block of code opens and reads the text file and asks the user whether they want to load it or not. if yes, then the program prints back the saved data and ends.
    with open("hero_save.txt", "r") as f:
        line = f.read()
        choice = input("Saved hero found. Load it? (Y/N): ")
        if choice.upper() == "Y":
            name, role, hero_id, email = line.strip().split(",")
            print(f"Welcome back, {name} the {role}! (ID: {hero_id}, Email: {email})")
            loaded = True
except FileNotFoundError:
    print("No saved hero found. Let's create one!")

if not loaded:
    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")

    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("Invalid ID -- must be 3 letters followed by 3 digits. Try again.")
        hero_id = input("Enter hero ID: ")

    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("Invalid email -- use format something@something.something. Try again.")
        email = input("Enter guild email: ")

    role = "Warrior"
    description = create_hero(name, role)
    print(description)

    with open("hero_save.txt", "w") as f:
        f.write(f"{name},{role},{hero_id},{email}\n")
    print("Hero saved!")
