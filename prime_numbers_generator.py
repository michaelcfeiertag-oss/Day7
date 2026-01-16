# BEGIN-OF-PROGRAM
# Generator of Prime-Numbers in a certain range

# PROGRAM PREPARATION:

# Import bibliotheques or functions
import math  # this is for "isqrt"-calculation within "Trial Division Test"

'''
Other approach would be to use methods from BIBLIOTHEQUE "SymPy"
where its method "isprime" will deliver boolean variable true if prime-number
or its method "factorint" will deliver a list of the prime-number factors of a number.
For that, installation via command 'PIP INSTALL SYMPY'.
'''

import os  # this is for handling files


# Define functions
# Function for "TRIAL DIVISION" - BEGIN
def is_prime_trial_division(n: int) -> bool:
    
    # Verify if a number is a PRIME-NUMBER by utilizing "TRIAL DIVISION"
    # Complexity : O(√n)
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    # Test only the odd numbers up to √n
    limit = int(math.isqrt(n)) + 1
    for i in range(5, limit, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True
# Function for "TRIAL DIVISION" - END

# Function for "FILE WRITER" - BEGIN
def write_to_file(filename, content):
    """Write content to a file (overwrites existing content)."""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"✅ Successfully wrote to '{filename}'.")
    except OSError as e:
        print(f"❌ Error writing to file: {e}")
# Function for "FILE WRITER" - END

# Function for "FILE APPENDER" - BEGIN
def append_to_file(filename, content):
    """Append content to a file."""
    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(content)
        print(f"✅ Successfully appended to '{filename}'.")
    except OSError as e:
        print(f"❌ Error appending to file: {e}")
# Function for "FILE APPENDER" - END


# MAIN PROGRAM - BEGIN:
# Prompt user and get the user`s input
numbermin = input("Tell the number to begin range: ")
numbermin_integer = int(numbermin)

numbermax = input("Tell the number to end range: ")

# Prepare for FOR-LOOP
numbermax_integer = int(numbermax)
numbermax_integer = numbermax_integer + 1

counter_integer = numbermin_integer

# Prepare List-Of-Lists alike table
loctable = [
    ["Number", "Is Prime"],
]

for counter_integer in range (numbermin_integer, numbermax_integer):
    
    # Call above defined function
    var_bool = is_prime_trial_division(counter_integer)
    
    # Handle print line
    txt_bool = str(var_bool)
    txt_counter = str(counter_integer)
    line = txt_counter + " as primary is: " + txt_bool
    print(line)

    # Add file line only for Primary Numbers
    if var_bool:
        loctable.append([txt_counter, txt_bool])
       
    # Add counter for next loop at end-of current loop
    counter_integer = counter_integer + 1


# 1️⃣ Write to file
file_name = "prime_numbers_text.txt"
write_to_file(file_name, "Hello, this file contains only Prime Numbers.\n")

# 2️⃣ Append to file
append_to_file(file_name, loctable)

# MAIN PROGRAM - END.
# END-OF-PROGRAM