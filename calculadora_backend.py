expression = ""
def on_digit_press(digit, display_variable):
    global expression
    expression += str(digit)
    display_variable.set(expression)

def on_operator_press(operator, display_variable):
    global expression
    if not expression and operator == '-':
        expression += operator
        display_variable.set(expression)
        return
    if expression:
        if expression[-1] not in ['+', '-', '*', '/']:
            expression += operator
            display_variable.set(expression)
        elif operator == '-' and expression[-1] in ['+', '*', '/']:
            expression += operator
            display_variable.set(expression)

def clear_display(display_variable):
    global expression
    expression = ""
    display_variable.set("")

def calculate_result(display_variable):
    global expression
    if not expression:
        return
    try:
        result = str(eval(expression))
        display_variable.set(result)
        expression = result
    except (SyntaxError,ZeroDivisionError):
        display_variable.set("Error")
        expression = ""
