"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 02

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the number of vowels in a given string.
"""

text = input("Enter a string: ")
print("Vowel count =", sum(ch.lower() in "aeiou" for ch in text))
