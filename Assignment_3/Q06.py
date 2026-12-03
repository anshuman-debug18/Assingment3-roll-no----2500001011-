"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 06

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count uppercase and lowercase characters in a string.
"""

text = input("Enter a string: ")
upper = sum(ch.isupper() for ch in text)
lower = sum(ch.islower() for ch in text)
print("Uppercase:", upper, "Lowercase:", lower)
