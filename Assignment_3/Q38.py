"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 38

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to remove duplicate elements from a list.
"""

items = input("Enter list elements: ").split()
unique = list(dict.fromkeys(items))
print("Without duplicates:", unique)
