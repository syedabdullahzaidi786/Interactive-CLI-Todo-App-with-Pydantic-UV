"""
Utility functions for the CLI Todo Application
"""


def format_error(message: str) -> str:
    """
    Format error messages in "Error: [specific issue]" format as specified
    """
    return f"Error: {message}"