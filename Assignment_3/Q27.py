"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 27

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to access the first, last and middle elements of a list.
"""

items = input("Enter list elements separated by spaces: ").split()
if items:
    print("First:", items[0], "Last:", items[-1], "Middle:", items[len(items)//2])
else: print("List is empty.")
