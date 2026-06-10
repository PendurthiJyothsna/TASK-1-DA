# -*- coding: utf-8 -*-
"""
Created on Sat Mar 14 12:16:55 2026

@author: anany
"""

import sys


def get_non_empty_input(prompt):
    """Prompt the user until a non-empty string is provided."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: Input cannot be empty. Please try again.")


def get_age(prompt):
    """Prompt the user until a valid integer age is provided."""
    while True:
        value = input(prompt).strip()
        try:
            age = int(value)
        except ValueError:
            print(
                f"Error: '{value}' is not a valid number. Please enter a whole number."
            )
            continue
        if age < 0:
            print("Error: Age cannot be negative. Please enter a valid age.")
            continue
        if age > 150:
            print("Error: Age seems unrealistic. Please enter a valid age.")
            continue
        return age


def main():
    try:
        name = get_non_empty_input("Enter the name: ")
        age = get_age("Enter the age: ")
        hobby = get_non_empty_input("Enter the Hobby: ")
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted. Exiting.")
        sys.exit(1)

    print("What is your name?", name)
    print("How old are you?", age)
    print("What is your favorite hobby?", hobby)
    print(f"Welcome {name}!")
    print(f"You are {age} years old and love {hobby}.")


if __name__ == "__main__":
    main()
