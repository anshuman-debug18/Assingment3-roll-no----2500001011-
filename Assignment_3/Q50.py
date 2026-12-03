"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 50

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create two sets and perform union, intersection, difference and symmetric difference operations.
"""

a = set(int(x) for x in input("First set integers: ").split())
b = set(int(x) for x in input("Second set integers: ").split())
print("Union:", a | b)
print("Intersection:", a & b)
print("Difference (A-B):", a - b)
print("Symmetric difference:", a ^ b)
