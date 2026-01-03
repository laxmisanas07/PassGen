import tkinter as tk
from tkinter import messagebox
import random
import string

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("PassGen - Secure Password Tool")
        self.root.geometry("500x400")
        self.root.config(bg="#0f172a") # Dark Theme

        # --- UI Elements ---
        # Title
        tk.Label(root, text="🔐 PASS-GEN PRO", font=("Impact", 24), bg="#0f172a", fg="#38bdf8").pack(pady=20)

        # Result Display (Password yahan dikhega)
        self.password_var = tk.StringVar()
        self.entry = tk.Entry(root, textvariable=self.password_var, font=("Consolas", 16), 
                              justify='center', bg="#1e293b", fg="#4ade80", bd=0)
        self.entry.pack(pady=10, ipady=10, fill=tk.X, padx=50)

        # Length Slider
        tk.Label(root, text="Password Length", font=("Arial", 10), bg="#0f172a", fg="white").pack(pady=5)
        self.length_scale = tk.Scale(root, from_=8, to=32, orient=tk.HORIZONTAL, bg="#0f172a", fg="white", highlightthickness=0)
        self.length_scale.set(12)
        self.length_scale.pack(pady=5)

        # Options (Checkboxes)
        self.use_symbols = tk.BooleanVar(value=True)
        self.use_numbers = tk.BooleanVar(value=True)
        self.use_upper = tk.BooleanVar(value=True)

        frame_opts = tk.Frame(root, bg="#0f172a")
        frame_opts.pack(pady=10)
        
        tk.Checkbutton(frame_opts, text="A-Z", variable=self.use_upper, bg="#0f172a", fg="white", selectcolor="#0f172a", activebackground="#0f172a").pack(side=tk.LEFT, padx=10)
        tk.Checkbutton(frame_opts, text="0-9", variable=self.use_numbers, bg="#0f172a", fg="white", selectcolor="#0f172a", activebackground="#0f172a").pack(side=tk.LEFT, padx=10)
        tk.Checkbutton(frame_opts, text="@#$", variable=self.use_symbols, bg="#0f172a", fg="white", selectcolor="#0f172a", activebackground="#0f172a").pack(side=tk.LEFT, padx=10)

        # Generate Button
        btn_gen = tk.Button(root, text="⚡ GENERATE", command=self.generate_password,
                            font=("Arial", 14, "bold"), bg="#f59e0b", fg="black", width=20)
        btn_gen.pack(pady=15)

        # Copy Button
        btn_copy = tk.Button(root, text="📋 Copy to Clipboard", command=self.copy_to_clipboard,
                             font=("Arial", 10), bg="#22c55e", fg="white")
        btn_copy.pack(pady=5)

        # Footer
        tk.Label(root, text="Secure. Random. Strong.", font=("Arial", 8), bg="#0f172a", fg="#64748b").pack(side=tk.BOTTOM, pady=10)

    # --- Functions ---
    def generate_password(self):
        length = self.length_scale.get()
        chars = string.ascii_lowercase
        
        if self.use_upper.get(): chars += string.ascii_uppercase
        if self.use_numbers.get(): chars += string.digits
        if self.use_symbols.get(): chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"

        password = "".join(random.choice(chars) for _ in range(length))
        self.password_var.set(password)

    def copy_to_clipboard(self):
        password = self.password_var.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            self.root.update()
            messagebox.showinfo("Copied", "Password copied to clipboard! 📋")
        else:
            messagebox.showwarning("Empty", "Generate a password first!")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()