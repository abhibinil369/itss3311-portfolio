# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Abhijith Binil
# Date: Sep 21, 2026
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found, #reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

# Gradebook
gradebook = {
    "Lewis": [85, 92, 80],
    "Max": [93, 95, 98],
    "Lando": [77, 79, 81],
}
# Asks for name to check with dictionary
# Added .capitalize() so when enterted the name in small letters it will automatically take it as capitalized so it would not show the use is not in the grade book and would generate the output scores 
name = input("Enter a student's name: ").capitalize()
# Checks if the name is in the dictionary
if name in gradebook:
    scores = gradebook[name]
# Calculates the average and finds the highest score 
    average = sum(scores)/ len(scores)
    highest = max(scores)
# Calculates how many scores are above the avergae score
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
# Generates the scores from highest to lowest
    sorted_scores = sorted(scores, reverse=True)
# Print out the final stats of the student
    print(f"{name}: {scores}")
    print(f" Average: {average:.2f}")
    print(f" Highest: {highest}")
    print(f" Scores above average: {above_count}")
    print(f" Sorted (highest to lowest): {sorted_scores}")
# If the students in not found and asks the user to add them 
else:
    print(f"{name} is not in the grade book.")
    choice = input(f"Would you like to add {name}? Enter Y or N: ")
# If the user choose Y asks for the student's scores 
    if choice.upper()== "Y":
        raw_scores = input(f"Enter {name}'s scores, seperated by commas: ")
# Asks for the new scores seperated by commas
        scores = []
        for p in raw_scores.split(","):
            scores.append(int(p))
# Adds the new student and their scores to the dictionary
        gradebook[name] = scores
# Confirms that the new student was added
        print(f"{name} added!")
# Calculates the stats for the newly added student
        average = sum(scores)/ len(scores)
        highest = max(scores)
# Calculates the scores above average        
        above_count = 0
        for s in scores:
            if s > average:
                above_count = above_count + 1
# Sorts the new student score from highest to lowest        
        sorted_scores = sorted(scores, reverse=True)
# Prints the same final stats for the newly added student        
        print(f"{name}: {scores}")
        print(f" Average: {average:.2f}")
        print(f" Highest: {highest}")
        print(f" Scores above average: {above_count}")
        print(f" Sorted (highest to lowest): {sorted_scores}")
