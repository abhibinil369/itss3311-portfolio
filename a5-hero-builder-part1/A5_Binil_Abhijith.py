# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Abhijith Binil
# Date: [Submission Date]
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random
# Creates hero
def create_hero(name, role="Warrior"):
    # returns the combined name and role
    return name + " the " + role

# Rolls damage
def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    # Formatting the string and returning both the values
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

# Level up
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level

# The Menu Loop
playing = True
while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ")
    if choice == "1":
        name = input("Enter hero name: ")
        use_default = input("Use default role (Warrior)? (Y/N): ")

        if use_default == "Y" or use_default == "y":
            hero = create_hero(name)
        else:
            role = input("Enter role: ")
            hero = create_hero(name, role)

        print(hero + " has entered the realm!")

    elif choice == "2":
        weapon = input("Enter weapon: ")
        use_default = input("Use default bonus (0)? (Y/N): ")

        if use_default == "Y" or use_default == "y":
            result = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            result = roll_damage(weapon, bonus)

# result 1 is the text message returned from the function
        print(result[1])
    elif choice == "3":
        current_lvl = int(input("Enter current level: "))
        use_default = input("Use default XP gain (50)? (Y/N): ")
        if use_default == "Y" or use_default == "y":
            new_lvl = level_up(current_lvl)
        else:
            xp = int(input("Enter XP: "))
            new_lvl = level_up(current_lvl, xp)
        if new_lvl > current_lvl:
            print("Level up! You are now level " + str(new_lvl))
        else:
            print("Not enough XP to level up. Still level " + str(current_lvl) +
".")
    elif choice == "Q" or choice == "q":
        print("Farewell, adventurer!")
        playing = False
