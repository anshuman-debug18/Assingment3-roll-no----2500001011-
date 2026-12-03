"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 25

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to check whether two strings are equal, ignoring their case.
"""

a = input("First string: ")
b = input("Second string: ")
print("Equal ignoring case:", a.casefold() == b.casefold())
