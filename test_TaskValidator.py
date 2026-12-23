import pytest
from TaskValidator import TaskValidator

class TestTaskValidator:
    validator = TaskValidator()

    # NOTE!!!!
    # I feel like i'm doing something wrong by creating lists of test case data
    # but at least if one of the cases fails, then entire test won't even complete or pass
    # if it works it works?

    # (input param, expected result)
    title_length_cases = [
        ("This is a ridiculously long title that should exceed 50 characters", True),
        ("Short title", False),
        ("The quick brown fox jumped over the lazy dog", False)
    ]

    # (input_param, expected result )
    empty_title_cases = [
        ("", True),
        (" ", True),
        ("   ", True),
        ("foo", False),
        ("  bar  ", False),
        (None, True)
    ]

    # we are expecting false on fail (title > 50), true on pass (title < 50)
    def test_is_title_too_long(self):
        for test in self.title_length_cases:
            assert self.validator.is_title_too_long(test[0]) == test[1] 

    # true is empty, false if not
    def test_is_title_empty(self):
        for test in self.empty_title_cases:
            assert self.validator.is_title_empty(test[0]) == test[1]