# ITSS 3311 Python Portfolio — Abhijith Binil

This repository showcases three Python projects completed for ITSS 3311 (Fall 2026). The assignments progress from dictionary lookups and summary statistics to modular functions and menu-driven character creation, and finally to regex-validated input and persistent file storage.

| Folder | Project | Main skills |
| :--- | :--- | :--- |
| [a4-grade-book-lookup](./a4-grade-book-lookup) | Student Grade Book Lookup | Dictionaries, lists, sorting, summary statistics |
| [a5-hero-builder-part1](a5-hero-builder-part1) | Hero Builder Part 1 | Functions, default parameters, loops, menu-driven CLI |
| [a6-hero-builder-part2](./a6-hero-builder-part2) | Hero Builder Part 2 | Regex validation, comma-delimited file persistence, `FileNotFoundError` handling |

## Resume bullets

- **A4 – Student Grade Book Lookup:** Built a Python grade book lookup tool using dictionaries, lists, and sorting functions (`sum()`, `len()`, `max()`, `sorted()`) to calculate student score averages, above-average counts, and dynamic record additions.
- **A5 – Hero Builder Part 1:** Built a menu-driven Python RPG character toolkit using modular functions, default and custom parameters, and interactive loops to create hero profiles, simulate damage rolls, and compute XP-based level-ups.
- **A6 – Hero Builder Part 2:** Engineered a Python character creation application utilizing regular-expression validation (`re`) and comma-delimited file persistence (`hero_save.txt`) with `FileNotFoundError` handling to validate and reload custom hero profiles.

## Career Map and Discussion

The card that surprised me most was **Hero Builder Part 2 (Regex Validation & File Persistence)** because I realized how much real-world software relies on strict pattern matching before saving data so a single formatting mistake does not break file parsing later.

### A4: Student Grade Book Lookup

In **A4: Student Grade Book Lookup**, Built a Python grade book program using dictionaries and lists that stores student scores, calculates averages, and sorts grades from highest to lowest.

### A5: Hero Builder Part 1

In **A5: Hero Builder Part 1**, Built a menu-driven Python RPG toolkit with reusable functions for hero creation and damage rolls that uses default parameters, checked with sample calls at startup.

### A6: Hero Builder Part 2

In **A6: Hero Builder Part 2**, Extended a Python hero builder with regex validation for names and IDs that re-prompts until input is valid, and saved heroes to a text file so they reload on the next run.

## How to run

Each project folder includes its own `README.md` and runs using standard Python 3 in VS Code or a terminal with no external dependencies. For example, to run A6:

```bash
cd a6-hero-builder-part2
python3 A6_Binil_Abhijith.py
```

## Honesty note

The code in each folder is my own ITSS 3311 coursework, with A6 building upon starter file-handling functions from A5. AI assistance (Gemini) was used only to organize the repository and draft or review the README documentation which I reviewed. All Career Map and discussion answers are written in my own words, and this repository contains no exam material, grades, or personal information.
