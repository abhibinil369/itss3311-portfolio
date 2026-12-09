# Assignment 5: Hero Builder Part 1

## What It Does
This interactive Python RPG toolkit uses reusable functions with default and custom parameters, conditional logic, loops, and a menu-driven interface to create hero characters, calculate damage rolls, and track XP-based level-ups.

## How to Run It
This program uses standard Python 3 with no external dependencies.

**Option 1: VS Code**
1. Open the `a5-hero-builder-part1` folder in VS Code.
2. Open `A5_Binil_Abhijith.py`.
3. Click **Run Python File** in the top-right corner.

**Option 2: Terminal**
```bash
python3 A5_Binil_Abhijith.py
```

## Screenshot
<img width="878" height="453" alt="Screenshot 2026-12-09 at 5 21 27 PM" src="https://github.com/user-attachments/assets/e794c640-0997-45c0-b5d9-c7670f3e86de" />

## Discussion Prompt Reflection
**Prompt:** Why do well-designed functions return values instead of printing them?

When a function returns its message, the rest of the program gets to choose what to do with it. It could print it, but a scoreboard could also save it, a store could check the damage number to price an item, or a test could check that it's correct. If the function printed the message itself, it would only work for showing text on the screen, and nothing else could reuse the result. Returning keeps the function flexible: it does one job (working out the damage) and leaves showing the result to other code.

## Acknowledgments
This code was written all by myself for the A4 assignment and did not use AI or outside tools.
