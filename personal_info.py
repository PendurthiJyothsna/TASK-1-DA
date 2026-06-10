# -*- coding: utf-8 -*-
"""
Created on Sat Mar 14 12:16:55 2026

@author: anany
"""


def get_personal_info():
    """Prompt the user for name, age, and hobby and return them."""
    name = input("Enter the name:")
    age = int(input("Enter the age:"))
    hobby = input("Enter the Hobby:")
    return name, age, hobby


def format_questions(name, age, hobby):
    """Return a list of question-answer strings."""
    return [
        f"What is your name? {name}",
        f"How old are you? {age}",
        f"What is your favorite hobby? {hobby}",
    ]


def welcome_message(name):
    """Return a welcome greeting for the given name."""
    return f"Welcome {name}!"


def summary_message(name, age, hobby):
    """Return a summary sentence about the person."""
    return f"You are {age} years old and love {hobby}."


def display_info(name, age, hobby):
    """Print questions, welcome message, and summary to stdout."""
    for line in format_questions(name, age, hobby):
        print(line)
    print(welcome_message(name))
    print(summary_message(name, age, hobby))


if __name__ == "__main__":
    name, age, hobby = get_personal_info()
    display_info(name, age, hobby)