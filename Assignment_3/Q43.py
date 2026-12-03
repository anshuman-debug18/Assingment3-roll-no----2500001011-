"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 43

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to find the index of a specified element in a list.
"""

items = input("Enter list elements: ").split()
value = input("Element to locate: ")
print("Index =", items.index(value) if value in items else "Not found")
