"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 04

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to reverse a string without using built-in reverse functions.
"""

text = input("Enter a string: ")
reversed_text = ""
for ch in text: reversed_text = ch + reversed_text
print("Reversed =", reversed_text)
