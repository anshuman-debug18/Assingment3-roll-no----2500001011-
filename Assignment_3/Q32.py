"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 32

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to append five elements to an existing list.
"""

items = input("Enter initial list elements: ").split()
for i in range(5): items.append(input(f"Element {i+1}: "))
print(items)
