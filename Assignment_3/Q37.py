"""
PYTHON PROGRAMMING ASSIGNMENT 3 - QUESTION 37

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to find the second-largest element in a list.
"""

numbers = sorted(set(int(x) for x in input("Enter integers: ").split()), reverse=True)
print("Second-largest distinct value:", numbers[1] if len(numbers) >= 2 else "Not available")
