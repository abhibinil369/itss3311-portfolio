# Assignment 4: Student Grade Book Lookup

## What It Does
A command-line Python application that looks up a student in a grade book dictionary (`gradebook`), calculates their score average, highest score, count of scores above average, and descending score order, and allows adding new students if not found.

## How to Run It
1. Ensure Python 3 is installed.
2. **Option 1 (Terminal):** Open a terminal in this folder and run:
   ```bash
   python3 A4_Binil_Abhijith.py
   ```
3. **Option 2 (VS Code):** Open this folder in VS Code, open `A4_Binil_Abhijith.py`, and click **Run Python File**.

## Screenshot
<img width="1040" height="189" alt="Screenshot 2026-12-09 at 4 54 46 PM" src="https://github.com/user-attachments/assets/c4e09816-9d59-4cea-a1b5-2d2f58a45e98" />


## Discussion Prompt Reflection
**Prompt:** Why use a dictionary for data lookups instead of just lists?

Using the dictionary allows us to map a unique student name directly to their specific grades, acting like a real-world database index. If we used only lists, we would have to loop through the entire list item by item just to find one student, which is slow and complicated. A dictionary lets us look up data instantly using a specific key, making the program much more effictive and easier to read.

## Acknowledgments
This code was written all by myself for the A4 assignment and did not use AI or outside tools.
