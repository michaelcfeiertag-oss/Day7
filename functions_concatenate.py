# String Concatenation in Python - Complete Example

def safe_str(value):
    """
    Safely convert any value to string.
    Handles None and non-string types gracefully.
    """
    return "" if value is None else str(value)

def concat_plus(str1, str2):
    """Concatenate using + operator."""
    return safe_str(str1) + safe_str(str2)

def concat_join(*args):
    """Concatenate using join() for multiple strings."""
    return "".join(safe_str(arg) for arg in args)

def concat_fstring(str1, str2):
    """Concatenate using f-strings."""
    return f"{safe_str(str1)}{safe_str(str2)}"

if __name__ == "__main__":
    # Example inputs
    s1 = "Hello"
    s2 = "World"
    s3 = None  # Edge case: None value

    print("Using + operator:", concat_plus(s1, s2))
    print("Using join():", concat_join(s1, " ", s2, "!"))
    print("Using f-string:", concat_fstring(s1, s2))
    
    # Handling None safely
    print("Handling None with +:", concat_plus(s1, s3))
    print("Handling None with join():", concat_join(s1, s3, "!"))
