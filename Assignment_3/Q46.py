"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 46

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create a tuple and access its elements using positive and negative indexing.
"""

values = tuple(input("Enter tuple values separated by spaces: ").split())
if values:
    print("First:", values[0], "Last:", values[-1])
    print("First (negative index):", values[-len(values)])
else: print("Tuple is empty.")
