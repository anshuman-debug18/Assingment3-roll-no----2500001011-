"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 47

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the occurrences of a given element in a tuple using count().
"""

values = tuple(input("Enter tuple values: ").split())
target = input("Element to count: ")
print("Occurrences =", values.count(target))
