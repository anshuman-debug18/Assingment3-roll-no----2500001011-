"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 35

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to sort a list in ascending and descending order.
"""

numbers = [int(x) for x in input("Enter integers: ").split()]
print("Ascending:", sorted(numbers))
print("Descending:", sorted(numbers, reverse=True))
