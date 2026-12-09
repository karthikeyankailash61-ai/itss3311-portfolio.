# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Kailash Karthikeyan
# Date: 9/21/26
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================
gradebook = { "Ben": [90, 92, 83], "Jacob": [85, 81, 90], "James": [75, 60, 81]}
name = input("Enter a student's name: ")
if name in gradebook:
scores = gradebook[name]
print(f"{name}: {scores}")
average = sum(scores)/len(scores)
highest = max(scores)
above_count = 0
for s in scores:
if s>average:
above_count = above_count + 1
sorted_scores = sorted(scores, reverse=True)
print("Average: ", average)
print("Highest: ", highest)
print("Scores above average: ", above_count)
print("Sorted (highest to lowest): ", sorted_scores)
else:
print(name + " is not in the grade book.")
choice = input("Would you like to add " +name + "? Enter Y or N: ")
if choice.upper() == "Y":
raw_scores = input("Enter " + name + "'s scores, separated by commas: ")
#to turn the raw scores into a list, i split the values separated by comma
by using the split function and made it a string list and made a new list for
numbers,
#then appended each score in string list to the number list through a for
loop then set raw scores to the number list.
string_list = raw_scores.split(",")
number_list = []
for score in string_list:
number_list.append(int(score))
raw_scores = number_list
gradebook[name] = raw_scores
print(name + " added!")
scores = gradebook[name]
print(f"{name}: {scores}")
average = sum(scores)/len(scores)
highest = max(scores)
above_count = 0
for s in scores:
if s>average:
above_count = above_count + 1
sorted_scores = sorted(scores, reverse=True)
print("Average: ", average)
print("Highest: ", highest)
print("Scores above average: ", above_count)
print("Sorted (highest to lowest): ", sorted_scores)
