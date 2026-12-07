SUPPORTED_OPERATIONS = ("sum", "multiply", "divide")


def get_sum(num1: int, num2: int) -> int:
    """
    Returns the sum of two integers.
    :param num1: First integer
    :type num1: int
    :param num2: Second integer
    :type num2: int
    :rtype: int

    :raises TypeError: If either argument is not an integer
    :raises TypeError: If either argument is a boolean
    :return: Sum of the two integers
    :rtype: int
    """
    if not isinstance(num1, int) or not isinstance(num2, int):
        raise TypeError("Both arguments must be integers")
    elif isinstance(num1, bool) or isinstance(num2, bool):
        raise TypeError("Boolean values are not allowed")
    return num1 + num2


def get_multiply(num1: int, num2: int) -> int:
    """
    Returns the multiplication result of two integers.

    :param num1: First integer
    :type num1: int
    :param num2: Second integer
    :type num2: int
    :raises TypeError: If either argument is not an integer
    :raises TypeError: If either argument is a boolean
    :return: Product of the two integers
    :rtype: int
    """
    if not isinstance(num1, int) or not isinstance(num2, int):
        raise TypeError("Both arguments must be integers")
    elif isinstance(num1, bool) or isinstance(num2, bool):
        raise TypeError("Boolean values are not allowed")
    return num1 * num2


def get_divide(num1: int, num2: int) -> float:
    """
    Returns the result of dividing the first integer by the second integer.

    :param num1: First integer
    :type num1: int
    :param num2: Second integer
    :type num2: int
    :raises TypeError: If either argument is not an integer
    :raises TypeError: If either argument is a boolean
    :raises ZeroDivisionError: If the second argument is zero
    :return: Result of dividing the first integer by the second integer
    :rtype: float
    """
    if not isinstance(num1, int) or not isinstance(num2, int):
        raise TypeError("Both arguments must be integers")
    elif isinstance(num1, bool) or isinstance(num2, bool):
        raise TypeError("Boolean values are not allowed")
    if num2 == 0:
        raise ZeroDivisionError("Division by zero is not allowed")
    return num1 / num2
