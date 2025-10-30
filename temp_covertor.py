from tkinter import *

def convert_temperature():
    """Converts temperature between Celsius, Fahrenheit, and Kelvin."""
    temp = entry.get().strip()
    if temp == "":
        result_label.config(text="Please enter a value!")
        return

    try:
        temp = float(temp)
        from_u = from_var.get()
        to_u = to_var.get()

        # Conversion formulas
        if from_u == "Celsius" and to_u == "Fahrenheit":
            ans = (temp * 9/5) + 32
        elif from_u == "Celsius" and to_u == "Kelvin":
            ans = temp + 273.15
        elif from_u == "Fahrenheit" and to_u == "Celsius":
            ans = (temp - 32) * 5/9
        elif from_u == "Fahrenheit" and to_u == "Kelvin":
            ans = (temp - 32) * 5/9 + 273.15
        elif from_u == "Kelvin" and to_u == "Celsius":
            ans = temp - 273.15
        elif from_u == "Kelvin" and to_u == "Fahrenheit":
            ans = (temp - 273.15) * 9/5 + 32
        else:
            ans = temp

        # Add degree symbols
        symbols = {"Celsius": "°C", "Fahrenheit": "°F", "Kelvin": "K"}
        result_label.config(
            text=f"Result: {round(ans, 2)} {symbols[to_u]}",
            fg="blue"
        )

    except ValueError:
        result_label.config(text="Enter a valid number!", fg="red")

# ---------------- Window setup ----------------
root = Tk()
root.title("🌡 Temperature Converter")
root.geometry("360x300")
root.configure(bg="#f8f8f8")


title = Label(root,text="Temperature Converter",font=("Arial", 16, "bold"),fg="red",bg="#f8f8f8"
)
title.pack(pady=15)


frame = Frame(root, bg="#f8f8f8")
frame.pack(pady=10)

units = ["Celsius", "Fahrenheit", "Kelvin"]

# From dropdown
from_var = StringVar(value="Celsius")
Label(frame, text="From:", font=("Arial", 11), bg="#f8f8f8").grid(row=0, column=0, padx=5, pady=5)
from_menu = OptionMenu(frame, from_var, *units)
from_menu.config(font=("Arial", 10))
from_menu.grid(row=0, column=1, padx=5, pady=5)

#dropdown
to_var = StringVar(value="Fahrenheit")
Label(frame, text="To:", font=("Arial", 11), bg="#f8f8f8").grid(row=1, column=0, padx=5, pady=5)
to_menu = OptionMenu(frame, to_var, *units)
to_menu.config(font=("Arial", 10))
to_menu.grid(row=1, column=1, padx=5, pady=5)

#temperature input
Label(frame, text="Enter value:", font=("Arial", 11), bg="#f8f8f8").grid(row=2, column=0, padx=5, pady=5)
entry = Entry(frame, width=10, font=("Arial", 12))
entry.grid(row=2, column=1, padx=5, pady=5)


convert_btn = Button(root,text="Convert",font=("Arial", 12, "bold"),bg="red",fg="white",width=12,command=convert_temperature)
convert_btn.pack(pady=15)

result_label = Label(root,text="",font=("Arial", 12, "bold"),bg="#f8f8f8",fg="black")
result_label.pack(pady=10)

root.mainloop()
