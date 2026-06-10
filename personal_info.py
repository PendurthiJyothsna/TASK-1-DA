# -*- coding: utf-8 -*-
"""
Created on Sat Mar 14 12:16:55 2026

@author: anany
"""

from utils import collect_inputs, display_qa_pairs, display_messages

# -- Collect user data --------------------------------------------------------
fields = [
    {"prompt": "Enter the name:", "cast": None},
    {"prompt": "Enter the age:", "cast": int},
    {"prompt": "Enter the Hobby:", "cast": None},
]
name, age, hobby = collect_inputs(fields)

# -- Display Q&A --------------------------------------------------------------
qa_pairs = [
    ("What is your name?", name),
    ("How old are you?", age),
    ("What is your favorite hobby?", hobby),
]
display_qa_pairs(qa_pairs)

# -- Display summary messages --------------------------------------------------
display_messages([
    f"Welcome {name}!",
    f"You are {age} years old and love {hobby}.",
])
