import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import time
from attacks.brute_force import brute_force_attack
from attacks.dictionary_attack import dictionary_attack

class PasswordAuditApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Password Audit Tool")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.configure_styles()
        self.create_widgets()

    def configure_styles(self):
        self.style.configure("TFrame", background="#1e1e1e")
        self.style.configure("TLabel", background="#1e1e1e", foreground="white", font=("Segoe UI", 10))
        self.style.configure("TButton", font=("Segoe UI", 10))
        self.style.configure("TEntry", font=("Segoe UI", 10))
        self.style.configure("TCombobox", font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"), foreground="#00d4ff")

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill="both", expand=True)

        ttk.Label(main_frame, text="Password Audit Tool", style="Header.TLabel").pack(pady=10)

        # Target Hash
        ttk.Label(main_frame, text="Target Hash").pack(anchor="w")
        self.hash_entry = ttk.Entry(main_frame, width=70)
        self.hash_entry.pack(pady=5)

        # Algorithm
        ttk.Label(main_frame, text="Hash Algorithm").pack(anchor="w")
        self.algo_var = tk.StringVar(value="md5")
        algo_menu = ttk.Combobox(main_frame, textvariable=self.algo_var, values=["md5", "sha1", "sha256"], state="readonly")
        algo_menu.pack(pady=5)

        # Attack Type
        ttk.Label(main_frame, text="Attack Type").pack(anchor="w")
        self.attack_var = tk.StringVar(value="Brute Force")
        attack_menu = ttk.Combobox(main_frame, textvariable=self.attack_var, values=["Brute Force", "Dictionary"], state="readonly")
        attack_menu.pack(pady=5)

        # Max Length
        ttk.Label(main_frame, text="Max Length (Brute Force)").pack(anchor="w")
        self.length_entry = ttk.Entry(main_frame)
        self.length_entry.pack(pady=5)

        # Wordlist
        ttk.Label(main_frame, text="Dictionary Wordlist").pack(anchor="w")
        wordlist_frame = ttk.Frame(main_frame)
        wordlist_frame.pack(fill="x", pady=5)

        self.wordlist_path = tk.StringVar()
        ttk.Entry(wordlist_frame, textvariable=self.wordlist_path, width=50).pack(side="left", padx=5)
        ttk.Button(wordlist_frame, text="Browse", command=self.browse_file).pack(side="left")

        # Progress Bar
        self.progress = ttk.Progressbar(main_frame, mode="indeterminate")
        self.progress.pack(fill="x", pady=15)

        # Start Button
        ttk.Button(main_frame, text="Start Attack", command=self.start_thread).pack(pady=10)

        # Results
        self.result_label = ttk.Label(main_frame, text="")
        self.result_label.pack(pady=5)

        self.time_label = ttk.Label(main_frame, text="")
        self.time_label.pack(pady=5)

    def browse_file(self):
        file_path = filedialog.askopenfilename()
        self.wordlist_path.set(file_path)

    def start_thread(self):
        thread = threading.Thread(target=self.run_attack)
        thread.start()

    def run_attack(self):
        target_hash = self.hash_entry.get().strip()
        algorithm = self.algo_var.get()
        attack_type = self.attack_var.get()

        if not target_hash:
            messagebox.showerror("Error", "Enter target hash")
            return

        self.progress.start()
        self.result_label.config(text="")
        self.time_label.config(text="")

        start_time = time.time()

        if attack_type == "Brute Force":
            try:
                max_len = int(self.length_entry.get())
            except:
                messagebox.showerror("Error", "Enter valid max length")
                self.progress.stop()
                return

            result = brute_force_attack(target_hash, algorithm, max_len)

        else:
            if not self.wordlist_path.get():
                messagebox.showerror("Error", "Select wordlist file")
                self.progress.stop()
                return

            result = dictionary_attack(target_hash, algorithm, self.wordlist_path.get())

        end_time = time.time()
        self.progress.stop()

        if result:
            self.result_label.config(text=f"Password Found: {result}")
        else:
            self.result_label.config(text="Password Not Found")

        self.time_label.config(text=f"Time Taken: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordAuditApp(root)
    root.mainloop()
