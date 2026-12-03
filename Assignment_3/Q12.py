"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 12

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to find the first and last occurrence of a character using string methods.
"""

text = input("Enter a string: ")
ch = input("Enter character: ")
print("First occurrence index:", text.find(ch))
print("Last occurrence index:", text.rfind(ch))
