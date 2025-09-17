#!/usr/bin/env python3
"""
Emotional Survey App
- Simple GUI (tkinter) to collect emotion ratings (Likert 1-5), optional comment, and save to CSV.
- View aggregated stats and a matplotlib plot (average per emotion).
- Extra features: export summary, view last responses, search comments, reset data.
"""

import csv
import os
from datetime import datetime
from statistics import mean
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog, simpledialog

# Try to import matplotlib for the summary plot. If unavailable, the app still works.
try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except Exception:
    MATPLOTLIB_AVAILABLE = False

DATA_FILE = os.path.join(os.path.expanduser("~"), "emotional_survey_responses.csv")
EMOTIONS = ["Happy", "Sad", "Anxious", "Calm", "Angry"]  # change/extend as needed


def ensure_header(path):
    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            header = ["timestamp"] + EMOTIONS + ["comment"]
            writer.writerow(header)


class EmotionalSurveyApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Emotional Survey App")
        self.geometry("720x560")
        self.resizable(False, False)

        ensure_header(DATA_FILE)

        self.vars = {e: tk.IntVar(value=3) for e in EMOTIONS}  # default mid-scale
        self.comment = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):
        frm = ttk.Frame(self, padding=12)
        frm.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frm, text="Rate how you feel right now (1 = Low, 5 = High):", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 8))

        for e in EMOTIONS:
            row = ttk.Frame(frm)
            row.pack(fill=tk.X, pady=6)
            ttk.Label(row, text=e, width=12).pack(side=tk.LEFT)
            for i in range(1, 6):
                rb = ttk.Radiobutton(row, text=str(i), variable=self.vars[e], value=i)
                rb.pack(side=tk.LEFT, padx=4)

        ttk.Label(frm, text="Optional comment:", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(12, 4))
        self.comment_box = scrolledtext.ScrolledText(frm, height=5, wrap=tk.WORD)
        self.comment_box.pack(fill=tk.X)

        btn_row = ttk.Frame(frm)
        btn_row.pack(fill=tk.X, pady=12)

        ttk.Button(btn_row, text="Save response", command=self.save_response).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="Open CSV folder", command=self.open_folder).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="Show summary", command=self.show_summary).pack(side=tk.LEFT, padx=6)
        if MATPLOTLIB_AVAILABLE:
            ttk.Button(btn_row, text="Plot averages", command=self.plot_averages).pack(side=tk.LEFT, padx=6)

        # New buttons
        ttk.Button(btn_row, text="Last responses", command=self.show_last_entries).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="Search comments", command=self.search_comments).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="Export summary", command=self.export_summary).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="Reset data", command=self.reset_data).pack(side=tk.LEFT, padx=6)

        ttk.Separator(frm).pack(fill=tk.X, pady=8)
        ttk.Label(frm, text=f"Data file: {DATA_FILE}", font=("Segoe UI", 8)).pack(anchor="w", pady=(6, 0))

    def save_response(self):
        comment = self.comment_box.get("1.0", tk.END).strip()
        values = [self.vars[e].get() for e in EMOTIONS]
        row = [datetime.utcnow().isoformat()] + values + [comment]
        try:
            with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(row)
            messagebox.showinfo("Saved", "Response saved successfully ✅")
            self.comment_box.delete("1.0", tk.END)
            for v in self.vars.values():
                v.set(3)
        except Exception as ex:
            messagebox.showerror("Error", f"Could not save response:\n{ex}")

    def open_folder(self):
        folder = os.path.dirname(DATA_FILE)
        try:
            if os.name == "nt":
                os.startfile(folder)
            elif os.name == "posix":
                import subprocess
                subprocess.Popen(["xdg-open", folder])
            else:
                messagebox.showinfo("Folder", f"CSV is at: {DATA_FILE}")
        except Exception:
            messagebox.showinfo("Folder", f"CSV is at: {DATA_FILE}")

    def read_all(self):
        rows = []
        try:
            with open(DATA_FILE, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    rows.append(r)
        except FileNotFoundError:
            pass
        return rows

    def show_summary(self):
        rows = self.read_all()
        if not rows:
            messagebox.showinfo("Summary", "No responses yet.")
            return
        stats = {}
        for e in EMOTIONS:
            vals = [int(r[e]) for r in rows if r[e].isdigit()]
            stats[e] = {"count": len(vals), "avg": round(mean(vals), 2) if vals else None}
        txt = "Responses: {}\n\n".format(len(rows))
        for e in EMOTIONS:
            txt += f"{e}: count={stats[e]['count']}, avg={stats[e]['avg']}\n"
        win = tk.Toplevel(self)
        win.title("Summary")
        win.geometry("380x260")
        st = scrolledtext.ScrolledText(win, wrap=tk.WORD)
        st.pack(fill=tk.BOTH, expand=True)
        st.insert(tk.END, txt)
        st.config(state=tk.DISABLED)

    def plot_averages(self):
        if not MATPLOTLIB_AVAILABLE:
            messagebox.showwarning("Plot unavailable", "matplotlib not available in this environment.")
            return
        rows = self.read_all()
        if not rows:
            messagebox.showinfo("Plot", "No data to plot yet.")
            return
        avgs = []
        for e in EMOTIONS:
            vals = [int(r[e]) for r in rows if r[e].isdigit()]
            avgs.append(mean(vals) if vals else 0)
        plt.figure(figsize=(7,4))
        plt.plot(EMOTIONS, avgs, marker='o')
        plt.title("Average rating per emotion")
        plt.ylabel("Average (1-5)")
        plt.xlabel("Emotion")
        plt.grid(True)
        plt.show()

    # NEW FEATURES --------------------------

    def export_summary(self):
        rows = self.read_all()
        if not rows:
            messagebox.showinfo("Export", "No responses yet.")
            return
        stats = {}
        for e in EMOTIONS:
            vals = [int(r[e]) for r in rows if r[e].isdigit()]
            stats[e] = {"count": len(vals), "avg": round(mean(vals), 2) if vals else None}
        export_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text file", "*.txt"), ("CSV file", "*.csv")]
        )
        if not export_path:
            return
        with open(export_path, "w", encoding="utf-8", newline="") as f:
            f.write(f"Responses: {len(rows)}\n\n")
            for e in EMOTIONS:
                f.write(f"{e}: count={stats[e]['count']}, avg={stats[e]['avg']}\n")
        messagebox.showinfo("Export", f"Summary exported to {export_path}")

    def show_last_entries(self, n=5):
        rows = self.read_all()
        if not rows:
            messagebox.showinfo("Last Entries", "No responses yet.")
            return
        txt = f"Showing last {min(n, len(rows))} responses:\n\n"
        for r in rows[-n:]:
            txt += f"{r['timestamp']}: " + ", ".join([f"{e}={r[e]}" for e in EMOTIONS])
            if r["comment"]:
                txt += f" | Comment: {r['comment']}"
            txt += "\n\n"
        win = tk.Toplevel(self)
        win.title("Last Responses")
        st = scrolledtext.ScrolledText(win, wrap=tk.WORD)
        st.pack(fill=tk.BOTH, expand=True)
        st.insert(tk.END, txt)
        st.config(state=tk.DISABLED)

    def search_comments(self):
        keyword = simpledialog.askstring("Search", "Enter keyword to search in comments:")
        if not keyword:
            return
        rows = self.read_all()
        matches = [r for r in rows if keyword.lower() in r["comment"].lower()]
        if not matches:
            messagebox.showinfo("Search", f"No comments found with '{keyword}'.")
            return
        txt = f"Comments with '{keyword}':\n\n"
        for r in matches:
            txt += f"{r['timestamp']} | {r['comment']}\n\n"
        win = tk.Toplevel(self)
        win.title(f"Search results for '{keyword}'")
        st = scrolledtext.ScrolledText(win, wrap=tk.WORD)
        st.pack(fill=tk.BOTH, expand=True)
        st.insert(tk.END, txt)
        st.config(state=tk.DISABLED)

    def reset_data(self):
        if messagebox.askyesno("Reset", "Are you sure you want to delete all responses?"):
            with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                header = ["timestamp"] + EMOTIONS + ["comment"]
                writer.writerow(header)
            messagebox.showinfo("Reset", "All data has been cleared.")

# ------------------------------------------

def main():
    app = EmotionalSurveyApp()
    app.mainloop()


if __name__ == "__main__":
    main()
