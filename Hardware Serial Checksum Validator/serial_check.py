def main():
    code = input("Serial: ")
    print("Valid" if is_valid_serial(code) else "Invalid")


def is_valid_serial(code: str) -> bool:
    sum = 0
    if len(code) == 7 and code[0:3] == "ZR-" and "4" not in code:
        for char in code[3:]:
            if not char.isdigit():
                return False
            sum += int(char)
        if sum % 3 == 0:
            return True
        else:
            return False
    else:
        return False


if __name__ == "__main__":
    main()


'''
Factory hardware units carry a formatted serial number with a built-in digit checksum. 
Write a loop-based validator enforcing every manufacturing rule.

SPECIFICATION
Implement is_valid_serial(code: str) -> bool.
Must start with the exact uppercase prefix "ZR-".
The portion after "ZR-" must consist of exactly 4 digits.
None of the digits may be "4" (reserved factory fault code).
The sum of all 4 digits must be divisible by 3 (checksum % 3 == 0).
'''