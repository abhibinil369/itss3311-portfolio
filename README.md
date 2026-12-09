# ITSS 3311 Python Portfolio
**Abhijith Binil**

## Project Highlights
* **Student Grade Book Lookup (A4):** Built a Python grade book lookup tool using dictionaries, lists, and sorting functions (`sum()`, `len()`, `max()`, `sorted()`) to calculate student score averages, above-average counts, and dynamic record additions.
* **Visitor Log File Handler (A5):** Developed a Python file-logging script demonstrating sequential file I/O modes (`'w'`, `'r'`, `'a'`) using `with open()` context managers to write, append, and read persistent visitor check-in records.
* **Hero Builder Part 2 (A6):** Engineered a Python character creation application utilizing regular-expression validation (`re`) and comma-delimited file persistence (`hero_save.txt`) with `FileNotFoundError` handling to validate and reload custom hero profiles.

## Career Map Reflection
The card that surprised me most was **Hero Builder Part 2 (Regex Validation & File Persistence)** because I realized how much real-world software relies on strict pattern matching before saving data so a single formatting mistake does not break file parsing later.

### A4: Student Grade Book Lookup
In **A4: Student Grade Book Lookup**, I used Python dictionaries and lists to store student records and compute summary metrics like averages and above-average counts. Seeing how key-value lookups retrieve specific records in constant time helped me understand how CRM systems and customer databases organize and query user profiles. Similarly, calculating class averages and filtering high performers mirrors how business intelligence dashboards and reporting tools automatically aggregate raw data into actionable KPIs. This project showed me how foundational data structures directly power everyday business analytics.

### A5: Visitor Log
In **A5: Visitor Log**, I worked with sequential file write (`'w'`), append (`'a'`), and read (`'r'`) modes inside `with open()` context managers to manage visitor check-in records. Understanding the difference between overwriting a file and appending new entries is critical for enterprise software that maintains persistent audit trails, server logs, and transaction histories. Using `with open()` also taught me the importance of safely closing file handles so historical records are never corrupted or accidentally lost. In production environments, this kind of reliable, non-destructive logging is essential for compliance and troubleshooting.

### A6: Hero Builder Part 2
In **A6: Hero Builder Part 2**, I combined regular expression (`re`) input validation, comma-delimited file storage, and `FileNotFoundError` exception handling to build a persistent character creator. Validating user input with regex patterns before writing to a file is just like how production web forms and ETL pipelines sanitize data before ingestion to prevent malformed records from breaking downstream parsing. At the same time, catching `FileNotFoundError` ensures the application recovers gracefully and initializes cleanly when a save file does not exist yet. Together, these techniques showed me how defensive programming keeps real-world software resilient against both bad input and missing resources.

## Projects
* [A4: Student Grade Book Lookup](./a4-grade-book-lookup)
* [A5: Visitor Log](./a5-visitor-log)
* [A6: Hero Builder Part 2](./a6-hero-builder-part2)
