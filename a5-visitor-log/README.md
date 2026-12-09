# Assignment 5: Visitor Log

## What It Does
A Python file-handling script that creates a `visitor_log.txt` file in write mode (`'w'`), appends additional check-in entries in append mode (`'a'`), and reads back the updated log contents using `with open()` context managers.

## How to Run It
1. Ensure Python 3 is installed.
2. **Option 1 (Terminal):** Open a terminal in this folder and run:
   ```bash
   python3 A5_Binil_Abhijith.py
   ```
3. **Option 2 (VS Code):** Open this folder in VS Code, open `A5_Binil_Abhijith.py`, and click **Run Python File**.

## Screenshot
![Visitor Log Output](./screenshot.png)

## Discussion Prompt Reflection
Managing write, append, and read file modes in Python parallels how enterprise applications maintain audit trails, server logs, and transaction histories. In business operations, systems must append new events without overwriting historical records while safely closing file streams to prevent data corruption. Even a lightweight visitor check-in log demonstrates the foundational persistence layer behind automated activity tracking.

## Acknowledgments
This code was written by Abhijith Binil for ITSS 3311 using Python 3 file I/O (`with open()`), with AI assistance used only for README formatting and documentation review (no outside code copied).
