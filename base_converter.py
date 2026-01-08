import numpy as np

# The Reference String
DIGITS = "0123456789ABCDEF"


def get_value(char):
    value = 0

    for digit in DIGITS:
        if digit == char:
            return value
        value = value + 1

    return np.nan


# --- STEP 1: Convert ANY Base to Decimal ---
def to_decimal(number_string, from_base):
    total = 0

    for char in number_string:
        val = get_value(char)

        if np.isnan(val) or val >= from_base:
            raise ValueError("Incorrect input for base given")

        # If check passes, continue operation
        # Shift the previous total up by the base, and add the new digit
        total = (total * from_base) + val

    return total


# --- STEP 2: Convert Decimal to ANY Base ---
def from_decimal(number, to_base):
    if number == 0:
        return "0"

    result_string = ""
    while number > 0:
        # The % symbol (Modulo) gets the remainder of division
        remainder = number % to_base

        # The // symbol does integer division (throws away the decimal part)
        number = number // to_base

        # Add the character corresponding to the remainder to the FRONT
        # Example: If remainder is 15, we add 'F'
        result_string = DIGITS[remainder] + result_string

    return result_string


# --- MAIN CONVERTER FUNCTION ---
def convert_base(number_string, source_base, target_base):
    # 1. Convert input to the bridge (Decimal)
    decimal_value = to_decimal(number_string, source_base)
    # 2. Convert bridge (Decimal) to target
    final_result = from_decimal(decimal_value, target_base)

    return final_result


print("--- Base Converter ---")
print("Enter 'q' for the number to quit.")

while True:
    # Get the number string from the user
    number_string = input("\nEnter the number you want to convert: ")
    if number_string.lower() == 'q':
        break  # Exit the while loop

    try:
        # Get the source base from the user
        source_base_str = input("Enter the current base (e.g., 2, 10, 16): ")
        if source_base_str.lower() == 'q':
            break
        elif source_base_str not in ["2", "10", "16"]:
            raise ValueError("Please enter one of the bases list.")
        source_base = int(source_base_str)

        # Get the target base from the user
        target_base_str = input("Enter the base you want to convert to (e.g., 2, 10, 16): ")
        if target_base_str.lower() == 'q':
            break
        elif target_base_str not in ["2", "10", "16"]:
            raise ValueError("Please enter one of the bases listed.")
        target_base = int(target_base_str)

        # --- Call your function with the user's input ---
        result = convert_base(number_string, source_base, target_base)

        # --- Print the result (if conversion was successful) ---
        if result is not None:
            print(f"RESULT: '{number_string}' (base {source_base}) == '{result}' (base {target_base})")
        else:
            print("No conversion needed")

    except ValueError as e:
        # Catch errors if user enters non-number for bases
        print(f"\n*** Value error: {e} ***")
    except Exception as e:
        # Catch other potential errors
        print(f"\n*** An unexpected error occurred: {e} ***")

print("\nGoodbye!")
