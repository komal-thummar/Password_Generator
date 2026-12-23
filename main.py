import tkinter as tk
from tkinter import messagebox
from password_generator import generate_password, password_strength


BG = "#f3f6fc"
CARD = "#ffffff"
DARK = "#172554"
BLUE = "#315eea"
MUTED = "#64748b"


class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("560x650")
        self.root.minsize(500, 600)
        self.root.configure(bg=BG)

        self.length_var = tk.IntVar(value=16)
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        self.show_var = tk.BooleanVar(value=False)

        self.build_ui()

    def build_ui(self):
        tk.Label(
            self.root, text="PASSWORD GENERATOR",
            font=("Segoe UI", 22, "bold"), fg=DARK, bg=BG
        ).pack(pady=(28, 5))

        tk.Label(
            self.root, text="Create a strong and secure password",
            font=("Segoe UI", 10), fg=MUTED, bg=BG
        ).pack(pady=(0, 20))

        card = tk.Frame(self.root, bg=CARD, padx=28, pady=25,
                        highlightthickness=1, highlightbackground="#dce4f2")
        card.pack(fill="both", expand=True, padx=28, pady=(0, 25))

        tk.Label(card, text="Your password", font=("Segoe UI", 11, "bold"),
                 fg=DARK, bg=CARD).pack(anchor="w")

        output_row = tk.Frame(card, bg="#f1f5ff", padx=10, pady=9)
        output_row.pack(fill="x", pady=(8, 5))

        self.password_entry = tk.Entry(
            output_row, font=("Consolas", 13), relief="flat",
            bg="#f1f5ff", fg=DARK, show="*"
        )
        self.password_entry.pack(side="left", fill="x", expand=True, ipady=5)

        tk.Button(
            output_row, text="Copy", command=self.copy_password,
            bg=BLUE, fg="white", activebackground="#2449c7",
            activeforeground="white", relief="flat", padx=13, pady=6,
            cursor="hand2"
        ).pack(side="right", padx=(8, 0))

        self.strength_label = tk.Label(
            card, text="Strength: Not generated",
            font=("Segoe UI", 9, "bold"), fg=MUTED, bg=CARD
        )
        self.strength_label.pack(anchor="w", pady=(4, 18))

        tk.Label(card, text="Password length", font=("Segoe UI", 11, "bold"),
                 fg=DARK, bg=CARD).pack(anchor="w")

        length_row = tk.Frame(card, bg=CARD)
        length_row.pack(fill="x", pady=(8, 15))

        self.length_scale = tk.Scale(
            length_row, from_=4, to=128, orient="horizontal",
            variable=self.length_var, showvalue=True, resolution=1,
            bg=CARD, fg=DARK, troughcolor="#dbe5ff",
            highlightthickness=0, activebackground=BLUE
        )
        self.length_scale.pack(fill="x")

        tk.Label(card, text="Include character types",
                 font=("Segoe UI", 11, "bold"), fg=DARK, bg=CARD
                 ).pack(anchor="w", pady=(5, 8))

        options = [
            ("Uppercase letters (A-Z)", self.upper_var),
            ("Lowercase letters (a-z)", self.lower_var),
            ("Numbers (0-9)", self.digits_var),
            ("Symbols (!@#$...)", self.symbols_var),
        ]
        for label, variable in options:
            tk.Checkbutton(
                card, text=label, variable=variable,
                font=("Segoe UI", 10), bg=CARD, fg="#334155",
                activebackground=CARD, selectcolor="#eaf0ff",
                cursor="hand2"
            ).pack(anchor="w", pady=2)

        tk.Checkbutton(
            card, text="Show password", variable=self.show_var,
            command=self.toggle_password, font=("Segoe UI", 9),
            bg=CARD, fg=MUTED, activebackground=CARD,
            selectcolor="#eaf0ff"
        ).pack(anchor="w", pady=(12, 5))

        tk.Button(
            card, text="Generate Password", command=self.generate,
            font=("Segoe UI", 11, "bold"), bg=BLUE, fg="white",
            activebackground="#2449c7", activeforeground="white",
            relief="flat", cursor="hand2", pady=12
        ).pack(fill="x", pady=(15, 8))

        tk.Button(
            card, text="Clear", command=self.clear,
            font=("Segoe UI", 10), bg="#e8eefc", fg=DARK,
            activebackground="#d9e3fa", relief="flat",
            cursor="hand2", pady=8
        ).pack(fill="x")

        tk.Label(
            self.root, text="Keep your passwords private and secure.",
            font=("Segoe UI", 9), fg=MUTED, bg=BG
        ).pack(pady=(0, 12))

    def generate(self):
        try:
            password = generate_password(
                self.length_var.get(),
                self.upper_var.get(),
                self.lower_var.get(),
                self.digits_var.get(),
                self.symbols_var.get()
            )
            self.password_entry.config(show="" if self.show_var.get() else "*")
            self.password_entry.delete(0, tk.END)
            self.password_entry.insert(0, password)
            strength = password_strength(password)
            color = {"Weak": "#dc2626", "Medium": "#d97706",
                     "Strong": "#15803d"}.get(strength, MUTED)
            self.strength_label.config(text=f"Strength: {strength}", fg=color)
        except (ValueError, TypeError) as error:
            messagebox.showerror("Invalid settings", str(error))

    def copy_password(self):
        password = self.password_entry.get()
        if not password:
            messagebox.showwarning("No password", "Generate a password first.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(password)
        self.root.update()
        messagebox.showinfo("Copied", "Password copied to clipboard.")

    def toggle_password(self):
        self.password_entry.config(show="" if self.show_var.get() else "*")

    def clear(self):
        self.password_entry.delete(0, tk.END)
        self.strength_label.config(text="Strength: Not generated", fg=MUTED)


if __name__ == "__main__":
    window = tk.Tk()
    app = PasswordGeneratorApp(window)
    window.mainloop()
