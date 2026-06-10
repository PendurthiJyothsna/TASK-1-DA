# -*- coding: utf-8 -*-
"""
Created on Sat Mar 14 12:16:55 2026

@author: anany
"""

MAX_INPUT_LENGTH = 100


def get_validated_name(prompt):
    """Prompt for a non-empty string, stripped and length-limited."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("Input cannot be empty. Please try again.")
            continue
        if len(value) > MAX_INPUT_LENGTH:
            print(
                f"Input too long (max {MAX_INPUT_LENGTH} characters). Please try again."
            )
            continue
        return value


def get_validated_age(prompt):
    """Prompt for an integer age within a reasonable range."""
    while True:
        raw = input(prompt).strip()
        try:
            age = int(raw)
        except ValueError:
            print("Please enter a valid whole number for age.")
            continue
        if age < 0 or age > 150:
            print("Please enter an age between 0 and 150.")
            continue
        return age


def main():
    name = get_validated_name("Enter the name: ")
    age = get_validated_age("Enter the age: ")
    hobby = get_validated_name("Enter the Hobby: ")

    print("What is your name?", name)
    print("How old are you?", age)
    print("What is your favorite hobby?", hobby)
    print(f"Welcome {name}!")
    print(f"You are {age} years old and love {hobby}.")


if __name__ == "__main__":
    main()
