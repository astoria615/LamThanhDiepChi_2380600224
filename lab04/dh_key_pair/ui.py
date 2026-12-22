import subprocess
import sys
import tkinter as tk
from tkinter import scrolledtext


def main():
    root = tk.Tk()
    root.title("DH Key Pair")
    output = scrolledtext.ScrolledText(root, width=70, height=20, wrap="char")

    def run(script):
        output.insert("end", f"Running {script}...\n")
        root.update()
        result = subprocess.run([sys.executable, script], capture_output=True, text=True)
        output.insert("end", (result.stdout + result.stderr or "Done") + "\n")
        output.see("end")

    tk.Button(root, text="Run Server", command=lambda: run("server.py")).pack(pady=5)
    tk.Button(root, text="Run Client", command=lambda: run("client.py")).pack(pady=5)
    output.pack(padx=10, pady=10, fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()
