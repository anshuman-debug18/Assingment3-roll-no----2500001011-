"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 49

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.
"""

original = (10, 20, 30)
try:
    original[0] = 99
except TypeError:
    print("Tuples are immutable; items cannot be changed.")
modified = original[:1] + (99,) + original[2:]
print("Original:", original, "Modified:", modified)
