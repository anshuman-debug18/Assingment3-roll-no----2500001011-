"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 33

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to delete an element from a list using the remove() method.
"""

items = input("Enter list elements: ").split()
value = input("Element to remove: ")
if value in items: items.remove(value)
else: print("Element not found.")
print(items)
