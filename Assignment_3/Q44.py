"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 44

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.
"""

original = [1, 2, 3]
assigned = original
copied = original.copy()
original.append(4)
print("Original:", original)
print("Direct assignment:", assigned)
print("copy():", copied)
