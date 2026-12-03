"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 40

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to find common elements between two lists.
"""

a = input("First list elements: ").split()
b = input("Second list elements: ").split()
print("Common elements:", list(dict.fromkeys(x for x in a if x in b)))
