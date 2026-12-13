import math
import re
import tkinter as tk

BG, SCREEN, KEY, OPKEY, EQUALS, HOVER = "#11111b", "#1e1e2e", "#45475a", "#585b70", "#5b4fe0", "#7f849c"
TEXT, ERROR, FONT = "#cdd6f4", "#f38ba8", "Helvetica"

BUTTONS = [
    ["C",    "(",   ")",   "%",  "DEL"],
    ["sqrt(", "7",  "8",   "9",  "/"],
    ["sin(", "4",   "5",   "6",  "*"],
    ["cos(", "1",   "2",   "3",  "-"],
    ["tan(", "0",   ".",   "^",  "+"],
    ["log(", "ln(", "pi",  "e",  "="],
]
OPERATORS = ("/", "*", "-", "+", "^", "%", "C", "DEL")
NAMES = {"sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan,  # angles in radians
         "log": math.log10, "ln": math.log, "pi": math.pi, "e": math.e}


def calculate(expression):
    """Safely evaluate a math expression and return a number."""
    expression = expression.replace("^", "**").replace("×", "*").replace("÷", "/")
    # Implicit multiplication: 2pi -> 2*pi, 3(4+1) -> 3*(4+1), 2sin(1) -> 2*sin(1), (1+2)3 -> (1+2)*3
    expression = re.sub(r"(\d|\)|pi|e)\s*(?=\(|pi|e(?![\da-z])|sqrt|sin|cos|tan|log|ln)", r"\1*", expression)
    expression = re.sub(r"(\)|pi)\s*(?=\d)", r"\1*", expression)
    try:
        result = eval(expression, {"__builtins__": {}}, NAMES)
    except ZeroDivisionError:
        raise ValueError("Cannot divide by zero")
    except OverflowError:
        raise ValueError("Number is too large")
    except ValueError:
        raise ValueError("Math error (e.g. sqrt of a negative)")
    except Exception:
        raise ValueError("Invalid expression")

    if isinstance(result, bool) or not isinstance(result, (int, float)):
        raise ValueError("Invalid expression")
    if isinstance(result, int) and abs(result) >= 10**15:   # keep huge integers readable (1e+20)
        try:
            result = float(result)
        except OverflowError:
            raise ValueError("Number is too large")
    if isinstance(result, float):
        if not math.isfinite(result):
            raise ValueError("Number is too large")
        result = round(result, 12)  # hides float noise like 0.30000000000000004
        return int(result) if result.is_integer() and abs(result) < 1e15 else result
    return result


class Calculator:
    def __init__(self, root):
        root.title("Scientific Calculator")
        root.configure(bg=BG, padx=10, pady=10)
        root.resizable(False, False)

        self.info = tk.Label(root, anchor="e", font=(FONT, 11), bg=BG, fg=TEXT)
        self.info.grid(row=0, column=0, columnspan=5, sticky="ew")
        self.entry = tk.Entry(root, font=(FONT, 26), justify="right", bd=0, bg=SCREEN,
                              fg=TEXT, insertbackground=TEXT)
        self.entry.grid(row=1, column=0, columnspan=5, sticky="ew", pady=8, ipady=10)
        self.entry.focus_set()

        for r, row in enumerate(BUTTONS, start=2):
            for c, label in enumerate(row):
                color = EQUALS if label == "=" else OPKEY if label in OPERATORS else KEY
                # Labels instead of Buttons: colors work the same on Windows, macOS and Linux
                b = tk.Label(root, text=label, font=(FONT, 13), width=5, height=2, bg=color, fg=TEXT)
                b.grid(row=r, column=c, padx=3, pady=3)
                b.bind("<Button-1>", lambda e, t=label: self.press(t))
                b.bind("<Enter>", lambda e, b=b: b.config(bg=HOVER))
                b.bind("<Leave>", lambda e, b=b, col=color: b.config(bg=col))

        root.bind("<Return>", lambda e: self.press("="))
        root.bind("<Escape>", lambda e: self.press("C"))

    def press(self, label):
        if label != "=":
            self.info.config(text="")           # clear old expression / error message
        if label == "C":
            self.entry.delete(0, tk.END)
        elif label == "DEL":                    # remove the character before the cursor
            pos = self.entry.index(tk.INSERT)
            if pos:
                self.entry.delete(pos - 1)
        elif label == "=":
            expression = self.entry.get().strip()
            if not expression:
                return
            try:
                result = calculate(expression)
            except ValueError as error:
                self.info.config(text=str(error), fg=ERROR)
                return
            self.info.config(text=expression + " =", fg=TEXT)
            self.entry.delete(0, tk.END)
            self.entry.insert(0, f"{result:.10g}" if isinstance(result, float) else str(result))
        else:
            self.entry.insert(tk.INSERT, label)  # insert at the cursor


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
