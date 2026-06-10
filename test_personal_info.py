# -*- coding: utf-8 -*-
"""Unit tests for personal_info module."""

from unittest.mock import patch, call
import pytest

from personal_info import (
    format_questions,
    get_personal_info,
    welcome_message,
    summary_message,
    display_info,
)


# ---------------------------------------------------------------------------
# format_questions
# ---------------------------------------------------------------------------


class TestFormatQuestions:
    def test_basic(self):
        result = format_questions("Alice", 25, "reading")
        assert result == [
            "What is your name? Alice",
            "How old are you? 25",
            "What is your favorite hobby? reading",
        ]

    def test_numeric_age_is_stringified(self):
        result = format_questions("Bob", 0, "chess")
        assert "How old are you? 0" in result

    def test_special_characters_in_name(self):
        result = format_questions("O'Brien", 30, "coding")
        assert result[0] == "What is your name? O'Brien"

    def test_empty_strings(self):
        result = format_questions("", 10, "")
        assert result[0] == "What is your name? "
        assert result[2] == "What is your favorite hobby? "

    def test_returns_three_items(self):
        assert len(format_questions("X", 1, "Y")) == 3


# ---------------------------------------------------------------------------
# welcome_message
# ---------------------------------------------------------------------------


class TestWelcomeMessage:
    def test_basic(self):
        assert welcome_message("Alice") == "Welcome Alice!"

    def test_empty_name(self):
        assert welcome_message("") == "Welcome !"

    def test_name_with_spaces(self):
        assert welcome_message("Mary Jane") == "Welcome Mary Jane!"


# ---------------------------------------------------------------------------
# summary_message
# ---------------------------------------------------------------------------


class TestSummaryMessage:
    def test_basic(self):
        assert (
            summary_message("Alice", 25, "reading")
            == "You are 25 years old and love reading."
        )

    def test_zero_age(self):
        assert (
            summary_message("Baby", 0, "sleeping")
            == "You are 0 years old and love sleeping."
        )

    def test_large_age(self):
        msg = summary_message("Elder", 120, "gardening")
        assert "120" in msg and "gardening" in msg


# ---------------------------------------------------------------------------
# get_personal_info
# ---------------------------------------------------------------------------


class TestGetPersonalInfo:
    @patch("builtins.input", side_effect=["Alice", "25", "reading"])
    def test_returns_tuple(self, mock_input):
        name, age, hobby = get_personal_info()
        assert name == "Alice"
        assert age == 25
        assert hobby == "reading"

    @patch("builtins.input", side_effect=["Bob", "0", "chess"])
    def test_zero_age(self, mock_input):
        _, age, _ = get_personal_info()
        assert age == 0

    @patch("builtins.input", side_effect=["", "10", ""])
    def test_empty_inputs(self, mock_input):
        name, age, hobby = get_personal_info()
        assert name == ""
        assert hobby == ""

    @patch("builtins.input", side_effect=["Eve", "not_a_number", "hiking"])
    def test_non_numeric_age_raises(self, mock_input):
        with pytest.raises(ValueError):
            get_personal_info()

    @patch("builtins.input", side_effect=["Alice", "25", "reading"])
    def test_prompts_are_correct(self, mock_input):
        get_personal_info()
        mock_input.assert_any_call("Enter the name:")
        mock_input.assert_any_call("Enter the age:")
        mock_input.assert_any_call("Enter the Hobby:")


# ---------------------------------------------------------------------------
# display_info
# ---------------------------------------------------------------------------


class TestDisplayInfo:
    @patch("builtins.print")
    def test_prints_all_lines(self, mock_print):
        display_info("Alice", 25, "reading")
        expected_calls = [
            call("What is your name? Alice"),
            call("How old are you? 25"),
            call("What is your favorite hobby? reading"),
            call("Welcome Alice!"),
            call("You are 25 years old and love reading."),
        ]
        mock_print.assert_has_calls(expected_calls)

    @patch("builtins.print")
    def test_print_count(self, mock_print):
        display_info("X", 1, "Y")
        assert mock_print.call_count == 5
