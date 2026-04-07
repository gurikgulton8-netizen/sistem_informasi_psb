import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")

        self.display = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="ridge", justify="right")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        self.create_buttons()

        self.current_input = ""
        self.operation = ""
        self.first_number = 0

    def create_buttons(self):
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('C', 5, 0), ('CE', 5, 1)
        ]

        for (text, row, col) in buttons:
            button = tk.Button(self.root, text=text, font=("Arial", 15), height=2, width=5,
                               command=lambda t=text: self.on_button_click(t))
            button.grid(row=row, column=col, padx=5, pady=5)

    def on_button_click(self, char):
        if char == 'C':
            self.clear_all()
        elif char == 'CE':
            self.clear_entry()
        elif char == '=':
            self.calculate()
        elif char in '+-*/':
            self.set_operation(char)
        else:
            self.append_to_display(char)

    def append_to_display(self, char):
        self.current_input += char
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current_input)

    def set_operation(self, op):
        if self.current_input:
            self.first_number = float(self.current_input)
            self.operation = op
            self.current_input = ""
            self.display.delete(0, tk.END)

    def calculate(self):
        if self.current_input and self.operation:
            second_number = float(self.current_input)
            if self.operation == '+':
                result = self.first_number + second_number
            elif self.operation == '-':
                result = self.first_number - second_number
            elif self.operation == '*':
                result = self.first_number * second_number
            elif self.operation == '/':
                if second_number != 0:
                    result = self.first_number / second_number
                else:
                    result = "Error"
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            self.current_input = str(result)
            self.operation = ""

    def clear_all(self):
        self.current_input = ""
        self.operation = ""
        self.first_number = 0
        self.display.delete(0, tk.END)

    def clear_entry(self):
        self.current_input = ""
        self.display.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()</content>
<parameter name="filePath">c:\xampp\htdocs\sistem_informasi_penerimaan_psb\sistem_informasi_psb\calculator.py
