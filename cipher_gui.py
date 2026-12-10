"""Tkinter interface for the Caesar, Vigenere and Multiplicative ciphers.  Run: python cipher_gui.py"""

import tkinter as tk
from tkinter import ttk

import ciphers

HINTS = {
    ciphers.CAESAR: "Key: a whole number, e.g. 3 (negative numbers and numbers above 25 also work).",
    ciphers.VIGENERE: "Key: letters only, e.g. LEMON. The key repeats along the message.",
    ciphers.MULTIPLICATIVE: "Key: a number with no common factor with 26: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23 or 25.",
}


class CipherApp(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=14)
        self.pack(fill="both", expand=True)
        self.algo = tk.StringVar(value=ciphers.CAESAR)
        self.key = tk.StringVar()
        self.hint = tk.StringVar(value=HINTS[ciphers.CAESAR])
        self.status = tk.StringVar()
        self._build()

    def _text_box(self, label, height=5, readonly=False):
        ttk.Label(self, text=label).pack(anchor="w", pady=(10, 2))
        box = tk.Text(self, height=height, width=64, wrap="word", font=("Consolas", 11))
        box.pack(fill="both", expand=True)
        return box

    def _build(self):
        # Algorithm selection
        ttk.Label(self, text="Algorithm").pack(anchor="w")
        row = ttk.Frame(self)
        row.pack(anchor="w")
        for name in (ciphers.CAESAR, ciphers.VIGENERE, ciphers.MULTIPLICATIVE):
            ttk.Radiobutton(row, text=name, value=name, variable=self.algo,
                            command=self._on_algo_change).pack(side="left", padx=(0, 14))

        # Plaintext and key
        self.plain = self._text_box("Plaintext")
        ttk.Label(self, text="Encryption key").pack(anchor="w", pady=(10, 2))
        ttk.Entry(self, textvariable=self.key, width=30).pack(anchor="w")
        ttk.Label(self, textvariable=self.hint, foreground="#555").pack(anchor="w")

        # Buttons
        buttons = ttk.Frame(self)
        buttons.pack(anchor="w", pady=10)
        ttk.Button(buttons, text="Encrypt", command=self.on_encrypt).pack(side="left", padx=(0, 8))
        ttk.Button(buttons, text="Decrypt", command=self.on_decrypt).pack(side="left", padx=(0, 8))
        ttk.Button(buttons, text="Clear", command=self.on_clear).pack(side="left")

        self.status_label = tk.Label(self, textvariable=self.status, anchor="w")
        self.status_label.pack(fill="x")

        # Outputs
        self.cipher = self._text_box("Ciphertext (paste ciphertext here to decrypt it)")
        self.output = self._text_box("Decrypted text")
        self.output.config(state="disabled")

    # ----- helpers -----
    def _say(self, message, ok):
        self.status.set(message)
        self.status_label.config(fg="#1d6b3a" if ok else "#a8281f")

    @staticmethod
    def _get(box):
        return box.get("1.0", "end-1c")

    @staticmethod
    def _set(box, value):
        state = box.cget("state")
        box.config(state="normal")
        box.delete("1.0", "end")
        box.insert("1.0", value)
        box.config(state=state)

    # ----- events -----
    def _on_algo_change(self):
        self.hint.set(HINTS[self.algo.get()])
        self.status.set("")

    def on_encrypt(self):
        try:
            result = ciphers.encrypt(self.algo.get(), self._get(self.plain), self.key.get())
        except ciphers.CipherError as err:
            self._set(self.cipher, "")
            self._set(self.output, "")
            return self._say(str(err), False)
        self._set(self.cipher, result)
        self._set(self.output, "")
        self._say("Encrypted. Press Decrypt to recover the original message.", True)

    def on_decrypt(self):
        try:
            result = ciphers.decrypt(self.algo.get(), self._get(self.cipher), self.key.get())
        except ciphers.CipherError as err:
            self._set(self.output, "")
            return self._say(str(err), False)
        self._set(self.output, result)
        self._say("Decrypted.", True)

    def on_clear(self):
        for box in (self.plain, self.cipher, self.output):
            self._set(box, "")
        self.key.set("")
        self.status.set("")
        self.plain.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Classical Cipher Tool")
    CipherApp(root)
    root.mainloop()
