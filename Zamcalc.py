import tkinter as tk
from tkinter import ttk, messagebox
import math

# =========================
# Zambia Premium Calculator
# =========================

ZAMBIA_VAT = 0.16

class ZambiaCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title(" Smart Calculator 🇿🇲")
        self.root.geometry("500x650")
        self.root.configure(bg="#0f172a")
        self.root.resizable(False, False)

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.create_display()
        self.create_buttons()
        self.create_finance_tools()

    def create_display(self):
        self.display = tk.Entry(
            self.root,
            font=("Segoe UI", 22),
            bg="#1e293b",
            fg="white",
            bd=0,
            justify="right"
        )
        self.display.pack(padx=20, pady=20, fill="x", ipady=15)

    def create_buttons(self):
        frame = tk.Frame(self.root, bg="#0f172a")
        frame.pack()

        buttons = [
            ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
            ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
            ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
            ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
            ('C',5,0)
        ]

        for (text,row,col) in buttons:
            button = tk.Button(
                frame,
                text=text,
                font=("Segoe UI", 16),
                width=5,
                height=2,
                bg="#000000",
                fg="white",
                bd=0,
                command=lambda t=text: self.on_click(t)
            )
            button.grid(row=row, column=col, padx=5, pady=5)

    def on_click(self, char):
        if char == "=":
            try:
                result = eval(self.display.get())
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, str(result))
            except:
                messagebox.showerror("Error", "Invalid Calculation")
        elif char == "C":
            self.display.delete(0, tk.END)
        else:
            self.display.insert(tk.END, char)

    # ========================
    # ZAMBIA SPECIFIC FEATURES
    # ========================

    def create_finance_tools(self):
        frame = tk.Frame(self.root, bg="#000000")
        frame.pack(pady=15)

        tk.Button(frame, text="Add VAT (16%)", font=("Segoe UI", 12),
                  bg="#16a34a", fg="white",
                  command=self.add_vat).grid(row=0, column=0, padx=5, pady=5)

        tk.Button(frame, text="Remove VAT", font=("Segoe UI", 12),
                  bg="#ff03036c", fg="white",
                  command=self.remove_vat).grid(row=0, column=1, padx=5, pady=5)

        tk.Button(frame, text="Loan Calculator", font=("Segoe UI", 12),
                  bg="#2563eb", fg="white",
                  command=self.loan_calculator).grid(row=1, column=0, padx=5, pady=5)

        tk.Button(frame, text="Profit Calculator", font=("Segoe UI", 12),
                  bg="#4a5a86", fg="white",
                  command=self.profit_calculator).grid(row=1, column=1, padx=5, pady=5)

    def add_vat(self):
        try:
            amount = float(self.display.get())
            result = amount + (amount * ZAMBIA_VAT)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, f"ZMW {result:.2f}")
        except:
            messagebox.showerror("Error", "Enter valid amount")

    def remove_vat(self):
        try:
            amount = float(self.display.get())
            result = amount / (1 + ZAMBIA_VAT)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, f"ZMW {result:.2f}")
        except:
            messagebox.showerror("Error", "Enter valid amount")

    def loan_calculator(self):
        try:
            principal = float(self.display.get())
            rate = 0.25  # 25% example interest
            years = 1

            total = principal * (1 + rate * years)
            monthly = total / 12

            messagebox.showinfo(
                "Loan Result 🇿🇲",
                f"Total Repayment: ZMW {total:.2f}\nMonthly: ZMW {monthly:.2f}"
            )
        except:
            messagebox.showerror("Error", "Enter loan amount first")

    def profit_calculator(self):
        try:
            cost = float(self.display.get())
            selling = cost * 1.30  # 30% markup
            profit = selling - cost

            messagebox.showinfo(
                "Business Profit 🇿🇲",
                f"Selling Price: ZMW {selling:.2f}\nProfit: ZMW {profit:.2f}"
            )
        except:
            messagebox.showerror("Error", "Enter cost price first")


# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = ZambiaCalculator(root)
    root.mainloop()