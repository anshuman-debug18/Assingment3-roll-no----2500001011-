"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 20

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate string formatting using the format() method and f-strings.
"""

name = input("Name: ")
marks = float(input("Marks: "))
print("Using format(): Name {}, Marks {:.2f}".format(name, marks))
print(f"Using f-string: Name {name}, Marks {marks:.2f}")
