def reverse_string(s):
    if s is None:
        raise ValueError("Input cannot be None")

    # Base case
    if len(s) <= 1:
        return s

    # Recursive case
    return s[-1] + reverse_string(s[:-1])