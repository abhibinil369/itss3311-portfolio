# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Abhijith Binil
# Date: October 12, 2026
# File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero.
# Uses: regex (re), file I/O (open), functions from A5
# =========================================================
import re
import random

# Functions from A5
# Creates hero
def create_hero(name, role="Warrior"):
    return name + " the " + role

# Rolls damage using a random number between 1 and 10
def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

# Checks if the hero has enough XP to level up
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level

# Checks that the name has only letters and spaces
def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))

# Checks that the ID is 3 letters followed by 3 numbers
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}\d{3}", code))

# Checks if the email looks like a real email address
def is_valid_email(email):
    return bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email))


# Check if a saved hero file already exists before making a new one
loaded = False
try:
    with open("hero_save.txt", "r") as f:
        line = f.read().strip()
        
    choice = input("Saved hero found. Load it? (Y/N): ")
    if choice.upper() == "Y":
        # Split the line by commas to get each piece of info back
        parts = line.split(",")
        saved_name = parts[0]
        saved_role = parts[1]
        saved_id = parts[2]
        saved_email = parts[3]
        
        saved_title = create_hero(saved_name, saved_role)
        print(f"Welcome back, {saved_title}! (ID: {saved_id}, Email: {saved_email})")
        loaded = True

# If the file does not exist yet on the first run, catch the error so it does not crash        
except FileNotFoundError:
    print("No saved hero found. Let's create one!")

# Only create a new hero if we did not load one above
if not loaded:
    # Ask for name and keep asking if it fails the regex check
    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")

# Ask for ID and keep asking if it does not match 3 letters + 3 digits    
    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("Invalid ID -- must be 3 letters followed by 3 digits. Try again.")
        hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")

# Ask for email and keep asking if it does not match email format    
    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("Invalid email format -- must be like name@domain.com. Try again.")
        email = input("Enter guild email: ")

    # Step 3: Create, Save, and Report
    role = "Warrior"
    description = create_hero(name, role)
    print(description + " has entered the realm!")

    # Save all four values to a text file separated by commas on one line
    with open("hero_save.txt", "w") as f:
        f.write(f"{name},{role},{hero_id},{email}")
    print("Hero saved!")