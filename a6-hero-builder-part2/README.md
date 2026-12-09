# Assignment 6: Hero Builder Part 2

## What It Does
An interactive Python character builder that validates a hero's name, 6-character guild ID, and email address using regular expressions (`re`), saves the profile to `hero_save.txt`, and reloads existing heroes on startup while catching `FileNotFoundError` on first run.

## How to Run It

   ```bash
   python3 A6_Binil_Abhijith.py
   ```

## Screenshot
![Hero Builder Part 2 Output](./screenshot.png)

## Discussion Prompt Reflection
**Prompt:** Why is it important to validate user input before saving it to a file?

Validating input before saving ensures that corrupted, blank, or maliciously formatted data never enters our system. In a real-world application like a customer database, bad data can crash the entire system when it tries to load or process it later. By using while loops and regular expressions to force the user to enter correct data upfront, we protect our save files and guarantee the program will run smoothly the next time it opens.

## Acknowledgments
This code was written by Abhijith Binil for ITSS 3311 using Python's `re` and `random` modules, building upon starter file-handling functions from Assignment 5, with AI assistance used only for README formatting and documentation review (no outside code copied).
