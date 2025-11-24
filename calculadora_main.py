import tkinter as tk
import calculadora_backend as backend

root = tk.Tk()
root.title("Calculadora")
root.geometry("350x450")
root.resizable(False, False)
root.configure(bg="white")

display_var = tk.StringVar()
display_label = tk.Label(root, textvariable=display_var, font=("Arial", 25, "bold"), bg="black", fg="white", anchor="e", padx=10, pady=10)
display_label.pack(fill="x", padx=10, pady=20)

button_frame = tk.Frame(root, bg="white")
button_frame.pack()

btn_style = {"font": ("Arial", 15), "width": 5, "height": 2, "relief": "ridge", "bd": 3}
num_style = {"bg": "yellow", "fg": "black", "activebackground": "yellow"}
op_style = {"bg": "orange", "fg": "black", "activebackground": "orange"}
eq_style = {"bg": "lightblue", "fg": "black", "activebackground": "lightblue"}
cl_style = {"bg": "red", "fg": "black", "activebackground": "red"}

#Fila 1: (7, 8, 9, /)

btn_7 = tk.Button(button_frame, text='7', command=lambda: backend.on_digit_press('7', display_var), **{**btn_style, **num_style})
btn_7.grid(row=0, column=0, padx=5, pady=5)

btn_8 = tk.Button(button_frame, text='8', command=lambda: backend.on_digit_press('8', display_var), **{**btn_style, **num_style})
btn_8.grid(row=0, column=1, padx=5, pady=5)

btn_9 = tk.Button(button_frame, text='9', command=lambda: backend.on_digit_press('9', display_var), **{**btn_style, **num_style})
btn_9.grid(row=0, column=2, padx=5, pady=5)

btn_divide = tk.Button(button_frame, text='/', command=lambda: backend.on_operator_press('/', display_var), **{**btn_style, **op_style})
btn_divide.grid(row=0, column=3, padx=5, pady=5)


#Fila 2: (4, 5, 6, *)
btn_4 = tk.Button(button_frame, text='4', command=lambda: backend.on_digit_press('4', display_var), **{**btn_style, **num_style})
btn_4.grid(row=1, column=0, padx=5, pady=5)

btn_5 = tk.Button(button_frame, text='5', command=lambda: backend.on_digit_press('5', display_var), **{**btn_style, **num_style})
btn_5.grid(row=1, column=1, padx=5, pady=5)

btn_6 = tk.Button(button_frame, text='6', command=lambda: backend.on_digit_press('6', display_var), **{**btn_style, **num_style})
btn_6.grid(row=1, column=2, padx=5, pady=5)

btn_multiply = tk.Button(button_frame, text='*', command=lambda: backend.on_operator_press('*', display_var), **{**btn_style, **op_style})
btn_multiply.grid(row=1, column=3, padx=5, pady=5)


#Fila 3: (1, 2, 3, -)
btn_1 = tk.Button(button_frame, text='1', command=lambda: backend.on_digit_press('1', display_var), **{**btn_style, **num_style})
btn_1.grid(row=2, column=0, padx=5, pady=5)

btn_2 = tk.Button(button_frame, text='2', command=lambda: backend.on_digit_press('2', display_var), **{**btn_style, **num_style})
btn_2.grid(row=2, column=1, padx=5, pady=5)

btn_3 = tk.Button(button_frame, text='3', command=lambda: backend.on_digit_press('3', display_var), **{**btn_style, **num_style})
btn_3.grid(row=2, column=2, padx=5, pady=5)

btn_subtract = tk.Button(button_frame, text='-', command=lambda: backend.on_operator_press('-', display_var), **{**btn_style, **op_style})
btn_subtract.grid(row=2, column=3, padx=5, pady=5)


#Fila 4: (0, AC, =, +)
btn_0 = tk.Button(button_frame, text='0', command=lambda: backend.on_digit_press('0', display_var), **{**btn_style, **num_style})
btn_0.grid(row=3, column=0, padx=5, pady=5)

btn_clear = tk.Button(button_frame, text='AC', command=lambda: backend.clear_display(display_var), **{**btn_style, **cl_style})
btn_clear.grid(row=3, column=1, padx=5, pady=5)

btn_equals = tk.Button(button_frame, text='=', command=lambda: backend.calculate_result(display_var), **{**btn_style, **eq_style})
btn_equals.grid(row=3, column=2, padx=5, pady=5)

btn_add = tk.Button(button_frame, text='+', command=lambda: backend.on_operator_press('+', display_var), **{**btn_style, **op_style})
btn_add.grid(row=3, column=3, padx=5, pady=5)

root.mainloop()