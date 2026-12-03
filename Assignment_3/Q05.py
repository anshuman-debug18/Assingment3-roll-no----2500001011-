"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 05

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to check whether a given string is a palindrome.
"""

text = input("Enter a string: ")
clean = "".join(ch.lower() for ch in text if ch.isalnum())
print("Palindrome" if clean == clean[::-1] else "Not a palindrome")
