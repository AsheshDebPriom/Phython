import math
import tkinter as tk


def basic_calculator():
    num1 = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if op == "+":
        print("Result:", num1 + num2)
    elif op == "-":
        print("Result:", num1 - num2)
    elif op == "*":
        print("Result:", num1 * num2)
    elif op == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Division by zero!")
    else:
        print("Invalid operator")


def function_calculator():
    def add(x, y): return x + y
    def sub(x, y): return x - y
    def mul(x, y): return x * y
    def div(x, y): return "Error (div by 0)" if y == 0 else x / y

    choice = input("Choose (+, -, *, /): ")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "+":
        print("Result:", add(a, b))
    elif choice == "-":
        print("Result:", sub(a, b))
    elif choice == "*":
        print("Result:", mul(a, b))
    elif choice == "/":
        print("Result:", div(a, b))
    else:
        print("Invalid input")


def eval_calculator():
    expression = input("Enter calculation (e.g., 2+3*4/2): ")
    try:
        print("Result:", eval(expression))
    except Exception as e:
        print("Error:", e)



def looping_calculator():
    while True:
        print("\nOptions: +, -, *, / or 'q' to quit")
        op = input("Enter operator: ")

        if op.lower() == 'q':
            print("Exiting calculator...")
            break

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if op == "+":
            print("Result:", num1 + num2)
        elif op == "-":
            print("Result:", num1 - num2)
        elif op == "*":
            print("Result:", num1 * num2)
        elif op == "/":
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Error: Division by zero!")
        else:
            print("Invalid operator")



def scientific_calculator():
    print("Options: sqrt, pow, sin, cos, tan, log, exp")
    choice = input("Enter operation: ")

    if choice == "sqrt":
        n = float(input("Enter number: "))
        print("Result:", math.sqrt(n))
    elif choice == "pow":
        a = float(input("Base: "))
        b = float(input("Exponent: "))
        print("Result:", math.pow(a, b))
    elif choice in ["sin", "cos", "tan"]:
        angle = float(input("Enter angle in degrees: "))
        rad = math.radians(angle)
        if choice == "sin":
            print("Result:", math.sin(rad))
        elif choice == "cos":
            print("Result:", math.cos(rad))
        elif choice == "tan":
            print("Result:", math.tan(rad))
    elif choice == "log":
        n = float(input("Enter number: "))
        print("Result:", math.log(n))
    elif choice == "exp":
        n = float(input("Enter number: "))
        print("Result:", math.exp(n))
    else:
        print("Invalid operation")



def gui_calculator():
    def click(btn_text):
        if btn_text == "=":
            try:
                result = str(eval(entry.get()))
                entry.delete(0, tk.END)
                entry.insert(tk.END, result)
            except:
                entry.delete(0, tk.END)
                entry.insert(tk.END, "Error")
        elif btn_text == "C":
            entry.delete(0, tk.END)
        else:
            entry.insert(tk.END, btn_text)

    root = tk.Tk()
    root.title("Calculator")

    entry = tk.Entry(root, width=20, font=("Arial", 18), borderwidth=5, relief="solid")
    entry.grid(row=0, column=0, columnspan=4)

    buttons = [
        "7", "8", "9", "/",
        "4", "5", "6", "*",
        "1", "2", "3", "-",
        "0", "C", "=", "+"
    ]

    row_val, col_val = 1, 0
    for b in buttons:
        tk.Button(root, text=b, width=5, height=2, font=("Arial", 14),
                  command=lambda x=b: click(x)).grid(row=row_val, column=col_val)
        col_val += 1
        if col_val > 3:
            col_val = 0
            row_val += 1

    root.mainloop()


def main():
    while True:
        print("\n=== Python Multi Calculator ===")
        print("1. Basic Calculator")
        print("2. Function-based Calculator")
        print("3. Eval Calculator")
        print("4. Looping Calculator")
        print("5. Scientific Calculator")
        print("6. GUI Calculator (Tkinter)")
        print("7. Exit")

        choice = input("Choose option (1-7): ")

        if choice == "1":
            basic_calculator()
        elif choice == "2":
            function_calculator()
        elif choice == "3":
            eval_calculator()
        elif choice == "4":
            looping_calculator()
        elif choice == "5":
            scientific_calculator()
        elif choice == "6":
            gui_calculator()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
