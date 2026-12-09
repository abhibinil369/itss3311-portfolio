# ITSS 3311 Python Portfolio — Abhijith Binil

This repository showcases three Python projects completed for ITSS 3311 (Fall 2026). The assignments progress from dictionary lookups and summary statistics to sequential file logging, and finally to regex-validated input and persistent file storage.

| Folder | Project | Main skills |
| :--- | :--- | :--- |
| [a4-grade-book-lookup](./a4-grade-book-lookup) | Student Grade Book Lookup | Dictionaries, lists, sorting, summary statistics (`sum()`, `len()`, `max()`, `sorted()`) |
| [a5-visitor-log](./a5-visitor-log) | Visitor Log File Handler | Sequential file I/O (`'w'`, `'r'`, `'a'`), `with open()` context managers |
| [a6-hero-builder-part2](./a6-hero-builder-part2) | Hero Builder Part 2 | Regex validation (`re`), comma-delimited file persistence, `FileNotFoundError` handling |

## Resume bullets

- **A4 – Student Grade Book Lookup:** Built a Python grade book lookup tool using dictionaries, lists, and sorting functions (`sum()`, `len()`, `max()`, `sorted()`) to calculate student score averages, above-average counts, and dynamic record additions.
- **A5 – Visitor Log File Handler:** Developed a Python file-logging script demonstrating sequential file I/O modes (`'w'`, `'r'`, `'a'`) using `with open()` context managers to write, append, and read persistent visitor check-in records.
- **A6 – Hero Builder Part 2:** Engineered a Python character creation application utilizing regular-expression validation (`re`) and comma-delimited file persistence (`hero_save.txt`) with `FileNotFoundError` handling to validate and reload custom hero profiles.

## Career Map and Discussion

The card that surprised me most was **Hero Builder Part 2 (Regex Validation & File Persistence)** because I realized how much real-world software relies on strict pattern matching before saving data so a single formatting mistake does not break file parsing later.

### A4: Student Grade Book Lookup

In **A4: Student Grade Book Lookup**, I used Python dictionaries and lists to store student records and compute summary metrics like averages and above-average counts. Seeing how key-value lookups retrieve specific records in constant time helped me understand how CRM systems and customer databases organize and query user profiles. Similarly, calculating class averages and filtering high performers mirrors how business intelligence dashboards and reporting tools automatically aggregate raw data into actionable KPIs. This project showed me how foundational data structures directly power everyday business analytics.

### A5: Visitor Log

In **A5: Visitor Log**, I worked with sequential file write (`'w'`), append (`'a'`), and read (`'r'`) modes inside `with open()` context managers to manage visitor check-in records. Understanding the difference between overwriting a file and appending new entries is critical for enterprise software that maintains persistent audit trails, server logs, and transaction histories. Using `with open()` also taught me the importance of safely closing file handles so historical records are never corrupted or accidentally lost. In production environments, this kind of reliable, non-destructive logging is essential for compliance and troubleshooting.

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
