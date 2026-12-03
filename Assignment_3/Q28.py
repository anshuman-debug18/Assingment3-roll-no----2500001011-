"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 28

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to find the largest and smallest elements in a list.
"""

numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
if numbers: print("Largest:", max(numbers), "Smallest:", min(numbers))
else: print("List is empty.")
