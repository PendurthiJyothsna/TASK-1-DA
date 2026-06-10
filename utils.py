# -*- coding: utf-8 -*-
"""Shared utility functions for collecting, displaying, and summarizing user data."""


def collect_inputs(fields):
    """Collect user inputs based on a list of field descriptors.

    Args:
        fields: List of dicts, each with keys:
            - "prompt": The prompt string shown to the user.
            - "cast": (optional) A callable to convert the input (e.g. int).

    Returns:
        List of collected values in the same order as ``fields``.
    """
    values = []
    for field in fields:
        raw = input(field["prompt"])
        cast = field.get("cast")
        values.append(cast(raw) if cast else raw)
    return values


def display_qa_pairs(pairs):
    """Print a sequence of question-answer pairs.

    Args:
        pairs: Iterable of (question, answer) tuples.
    """
    for question, answer in pairs:
        print(question, answer)


def display_messages(messages):
    """Print a sequence of pre-formatted message strings.

    Args:
        messages: Iterable of strings to print.
    """
    for message in messages:
        print(message)
