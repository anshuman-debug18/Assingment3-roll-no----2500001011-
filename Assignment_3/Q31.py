"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 31

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to insert an element at a specified position in a list.
"""

items = input("Enter list elements separated by spaces: ").split()
value = input("Element to insert: ")
position = int(input("Index to insert at: "))
items.insert(position, value)
print(items)
