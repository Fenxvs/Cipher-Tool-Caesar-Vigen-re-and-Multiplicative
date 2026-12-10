# Cipher Tool: Caesar, Vigenère and Multiplicative

A small Python desktop app that encrypts and decrypts text with three classical substitution ciphers: **Caesar**, **Vigenère** and **Multiplicative** (a monoalphabetic cipher). It has a Tkinter interface, input validation, and a unit test suite.

## Features

- Encryption and decryption for all three ciphers
- Algorithm selection, key input, and separate ciphertext and decrypted-text boxes
- Key validation for each algorithm
- Clear error messages for empty text and invalid keys
- Letter case is preserved. Spaces, digits and punctuation are left unchanged.

## Requirements

- Python 3.8 or newer
- Tkinter (included with Python on Windows and macOS; on Linux run `sudo apt install python3-tk`)

No third-party packages are needed.

## Project structure

| File | Purpose |
| --- | --- |
| `ciphers.py` | Cipher logic and key validation (no GUI) |
| `cipher_gui.py` | Tkinter user interface |
| `test_ciphers.py` | Unit tests |

## Usage

```bash
python cipher_gui.py
```

1. Choose **Caesar**, **Vigenère** or **Multiplicative**.
2. Type your text in **Plaintext** and enter a key.
3. Click **Encrypt** to see the result in **Ciphertext**.
4. Click **Decrypt** to turn the ciphertext back into text in **Decrypted text**. You can also paste ciphertext into the Ciphertext box and decrypt it.
5. Click **Clear** to reset all fields.

## How the ciphers work

Letters are numbered A=0 to Z=25. With key *k*:

| Cipher | Encrypt | Decrypt |
| --- | --- | --- |
| Caesar | `(x + k) mod 26` | `(x - k) mod 26` |
| Vigenère | `(x + kᵢ) mod 26`, where `kᵢ` is the next letter of the repeating keyword | `(x - kᵢ) mod 26` |
| Multiplicative | `(a · x) mod 26` | `(a⁻¹ · x) mod 26`, where `a⁻¹` is the modular inverse of `a` |

## Key rules

| Algorithm | Valid key | Examples |
| --- | --- | --- |
| Caesar | A whole number. Negative numbers and numbers above 25 wrap around. | `3`, `-5`, `29` |
| Vigenère | Letters A–Z only, with no spaces, digits or symbols | `LEMON`, `key` |
| Multiplicative | A whole number with no common factor with 26. Valid values (mod 26): 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25 | `5`, `7`, `25` |

The multiplicative key must be coprime with 26. Otherwise two different letters would encrypt to the same letter, and decryption would be impossible. For example, key `2` sends both `A` and `N` to `A`.

## Examples

| Algorithm | Key | Plaintext | Ciphertext |
| --- | --- | --- | --- |
| Caesar | `3` | `Hello, World!` | `Khoor, Zruog!` |
| Vigenère | `LEMON` | `ATTACKATDAWN` | `LXFOPVEFRNHR` |
| Multiplicative | `5` | `HELLO` | `JUDDS` |
| Multiplicative | `3` | `Hello, World!` | `Vmhhq, Oqzhj!` |

## Running the tests

```bash
python -m unittest -v test_ciphers
```

For each algorithm the tests cover: encrypting normal text, decrypting to recover the original, using different keys, handling empty inputs, and handling invalid keys. The multiplicative tests also check every valid key and the modular inverse.

## Notes

These are classical ciphers and are **not secure**. A multiplicative cipher has only 12 valid keys and keeps letter frequencies intact, so it is easy to break. This project is for learning and coursework, not for protecting real data.

## License

Add a license of your choice (for example MIT) before publishing.
