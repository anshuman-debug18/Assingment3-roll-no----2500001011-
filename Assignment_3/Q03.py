"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 03

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count vowels and consonants separately in a string.
"""

text = input("Enter a string: ")
vowels = sum(ch.lower() in "aeiou" for ch in text)
consonants = sum(ch.isalpha() and ch.lower() not in "aeiou" for ch in text)
print("Vowels:", vowels, "Consonants:", consonants)
