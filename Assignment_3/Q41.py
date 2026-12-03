"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 41

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate list slicing with different index ranges.
"""

items = input("Enter list elements: ").split()
print("Original:", items)
print("First three:", items[:3])
print("From index 2:", items[2:])
print("Every second:", items[::2])
print("Reversed:", items[::-1])
