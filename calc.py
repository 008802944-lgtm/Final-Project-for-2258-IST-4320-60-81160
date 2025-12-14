import tkinter as tk
from tkinter import messagebox

# Custom function to perform the calculations
def calculate(operation):
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "%":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero.")
                return
            result = num1 / num2

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# Creates the main window
root = tk.Tk()
root.title("Calculator | 2258-IST-4320-60-81160 | KL")
root.geometry("320x220")
root.resizable(False, False)

# UI elements
label1 = tk.Label(root, text="Enter first number:")
label1.pack()

entry1 = tk.Entry(root)
entry1.pack()

label2 = tk.Label(root, text="Enter second number:")
label2.pack()

entry2 = tk.Entry(root)
entry2.pack()

# Frame to hold the buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

btn_sub = tk.Button(button_frame, text="-", width=5, command=lambda: calculate("-"))
btn_sub.grid(row=0, column=0, padx=5)

btn_add = tk.Button(button_frame, text="+", width=5, command=lambda: calculate("+"))
btn_add.grid(row=0, column=1, padx=5)

btn_mul = tk.Button(button_frame, text="*", width=5, command=lambda: calculate("*"))
btn_mul.grid(row=0, column=2, padx=5)

btn_div = tk.Button(button_frame, text="%", width=5, command=lambda: calculate("%"))
btn_div.grid(row=0, column=3, padx=5)

result_label = tk.Label(root, text="Result:")
result_label.pack()

# Runs the app
root.mainloop()
