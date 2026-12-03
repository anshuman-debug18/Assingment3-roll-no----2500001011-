"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 18

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to find the longest word in a given sentence using string operations.
"""

words = input("Enter a sentence: ").split()
print("Longest word =", max(words, key=len) if words else "No words entered")
