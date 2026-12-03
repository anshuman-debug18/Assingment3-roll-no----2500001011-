"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 19

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the frequency of each character in a string.
"""

text = input("Enter text: ")
frequency = {}
for ch in text: frequency[ch] = frequency.get(ch, 0) + 1
for ch, count in frequency.items(): print(repr(ch), ":", count)
