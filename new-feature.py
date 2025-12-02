def describe_number(n: int) -> str:
    """
    Return a short description of the given integer.

    Examples:
        >>> describe_number(3)
        '3 is a positive odd number'
        >>> describe_number(-2)
        '-2 is a negative even number'
    """
    if n == 0:
        sign = "zero"
    elif n > 0:
        sign = "a positive"
    else:
        sign = "a negative"

    parity = "even" if n % 2 == 0 else "odd"
    return f"{n} is {sign} {parity} number"


