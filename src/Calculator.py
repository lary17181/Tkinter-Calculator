#Calculator.py
import tkinter
import math

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".","√", "="]
]

right_Symbols = {"÷", "x", "-", "+", "="}
top_symbols = {"AC", "+/-", "+/-","%"}

row_count = len(button_values) #5
column_count = len(button_values[0]) #4


color_light_gray ="#D4D4D2"
color_black ="#1C1C1C"
color_dark_gray = "#505050"
color_orange ="#FF9500"
color_white = "#FFFFFF"

#Windiw setup
window = tkinter.Tk() #create the window
window.title("Calculator")
window.resizable(False,False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45), background=color_black, 
                      foreground=color_white, anchor="e", width=column_count)
#Grid System
label.grid(row=0, column=0, columnspan=column_count , sticky="we")

for row in range(row_count):
    for column in range (column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30), 
                                width=column_count-1, height=1,
                                command= lambda value = value: button_Clicked(value))
        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_Symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white, background=color_dark_gray)

        button.grid(row=row+1, column=column)
frame.pack()

#A + B, A-B, A*B, A/B
A = "0"
Operator =None
B = None

def clear_All():
    global A, B, Operator
    A = "0"
    B = None
    Operator = None
    label["text"] = "0"

def remove_zero_decimal(num):
    if num % 1 == 0:
        return int(num)
    else:
        return str(num)

def button_Clicked(value):
    global right_Symbols, label ,A , B, Operator
    
    if value == "√":
        num = float(label["text"])
        if num < 0:
            label["text"] = "Erro"
        else:
            result = math.sqrt(num)
            label["text"] = remove_zero_decimal(result)
        return  
    
    if value in right_Symbols:
        if value == "=":
           if A is not None and Operator is not None:
               B = label ["text"]
               numA = float(A)
               numB = float(B)

               if Operator == "+":
                   label["text"] = remove_zero_decimal(numA + numB)
               elif Operator == "-":
                   label["text"] = remove_zero_decimal(numA - numB)
               elif Operator == "x":
                   label["text"] = remove_zero_decimal(numA * numB)
               elif Operator == "÷":
                    label["text"] = remove_zero_decimal(numA / numB)

                    clear_All()

                
        elif value in "+-x÷":
            if Operator is None:
                A = label["text"]
                Operator = value
                label["text"] = "0"
                B = "0" 
    elif value in top_symbols:
        if value == "AC":
            clear_All()
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)
        elif value == "√":
            num = float(label["text"])
            if num < 0:
                label["text"] = "Erro"
            else:
                result = math.sqrt(num)
                label["text"] = remove_zero_decimal(result)
    else: #Numbers or .
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value

#Center the window
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()

