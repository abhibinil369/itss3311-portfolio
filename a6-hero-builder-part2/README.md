# Assignment 6: Hero Builder Part 2

## What It Does
An interactive Python character builder that validates a hero's name, 6-character guild ID, and email address using regular expressions (`re`), saves the profile to `hero_save.txt`, and reloads existing heroes on startup while catching `FileNotFoundError` on first run.

## How to Run It
1. Ensure Python 3 is installed.
2. **Option 1 (Terminal):** Open a terminal in this folder and run:
   ```bash
   python3 A6_Binil_Abhijith.py
   ```
3. **Option 2 (VS Code):** Open this folder in VS Code, open `A6_Binil_Abhijith.py`, and click **Run Python File**.

## Screenshot
![Hero Builder Part 2 Output](./screenshot.png)

## Discussion Prompt Reflection
Enforcing regular-expression rules before saving comma-delimited records directly reflects how real-world web forms and ETL pipelines protect data integrity. In production business applications, validating IDs and email formats at entry prevents malformed delimiters or invalid strings from breaking downstream file parsers and databases. Pairing input validation with `FileNotFoundError` handling ensures applications start cleanly even before initial data files exist.

## Acknowledgments
This code was written by Abhijith Binil for ITSS 3311 using Python's `re` and `random` modules, building upon starter file-handling functions from Assignment 5, with AI assistance used only for README formatting and documentation review (no outside code copied).
