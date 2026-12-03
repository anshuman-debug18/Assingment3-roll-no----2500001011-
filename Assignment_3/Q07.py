"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 07

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the number of digits, alphabets and special characters in a string.
"""

text = input("Enter a string: ")
digits = sum(ch.isdigit() for ch in text)
alphabets = sum(ch.isalpha() for ch in text)
special = sum(not ch.isalnum() and not ch.isspace() for ch in text)
print("Digits:", digits, "Alphabets:", alphabets, "Special:", special)
