import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import webbrowser

BG, PANEL, FIELD = "#090d16", "#111a2a", "#0b1321"
ACCENT, TEXT, MUTED = "#7c5cff", "#e8edff", "#91a0bd"

class VibeSnoserApp:
    def __init__(self, root):
        self.root = root
        root.title("VIBE SNOSER")
        root.geometry("900x690")
        root.minsize(760, 620)
        root.configure(bg=BG)
        self.evidence = []
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground=FIELD, background=PANEL,
                        foreground=TEXT, arrowcolor=TEXT, bordercolor="#26334b")
        style.map("TCombobox", fieldbackground=[("readonly", FIELD)],
                  foreground=[("readonly", TEXT)])

        header = tk.Frame(root, bg=BG)
        header.pack(fill="x", padx=34, pady=(26, 18))
        tk.Label(header, text="VIBE", font=("Segoe UI", 26, "bold"),
                 fg=ACCENT, bg=BG).pack(side="left")
        tk.Label(header, text=" SNOSER", font=("Segoe UI", 26, "bold"),
                 fg=TEXT, bg=BG).pack(side="left")
        tk.Label(header, text="REPORT ASSISTANT / v1.0", font=("Consolas", 9),
                 fg=MUTED, bg=BG).pack(side="right", pady=12)

        card = tk.Frame(root, bg=PANEL, highlightbackground="#26334b", highlightthickness=1)
        card.pack(fill="both", expand=True, padx=34, pady=(0, 18))
        inner = tk.Frame(card, bg=PANEL)
        inner.pack(fill="both", expand=True, padx=26, pady=22)

        self.field(inner, "TELEGRAM USERNAME", "username")
        tk.Label(inner, text="VIOLATION CATEGORY", bg=PANEL, fg=MUTED,
                 font=("Consolas", 9, "bold")).pack(anchor="w", pady=(17, 7))
        self.category = ttk.Combobox(inner, state="readonly", values=[
            "Spam / unwanted messages", "Scam / fraud", "Threats / harassment",
            "Sexual or adult content", "Impersonation", "Other"])
        self.category.current(0)
        self.category.pack(fill="x", ipady=7)

        tk.Label(inner, text="FACTUAL DESCRIPTION (WHAT HAPPENED?)", bg=PANEL,
                 fg=MUTED, font=("Consolas", 9, "bold")).pack(anchor="w", pady=(17, 7))
        self.details = tk.Text(inner, height=6, bg=FIELD, fg=TEXT, insertbackground=TEXT,
                               relief="flat", font=("Segoe UI", 10), wrap="word",
                               padx=12, pady=10)
        self.details.pack(fill="x")
        self.details.insert("1.0", "Describe the specific messages or actions, with dates if known.")

        row = tk.Frame(inner, bg=PANEL)
        row.pack(fill="x", pady=(14, 8))
        tk.Button(row, text="+ ADD EVIDENCE FILE", command=self.add_evidence,
                  bg="#202d45", fg=TEXT, activebackground="#2b3b59",
                  activeforeground=TEXT, relief="flat", padx=14, pady=9,
                  font=("Consolas", 9, "bold"), cursor="hand2").pack(side="left")
        self.evidence_label = tk.Label(row, text="No files selected", bg=PANEL,
                                       fg=MUTED, font=("Segoe UI", 9))
        self.evidence_label.pack(side="left", padx=12)

        actions = tk.Frame(inner, bg=PANEL)
        actions.pack(fill="x", pady=(16, 0))
        tk.Button(actions, text="GENERATE REPORT DRAFT", command=self.generate,
                  bg=ACCENT, fg="white", activebackground="#6748dc",
                  activeforeground="white", relief="flat", padx=18, pady=12,
                  font=("Consolas", 10, "bold"), cursor="hand2").pack(side="left")
        tk.Button(actions, text="OPEN TELEGRAM HELP",
                  command=lambda: webbrowser.open("https://telegram.org/faq"),
                  bg="#202d45", fg=TEXT, activebackground="#2b3b59",
                  activeforeground=TEXT, relief="flat", padx=18, pady=12,
                  font=("Consolas", 9, "bold"), cursor="hand2").pack(side="left", padx=10)

        tk.Label(root, text="For legitimate reports only • No automated or mass reporting",
                 bg=BG, fg=MUTED, font=("Segoe UI", 9)).pack(pady=(0, 16))

    def field(self, parent, label, name):
        tk.Label(parent, text=label, bg=PANEL, fg=MUTED,
                 font=("Consolas", 9, "bold")).pack(anchor="w", pady=(0, 7))
        entry = tk.Entry(parent, bg=FIELD, fg=TEXT, insertbackground=TEXT,
                         relief="flat", font=("Segoe UI", 11))
        entry.pack(fill="x", ipady=10, padx=1)
        setattr(self, name, entry)

    def add_evidence(self):
        files = filedialog.askopenfilenames(title="Select evidence")
        if files:
            self.evidence.extend(files)
            self.evidence_label.config(text=f"{len(self.evidence)} file(s) selected")

    def generate(self):
        username = self.username.get().strip().lstrip("@")
        details = self.details.get("1.0", "end").strip()
        if not username or not details:
            messagebox.showwarning("Missing information",
                                   "Enter the username and describe the actual incident.")
            return
        report = (
            "Telegram report draft\n"
            f"Prepared: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
            f"Account: @{username}\nCategory: {self.category.get()}\n\n"
            f"Description:\n{details}\n\n"
            "Evidence files (attach manually):\n"
            + ("\n".join(self.evidence) if self.evidence else "None selected")
            + "\n\nReview for accuracy before submitting. Do not include unsupported claims."
        )
        self.root.clipboard_clear()
        self.root.clipboard_append(report)
        messagebox.showinfo("Draft copied",
            "The draft was copied to your clipboard. Review it and submit it yourself through Telegram's official reporting options.")

if __name__ == "__main__":
    root = tk.Tk()
    VibeSnoserApp(root)
    root.mainloop()
