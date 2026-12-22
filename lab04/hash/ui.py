import os
import subprocess
import sys
import tkinter as tk
from tkinter import scrolledtext, ttk


def main():
    root = tk.Tk()
    root.title("Hash")
    entry = tk.Entry(root, width=70)
    entry.pack(padx=10, pady=10)
    scripts = ["md5_hash.py", "md5_library.py", "sha-256.py", "sha-3.py", "blake2.py"]
    choice = ttk.Combobox(root, values=scripts, state="readonly")
    choice.current(0)
    choice.pack()
    output = scrolledtext.ScrolledText(root, width=70, height=10, wrap="char")

    def run():
        result = subprocess.run(
            [sys.executable, choice.get()],
            input=entry.get() + "\n",
            capture_output=True,
            encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        output.delete("1.0", "end")
        output.insert("end", result.stdout + result.stderr)

    tk.Button(root, text="Hash", command=run).pack(pady=10)
    output.pack(padx=10, pady=(0, 10), fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()
