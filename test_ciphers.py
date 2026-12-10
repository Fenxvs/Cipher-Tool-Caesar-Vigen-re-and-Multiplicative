"""Run: python -m unittest -v test_ciphers"""

import unittest

import ciphers as c


class CaesarTests(unittest.TestCase):
    def test_1_encrypt_normal_text(self):
        self.assertEqual(c.caesar_encrypt("Hello, World!", "3"), "Khoor, Zruog!")

    def test_2_decrypt_recovers_original(self):
        msg = "Attack at Dawn 123!"
        self.assertEqual(c.caesar_decrypt(c.caesar_encrypt(msg, "7"), "7"), msg)
        self.assertEqual(c.caesar_decrypt("Khoor, Zruog!", "3"), "Hello, World!")

    def test_3_different_keys(self):
        self.assertEqual(c.caesar_encrypt("Hello", "13"), "Uryyb")
        self.assertEqual(c.caesar_encrypt("abc", "-1"), "zab")
        self.assertEqual(c.caesar_encrypt("abc", "29"), c.caesar_encrypt("abc", "3"))
        self.assertEqual(c.caesar_encrypt("Hello", "0"), "Hello")

    def test_4_empty_inputs(self):
        with self.assertRaises(c.CipherError):
            c.caesar_encrypt("", "3")
        with self.assertRaises(c.CipherError):
            c.caesar_encrypt("   ", "3")
        with self.assertRaises(c.CipherError):
            c.caesar_encrypt("abc", "")
        with self.assertRaises(c.CipherError):
            c.caesar_decrypt("", "3")

    def test_5_invalid_keys(self):
        for bad in ["abc", "2.5", "3x", "1 2", "--4"]:
            with self.subTest(key=bad), self.assertRaises(c.CipherError):
                c.caesar_encrypt("Hi", bad)


class VigenereTests(unittest.TestCase):
    def test_1_encrypt_normal_text(self):
        self.assertEqual(c.vigenere_encrypt("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR")

    def test_2_decrypt_recovers_original(self):
        self.assertEqual(c.vigenere_decrypt("LXFOPVEFRNHR", "LEMON"), "ATTACKATDAWN")
        msg = "Meet @ 5pm, Zoë!"
        self.assertEqual(c.vigenere_decrypt(c.vigenere_encrypt(msg, "Cipher"), "Cipher"), msg)

    def test_3_different_keys_and_case(self):
        self.assertEqual(c.vigenere_encrypt("Hello, World!", "key"), "Rijvs, Uyvjn!")
        self.assertEqual(c.vigenere_encrypt("Hello, World!", "A"), "Hello, World!")
        self.assertEqual(c.vigenere_encrypt("abc", "B"), "bcd")
        self.assertEqual(c.vigenere_encrypt("Hello", "KEY"), c.vigenere_encrypt("Hello", "key"))

    def test_4_empty_inputs(self):
        with self.assertRaises(c.CipherError):
            c.vigenere_encrypt("", "LEMON")
        with self.assertRaises(c.CipherError):
            c.vigenere_encrypt("abc", "")
        with self.assertRaises(c.CipherError):
            c.vigenere_decrypt("   ", "LEMON")

    def test_5_invalid_keys(self):
        for bad in ["AB1", "A B", "5", "key!", "ключ"]:
            with self.subTest(key=bad), self.assertRaises(c.CipherError):
                c.vigenere_encrypt("Hi", bad)


class MultiplicativeTests(unittest.TestCase):
    def test_1_encrypt_normal_text(self):
        self.assertEqual(c.multiplicative_encrypt("HELLO", "5"), "JUDDS")
        self.assertEqual(c.multiplicative_encrypt("Hello, World!", "3"), "Vmhhq, Oqzhj!")

    def test_2_decrypt_recovers_original(self):
        self.assertEqual(c.multiplicative_decrypt("JUDDS", "5"), "HELLO")
        msg = "Attack at Dawn 123! Zoë"
        for key in ["3", "7", "25"]:
            with self.subTest(key=key):
                self.assertEqual(c.multiplicative_decrypt(c.multiplicative_encrypt(msg, key), key), msg)

    def test_3_different_keys(self):
        self.assertEqual(c.multiplicative_encrypt("HELLO", "7"), "XCZZU")
        self.assertEqual(c.multiplicative_encrypt("abc", "25"), "azy")
        self.assertEqual(c.multiplicative_encrypt("Hello", "1"), "Hello")
        self.assertEqual(c.multiplicative_encrypt("abc", "29"), c.multiplicative_encrypt("abc", "3"))
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        for key in c.valid_multiplicative_keys():  # every valid key must be reversible
            with self.subTest(key=key):
                cipher = c.multiplicative_encrypt(alphabet, str(key))
                self.assertEqual(len(set(cipher)), 26)
                self.assertEqual(c.multiplicative_decrypt(cipher, str(key)), alphabet)

    def test_4_empty_inputs(self):
        with self.assertRaises(c.CipherError):
            c.multiplicative_encrypt("", "5")
        with self.assertRaises(c.CipherError):
            c.multiplicative_encrypt("   ", "5")
        with self.assertRaises(c.CipherError):
            c.multiplicative_encrypt("abc", "")
        with self.assertRaises(c.CipherError):
            c.multiplicative_decrypt("", "5")

    def test_5_invalid_keys(self):
        # not numbers, not whole numbers, or not coprime with 26 (even, multiples of 13, 0)
        for bad in ["abc", "2.5", "5x", "2", "4", "13", "26", "0", "-2"]:
            with self.subTest(key=bad), self.assertRaises(c.CipherError):
                c.multiplicative_encrypt("Hi", bad)

    def test_6_modular_inverse(self):
        self.assertEqual(c.modular_inverse(5), 21)
        for key in c.valid_multiplicative_keys():
            self.assertEqual(key * c.modular_inverse(key) % 26, 1)


if __name__ == "__main__":
    unittest.main()
