"""Caesar, Vigenere and Multiplicative cipher logic (no GUI, so it can be unit tested)."""

import math
import re

CAESAR = "Caesar"
VIGENERE = "Vigenère"
MULTIPLICATIVE = "Multiplicative"


class CipherError(ValueError):
    """Raised for empty text or an invalid key. The message is user-friendly."""


def _is_upper(ch):
    return "A" <= ch <= "Z"


def _is_lower(ch):
    return "a" <= ch <= "z"


def _shift_char(ch, shift):
    """Shift one ASCII letter; leave every other character unchanged."""
    if _is_upper(ch):
        return chr((ord(ch) - 65 + shift) % 26 + 65)
    if _is_lower(ch):
        return chr((ord(ch) - 97 + shift) % 26 + 97)
    return ch


def _multiply_char(ch, factor):
    """Multiply one ASCII letter's position (A=0 ... Z=25) by factor mod 26."""
    if _is_upper(ch):
        return chr((ord(ch) - 65) * factor % 26 + 65)
    if _is_lower(ch):
        return chr((ord(ch) - 97) * factor % 26 + 97)
    return ch


# ---------- key validation ----------
def validate_caesar_key(key):
    """Return the key as an int. Must be a whole number such as 3, -5 or +12."""
    key = (key or "").strip()
    if not key:
        raise CipherError("Enter an encryption key.")
    if not re.fullmatch(r"[+-]?[0-9]+", key):
        raise CipherError("Caesar key must be a whole number, such as 3 or -5.")
    value = int(key)
    if abs(value) > 1_000_000:
        raise CipherError("Caesar key is too large. Use a number between -1000000 and 1000000.")
    return value


def validate_vigenere_key(key):
    """Return the key as given. Must contain only the letters A-Z / a-z."""
    key = key or ""
    if not key:
        raise CipherError("Enter an encryption key.")
    if not re.fullmatch(r"[A-Za-z]+", key):
        raise CipherError("Vigenère key must contain letters A-Z only: no spaces, digits or symbols.")
    return key


def valid_multiplicative_keys():
    """Keys 1..25 that share no factor with 26 (only these have an inverse)."""
    return [k for k in range(1, 26) if math.gcd(k, 26) == 1]


def validate_multiplicative_key(key):
    """Return the key as an int in 1..25. It must be coprime with 26."""
    key = (key or "").strip()
    if not key:
        raise CipherError("Enter an encryption key.")
    if not re.fullmatch(r"[+-]?[0-9]+", key):
        raise CipherError("Multiplicative key must be a whole number, such as 7.")
    value = int(key)
    if abs(value) > 1_000_000:
        raise CipherError("Multiplicative key is too large. Use a number between -1000000 and 1000000.")
    value %= 26
    if math.gcd(value, 26) != 1:
        valid = ", ".join(str(k) for k in valid_multiplicative_keys())
        raise CipherError(f"Key must be coprime with 26 (no common factor with 26). Valid keys: {valid}.")
    return value


def _check_text(text, action):
    if text is None or text.strip() == "":
        raise CipherError(f"Enter some text to {action}.")


# ---------- Caesar ----------
def caesar_encrypt(text, key):
    _check_text(text, "encrypt")
    shift = validate_caesar_key(key) % 26
    return "".join(_shift_char(c, shift) for c in text)


def caesar_decrypt(text, key):
    _check_text(text, "decrypt")
    shift = validate_caesar_key(key) % 26
    return "".join(_shift_char(c, -shift) for c in text)


# ---------- Vigenere ----------
def _vigenere(text, key, direction):
    shifts = [ord(k) - 65 for k in key.upper()]
    out, i = [], 0
    for ch in text:
        if _is_upper(ch) or _is_lower(ch):
            out.append(_shift_char(ch, direction * shifts[i % len(shifts)]))
            i += 1  # the key only advances on letters
        else:
            out.append(ch)
    return "".join(out)


def vigenere_encrypt(text, key):
    _check_text(text, "encrypt")
    return _vigenere(text, validate_vigenere_key(key), 1)


def vigenere_decrypt(text, key):
    _check_text(text, "decrypt")
    return _vigenere(text, validate_vigenere_key(key), -1)


# ---------- Multiplicative ----------
def modular_inverse(a, m=26):
    """Return x such that (a * x) % m == 1."""
    return pow(a, -1, m)


def multiplicative_encrypt(text, key):
    _check_text(text, "encrypt")
    a = validate_multiplicative_key(key)
    return "".join(_multiply_char(c, a) for c in text)


def multiplicative_decrypt(text, key):
    _check_text(text, "decrypt")
    a_inv = modular_inverse(validate_multiplicative_key(key))
    return "".join(_multiply_char(c, a_inv) for c in text)


# ---------- dispatch used by the GUI ----------
_ENCRYPTORS = {CAESAR: caesar_encrypt, VIGENERE: vigenere_encrypt, MULTIPLICATIVE: multiplicative_encrypt}
_DECRYPTORS = {CAESAR: caesar_decrypt, VIGENERE: vigenere_decrypt, MULTIPLICATIVE: multiplicative_decrypt}


def encrypt(algorithm, text, key):
    return _ENCRYPTORS[algorithm](text, key)


def decrypt(algorithm, text, key):
    return _DECRYPTORS[algorithm](text, key)
