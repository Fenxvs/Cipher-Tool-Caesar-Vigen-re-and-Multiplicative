"""Run: python test_ciphers.py
Runs every test case and saves the results to test_results.xlsx (needs: pip install openpyxl)."""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

import ciphers

# (algorithm, test, operation, input text, key, expected output)
# Expected "ERROR" means the cipher should reject the input.
TESTS = [
    ("Caesar", "Encrypt normal text", "Encrypt", "Hello, World!", "3", "Khoor, Zruog!"),
    ("Caesar", "Decrypt recovers original", "Decrypt", "Khoor, Zruog!", "3", "Hello, World!"),
    ("Caesar", "Different key", "Encrypt", "Hello", "13", "Uryyb"),
    ("Caesar", "Empty input", "Encrypt", "", "3", "ERROR"),
    ("Caesar", "Invalid key", "Encrypt", "Hi", "abc", "ERROR"),

    ("Vigenère", "Encrypt normal text", "Encrypt", "ATTACKATDAWN", "LEMON", "LXFOPVEFRNHR"),
    ("Vigenère", "Decrypt recovers original", "Decrypt", "LXFOPVEFRNHR", "LEMON", "ATTACKATDAWN"),
    ("Vigenère", "Different key and mixed case", "Encrypt", "Hello, World!", "key", "Rijvs, Uyvjn!"),
    ("Vigenère", "Empty input", "Encrypt", "", "LEMON", "ERROR"),
    ("Vigenère", "Invalid key", "Encrypt", "Hi", "AB1", "ERROR"),

    ("Multiplicative", "Encrypt normal text", "Encrypt", "HELLO", "5", "JUDDS"),
    ("Multiplicative", "Decrypt recovers original", "Decrypt", "JUDDS", "5", "HELLO"),
    ("Multiplicative", "Different key", "Encrypt", "HELLO", "7", "XCZZU"),
    ("Multiplicative", "Empty input", "Encrypt", "", "5", "ERROR"),
    ("Multiplicative", "Invalid key (not a number)", "Encrypt", "Hi", "abc", "ERROR"),
    ("Multiplicative", "Invalid key (not coprime with 26)", "Encrypt", "Hi", "2", "ERROR"),
]


def run_test(algorithm, operation, text, key):
    """Return (actual output, error message). Output is 'ERROR' if the cipher rejects the input."""
    try:
        if operation == "Encrypt":
            return ciphers.encrypt(algorithm, text, key), ""
        return ciphers.decrypt(algorithm, text, key), ""
    except ciphers.CipherError as err:
        return "ERROR", str(err)


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = "Test Results"
    ws.append(["#", "Algorithm", "Test", "Operation", "Input text", "Key", "Expected", "Actual", "Result", "Error message"])

    passed = 0
    for number, (algorithm, name, operation, text, key, expected) in enumerate(TESTS, 1):
        actual, message = run_test(algorithm, operation, text, key)
        result = "PASS" if actual == expected else "FAIL"
        passed += result == "PASS"
        ws.append([number, algorithm, name, operation, text or "(empty)", key, expected, actual, result, message])

    ws.append([])
    ws.append([f"{passed} of {len(TESTS)} tests passed"])

    # simple formatting
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E5F")
    for row in ws.iter_rows(min_row=2, max_row=len(TESTS) + 1):
        colour = "C6EFCE" if row[8].value == "PASS" else "FFC7CE"
        row[8].fill = PatternFill("solid", fgColor=colour)
    for column, width in zip("ABCDEFGHIJ", [4, 16, 34, 10, 18, 8, 18, 18, 8, 60]):
        ws.column_dimensions[column].width = width
    ws.cell(row=len(TESTS) + 3, column=1).font = Font(bold=True)

    output = Path(__file__).with_name("test_results.xlsx")
    wb.save(output)
    print(f"Results saved to {output.name}")


if __name__ == "__main__":
    main()
