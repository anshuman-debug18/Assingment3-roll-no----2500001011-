"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 34

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to delete an element from a specified index using pop().
"""

items = input("Enter list elements: ").split()
if items:
    index = int(input(f"Index 0 to {len(items)-1} to remove: "))
    if -len(items) <= index < len(items): print("Removed:", items.pop(index))
    else: print("Invalid index.")
else: print("List is empty.")
print(items)
