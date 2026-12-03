"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 29

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the sum and average of all elements in a list.
"""

numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
if numbers: print("Sum:", sum(numbers), "Average:", sum(numbers)/len(numbers))
else: print("List is empty.")
