"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 30

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the number of even and odd elements in a list.
"""

numbers = [int(x) for x in input("Enter integers separated by spaces: ").split()]
print("Even count:", sum(n % 2 == 0 for n in numbers))
print("Odd count:", sum(n % 2 != 0 for n in numbers))
