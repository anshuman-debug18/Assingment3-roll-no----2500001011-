"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 26

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create a list of 10 numbers and display all its elements.
"""

numbers = [int(x) for x in input("Enter 10 integers separated by spaces: ").split()]
if len(numbers) != 10: print("Please enter exactly 10 integers.")
else:
    for item in numbers: print(item)
