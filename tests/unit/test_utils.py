import pytest
from src.lib.utils import validate_task_title, validate_task_id, sanitize_input


class TestUtils:
    """
    Unit tests for utility functions
    """

    def test_validate_task_title_valid(self):
        """Test that validate_task_title returns True for valid titles"""
        # Act & Assert
        valid_cases = [
            ("Valid title", True, None),
            ("a", True, None),  # Minimum length
            ("x" * 200, True, None),  # Maximum length
            ("Title with spaces", True, None),
            ("Title with numbers 123", True, None),
            ("Title with symbols !@#$%", True, None),
        ]

        for title, expected_valid, expected_error in valid_cases:
            is_valid, error_msg = validate_task_title(title)
            assert is_valid == expected_valid, f"Failed for title: {title}"
            assert error_msg == expected_error, f"Failed for title: {title}"

    def test_validate_task_title_invalid(self):
        """Test that validate_task_title returns False for invalid titles"""
        # Act & Assert
        invalid_cases = [
            ("", False, "Title cannot be empty"),
            (" ", False, "Title cannot be empty"),
            ("\t", False, "Title cannot be empty"),
            ("\n", False, "Title cannot be empty"),
            ("x" * 201, False, "Title must be 200 characters or less"),
        ]

        for title, expected_valid, expected_error in invalid_cases:
            is_valid, error_msg = validate_task_title(title)
            assert is_valid == expected_valid, f"Failed for title: {title}"
            assert error_msg == expected_error, f"Failed for title: {title}"

    def test_validate_task_id_valid(self):
        """Test that validate_task_id returns True for valid task IDs"""
        # Act & Assert
        valid_cases = [
            ("1", True, None),
            ("999", True, None),
            ("12345", True, None),
        ]

        for task_id, expected_valid, expected_error in valid_cases:
            is_valid, error_msg = validate_task_id(task_id)
            assert is_valid == expected_valid, f"Failed for task_id: {task_id}"
            assert error_msg == expected_error, f"Failed for task_id: {task_id}"

    def test_validate_task_id_invalid(self):
        """Test that validate_task_id returns False for invalid task IDs"""
        # Act & Assert
        invalid_cases = [
            ("", False, "Task ID must be a valid integer"),
            ("abc", False, "Task ID must be a valid integer"),
            ("12.5", False, "Task ID must be a valid integer"),
            ("-1", False, "Task ID must be a positive integer"),
            ("0", False, "Task ID must be a positive integer"),
            ("123 456", False, "Task ID must be a valid integer"),  # Contains internal spaces
        ]

        for task_id, expected_valid, expected_error in invalid_cases:
            is_valid, error_msg = validate_task_id(task_id)
            assert is_valid == expected_valid, f"Failed for task_id: {task_id}"
            assert error_msg == expected_error, f"Failed for task_id: {task_id}"

    def test_sanitize_input(self):
        """Test that sanitize_input properly strips whitespace"""
        # Act & Assert
        test_cases = [
            ("  hello world  ", "hello world"),
            ("  hello\tworld\n", "hello\tworld"),
            ("", ""),
            ("no_spaces", "no_spaces"),
            ("\t\n  spaced  \t\n", "spaced"),
            (None, None),
        ]

        for input_str, expected_output in test_cases:
            result = sanitize_input(input_str)
            assert result == expected_output, f"Failed for input: {repr(input_str)}"

    def test_sanitize_input_none(self):
        """Test that sanitize_input handles None input correctly"""
        # Act
        result = sanitize_input(None)

        # Assert
        assert result is None