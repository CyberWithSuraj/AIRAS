import csv
from collections import defaultdict
from statistics import mean
import tkinter as tk
from tkinter import filedialog, messagebox

def analyze_csv():
    path = filedialog.askopenfilename(filetypes=[("CSV Files","*.csv")])
    if not path:
        return

    data = defaultdict(int)

    try:
        with open(path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                month = row.get("Month","Unknown")
                total = int(row.get("Total_Calculated",0))
                data[month] += total

        avg = mean(data.values())

        result_box.delete(1.0, tk.END)
        for m, v in data.items():
            if v > avg * 1.5:
                risk = "HIGH RISK"
            elif v > avg:
                risk = "MEDIUM RISK"
            else:
                risk = "LOW RISK"

            result_box.insert(tk.END, f"{m} : {v} → {risk}\n")

        messagebox.showinfo("Analysis Complete", "Risk analysis completed successfully")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI
root = tk.Tk()
root.title("AIRAS-Lite | Aadhaar Risk Analysis")
root.geometry("550x400")

tk.Label(root, text="Aadhaar Intelligence & Risk Analysis System",
         font=("Arial", 14, "bold")).pack(pady=10)

tk.Button(root, text="Upload Aadhaar CSV & Analyze",
          command=analyze_csv,
          bg="#2c3e50", fg="white", padx=10).pack(pady=10)

result_box = tk.Text(root, height=15, width=60)
result_box.pack(pady=10)

root.mainloop()
