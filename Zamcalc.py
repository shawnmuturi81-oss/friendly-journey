import ast
import math
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

# =========================
# Zambia Smart Calculator + Agriculture Support
# =========================

ZAMBIA_VAT = 0.16

# Example extension guidance amounts (kg/hectare)
FERTILIZER_GUIDE = {
    "maize": {"compound_d": 200, "urea": 200},
    "soybean": {"compound_d": 100, "urea": 0},
    "groundnut": {"compound_d": 100, "urea": 0},
    "cassava": {"compound_d": 100, "urea": 50},
    "sorghum": {"compound_d": 100, "urea": 100},
}


class ZambiaCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Calculator & Agri Assistant 🇿🇲")
        self.root.geometry("560x760")
        self.root.configure(bg="#0f172a")
        self.root.resizable(False, False)

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.create_display()
        self.create_buttons()
        self.create_finance_tools()
        self.create_agriculture_tools()

    def create_display(self):
        self.display = tk.Entry(
            self.root,
            font=("Segoe UI", 22),
            bg="#1e293b",
            fg="white",
            bd=0,
            justify="right",
        )
        self.display.pack(padx=20, pady=20, fill="x", ipady=15)

    def create_buttons(self):
        frame = tk.Frame(self.root, bg="#0f172a")
        frame.pack()

        buttons = [
            ("7", 1, 0),
            ("8", 1, 1),
            ("9", 1, 2),
            ("/", 1, 3),
            ("4", 2, 0),
            ("5", 2, 1),
            ("6", 2, 2),
            ("*", 2, 3),
            ("1", 3, 0),
            ("2", 3, 1),
            ("3", 3, 2),
            ("-", 3, 3),
            ("0", 4, 0),
            (".", 4, 1),
            ("=", 4, 2),
            ("+", 4, 3),
            ("C", 5, 0),
        ]

        for text, row, col in buttons:
            button = tk.Button(
                frame,
                text=text,
                font=("Segoe UI", 16),
                width=5,
                height=2,
                bg="#000000",
                fg="white",
                bd=0,
                command=lambda t=text: self.on_click(t),
            )
            button.grid(row=row, column=col, padx=5, pady=5)

    def on_click(self, char):
        if char == "=":
            self.calculate_expression()
        elif char == "C":
            self.display.delete(0, tk.END)
        else:
            self.display.insert(tk.END, char)

    def calculate_expression(self):
        try:
            expression = self.display.get().strip()
            result = self.safe_eval(expression)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, str(result))
        except Exception:
            messagebox.showerror("Error", "Invalid calculation")

    def safe_eval(self, expression):
        allowed_operators = {
            ast.Add: lambda a, b: a + b,
            ast.Sub: lambda a, b: a - b,
            ast.Mult: lambda a, b: a * b,
            ast.Div: lambda a, b: a / b,
            ast.Pow: lambda a, b: a**b,
            ast.Mod: lambda a, b: a % b,
            ast.USub: lambda a: -a,
        }

        def _eval(node):
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
                return node.value
            if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_operators:
                return allowed_operators[type(node.op)](_eval(node.operand))
            if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
                return allowed_operators[type(node.op)](_eval(node.left), _eval(node.right))
            raise ValueError("Unsupported expression")

        parsed = ast.parse(expression, mode="eval")
        return _eval(parsed.body)

    # ========================
    # ZAMBIA FINANCE FEATURES
    # ========================

    def create_finance_tools(self):
        frame = tk.LabelFrame(
            self.root,
            text="Financial Tools",
            bg="#111827",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=8,
            pady=8,
        )
        frame.pack(pady=15, padx=15, fill="x")

        tk.Button(
            frame,
            text="Add VAT (16%)",
            font=("Segoe UI", 12),
            bg="#16a34a",
            fg="white",
            command=self.add_vat,
        ).grid(row=0, column=0, padx=5, pady=5)

        tk.Button(
            frame,
            text="Remove VAT",
            font=("Segoe UI", 12),
            bg="#dc2626",
            fg="white",
            command=self.remove_vat,
        ).grid(row=0, column=1, padx=5, pady=5)

        tk.Button(
            frame,
            text="Loan Calculator",
            font=("Segoe UI", 12),
            bg="#2563eb",
            fg="white",
            command=self.loan_calculator,
        ).grid(row=1, column=0, padx=5, pady=5)

        tk.Button(
            frame,
            text="Profit Calculator",
            font=("Segoe UI", 12),
            bg="#4a5a86",
            fg="white",
            command=self.profit_calculator,
        ).grid(row=1, column=1, padx=5, pady=5)

    def add_vat(self):
        try:
            amount = float(self.display.get())
            result = amount + (amount * ZAMBIA_VAT)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, f"ZMW {result:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Enter a valid amount")

    def remove_vat(self):
        try:
            amount = float(self.display.get())
            result = amount / (1 + ZAMBIA_VAT)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, f"ZMW {result:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Enter a valid amount")

    def loan_calculator(self):
        try:
            principal = float(self.display.get())
            rate = 0.25  # simple example interest (25%)
            years = 1

            total = principal * (1 + rate * years)
            monthly = total / 12

            messagebox.showinfo(
                "Loan Result 🇿🇲",
                f"Total Repayment: ZMW {total:.2f}\nMonthly: ZMW {monthly:.2f}",
            )
        except ValueError:
            messagebox.showerror("Error", "Enter loan amount first")

    def profit_calculator(self):
        try:
            cost = float(self.display.get())
            selling = cost * 1.30
            profit = selling - cost

            messagebox.showinfo(
                "Business Profit 🇿🇲",
                f"Selling Price: ZMW {selling:.2f}\nProfit: ZMW {profit:.2f}",
            )
        except ValueError:
            messagebox.showerror("Error", "Enter cost price first")

    # ========================
    # AGRICULTURE CITIZEN SUPPORT
    # ========================

    def create_agriculture_tools(self):
        frame = tk.LabelFrame(
            self.root,
            text="Ministry of Agriculture Support Tools",
            bg="#0b3b2e",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=8,
            pady=8,
        )
        frame.pack(pady=5, padx=15, fill="x")

        tk.Button(
            frame,
            text="Fertilizer Planner",
            font=("Segoe UI", 11),
            bg="#047857",
            fg="white",
            command=self.fertilizer_planner,
        ).grid(row=0, column=0, padx=5, pady=5, sticky="ew")

        tk.Button(
            frame,
            text="Drought Risk Check",
            font=("Segoe UI", 11),
            bg="#b45309",
            fg="white",
            command=self.drought_risk_check,
        ).grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        tk.Button(
            frame,
            text="Citizen Priority Score",
            font=("Segoe UI", 11),
            bg="#7c3aed",
            fg="white",
            command=self.citizen_priority_score,
        ).grid(row=1, column=0, padx=5, pady=5, sticky="ew")

        tk.Button(
            frame,
            text="Pest Alert Advice",
            font=("Segoe UI", 11),
            bg="#be123c",
            fg="white",
            command=self.pest_alert_advice,
        ).grid(row=1, column=1, padx=5, pady=5, sticky="ew")

    def fertilizer_planner(self):
        crop = simpledialog.askstring(
            "Crop Type", "Enter crop (maize, soybean, groundnut, cassava, sorghum):"
        )
        if not crop:
            return

        hectares = simpledialog.askfloat("Land Size", "Enter land size in hectares:")
        if hectares is None or hectares <= 0:
            messagebox.showerror("Input Error", "Please enter a valid land size")
            return

        crop = crop.strip().lower()
        if crop not in FERTILIZER_GUIDE:
            supported = ", ".join(FERTILIZER_GUIDE.keys())
            messagebox.showinfo("Unsupported Crop", f"Supported crops: {supported}")
            return

        guide = FERTILIZER_GUIDE[crop]
        compound_total = guide["compound_d"] * hectares
        urea_total = guide["urea"] * hectares

        messagebox.showinfo(
            "Fertilizer Plan 🇿🇲",
            (
                f"Crop: {crop.title()}\n"
                f"Land: {hectares:.2f} ha\n\n"
                f"Compound D needed: {compound_total:.1f} kg\n"
                f"Urea needed: {urea_total:.1f} kg\n\n"
                "Use local extension officer guidelines to fine-tune soil-specific rates."
            ),
        )

    def drought_risk_check(self):
        rainfall = simpledialog.askfloat(
            "Rainfall", "Enter expected seasonal rainfall (mm):"
        )
        if rainfall is None or rainfall < 0:
            messagebox.showerror("Input Error", "Please enter valid rainfall")
            return

        water_source = simpledialog.askstring(
            "Water Source",
            "Main water source? (rainfed, borehole, river, dam):",
        )
        water_source = (water_source or "").strip().lower()

        risk = "High"
        advice = [
            "Prioritize drought-tolerant seed varieties.",
            "Encourage early planting at first effective rains.",
        ]

        if rainfall >= 800:
            risk = "Low"
            advice = [
                "Maintain normal planting schedule.",
                "Promote soil moisture conservation and drainage checks.",
            ]
        elif rainfall >= 600:
            risk = "Medium"
            advice = [
                "Use mixed strategy: drought-tolerant seed + staggered planting.",
                "Mulch and rip lines to preserve moisture.",
            ]

        if water_source in {"borehole", "river", "dam"}:
            advice.append("Activate small-scale irrigation support where possible.")

        messagebox.showinfo(
            "Drought Risk Result",
            f"Risk Level: {risk}\n\nRecommended Actions:\n- " + "\n- ".join(advice),
        )

    def citizen_priority_score(self):
        hectares = simpledialog.askfloat("Farm Size", "Farm size in hectares:")
        income = simpledialog.askfloat("Income", "Estimated monthly household income (ZMW):")
        dependents = simpledialog.askinteger("Dependents", "Number of dependents:")
        shocks = simpledialog.askinteger(
            "Recent Shocks",
            "How many shocks in last 12 months? (flood, drought, pests, etc):",
        )

        if None in (hectares, income, dependents, shocks):
            return
        if hectares < 0 or income < 0 or dependents < 0 or shocks < 0:
            messagebox.showerror("Input Error", "All values must be non-negative")
            return

        score = 0
        score += 30 if hectares <= 2 else 15 if hectares <= 5 else 5
        score += 30 if income <= 2000 else 15 if income <= 5000 else 5
        score += min(dependents * 5, 20)
        score += min(shocks * 5, 20)

        if score >= 70:
            category = "High Priority"
        elif score >= 45:
            category = "Medium Priority"
        else:
            category = "Standard Priority"

        messagebox.showinfo(
            "Citizen Support Priority",
            (
                f"Priority Score: {score}/100\n"
                f"Category: {category}\n\n"
                "Suggestion: Use this score to triage fertilizer support, irrigation grants, "
                "and extension officer visits."
            ),
        )

    def pest_alert_advice(self):
        pest = simpledialog.askstring(
            "Pest Issue", "Enter pest problem (fall armyworm, aphids, stalk borer):"
        )
        if not pest:
            return

        pest = pest.strip().lower()
        advice_map = {
            "fall armyworm": [
                "Scout fields twice weekly at early growth stage.",
                "Apply recommended control only when infestation threshold is reached.",
                "Promote community-wide synchronized planting.",
            ],
            "aphids": [
                "Encourage early detection on leaf undersides.",
                "Avoid excess nitrogen that attracts aphids.",
                "Use approved control products through extension guidance.",
            ],
            "stalk borer": [
                "Destroy crop residues after harvest.",
                "Use timely planting to reduce vulnerability window.",
                "Promote crop rotation where possible.",
            ],
        }

        advice = advice_map.get(
            pest,
            [
                "Record outbreak location and intensity.",
                "Contact nearest camp extension office for localized recommendations.",
                "Promote farmer training on integrated pest management.",
            ],
        )

        messagebox.showinfo(
            "Pest Alert Advice",
            f"Problem: {pest.title()}\n\nAction Steps:\n- " + "\n- ".join(advice),
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = ZambiaCalculator(root)
    root.mainloop()
