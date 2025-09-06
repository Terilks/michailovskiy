from tkinter import *
from tkinter import messagebox

'''
Инициализация ui. Расставление элементов по сетке
'''
def init_ui():
    root.title("Индекс роста и веса")
    root.geometry('500x500')

    label_height.grid(row=0, column=0)
    label_weigth.grid(row=1, column=0)

    entry_height.grid(row=0, column=1)
    entry_weight.grid(row=1, column=1)

    btn_start.grid(row=2)

    label_result.grid(row=3)


def is_digit_input(input):
    if input.isdigit():
        return True
    return False

def validate_entry_height(input):
    if not is_digit_input(input):
        return False
    return True

def validate_entry_weight(input):
    if not is_digit_input(input):
        return False
    return True

def calculate_index(height, weight):
    return weight / (height**2)

def start_command():
    try:
        height = (float)(entry_height.get()) / 100
        weight = (float)(entry_weight.get())

        result = calculate_index(height, weight)

        label_result.config(text=f"Ваш результат: {result}")
    except ZeroDivisionError:
        messagebox.showerror("Ошибка", "Пожалуйста, введите корректное значение")
    except:
        messagebox.showerror("Ошибка", "Пожалуйста, введите корректное значение")


root = Tk()

label_height = Label(root, text="Введите ваш рост:")
label_weigth = Label(root, text="Введите ваш вес:")
label_result = Label(root, text="Ваш результат: ")

reg_entry_height = root.register(validate_entry_height)
reg_entry_weight = root.register(validate_entry_weight)

entry_height = Entry(root, validate='key', validatecommand=(reg_entry_height, '%S'))
entry_weight = Entry(root, validate='key', validatecommand=(reg_entry_weight, '%S'))

btn_start = Button(root, text="Начать", command=start_command)

init_ui()

if __name__ == '__main__':
    mainloop()