import tkinter as tk
root = tk.Tk()
root.title("Calculator")
root.geometry("400x550")
root.resizable(False, False)

entry1 = tk.Entry(root, width=16, borderwidth=2, bg="black", fg="white", justify="right", font=("bold", 24))
entry1.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=15, ipadx=10)

def press(v):
    entry1.insert(tk.END, v)

def clear():
    entry1.delete(0, tk.END)

def backspace():
    entry1.delete(len(entry1.get()) - 1, tk.END)

def sqrt():
    try:
        value = float(entry1.get())
        entry1.delete(0, tk.END)
        entry1.insert(0, str(value ** 0.5))
    except:
        entry1.delete(0, tk.END)
        entry1.insert(0, "Error")

def cal():
    try:
        result = eval(entry1.get())
        entry1.delete(0, tk.END)
        entry1.insert(0, str(result))
    except:
        entry1.delete(0, tk.END)
        entry1.insert(0, "Error")

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+',
    'C','⌫','√'
]

r, c = 1, 0
for i in buttons:
    if i == '=':
        cmd = cal
    elif i == 'C':
        cmd = clear
    elif i == '⌫':
        cmd = backspace
    elif i == '√':
        cmd = sqrt
    else:
        cmd = lambda x=i: press(x)
    tk.Button(root,text=i,font=('bold', 20),width=5,height=2,command=cmd,
        bg="blue" if i in "/*-+=" else "gray",bd=0).grid(row=r, column=c, padx=2, pady=2)
    c += 1
    if c == 4:
        c = 0
        r += 1
root.mainloop()