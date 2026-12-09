# ITSS 3311 Python Portfolio — Abhijith Binil

This repository showcases three Python projects completed for ITSS 3311 (Fall 2026). The assignments progress from dictionary lookups and summary statistics to modular functions and menu-driven character creation, and finally to regex-validated input and persistent file storage.

| Folder | Project | Main skills |
| :--- | :--- | :--- |
| [a4-grade-book-lookup](./a4-grade-book-lookup) | Student Grade Book Lookup | Dictionaries, lists, sorting, summary statistics (`sum()`, `len()`, `max()`, `sorted()`) |
| [a5-hero-builder-part1](a5-hero-builder-part1) | Hero Builder Part 1 | Functions, default parameters, loops, menu-driven CLI |
| [a6-hero-builder-part2](./a6-hero-builder-part2) | Hero Builder Part 2 | Regex validation (`re`), comma-delimited file persistence, `FileNotFoundError` handling |

## Resume bullets

- **A4 – Student Grade Book Lookup:** Built a Python grade book lookup tool using dictionaries, lists, and sorting functions (`sum()`, `len()`, `max()`, `sorted()`) to calculate student score averages, above-average counts, and dynamic record additions.
- **A5 – Hero Builder Part 1:** Built a menu-driven Python RPG character toolkit using modular functions, default and custom parameters, and interactive loops to create hero profiles, simulate damage rolls, and compute XP-based level-ups.
- **A6 – Hero Builder Part 2:** Engineered a Python character creation application utilizing regular-expression validation (`re`) and comma-delimited file persistence (`hero_save.txt`) with `FileNotFoundError` handling to validate and reload custom hero profiles.

## Career Map and Discussion

The card that surprised me most was **Hero Builder Part 2 (Regex Validation & File Persistence)** because I realized how much real-world software relies on strict pattern matching before saving data so a single formatting mistake does not break file parsing later.

### A4: Student Grade Book Lookup

In **A4: Student Grade Book Lookup**, I used Python dictionaries and lists to store student records and compute summary metrics like averages and above-average counts. Seeing how key-value lookups retrieve specific records in constant time helped me understand how CRM systems and customer databases organize and query user profiles. Similarly, calculating class averages and filtering high performers mirrors how business intelligence dashboards and reporting tools automatically aggregate raw data into actionable KPIs. This project showed me how foundational data structures directly power everyday business analytics.

### A5: Hero Builder Part 1

In **A5: Hero Builder Part 1**, I structured an RPG character toolkit using modular functions with default and custom parameters alongside an interactive menu loop. Breaking tasks like hero creation, damage calculation, and XP level-ups into separate functions showed me how real-world applications isolate reusable business logic so each feature can be maintained independently. Using default parameters also mirrors how configurable software services provide sensible baseline behavior while still allowing callers to override specific options when needed. Finally, wrapping these functions in a menu-driven CLI demonstrated how user-facing workflows guide people through multi-step operations without duplicating code.

### A6: Hero Builder Part 2

In **A6: Hero Builder Part 2**, I combined regular expression (`re`) input validation, comma-delimited file storage, and `FileNotFoundError` exception handling to build a persistent character creator. Validating user input with regex patterns before writing to a file is just like how production web forms and ETL pipelines sanitize data before ingestion to prevent malformed records from breaking downstream parsing. At the same time, catching `FileNotFoundError` ensures the application recovers gracefully and initializes cleanly when a save file does not exist yet. Together, these techniques showed me how defensive programming keeps real-world software resilient against both bad input and missing resources.

## How to run

Each project folder includes its own `README.md` and runs using standard Python 3 in VS Code or a terminal with no external dependencies. For example, to run A6:

```bash
cd a6-hero-builder-part2
python3 A6_Binil_Abhijith.py
```

## Honesty note

The code in each folder is my own ITSS 3311 coursework, with A6 building upon starter file-handling functions from A5. AI assistance was used only to organize the repository and draft or review the README documentation. All Career Map and discussion answers are written in my own words, and this repository contains no exam material, grades, or personal information.
