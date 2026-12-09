"""
Module description.

This module contains the ClassName class.
"""

from typing import Optional


class Buffer:
    """
    Short description of the class.

    Attributes:
        name (str): Description of the attribute.
    """

    def __init__(self, name: str):
        """
        Initialize the class.

        Args:
            name: Name of the object.
        """
        self.name = name

    def do_something(self) -> None:
        """
        Perform an operation.
        """
        pass

    def get_name(self) -> str:
        """
        Return the object's name.

        Returns:
            The name of the object.
        """
        return self.name

    def __str__(self) -> str:
        """Return a human-readable representation."""
        return f"ClassName(name={self.name})"

    def __repr__(self) -> str:
        """Return an unambiguous representation."""
        return f"{self.__class__.__name__}(name={self.name!r})"


if __name__ == "__main__":
    # Simple usage example
    obj = ClassName("Example")
    print(obj)