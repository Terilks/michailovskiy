import math
from tkinter import *
from tkinter import messagebox

def btn_number_command(number):
    label_result['text'] += str(number)

def btn_clear_command():
    label_result['text'] = ''

def btn_calculate_command():
    operators_const = ['+', '-', '*', '/', '^', '√', '(', ')']

    expr = label_result['text']

    tokens = []
    num_buf = ''
    name_buf = ''

    for c in expr:
        if c.isdigit():
            num_buf += c
        elif c.isalpha():
            if num_buf:
                tokens.append(num_buf)
                num_buf = ''
            name_buf += c
        else:
            if num_buf:
                tokens.append(num_buf)
                num_buf = ''
            if name_buf:
                tokens.append(name_buf)
                name_buf = ''
            if c in operators_const:
                tokens.append(c)
    if num_buf:
        tokens.append(num_buf)
    if name_buf:
        tokens.append(name_buf)

    print("tokens:", tokens)

    priority = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    rpn = []
    operators = []

    for token in tokens:
        if token.isdigit():
            rpn.append(token)

        elif token in priority:
            while (
                operators
                and operators[-1] in priority
                and priority[operators[-1]] >= priority[token]
            ):
                rpn.append(operators.pop())
            operators.append(token)


        elif token == '√' or token.isalpha():
            operators.append(token)

        elif token == '(':
            operators.append(token)

        elif token == ')':
            while (
                operators
                and operators[-1] != '('
            ):
                rpn.append(operators.pop())
            if operators[-1] == '(':
                operators.pop()
            if operators and (operators[-1] == '√' or operators[-1].isalpha()):
                rpn.append(operators.pop())

    while operators:
        if operators[-1] in ('(', ')'):
            raise ValueError()
        rpn.append(operators.pop())

    print(rpn)

    st = []
    for t in rpn:
        try:
            st.append(float(t))
        except ValueError:
            if t == '√':
                if len(st) < 1:
                    raise ValueError()
                a = st.pop()
                if a < 0:
                    messagebox.showerror()
                    return
                st.append(math.sqrt(a))
            elif t == 'sin' or t == 'cos':
                if len(st) < 1:
                    raise ValueError()
                a = st.pop()
                if t == 'sin':
                    st.append(math.sin(a))
                else:
                    st.append(math.cos(a))
            elif t == 'tn' or t == 'ctn':
                if len(st) < 1:
                    raise ValueError()
                a = st.pop()
                if t == 'tn':
                    st.append(math.tan(a))
                else:
                    s = math.sin(a)
                    st.append(math.cos(a) / s)
            elif t == 'abs':
                if len(st) < 1:
                    raise ValueError()
                a = st.pop()
                st.append(abs(a))
            else:
                if len(st) < 2:
                    raise ValueError()
                b = st.pop()
                a = st.pop()
                if t == '+':
                    st.append(a + b)
                elif t == '-':
                    st.append(a - b)
                elif t == '*':
                    st.append(a * b)
                elif t == '^':
                    st.append(a ** b)
                elif t == '/':
                    if b == 0:
                        return
                    st.append(a / b)
                else:
                    raise ValueError()


    result = st[0]
    label_result['text'] = str(result)


root = Tk()

root.title("Calculator")
root.geometry("320x200")

label_result = Label(root, text="", bg='gray')
label_result.grid(row=0, column=0, columnspan=3)

btn_clear = Button(root, text="C", command= lambda: btn_clear_command()).grid(row=1, column=0)
btn_lc = Button(root, text="(", command= lambda: btn_number_command('(')).grid(row=1, column=1)
btn_rc = Button(root, text=")", command= lambda: btn_number_command(')')).grid(row=1, column=2)
btn_divide = Button(root, text="/", command= lambda: btn_number_command('/')).grid(row=1, column=3)
btn_step = Button(root, text="^", command= lambda: btn_number_command('^')).grid(row=1, column=4)

btn_seven = Button(root, text="7", command= lambda: btn_number_command(7)).grid(row=2, column=0)
btn_eight = Button(root, text="8", command= lambda: btn_number_command(8)).grid(row=2, column=1)
btn_nine = Button(root, text="9", command= lambda: btn_number_command(9)).grid(row=2, column=2)
btn_multiply = Button(root, text="*", command= lambda: btn_number_command('*')).grid(row=2, column=3)
btn_step = Button(root, text="√", command= lambda: btn_number_command('√')).grid(row=2, column=4)

btn_four = Button(root, text="4", command= lambda: btn_number_command(4)).grid(row=3, column=0)
btn_five = Button(root, text="5", command= lambda: btn_number_command(5)).grid(row=3, column=1)
btn_six = Button(root, text="6", command= lambda: btn_number_command(6)).grid(row=3, column=2)
btn_minus = Button(root, text="-", command= lambda: btn_number_command('-')).grid(row=3, column=3)
btn_sin = Button(root, text="sin(", command= lambda: btn_number_command('sin(')).grid(row=3, column=4)
btn_tn = Button(root, text="tn(", command= lambda: btn_number_command('tn(')).grid(row=3, column=5)

btn_one = Button(root, text="1", command= lambda: btn_number_command(1)).grid(row=4, column=0)
btn_two = Button(root, text="2", command= lambda: btn_number_command(2)).grid(row=4, column=1)
btn_three = Button(root, text="3", command= lambda: btn_number_command(3)).grid(row=4, column=2)
btn_plus = Button(root, text="+", command= lambda: btn_number_command('+')).grid(row=4, column=3)
btn_cos = Button(root, text="cos(", command=lambda: btn_number_command('cos(')).grid(row=4, column=4)
btn_ctn = Button(root, text="ctn(", command=lambda: btn_number_command('ctn(')).grid(row=4, column=5)

btn_zero = Button(root, text="0", command= lambda: btn_number_command(0)).grid(row=5, column=1)
btn_eql = Button(root, text="=", command= lambda: btn_calculate_command()).grid(row=5, column=3)
btn_abs = Button(root, text="abs(", command= lambda: btn_number_command('abs(')).grid(row=5, column=4)

if __name__ == '__main__':
    mainloop()